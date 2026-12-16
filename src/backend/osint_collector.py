import tweepy
import random
from datetime import datetime, timedelta
from config import Config
import time

class OSINTCollector:
    """Collects cybersecurity threat intelligence from Twitter and other sources"""
    
    def __init__(self):
        self.demo_mode = Config.DEMO_MODE
        
        if not self.demo_mode:
            # Initialize Twitter API client
            self.client = tweepy.Client(
                bearer_token=Config.TWITTER_BEARER_TOKEN,
                consumer_key=Config.TWITTER_API_KEY,
                consumer_secret=Config.TWITTER_API_SECRET,
                access_token=Config.TWITTER_ACCESS_TOKEN,
                access_token_secret=Config.TWITTER_ACCESS_SECRET,
                wait_on_rate_limit=True
            )
        else:
            print("Running in DEMO MODE - using simulated threat data")
            self.client = None
    
    def collect_threats_stream(self, callback):
        """Stream real-time threats (or simulate in demo mode)"""
        if self.demo_mode:
            self._simulate_threat_stream(callback)
        else:
            self._collect_from_twitter(callback)
    
    def _collect_from_twitter(self, callback):
        """Collect real threats from Twitter API"""
        try:
            # Search for recent tweets with threat keywords
            query = ' OR '.join([f'"{keyword}"' for keyword in Config.THREAT_KEYWORDS[:10]])
            query += ' -is:retweet lang:en'
            
            tweets = self.client.search_recent_tweets(
                query=query,
                max_results=10,
                tweet_fields=['created_at', 'author_id', 'public_metrics', 'entities'],
                expansions=['author_id'],
                user_fields=['username', 'verified']
            )
            
            if tweets.data:
                for tweet in tweets.data:
                    # Find author info
                    author = None
                    if tweets.includes and 'users' in tweets.includes:
                        author = next((u for u in tweets.includes['users'] if u.id == tweet.author_id), None)
                    
                    threat_data = {
                        'source': 'twitter',
                        'source_id': str(tweet.id),
                        'text': tweet.text,
                        'author': author.username if author else 'unknown',
                        'author_verified': author.verified if author else False,
                        'timestamp': tweet.created_at,
                        'engagement': tweet.public_metrics,
                        'raw_data': tweet.data
                    }
                    
                    callback(threat_data)
        
        except Exception as e:
            print(f"Error collecting from Twitter: {e}")
    
    def _simulate_threat_stream(self, callback):
        """Simulate threat data for demo purposes"""
        threat_templates = [
            {
                'text': 'ALERT: New phishing campaign targeting {target} users detected. Attackers impersonating {brand} to steal credentials. #cybersecurity #phishing',
                'category': 'Phishing',
                'severity': 'HIGH'
            },
            {
                'text': 'Breaking: {organization} confirms data breach affecting {number} million users. Personal information including emails and passwords compromised. #databreach #infosec',
                'category': 'Data Breach',
                'severity': 'CRITICAL'
            },
            {
                'text': 'New ransomware variant "{name}" spreading rapidly. Uses {technique} for initial access. Organizations advised to patch immediately. #ransomware #cyberthreat',
                'category': 'Ransomware',
                'severity': 'CRITICAL'
            },
            {
                'text': 'Zero-day vulnerability discovered in {software}. CVE-{cve} allows remote code execution. Patch not yet available. #zeroday #vulnerability',
                'category': 'Zero-Day Exploit',
                'severity': 'CRITICAL'
            },
            {
                'text': 'Massive DDoS attack targeting {target} infrastructure. Traffic exceeding {volume} Gbps. Services experiencing disruptions. #ddos #cyberattack',
                'category': 'DDoS Attack',
                'severity': 'HIGH'
            },
            {
                'text': 'APT group {group} linked to recent supply chain attack. Malicious code injected into {software} update. #apt #supplychain',
                'category': 'APT (Advanced Persistent Threat)',
                'severity': 'CRITICAL'
            },
            {
                'text': 'New malware strain "{name}" detected in the wild. Targets {platform} systems using {method}. #malware #cybersecurity',
                'category': 'Malware',
                'severity': 'MEDIUM'
            },
            {
                'text': 'Social engineering campaign impersonating {authority} to distribute malware. Users urged to verify sender identity. #socialengineering #phishing',
                'category': 'Social Engineering',
                'severity': 'MEDIUM'
            },
            {
                'text': 'Critical vulnerability in {product} allows privilege escalation. Affects versions {version}. Update immediately. #vulnerability #patch',
                'category': 'Zero-Day Exploit',
                'severity': 'HIGH'
            },
            {
                'text': 'Insider threat at {company} results in unauthorized data access. Investigation ongoing. #insiderthreat #datasecurity',
                'category': 'Insider Threat',
                'severity': 'HIGH'
            }
        ]
        
        targets = ['Microsoft Office 365', 'Google Workspace', 'banking', 'healthcare', 'government', 'financial services']
        brands = ['PayPal', 'Amazon', 'Microsoft', 'Apple', 'Google', 'Netflix']
        organizations = ['Acme Corp', 'TechGiant Inc', 'Global Finance Ltd', 'HealthCare Systems', 'RetailMart']
        software = ['Apache', 'WordPress', 'Chrome', 'Windows', 'Linux Kernel', 'OpenSSL']
        apt_groups = ['APT29', 'APT41', 'Lazarus Group', 'FIN7', 'Carbanak']
        platforms = ['Windows', 'Linux', 'macOS', 'Android', 'iOS']
        methods = ['spear phishing', 'watering hole attacks', 'drive-by downloads', 'USB drops']
        
        authors = ['@CyberSecNews', '@ThreatIntel', '@InfoSecDaily', '@SecurityAlert', '@CERTAlert']
        
        while True:
            template = random.choice(threat_templates)
            
            # Fill in template variables
            text = template['text'].format(
                target=random.choice(targets),
                brand=random.choice(brands),
                organization=random.choice(organizations),
                number=random.randint(1, 50),
                name=f"{''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=6))}",
                technique=random.choice(['spear phishing', 'RDP brute force', 'SQL injection', 'credential stuffing']),
                software=random.choice(software),
                cve=f"{random.randint(2020, 2024)}-{random.randint(1000, 9999)}",
                volume=random.randint(50, 500),
                group=random.choice(apt_groups),
                platform=random.choice(platforms),
                method=random.choice(methods),
                authority=random.choice(['IRS', 'FBI', 'IT Department', 'CEO']),
                product=random.choice(software),
                version=f"{random.randint(1, 10)}.{random.randint(0, 9)}.x",
                company=random.choice(organizations)
            )
            
            threat_data = {
                'source': 'twitter_demo',
                'source_id': f"demo_{int(time.time())}_{random.randint(1000, 9999)}",
                'text': text,
                'author': random.choice(authors),
                'author_verified': random.choice([True, False]),
                'timestamp': datetime.utcnow(),
                'engagement': {
                    'like_count': random.randint(10, 500),
                    'retweet_count': random.randint(5, 200),
                    'reply_count': random.randint(0, 50)
                },
                'category_hint': template['category'],
                'severity_hint': template['severity']
            }
            
            callback(threat_data)
            
            # Wait 3-8 seconds between simulated threats
            time.sleep(random.uniform(3, 8))
    
    def search_threats(self, keywords=None, limit=10):
        """Search for specific threats"""
        if self.demo_mode:
            return self._simulate_search_results(keywords, limit)
        else:
            return self._search_twitter(keywords, limit)
    
    def _search_twitter(self, keywords, limit):
        """Search Twitter for specific threats"""
        try:
            query = ' OR '.join([f'"{kw}"' for kw in (keywords or Config.THREAT_KEYWORDS[:5])])
            query += ' -is:retweet lang:en'
            
            tweets = self.client.search_recent_tweets(
                query=query,
                max_results=min(limit, 100),
                tweet_fields=['created_at', 'author_id', 'public_metrics']
            )
            
            results = []
            if tweets.data:
                for tweet in tweets.data:
                    results.append({
                        'source': 'twitter',
                        'text': tweet.text,
                        'timestamp': tweet.created_at,
                        'engagement': tweet.public_metrics
                    })
            
            return results
        
        except Exception as e:
            print(f"Error searching Twitter: {e}")
            return []
    
    def _simulate_search_results(self, keywords, limit):
        """Simulate search results for demo"""
        results = []
        for _ in range(limit):
            # Generate a simulated threat
            threat_data = {
                'source': 'twitter_demo',
                'text': f"Simulated threat related to {random.choice(keywords or Config.THREAT_KEYWORDS)}",
                'timestamp': datetime.utcnow() - timedelta(hours=random.randint(0, 24)),
                'engagement': {
                    'like_count': random.randint(1, 100),
                    'retweet_count': random.randint(0, 50)
                }
            }
            results.append(threat_data)
        
        return results
