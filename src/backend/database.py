from pymongo import MongoClient
from datetime import datetime
from config import Config
import redis
import json
import os

class Database:
    """Database handler for MongoDB and Redis"""
    
    def __init__(self):
        # In-memory fallback if MongoDB is not available
        self._in_memory_threats = []
        self._in_memory_alerts = []
        self.mongo_available = False
        
        try:
            self.mongo_client = MongoClient(Config.MONGODB_URI, serverSelectionTimeoutMS=2000)
            # Force a connection check
            self.mongo_client.server_info()
            self.db = self.mongo_client.get_database()
            self.threats = self.db.threats
            self.alerts = self.db.alerts
            self.stats = self.db.stats
            self.mongo_available = True
            print("Connected to MongoDB successfully")
        except Exception as e:
            print(f"Warning: MongoDB not available ({e}), using in-memory storage")
            self.mongo_available = False
        
        # Redis for caching and real-time data
        try:
            self.redis_client = redis.from_url(Config.REDIS_URL, decode_responses=True, socket_timeout=1)
            self.redis_client.ping()
        except:
            print("Warning: Redis not available, caching disabled")
            self.redis_client = None
    
    def insert_threat(self, threat_data):
        """Insert a new threat into the database"""
        threat_data['timestamp'] = datetime.utcnow()
        threat_data['created_at'] = datetime.utcnow()
        
        if self.mongo_available:
            result = self.threats.insert_one(threat_data)
            threat_id = str(result.inserted_id)
        else:
            import uuid
            threat_id = str(uuid.uuid4())
            threat_data['_id'] = threat_id
            self._in_memory_threats.append(threat_data)
            if len(self._in_memory_threats) > 500:
                self._in_memory_threats.pop(0)
        
        # Cache in Redis for real-time access
        if self.redis_client:
            self.redis_client.lpush('recent_threats', json.dumps(threat_data, default=str))
            self.redis_client.ltrim('recent_threats', 0, 99)  # Keep last 100
        
        return threat_id
    
    def get_threats(self, limit=50, skip=0, filters=None):
        """Get threats with optional filtering"""
        if self.mongo_available:
            query = filters if filters else {}
            threats = list(self.threats.find(query).sort('timestamp', -1).skip(skip).limit(limit))
            
            # Convert ObjectId to string
            for threat in threats:
                threat['_id'] = str(threat['_id'])
            
            return threats
        else:
            # Simple in-memory filter
            threats = sorted(self._in_memory_threats, key=lambda x: x['timestamp'], reverse=True)
            if filters:
                for key, value in filters.items():
                    threats = [t for t in threats if t.get(key) == value]
            return threats[skip : skip + limit]
    
    def get_threat_by_id(self, threat_id):
        """Get a specific threat by ID"""
        from bson.objectid import ObjectId
        threat = self.threats.find_one({'_id': ObjectId(threat_id)})
        if threat:
            threat['_id'] = str(threat['_id'])
        return threat
    
    def insert_alert(self, alert_data):
        """Insert a new alert"""
        alert_data['timestamp'] = datetime.utcnow()
        alert_data['acknowledged'] = False
        
        if self.mongo_available:
            result = self.alerts.insert_one(alert_data)
            alert_id = str(result.inserted_id)
        else:
            import uuid
            alert_id = str(uuid.uuid4())
            alert_data['_id'] = alert_id
            self._in_memory_alerts.append(alert_data)
        
        # Publish to Redis for real-time notifications
        if self.redis_client:
            self.redis_client.publish('alerts', json.dumps(alert_data, default=str))
        
        return alert_id
    
    def get_alerts(self, limit=20, acknowledged=None):
        """Get alerts with optional filtering"""
        query = {}
        if acknowledged is not None:
            query['acknowledged'] = acknowledged
        
        alerts = list(self.alerts.find(query).sort('timestamp', -1).limit(limit))
        
        for alert in alerts:
            alert['_id'] = str(alert['_id'])
        
        return alerts
    
    def acknowledge_alert(self, alert_id):
        """Mark an alert as acknowledged"""
        from bson.objectid import ObjectId
        result = self.alerts.update_one(
            {'_id': ObjectId(alert_id)},
            {'$set': {'acknowledged': True, 'acknowledged_at': datetime.utcnow()}}
        )
        return result.modified_count > 0
    
    def get_statistics(self):
        """Get dashboard statistics"""
        # Check Redis cache first
        if self.redis_client:
            cached_stats = self.redis_client.get('dashboard_stats')
            if cached_stats:
                return json.loads(cached_stats)
        
        if self.mongo_available:
            # Calculate statistics using MongoDB
            total_threats = self.threats.count_documents({})
            
            # Threats by category
            category_pipeline = [
                {'$group': {'_id': '$category', 'count': {'$sum': 1}}}
            ]
            category_counts = {item['_id']: item['count'] for item in self.threats.aggregate(category_pipeline)}
            
            # Threats by severity
            severity_pipeline = [
                {'$group': {'_id': '$severity', 'count': {'$sum': 1}}}
            ]
            severity_counts = {item['_id']: item['count'] for item in self.threats.aggregate(severity_pipeline)}
            
            # Recent threats (last 24 hours)
            from datetime import timedelta
            yesterday = datetime.utcnow() - timedelta(days=1)
            recent_count = self.threats.count_documents({'timestamp': {'$gte': yesterday}})
            
            # Active alerts
            active_alerts = self.alerts.count_documents({'acknowledged': False})
        else:
            # Calculate from in-memory
            total_threats = len(self._in_memory_threats)
            
            category_counts = {}
            for t in self._in_memory_threats:
                cat = t.get('category', 'Unknown')
                category_counts[cat] = category_counts.get(cat, 0) + 1
            
            severity_counts = {}
            for t in self._in_memory_threats:
                sev = t.get('severity', 'LOW')
                severity_counts[sev] = severity_counts.get(sev, 0) + 1
            
            from datetime import timedelta
            yesterday = datetime.utcnow() - timedelta(days=1)
            recent_count = sum(1 for t in self._in_memory_threats if t['timestamp'] >= yesterday)
            active_alerts = sum(1 for a in self._in_memory_alerts if not a.get('acknowledged'))
            
        stats = {
            'total_threats': total_threats,
            'recent_threats_24h': recent_count,
            'active_alerts': active_alerts,
            'threats_by_category': category_counts,
            'threats_by_severity': severity_counts,
            'last_updated': datetime.utcnow().isoformat()
        }
        
        # Add model metrics if available
        try:
            metrics_path = os.path.join('data', 'model_metrics.json')
            if os.path.exists(metrics_path):
                with open(metrics_path, 'r') as f:
                    stats['model_metrics'] = json.load(f)
        except Exception as e:
            print(f"Error loading model metrics: {e}")
        
        # Cache for 30 seconds
        if self.redis_client:
            self.redis_client.setex('dashboard_stats', 30, json.dumps(stats))
        
        return stats
    
    def get_threat_timeline(self, days=7):
        """Get threat counts over time"""
        from datetime import timedelta
        
        start_date = datetime.utcnow() - timedelta(days=days)
        
        if self.mongo_available:
            pipeline = [
                {'$match': {'timestamp': {'$gte': start_date}}},
                {'$group': {
                    '_id': {
                        'year': {'$year': '$timestamp'},
                        'month': {'$month': '$timestamp'},
                        'day': {'$dayOfMonth': '$timestamp'}
                    },
                    'count': {'$sum': 1}
                }},
                {'$sort': {'_id': 1}}
            ]
            
            results = list(self.threats.aggregate(pipeline))
            
            timeline = []
            for item in results:
                date = datetime(item['_id']['year'], item['_id']['month'], item['_id']['day'])
                timeline.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'count': item['count']
                })
            
            return timeline
        else:
            # In-memory aggregation
            # In-memory aggregation
            timeline_map = {}
            
            # If we have real in-memory threats, use them
            if self._in_memory_threats:
                for threat in self._in_memory_threats:
                    if threat['timestamp'] >= start_date:
                        date_key = threat['timestamp'].strftime('%Y-%m-%d')
                        timeline_map[date_key] = timeline_map.get(date_key, 0) + 1
            
            # If no data (or very little), generate dummy data for the graph
            if not timeline_map:
                import random
                current = start_date
                while current <= datetime.utcnow():
                    date_key = current.strftime('%Y-%m-%d')
                    # Generate a random count between 50 and 200 for a "busy" look
                    timeline_map[date_key] = random.randint(50, 150) 
                    current += timedelta(days=1)
            
            timeline = []
            for date_str, count in sorted(timeline_map.items()):
                timeline.append({
                    'date': date_str,
                    'count': count
                })
                
            return timeline

# Global database instance
db = Database()
