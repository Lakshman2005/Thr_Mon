"use client";

import { Search, Brain, Bell, Lock, Database, Layout } from "lucide-react";

export default function Features() {
    return (
        <div className="min-h-screen py-24 px-6">
            <div className="max-w-7xl mx-auto">
                <div className="text-center mb-16">
                    <h1 className="text-4xl font-bold text-white mb-4">System Capabilities</h1>
                    <p className="text-gray-400">Comprehensive tools for modern threat hunting.</p>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                    {[
                        {
                            icon: Search,
                            title: "Smart OSINT Filtering",
                            desc: "Automatically weeds out irrelevant noise and non-security related posts using regex and keyword proximity analysis."
                        },
                        {
                            icon: Brain,
                            title: "Context-Aware NLP",
                            desc: "Uses BERT embeddings to understand the context of 'exploit' or 'attack', distinguishing between educational content and actual threats."
                        },
                        {
                            icon: Bell,
                            title: "Real-Time WebSocket Alerts",
                            desc: "Zero-latency notification system that pushes alerts to the dashboard the moment a threat is classified."
                        },
                        {
                            icon: Layout,
                            title: "Interactive Dashboard",
                            desc: "Visualize threat landscapes with dynamic charts, heatmaps, and timeline views."
                        },
                        {
                            icon: Lock,
                            title: "MITRE ATT&CK Mapping",
                            desc: "Standardizes threat reporting by mapping detected TTPs to the globally recognized MITRE framework."
                        },
                        {
                            icon: Database,
                            title: "Scalable Architecture",
                            desc: "Built on a microservices architecture with Redis queueing to handle high-volume data streams."
                        }
                    ].map((feature, i) => (
                        <div key={i} className="p-8 rounded-2xl bg-white/5 border border-white/10 hover:bg-white/10 hover:border-cyber-blue/30 transition-all duration-300 group">
                            <feature.icon className="w-10 h-10 text-cyber-blue mb-6 group-hover:scale-110 transition-transform" />
                            <h3 className="text-xl font-semibold text-white mb-3">{feature.title}</h3>
                            <p className="text-gray-400 leading-relaxed">{feature.desc}</p>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
}
