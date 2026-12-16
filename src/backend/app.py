from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import threading
import time
from datetime import datetime

from config import Config
from database import db
from osint_collector import OSINTCollector
from smart_filter import SmartFilter
from threat_classifier import ThreatClassifier
from mitre_mapper import MITREMapper
from alert_system import alert_system

app = Flask(__name__)
app.config['SECRET_KEY'] = Config.SECRET_KEY
CORS(app, origins=[Config.FRONTEND_URL])
# Force threading mode for Windows compatibility and debugging stability
socketio = SocketIO(app, cors_allowed_origins=[Config.FRONTEND_URL], async_mode='threading')

# Initialize components
osint_collector = OSINTCollector()
smart_filter = SmartFilter()
threat_classifier = ThreatClassifier()
mitre_mapper = MITREMapper()

# Global state
threat_processing_active = False

def process_threat_data(raw_threat):
    """Process raw threat data through the pipeline"""
    try:
        # Step 1: Smart filtering
        is_credible, credibility_score, reason = smart_filter.filter_threat(raw_threat)
        
        if not is_credible:
            print(f"Filtered out threat: {reason}")
            return None
        
        raw_threat['credibility_score'] = credibility_score
        raw_threat['credibility_reason'] = reason
        
        # Step 2: Threat classification
        classification = threat_classifier.classify_threat(raw_threat['text'])
        raw_threat.update(classification)
        
        # Step 3: Extract indicators
        raw_threat['indicators'] = threat_classifier.extract_indicators(raw_threat['text'])
        
        # Step 4: MITRE ATT&CK mapping
        mitre_data = mitre_mapper.map_threat(raw_threat)
        raw_threat['mitre_attack'] = mitre_data
        
        # Step 5: Save to database
        threat_id = db.insert_threat(raw_threat)
        raw_threat['_id'] = threat_id
        
        # Step 6: Generate alert if needed
        alert_id = alert_system.generate_alert(raw_threat)
        if alert_id:
            raw_threat['alert_generated'] = True
            raw_threat['alert_id'] = alert_id
        
        # Prepare for emission (convert datetime to string)
        emission_data = raw_threat.copy()
        if 'timestamp' in emission_data and isinstance(emission_data['timestamp'], datetime):
            emission_data['timestamp'] = emission_data['timestamp'].isoformat()
        if 'created_at' in emission_data and isinstance(emission_data['created_at'], datetime):
            emission_data['created_at'] = emission_data['created_at'].isoformat()
        if '_id' in emission_data:
            emission_data['_id'] = str(emission_data['_id'])
            
        # Step 7: Emit to connected clients via WebSocket
        socketio.emit('new_threat', emission_data)
        
        print(f"Processed threat: {classification['category']} - {classification['severity']}")
        
        return raw_threat
    
    except Exception as e:
        print(f"Error processing threat: {e}")
        return None

def threat_collection_worker():
    """Background worker for collecting and processing threats"""
    global threat_processing_active
    
    print("Starting threat collection worker...")
    
    def handle_new_threat(raw_threat):
        """Callback for new threats from OSINT collector"""
        processed = process_threat_data(raw_threat)
        if processed:
            # Emit statistics update
            stats = db.get_statistics()
            socketio.emit('stats_update', stats)
    
    # Start collecting threats
    osint_collector.collect_threats_stream(handle_new_threat)

# API Routes

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'demo_mode': Config.DEMO_MODE
    })

@app.route('/api/threats', methods=['GET'])
def get_threats():
    """Get threats with optional filtering"""
    try:
        limit = int(request.args.get('limit', 50))
        skip = int(request.args.get('skip', 0))
        category = request.args.get('category')
        severity = request.args.get('severity')
        
        filters = {}
        if category:
            filters['category'] = category
        if severity:
            filters['severity'] = severity
        
        threats = db.get_threats(limit=limit, skip=skip, filters=filters)
        
        return jsonify({
            'success': True,
            'count': len(threats),
            'threats': threats
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/threats/<threat_id>', methods=['GET'])
def get_threat(threat_id):
    """Get a specific threat by ID"""
    try:
        threat = db.get_threat_by_id(threat_id)
        
        if not threat:
            return jsonify({'success': False, 'error': 'Threat not found'}), 404
        
        return jsonify({
            'success': True,
            'threat': threat
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """Get dashboard statistics"""
    try:
        stats = db.get_statistics()
        return jsonify({
            'success': True,
            'stats': stats
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/stats/timeline', methods=['GET'])
def get_timeline():
    """Get threat timeline"""
    try:
        days = int(request.args.get('days', 7))
        timeline = db.get_threat_timeline(days=days)
        
        return jsonify({
            'success': True,
            'timeline': timeline
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/alerts', methods=['GET'])
def get_alerts():
    """Get alerts"""
    try:
        limit = int(request.args.get('limit', 20))
        active_only = request.args.get('active_only', 'false').lower() == 'true'
        
        if active_only:
            alerts = alert_system.get_active_alerts(limit=limit)
        else:
            alerts = alert_system.get_all_alerts(limit=limit)
        
        return jsonify({
            'success': True,
            'count': len(alerts),
            'alerts': alerts
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/alerts/<alert_id>/acknowledge', methods=['POST'])
def acknowledge_alert(alert_id):
    """Acknowledge an alert"""
    try:
        success = alert_system.acknowledge_alert(alert_id)
        
        if success:
            return jsonify({'success': True, 'message': 'Alert acknowledged'})
        else:
            return jsonify({'success': False, 'error': 'Alert not found'}), 404
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/mitre/tactics', methods=['GET'])
def get_mitre_tactics():
    """Get all MITRE ATT&CK tactics"""
    try:
        tactics = mitre_mapper.get_all_tactics()
        return jsonify({
            'success': True,
            'tactics': tactics
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/mitre/heatmap', methods=['GET'])
def get_mitre_heatmap():
    """Get MITRE ATT&CK tactics heatmap"""
    try:
        limit = int(request.args.get('limit', 100))
        threats = db.get_threats(limit=limit)
        heatmap = mitre_mapper.get_tactics_heatmap(threats)
        
        return jsonify({
            'success': True,
            'heatmap': heatmap
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all threat categories"""
    return jsonify({
        'success': True,
        'categories': Config.THREAT_CATEGORIES
    })

# WebSocket Events

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print('Client connected')
    emit('connection_response', {'status': 'connected'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected')

@socketio.on('request_stats')
def handle_stats_request():
    """Handle stats request from client"""
    stats = db.get_statistics()
    emit('stats_update', stats)

# Start background threat collection
def start_threat_collection():
    """Start the threat collection in a background thread"""
    global threat_processing_active
    
    if not threat_processing_active:
        threat_processing_active = True
        socketio.start_background_task(threat_collection_worker)
        print("Threat collection started")

if __name__ == '__main__':
    # Start threat collection
    start_threat_collection()
    
    # Run the Flask app
    print(f"Starting server on http://localhost:5000")
    print(f"Demo mode: {Config.DEMO_MODE}")
    socketio.run(app, host='0.0.0.0', port=5000, debug=Config.DEBUG)
