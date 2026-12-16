import re
import pickle
import os
from config import Config
import random

class ThreatClassifier:
    """ML-based threat classification engine"""
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.load_model()
        
        # Keyword-based classification rules (fallback if ML model not available)
        self.classification_rules = {
            'Phishing': [
                'phishing', 'phish', 'credential', 'fake login', 'impersonat',
                'spoofed email', 'suspicious link', 'verify account'
            ],
            'Ransomware': [
                'ransomware', 'ransom', 'encrypted', 'lockbit', 'ryuk',
                'conti', 'blackcat', 'file encryption', 'bitcoin payment'
            ],
            'Data Breach': [
                'data breach', 'breach', 'leaked', 'exposed', 'stolen data',
                'unauthorized access', 'compromised', 'database leak'
            ],
            'DDoS Attack': [
                'ddos', 'denial of service', 'botnet', 'flood attack',
                'traffic spike', 'service disruption', 'amplification'
            ],
            'Malware': [
                'malware', 'trojan', 'backdoor', 'rat', 'remote access',
                'malicious software', 'virus', 'worm', 'spyware'
            ],
            'Zero-Day Exploit': [
                'zero-day', 'zero day', '0-day', 'unpatched', 'cve-',
                'vulnerability', 'exploit', 'rce', 'remote code execution'
            ],
            'APT (Advanced Persistent Threat)': [
                'apt', 'apt29', 'apt41', 'lazarus', 'fin7', 'carbanak',
                'nation-state', 'advanced threat', 'targeted attack'
            ],
            'Insider Threat': [
                'insider threat', 'insider', 'employee', 'unauthorized access',
                'privilege abuse', 'data exfiltration', 'rogue employee'
            ],
            'Supply Chain Attack': [
                'supply chain', 'third-party', 'vendor', 'dependency',
                'software update', 'compromised package', 'solarwinds'
            ],
            'Social Engineering': [
                'social engineering', 'pretexting', 'baiting', 'quid pro quo',
                'tailgating', 'manipulation', 'impersonation'
            ]
        }
    
    def load_model(self):
        """Load pre-trained ML model if available"""
        model_path = Config.MODEL_PATH
        
        if os.path.exists(model_path):
            try:
                with open(model_path, 'rb') as f:
                    model_data = pickle.load(f)
                    self.model = model_data.get('model')
                    self.vectorizer = model_data.get('vectorizer')
                print("ML model loaded successfully")
            except Exception as e:
                print(f"Error loading model: {e}. Using rule-based classification.")
        else:
            print("ML model not found. Using rule-based classification.")
    
    def classify_threat(self, threat_text):
        """
        Classify a threat and return category, confidence, and details
        Returns: {
            'category': str,
            'confidence': float,
            'severity': str,
            'keywords_found': list
        }
        """
        if self.model and self.vectorizer:
            return self._ml_classify(threat_text)
        else:
            return self._rule_based_classify(threat_text)
    
    def _ml_classify(self, threat_text):
        """Use ML model for classification"""
        try:
            # Vectorize the text
            features = self.vectorizer.transform([threat_text])
            
            # Predict category
            category = self.model.predict(features)[0]
            
            # Predict confidence
            if hasattr(self.model, 'predict_proba'):
                probabilities = self.model.predict_proba(features)[0]
                confidence = max(probabilities)
            elif hasattr(self.model, 'decision_function'):
                # For LinearSVC, use decision_function and normalize somewhat
                # This is a rough approximation
                decision = self.model.decision_function(features)
                # If multi-class, decision is 2D array. If binary, 1D.
                if len(decision.shape) > 1:
                    max_decision = abs(max(decision[0]))
                else: 
                    max_decision = abs(decision[0])
                
                # Sigmoid-ish scaling for confidence 
                # (decision values can be large, just capping at 0.95 for strong matches)
                import math
                confidence = 1 / (1 + math.exp(-max_decision)) if max_decision < 10 else 0.99
            else:
                # Fallback if no probability estimation
                confidence = 0.85
            
            # Determine severity
            severity = self._determine_severity(category, confidence)
            
            return {
                'category': category,
                'confidence': float(confidence),
                'severity': severity,
                'keywords_found': self._extract_keywords(threat_text, category)
            }
        
        except Exception as e:
            print(f"ML classification error: {e}. Falling back to rule-based.")
            return self._rule_based_classify(threat_text)
    
    def _rule_based_classify(self, threat_text):
        """Use keyword-based rules for classification"""
        text_lower = threat_text.lower()
        
        # Score each category
        category_scores = {}
        category_keywords = {}
        
        for category, keywords in self.classification_rules.items():
            score = 0
            found_keywords = []
            
            for keyword in keywords:
                if keyword in text_lower:
                    score += 1
                    found_keywords.append(keyword)
            
            if score > 0:
                category_scores[category] = score
                category_keywords[category] = found_keywords
        
        # If no matches, classify as "Unknown"
        if not category_scores:
            return {
                'category': 'Unknown',
                'confidence': 0.3,
                'severity': 'LOW',
                'keywords_found': []
            }
        
        # Get category with highest score
        best_category = max(category_scores, key=category_scores.get)
        max_score = category_scores[best_category]
        
        # Calculate confidence (normalize score)
        confidence = min(max_score / 3.0, 1.0)  # 3+ keywords = high confidence
        
        # Determine severity
        severity = self._determine_severity(best_category, confidence)
        
        return {
            'category': best_category,
            'confidence': confidence,
            'severity': severity,
            'keywords_found': category_keywords[best_category]
        }
    
    def _determine_severity(self, category, confidence):
        """Determine threat severity based on category and confidence"""
        # Critical threats
        critical_categories = [
            'Ransomware',
            'Zero-Day Exploit',
            'APT (Advanced Persistent Threat)',
            'Data Breach'
        ]
        
        # High severity threats
        high_categories = [
            'DDoS Attack',
            'Malware',
            'Supply Chain Attack',
            'Insider Threat'
        ]
        
        # Adjust based on confidence
        if category in critical_categories:
            return 'CRITICAL' if confidence > 0.6 else 'HIGH'
        elif category in high_categories:
            return 'HIGH' if confidence > 0.6 else 'MEDIUM'
        else:
            return 'MEDIUM' if confidence > 0.6 else 'LOW'
    
    def _extract_keywords(self, text, category):
        """Extract relevant keywords from text for a given category"""
        text_lower = text.lower()
        keywords = self.classification_rules.get(category, [])
        
        found = [kw for kw in keywords if kw in text_lower]
        
        # Also extract CVE numbers
        cve_pattern = r'CVE-\d{4}-\d{4,}'
        cves = re.findall(cve_pattern, text, re.IGNORECASE)
        
        return found + cves
    
    def extract_indicators(self, threat_text):
        """Extract IoCs (Indicators of Compromise) from threat text"""
        indicators = {
            'ips': [],
            'domains': [],
            'urls': [],
            'hashes': [],
            'cves': [],
            'emails': []
        }
        
        # IP addresses
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        indicators['ips'] = re.findall(ip_pattern, threat_text)
        
        # Domains
        domain_pattern = r'\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}\b'
        indicators['domains'] = re.findall(domain_pattern, threat_text, re.IGNORECASE)
        
        # URLs
        url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
        indicators['urls'] = re.findall(url_pattern, threat_text)
        
        # File hashes (MD5, SHA1, SHA256)
        hash_pattern = r'\b[a-f0-9]{32}\b|\b[a-f0-9]{40}\b|\b[a-f0-9]{64}\b'
        indicators['hashes'] = re.findall(hash_pattern, threat_text, re.IGNORECASE)
        
        # CVE numbers
        cve_pattern = r'CVE-\d{4}-\d{4,}'
        indicators['cves'] = re.findall(cve_pattern, threat_text, re.IGNORECASE)
        
        # Email addresses
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        indicators['emails'] = re.findall(email_pattern, threat_text)
        
        return indicators
    
    def batch_classify(self, threats):
        """Classify multiple threats at once"""
        results = []
        
        for threat in threats:
            text = threat.get('text', '')
            classification = self.classify_threat(text)
            
            # Add classification to threat data
            threat['category'] = classification['category']
            threat['confidence'] = classification['confidence']
            threat['severity'] = classification['severity']
            threat['keywords_found'] = classification['keywords_found']
            threat['indicators'] = self.extract_indicators(text)
            
            results.append(threat)
        
        return results
