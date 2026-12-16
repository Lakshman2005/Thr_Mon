import re
from datetime import datetime, timedelta

class SmartFilter:
    """Filters and validates threat intelligence data for credibility and relevance"""
    
    def __init__(self):
        # Spam/noise indicators
        self.spam_patterns = [
            r'follow\s+me',
            r'check\s+out\s+my',
            r'click\s+here',
            r'buy\s+now',
            r'limited\s+offer',
            r'congratulations',
            r'you\'ve\s+won'
        ]
        
        # Credible source indicators
        self.credible_sources = [
            'cert', 'cisa', 'nist', 'mitre', 'security',
            'infosec', 'cyber', 'threat', 'vulnerability',
            'researcher', 'analyst', 'official'
        ]
        
        # Minimum engagement thresholds
        self.min_engagement = {
            'verified': 0,  # Verified accounts need no minimum
            'unverified': 5  # Unverified need at least 5 engagements
        }
    
    def filter_threat(self, threat_data):
        """
        Filter a single threat and return credibility score
        Returns: (is_credible: bool, credibility_score: float, reason: str)
        """
        scores = []
        reasons = []
        
        # Check for spam patterns
        spam_score = self._check_spam(threat_data.get('text', ''))
        scores.append(spam_score)
        if spam_score < 0.5:
            reasons.append('Contains spam patterns')
        
        # Check source credibility
        source_score = self._check_source_credibility(threat_data)
        scores.append(source_score)
        if source_score > 0.7:
            reasons.append('Credible source')
        
        # Check engagement
        engagement_score = self._check_engagement(threat_data)
        scores.append(engagement_score)
        if engagement_score > 0.6:
            reasons.append('High engagement')
        
        # Check content relevance
        relevance_score = self._check_relevance(threat_data.get('text', ''))
        scores.append(relevance_score)
        if relevance_score > 0.7:
            reasons.append('Highly relevant content')
        
        # Check recency
        recency_score = self._check_recency(threat_data.get('timestamp'))
        scores.append(recency_score)
        
        # Calculate overall credibility score
        credibility_score = sum(scores) / len(scores)
        
        # Threat is credible if score > 0.6
        is_credible = credibility_score > 0.6
        
        reason = '; '.join(reasons) if reasons else 'Low credibility score'
        
        return is_credible, credibility_score, reason
    
    def _check_spam(self, text):
        """Check for spam patterns (lower score = more spam)"""
        text_lower = text.lower()
        
        spam_count = sum(1 for pattern in self.spam_patterns if re.search(pattern, text_lower))
        
        # More spam patterns = lower score
        if spam_count >= 2:
            return 0.0
        elif spam_count == 1:
            return 0.3
        else:
            return 1.0
    
    def _check_source_credibility(self, threat_data):
        """Check source credibility based on author info"""
        score = 0.5  # Base score
        
        author = threat_data.get('author', '').lower()
        is_verified = threat_data.get('author_verified', False)
        
        # Verified accounts get bonus
        if is_verified:
            score += 0.3
        
        # Check if author name contains credible keywords
        credible_keywords_found = sum(1 for keyword in self.credible_sources if keyword in author)
        score += min(credible_keywords_found * 0.1, 0.3)
        
        return min(score, 1.0)
    
    def _check_engagement(self, threat_data):
        """Check engagement metrics"""
        engagement = threat_data.get('engagement', {})
        is_verified = threat_data.get('author_verified', False)
        
        total_engagement = (
            engagement.get('like_count', 0) +
            engagement.get('retweet_count', 0) * 2 +  # Retweets weighted more
            engagement.get('reply_count', 0)
        )
        
        # Verified accounts need less engagement
        threshold = self.min_engagement['verified'] if is_verified else self.min_engagement['unverified']
        
        if total_engagement < threshold:
            return 0.3
        elif total_engagement < threshold * 3:
            return 0.6
        else:
            return 1.0
    
    def _check_relevance(self, text):
        """Check content relevance to cybersecurity threats"""
        from config import Config
        
        text_lower = text.lower()
        
        # Count threat keywords
        keyword_matches = sum(1 for keyword in Config.THREAT_KEYWORDS if keyword.lower() in text_lower)
        
        # Check for technical indicators
        technical_patterns = [
            r'cve-\d{4}-\d{4,}',  # CVE numbers
            r'apt\d+',  # APT groups
            r'ransomware',
            r'malware',
            r'exploit',
            r'vulnerability',
            r'patch',
            r'zero-day',
            r'backdoor',
            r'trojan'
        ]
        
        technical_matches = sum(1 for pattern in technical_patterns if re.search(pattern, text_lower))
        
        # Calculate relevance score
        total_matches = keyword_matches + technical_matches
        
        if total_matches >= 3:
            return 1.0
        elif total_matches == 2:
            return 0.8
        elif total_matches == 1:
            return 0.6
        else:
            return 0.3
    
    def _check_recency(self, timestamp):
        """Check how recent the threat is (newer = higher score)"""
        if not timestamp:
            return 0.5
        
        if isinstance(timestamp, str):
            try:
                timestamp = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            except:
                return 0.5
        
        age = datetime.utcnow() - timestamp.replace(tzinfo=None)
        
        # Score based on age
        if age < timedelta(hours=1):
            return 1.0
        elif age < timedelta(hours=6):
            return 0.9
        elif age < timedelta(hours=24):
            return 0.7
        elif age < timedelta(days=3):
            return 0.5
        else:
            return 0.3
    
    def deduplicate_threats(self, threats, similarity_threshold=0.8):
        """Remove duplicate threats based on text similarity"""
        if not threats:
            return []
        
        unique_threats = []
        seen_texts = []
        
        for threat in threats:
            text = threat.get('text', '')
            
            # Check similarity with existing threats
            is_duplicate = False
            for seen_text in seen_texts:
                similarity = self._text_similarity(text, seen_text)
                if similarity > similarity_threshold:
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                unique_threats.append(threat)
                seen_texts.append(text)
        
        return unique_threats
    
    def _text_similarity(self, text1, text2):
        """Calculate simple text similarity (Jaccard similarity)"""
        # Tokenize
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        # Calculate Jaccard similarity
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        if not union:
            return 0.0
        
        return len(intersection) / len(union)
    
    def batch_filter(self, threats):
        """Filter a batch of threats and return only credible ones"""
        credible_threats = []
        
        for threat in threats:
            is_credible, score, reason = self.filter_threat(threat)
            
            if is_credible:
                threat['credibility_score'] = score
                threat['credibility_reason'] = reason
                credible_threats.append(threat)
        
        # Deduplicate
        credible_threats = self.deduplicate_threats(credible_threats)
        
        return credible_threats
