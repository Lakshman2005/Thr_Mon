export interface Threat {
    _id: string;
    text: string;
    source: string;
    timestamp: string;
    category: 'Phishing' | 'Malware' | 'DDoS' | 'Data Leak' | 'Ransomware' | 'Benign';
    severity: 'Low' | 'Medium' | 'High' | 'Critical';
    credibility_score: number;
    mitre_attack?: {
        tactic: string;
        technique: string;
        id: string;
    };
}

export interface Stats {
    total_threats: number;
    high_severity_count: number;
    active_sources: number;
    category_distribution: Record<string, number>;
    recent_activity: number[];
    model_metrics?: {
        precision: number;
        recall: number;
        f1_score: number;
        accuracy: number;
    };
}
