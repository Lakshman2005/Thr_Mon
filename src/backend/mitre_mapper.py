import requests
import json
from config import Config

class MITREMapper:
    """Maps threats to MITRE ATT&CK framework tactics and techniques"""
    
    def __init__(self):
        self.attack_data = None
        self.load_attack_data()
        
        # Manual mappings for common threat categories
        self.category_mappings = {
            'Phishing': {
                'tactics': ['Initial Access', 'Credential Access'],
                'techniques': [
                    {'id': 'T1566', 'name': 'Phishing'},
                    {'id': 'T1566.001', 'name': 'Spearphishing Attachment'},
                    {'id': 'T1566.002', 'name': 'Spearphishing Link'},
                    {'id': 'T1078', 'name': 'Valid Accounts'}
                ]
            },
            'Ransomware': {
                'tactics': ['Impact', 'Execution', 'Defense Evasion'],
                'techniques': [
                    {'id': 'T1486', 'name': 'Data Encrypted for Impact'},
                    {'id': 'T1490', 'name': 'Inhibit System Recovery'},
                    {'id': 'T1489', 'name': 'Service Stop'},
                    {'id': 'T1059', 'name': 'Command and Scripting Interpreter'}
                ]
            },
            'Data Breach': {
                'tactics': ['Exfiltration', 'Collection', 'Credential Access'],
                'techniques': [
                    {'id': 'T1041', 'name': 'Exfiltration Over C2 Channel'},
                    {'id': 'T1567', 'name': 'Exfiltration Over Web Service'},
                    {'id': 'T1005', 'name': 'Data from Local System'},
                    {'id': 'T1003', 'name': 'OS Credential Dumping'}
                ]
            },
            'DDoS Attack': {
                'tactics': ['Impact'],
                'techniques': [
                    {'id': 'T1498', 'name': 'Network Denial of Service'},
                    {'id': 'T1499', 'name': 'Endpoint Denial of Service'}
                ]
            },
            'Malware': {
                'tactics': ['Execution', 'Persistence', 'Defense Evasion'],
                'techniques': [
                    {'id': 'T1204', 'name': 'User Execution'},
                    {'id': 'T1547', 'name': 'Boot or Logon Autostart Execution'},
                    {'id': 'T1055', 'name': 'Process Injection'},
                    {'id': 'T1027', 'name': 'Obfuscated Files or Information'}
                ]
            },
            'Zero-Day Exploit': {
                'tactics': ['Initial Access', 'Privilege Escalation', 'Execution'],
                'techniques': [
                    {'id': 'T1190', 'name': 'Exploit Public-Facing Application'},
                    {'id': 'T1068', 'name': 'Exploitation for Privilege Escalation'},
                    {'id': 'T1203', 'name': 'Exploitation for Client Execution'}
                ]
            },
            'APT (Advanced Persistent Threat)': {
                'tactics': ['Persistence', 'Lateral Movement', 'Command and Control', 'Exfiltration'],
                'techniques': [
                    {'id': 'T1078', 'name': 'Valid Accounts'},
                    {'id': 'T1021', 'name': 'Remote Services'},
                    {'id': 'T1071', 'name': 'Application Layer Protocol'},
                    {'id': 'T1041', 'name': 'Exfiltration Over C2 Channel'}
                ]
            },
            'Insider Threat': {
                'tactics': ['Collection', 'Exfiltration', 'Impact'],
                'techniques': [
                    {'id': 'T1005', 'name': 'Data from Local System'},
                    {'id': 'T1048', 'name': 'Exfiltration Over Alternative Protocol'},
                    {'id': 'T1485', 'name': 'Data Destruction'}
                ]
            },
            'Supply Chain Attack': {
                'tactics': ['Initial Access', 'Execution'],
                'techniques': [
                    {'id': 'T1195', 'name': 'Supply Chain Compromise'},
                    {'id': 'T1195.002', 'name': 'Compromise Software Supply Chain'}
                ]
            },
            'Social Engineering': {
                'tactics': ['Initial Access', 'Execution'],
                'techniques': [
                    {'id': 'T1566', 'name': 'Phishing'},
                    {'id': 'T1204', 'name': 'User Execution'},
                    {'id': 'T1598', 'name': 'Phishing for Information'}
                ]
            }
        }
        
        # Known threat actors
        self.threat_actors = [
            'APT29', 'APT41', 'Lazarus Group', 'FIN7', 'Carbanak',
            'Wizard Spider', 'Sandworm', 'Turla', 'OilRig', 'Kimsuky',
            'Fancy Bear', 'Cozy Bear', 'Equation Group', 'DarkSide', 'REvil'
        ]
    
    def load_attack_data(self):
        """Load MITRE ATT&CK data from API or local cache"""
        try:
            response = requests.get(Config.MITRE_API_URL, timeout=10)
            if response.status_code == 200:
                self.attack_data = response.json()
                print("MITRE ATT&CK data loaded successfully")
        except Exception as e:
            print(f"Could not load MITRE ATT&CK data: {e}")
            self.attack_data = None
    
    def map_threat(self, threat_data):
        """
        Map a threat to MITRE ATT&CK framework
        Returns: {
            'tactics': list,
            'techniques': list,
            'threat_actors': list,
            'kill_chain_phases': list
        }
        """
        category = threat_data.get('category', 'Unknown')
        text = threat_data.get('text', '')
        
        # Get base mapping from category
        mapping = self.category_mappings.get(category, {
            'tactics': ['Unknown'],
            'techniques': []
        })
        
        # Identify potential threat actors
        threat_actors = self._identify_threat_actors(text)
        
        # Determine kill chain phase
        kill_chain = self._determine_kill_chain_phase(mapping['tactics'])
        
        return {
            'tactics': mapping['tactics'],
            'techniques': mapping['techniques'],
            'threat_actors': threat_actors,
            'kill_chain_phases': kill_chain
        }
    
    def _identify_threat_actors(self, text):
        """Identify mentioned threat actors in the text"""
        text_upper = text.upper()
        identified = []
        
        for actor in self.threat_actors:
            if actor.upper() in text_upper:
                identified.append(actor)
        
        return identified
    
    def _determine_kill_chain_phase(self, tactics):
        """Map tactics to Cyber Kill Chain phases"""
        kill_chain_mapping = {
            'Reconnaissance': 'Reconnaissance',
            'Resource Development': 'Weaponization',
            'Initial Access': 'Delivery',
            'Execution': 'Exploitation',
            'Persistence': 'Installation',
            'Privilege Escalation': 'Installation',
            'Defense Evasion': 'Installation',
            'Credential Access': 'Exploitation',
            'Discovery': 'Exploitation',
            'Lateral Movement': 'Command and Control',
            'Collection': 'Actions on Objectives',
            'Command and Control': 'Command and Control',
            'Exfiltration': 'Actions on Objectives',
            'Impact': 'Actions on Objectives'
        }
        
        phases = []
        for tactic in tactics:
            phase = kill_chain_mapping.get(tactic)
            if phase and phase not in phases:
                phases.append(phase)
        
        return phases
    
    def get_all_tactics(self):
        """Get all MITRE ATT&CK tactics"""
        return [
            'Reconnaissance',
            'Resource Development',
            'Initial Access',
            'Execution',
            'Persistence',
            'Privilege Escalation',
            'Defense Evasion',
            'Credential Access',
            'Discovery',
            'Lateral Movement',
            'Collection',
            'Command and Control',
            'Exfiltration',
            'Impact'
        ]
    
    def get_tactics_heatmap(self, threats):
        """
        Generate a heatmap of tactics usage across threats
        Returns: dict with tactic names as keys and counts as values
        """
        heatmap = {tactic: 0 for tactic in self.get_all_tactics()}
        
        for threat in threats:
            mitre_data = threat.get('mitre_attack', {})
            tactics = mitre_data.get('tactics', [])
            
            for tactic in tactics:
                if tactic in heatmap:
                    heatmap[tactic] += 1
        
        return heatmap
    
    def get_technique_details(self, technique_id):
        """Get detailed information about a specific technique"""
        # This would query the MITRE ATT&CK API for full details
        # For now, return basic info
        return {
            'id': technique_id,
            'name': f'Technique {technique_id}',
            'description': 'Detailed description would come from MITRE API',
            'platforms': ['Windows', 'Linux', 'macOS'],
            'data_sources': []
        }
