import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    # Database Configuration
    MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/threat_monitor')
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379')
    
    # Twitter API Configuration
    TWITTER_API_KEY = os.getenv('TWITTER_API_KEY', '')
    TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET', '')
    TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN', '')
    TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN', '')
    TWITTER_ACCESS_SECRET = os.getenv('TWITTER_ACCESS_SECRET', '')
    
    # MITRE ATT&CK Configuration
    MITRE_API_URL = os.getenv('MITRE_API_URL', 'https://raw.githubusercontent.com/mitre/cti/master/enterprise-attack/enterprise-attack.json')
    
    # Alert Configuration
    ENABLE_EMAIL_ALERTS = os.getenv('ENABLE_EMAIL_ALERTS', 'False') == 'True'
    SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
    SMTP_USERNAME = os.getenv('SMTP_USERNAME', '')
    SMTP_PASSWORD = os.getenv('SMTP_PASSWORD', '')
    ALERT_EMAIL = os.getenv('ALERT_EMAIL', '')
    
    # ML Model Configuration
    MODEL_PATH = os.getenv('MODEL_PATH', '../ml/models/threat_classifier.pkl')
    CONFIDENCE_THRESHOLD = float(os.getenv('CONFIDENCE_THRESHOLD', '0.7'))
    
    # Frontend Configuration
    FRONTEND_URL = os.getenv('FRONTEND_URL', 'http://localhost:3000')
    
    # Threat Monitoring Keywords
    THREAT_KEYWORDS = [
        'cyber attack', 'data breach', 'ransomware', 'phishing', 
        'malware', 'ddos', 'vulnerability', 'exploit', 'zero-day',
        'apt', 'threat actor', 'cybersecurity', 'infosec', 'security breach',
        'hacker', 'cyber threat', 'security alert', 'cve', 'patch'
    ]
    
    # Threat Categories
    THREAT_CATEGORIES = [
        'Phishing',
        'Ransomware',
        'Data Breach',
        'DDoS Attack',
        'Malware',
        'Zero-Day Exploit',
        'APT (Advanced Persistent Threat)',
        'Insider Threat',
        'Supply Chain Attack',
        'Social Engineering'
    ]
    
    # Severity Levels
    SEVERITY_LEVELS = {
        'CRITICAL': 4,
        'HIGH': 3,
        'MEDIUM': 2,
        'LOW': 1
    }
    
    # Demo Mode (uses simulated data if Twitter API not available)
    DEMO_MODE = not bool(TWITTER_BEARER_TOKEN)
