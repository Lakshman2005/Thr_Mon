"use client";

import { Brain, Shield, Users, Target } from "lucide-react";

export default function About() {
    return (
        <div className="min-h-screen py-24 px-6">
            <div className="max-w-4xl mx-auto space-y-16">

                {/* Header */}
                <div className="text-center space-y-4">
                    <h1 className="text-4xl md:text-5xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-gray-400">
                        About The Project
                    </h1>
                    <p className="text-gray-400 max-w-2xl mx-auto">
                        Bridging the gap between Open Source Intelligence and Proactive Defense.
                    </p>
                </div>

                {/* Mission Statement */}
                <div className="bg-white/5 border border-white/10 rounded-2xl p-8 backdrop-blur-sm">
                    <h2 className="text-2xl font-bold text-white mb-4 flex items-center gap-2">
                        <Target className="text-cyber-blue" /> Our Mission
                    </h2>
                    <p className="text-gray-300 leading-relaxed">
                        The digital landscape is evolving rapidly, and so are cyber threats. Traditional security measures often react too late.
                        Our mission is to shift the paradigm from reactive to <strong>proactive</strong> defense by leveraging NLP to detect
                        threats discussing in the wild before they are weaponized.
                    </p>
                </div>

                {/* Architecture Grid */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div className="space-y-6">
                        <h3 className="text-xl font-semibold text-white">Core Technologies</h3>
                        <ul className="space-y-4">
                            {[
                                { icon: Brain, label: "Hybrid Deep Learning", desc: "BERT + LSTM for context-aware classification." },
                                { icon: Shield, label: "MITRE ATT&CK", desc: "Automated mapping to industry standards." },
                                { icon: Users, label: "OSINT Aggregation", desc: "Real-time data from social platforms." },
                            ].map((item, i) => (
                                <li key={i} className="flex items-start gap-4 p-4 rounded-xl bg-white/5 border border-white/5 hover:bg-white/10 transition">
                                    <item.icon className="w-6 h-6 text-cyber-green shrink-0 mt-1" />
                                    <div>
                                        <h4 className="font-medium text-white">{item.label}</h4>
                                        <p className="text-sm text-gray-400">{item.desc}</p>
                                    </div>
                                </li>
                            ))}
                        </ul>
                    </div>

                    <div className="bg-gradient-to-br from-cyber-blue/20 to-cyber-purple/20 rounded-2xl p-8 flex items-center justify-center border border-white/10 relative overflow-hidden group">
                        <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-30" />
                        <div className="relative z-10 text-center">
                            <div className="text-6xl font-bold text-white mb-2 group-hover:scale-110 transition-transform duration-500">92%</div>
                            <div className="text-cyber-blue font-medium">Classification Accuracy</div>
                        </div>
                    </div>
                </div>

                {/* Team Section */}
                <div className="space-y-8">
                    <h2 className="text-2xl font-bold text-white text-center">Development Team</h2>
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                        {[
                            { name: "Konanki Varalakshmi", role: "Frontend & NLP", id: "22102A040873" },
                            { name: "Malla Kiran Kumar", role: "Backend Architect", id: "22102A040908" },
                            { name: "Kosaru Laxmipati", role: "Data Engineer", id: "22102A040881" },
                        ].map((member, i) => (
                            <div key={i} className="p-6 rounded-xl bg-dark-card border border-white/5 text-center hover:border-cyber-blue/30 transition-all">
                                <div className="w-16 h-16 rounded-full bg-white/10 mx-auto mb-4 flex items-center justify-center text-xl font-bold text-cyber-blue">
                                    {member.name.charAt(0)}
                                </div>
                                <h3 className="font-semibold text-white">{member.name}</h3>
                                <p className="text-sm text-cyber-purple mb-2">{member.role}</p>
                                <p className="text-xs text-gray-500">{member.id}</p>
                            </div>
                        ))}
                    </div>
                </div>

            </div>
        </div>
    );
}
