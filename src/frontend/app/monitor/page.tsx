"use client";

import { useEffect, useRef } from 'react';
import { useThreats } from '@/context/ThreatContext';
import { Shield, AlertTriangle, Activity, Terminal, Share2, Globe } from 'lucide-react';

export default function Monitor() {
    const { threats, eventCount, isConnected } = useThreats();
    const scrollRef = useRef<HTMLDivElement>(null);

    // Auto-scroll to top when new threats arrive
    useEffect(() => {
        if (scrollRef.current) {
            scrollRef.current.scrollTop = 0;
        }
    }, [threats]);

    const getSeverityColor = (severity: string) => {
        switch (severity.toLowerCase()) {
            case 'critical': return 'text-red-500 bg-red-500/10 border-red-500/20';
            case 'high': return 'text-orange-500 bg-orange-500/10 border-orange-500/20';
            case 'medium': return 'text-yellow-500 bg-yellow-500/10 border-yellow-500/20';
            default: return 'text-blue-500 bg-blue-500/10 border-blue-500/20';
        }
    };

    return (
        <div className="min-h-screen p-6 max-w-7xl mx-auto space-y-6">
            {/* Header */}
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 bg-white/5 p-6 rounded-2xl border border-white/10 backdrop-blur-sm">
                <div>
                    <h1 className="text-3xl font-bold text-white flex items-center gap-3">
                        <Activity className="text-cyber-green animate-pulse" /> Live Threat Monitor
                    </h1>
                    <p className="text-gray-400 mt-1">Real-time incoming threat stream from all active sensors.</p>
                </div>
                <div className="flex items-center gap-3">
                    <div className={`px-4 py-2 rounded-full border ${isConnected ? 'bg-green-500/10 border-green-500/20 text-green-400' : 'bg-red-500/10 border-red-500/20 text-red-400'} flex items-center gap-2`}>
                        <div className={`w-2 h-2 rounded-full ${isConnected ? 'bg-green-500 animate-pulse' : 'bg-red-500'}`} />
                        {isConnected ? 'System Online' : 'Connecting...'}
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Main Feed */}
                <div className="lg:col-span-2 space-y-4">
                    <div className="bg-dark-card border border-white/10 rounded-xl p-4 flex items-center justify-between">
                        <h2 className="font-semibold text-white flex items-center gap-2">
                            <Terminal className="w-5 h-5 text-cyber-blue" /> Live Feed
                        </h2>
                        <div className="flex items-center gap-3">
                            {/* Debug counter to verify socket events */}
                            <span className="text-xs text-cyber-green font-mono">Rx: {eventCount}</span>
                            <span className="text-xs text-gray-500 font-mono">buffer_size: 50</span>
                        </div>
                    </div>

                    <div className="space-y-3" ref={scrollRef}>
                        {threats.map((threat, idx) => (
                            <div
                                key={threat._id || idx}
                                className="group bg-white/5 hover:bg-white/10 border border-white/5 hover:border-cyber-blue/30 rounded-lg p-4 transition-all duration-200"
                            >
                                <div className="flex justify-between items-start mb-2">
                                    <div className="flex items-center gap-2">
                                        <span className={`px-2 py-0.5 rounded text-xs font-bold border ${getSeverityColor(threat.severity)}`}>
                                            {threat.severity}
                                        </span>
                                        <span className="text-cyber-blue text-sm font-mono">{threat.category}</span>
                                    </div>
                                    <span className="text-gray-500 text-xs font-mono">
                                        {new Date(threat.timestamp).toLocaleTimeString()}
                                    </span>
                                </div>
                                <p className="text-gray-300 font-mono text-sm mb-3 line-clamp-2">{threat.text}</p>
                                <div className="flex items-center gap-4 text-xs text-gray-400 border-t border-white/5 pt-3">
                                    <div className="flex items-center gap-1">
                                        <Globe className="w-3 h-3" /> {threat.source}
                                    </div>
                                    {threat.mitre_attack && (
                                        <div className="flex items-center gap-1 text-cyber-purple">
                                            <Shield className="w-3 h-3" /> {threat.mitre_attack.id} - {threat.mitre_attack.technique}
                                        </div>
                                    )}
                                    <div className="ml-auto flex items-center gap-1">
                                        <div className="w-16 h-1.5 bg-gray-700 rounded-full overflow-hidden">
                                            <div
                                                className="h-full bg-cyber-green rounded-full"
                                                style={{ width: `${(threat.credibility_score || 0) * 100}%` }}
                                            />
                                        </div>
                                        <span>{Math.round((threat.credibility_score || 0) * 100)}% Conf.</span>
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>

                {/* Sidebar Stats */}
                <div className="space-y-6">
                    <div className="bg-gradient-to-br from-cyber-blue/20 to-cyber-purple/20 rounded-2xl p-6 border border-white/10 text-center">
                        <div className="text-4xl font-bold text-white mb-1">{threats.length}</div>
                        <div className="text-sm text-cyber-blue">Events in Buffer</div>
                    </div>

                    <div className="bg-dark-card border border-white/10 rounded-2xl p-6">
                        <h3 className="font-semibold text-white mb-4 flex items-center gap-2">
                            <AlertTriangle className="w-4 h-4 text-orange-400" /> Top Active Threats
                        </h3>
                        <div className="space-y-3">
                            {['Ransomware-X', 'Phishing Campaign #402', 'DDoS Botnet-7'].map((t, i) => (
                                <div key={i} className="flex items-center justify-between text-sm">
                                    <span className="text-gray-300">{t}</span>
                                    <span className="text-xs text-red-400 font-mono">CRITICAL</span>
                                </div>
                            ))}
                        </div>
                    </div>

                    <div className="bg-dark-card border border-white/10 rounded-2xl p-6">
                        <h3 className="font-semibold text-white mb-4 flex items-center gap-2">
                            <Share2 className="w-4 h-4 text-cyber-blue" /> Network Status
                        </h3>
                        <div className="space-y-4">
                            {[
                                { name: "OSINT Scraper", status: "Active", color: "bg-green-500" },
                                { name: "NLP Engine", status: "Processing", color: "bg-blue-500" },
                                { name: "Database", status: "Connected", color: "bg-green-500" },
                            ].map((item, i) => (
                                <div key={i} className="flex items-center justify-between">
                                    <span className="text-gray-400 text-sm">{item.name}</span>
                                    <div className="flex items-center gap-2">
                                        <div className={`w-2 h-2 rounded-full ${item.color} animate-pulse`} />
                                        <span className="text-xs text-white">{item.status}</span>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
