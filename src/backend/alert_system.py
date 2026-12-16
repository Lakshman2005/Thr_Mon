from datetime import datetime
from database import db
from config import Config

class AlertSystem:
    """Real-time alert generation and management system"""
    
    def __init__(self):
        self.alert_thresholds = {
            'CRITICAL': 0.8,  # Confidence threshold for critical alerts
            'HIGH': 0.7,
            'MEDIUM': 0.5,
            'LOW': 0.3
        }
        
        self.alert_callbacks = []
    
    def register_callback(self, callback):
        """Register a callback function for real-time alerts"""
        self.alert_callbacks.append(callback)
    
    def generate_alert(self, threat_data):
        """
        Generate an alert from threat data if it meets criteria
        Returns: alert_id if alert generated, None otherwise
        """
        severity = threat_data.get('severity', 'LOW')
        confidence = threat_data.get('confidence', 0.0)
        category = threat_data.get('category', 'Unknown')
        
        # Check if alert should be generated
        threshold = self.alert_thresholds.get(severity, 0.5)
        
        if confidence < threshold:
            return None  # Don't generate alert for low confidence
        
        # Create alert data
        alert_data = {
            'threat_id': threat_data.get('_id'),
            'category': category,
            'severity': severity,
            'confidence': confidence,
            'title': self._generate_alert_title(threat_data),
            'description': self._generate_alert_description(threat_data),
            'source': threat_data.get('source', 'unknown'),
            'indicators': threat_data.get('indicators', {}),
            'mitre_attack': threat_data.get('mitre_attack', {}),
            'recommended_actions': self._get_recommended_actions(category, severity),
            'timestamp': datetime.utcnow(),
            'acknowledged': False
        }
        
        # Save to database
        alert_id = db.insert_alert(alert_data)
        alert_data['_id'] = alert_id
        
        # Trigger callbacks for real-time notifications
        for callback in self.alert_callbacks:
            try:
                callback(alert_data)
            except Exception as e:
                print(f"Alert callback error: {e}")
        
        return alert_id
    
    def _generate_alert_title(self, threat_data):
        """Generate a concise alert title"""
        category = threat_data.get('category', 'Unknown Threat')
        severity = threat_data.get('severity', 'MEDIUM')
        
        return f"{severity} - {category} Detected"
    
    def _generate_alert_description(self, threat_data):
        """Generate detailed alert description"""
        text = threat_data.get('text', '')
        source = threat_data.get('source', 'unknown')
        author = threat_data.get('author', 'unknown')
        
        # Truncate text if too long
        if len(text) > 200:
            text = text[:200] + '...'
        
        description = f"Threat detected from {source} (author: {author}):\n\n{text}"
        
        # Add MITRE ATT&CK info
        mitre = threat_data.get('mitre_attack', {})
        if mitre.get('tactics'):
            description += f"\n\nMITRE ATT&CK Tactics: {', '.join(mitre['tactics'])}"
        
        # Add threat actors if identified
        if mitre.get('threat_actors'):
            description += f"\n\nPotential Threat Actors: {', '.join(mitre['threat_actors'])}"
        
        return description
    
    def _get_recommended_actions(self, category, severity):
        """Get recommended actions based on threat category and severity"""
        actions = {
            'Phishing': [
                'Alert users about the phishing campaign',
                'Block sender domains/emails',
                'Review email security filters',
                'Conduct phishing awareness training'
            ],
            'Ransomware': [
                'Isolate affected systems immediately',
                'Verify backup integrity',
                'Do NOT pay the ransom',
                'Contact incident response team',
                'Preserve evidence for forensics'
            ],
            'Data Breach': [
                'Contain the breach immediately',
                'Identify scope of compromised data',
                'Reset credentials for affected accounts',
                'Notify affected parties as required',
                'Review access logs'
            ],
            'DDoS Attack': [
                'Enable DDoS mitigation services',
                'Contact ISP for traffic filtering',
                'Scale infrastructure if possible',
                'Monitor traffic patterns'
            ],
            'Malware': [
                'Quarantine infected systems',
                'Run full antivirus scan',
                'Update security signatures',
                'Review endpoint protection logs',
                'Check for lateral movement'
            ],
            'Zero-Day Exploit': [
                'Apply patches immediately when available',
                'Implement temporary mitigations',
                'Monitor for exploitation attempts',
                'Review vulnerability management process'
            ],
            'APT (Advanced Persistent Threat)': [
                'Engage incident response team',
                'Conduct thorough threat hunting',
                'Review all access logs',
                'Implement enhanced monitoring',
                'Consider external forensics support'
            ],
            'Insider Threat': [
                'Investigate user activity',
                'Review access permissions',
                'Preserve evidence',
                'Involve HR and legal teams',
                'Implement additional monitoring'
            ],
            'Supply Chain Attack': [
                'Verify software integrity',
                'Review vendor security practices',
                'Scan for indicators of compromise',
                'Update affected software',
                'Assess blast radius'
            ],
            'Social Engineering': [
                'Alert affected users',
                'Conduct security awareness training',
                'Review authentication mechanisms',
                'Implement additional verification steps'
            ]
        }
        
        base_actions = actions.get(category, [
            'Investigate the threat',
            'Monitor for related activity',
            'Update security controls'
        ])
        
        # Add severity-specific actions
        if severity in ['CRITICAL', 'HIGH']:
            base_actions.insert(0, 'IMMEDIATE ACTION REQUIRED')
            base_actions.append('Escalate to security leadership')
        
        return base_actions
    
    def get_active_alerts(self, limit=20):
        """Get all active (unacknowledged) alerts"""
        return db.get_alerts(limit=limit, acknowledged=False)
    
    def get_all_alerts(self, limit=50):
        """Get all alerts"""
        return db.get_alerts(limit=limit)
    
    def acknowledge_alert(self, alert_id):
        """Mark an alert as acknowledged"""
        return db.acknowledge_alert(alert_id)
    
    def get_alert_statistics(self):
        """Get alert statistics for dashboard"""
        all_alerts = db.get_alerts(limit=1000)
        
        stats = {
            'total_alerts': len(all_alerts),
            'active_alerts': len([a for a in all_alerts if not a.get('acknowledged', False)]),
            'by_severity': {
                'CRITICAL': 0,
                'HIGH': 0,
                'MEDIUM': 0,
                'LOW': 0
            },
            'by_category': {}
        }
        
        for alert in all_alerts:
            severity = alert.get('severity', 'LOW')
            category = alert.get('category', 'Unknown')
            
            stats['by_severity'][severity] = stats['by_severity'].get(severity, 0) + 1
            stats['by_category'][category] = stats['by_category'].get(category, 0) + 1
        
        return stats

# Global alert system instance
alert_system = AlertSystem()
