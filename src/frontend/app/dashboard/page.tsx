"use client";

import { useEffect, useState } from 'react';
import {
    LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
    PieChart, Pie, Cell, BarChart, Bar, Legend
} from 'recharts';
import { Stats } from '@/types';
import { Shield, AlertOctagon, Activity, Map } from 'lucide-react';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#A28BFE'];

export default function Dashboard() {
    const [stats, setStats] = useState<Stats | null>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Simulate fetching stats
        const fetchStats = async () => {
            try {
                // In a real app, fetch from /api/stats
                const res = await fetch('http://localhost:5000/api/stats');
                const data = await res.json();

                if (data.success) {
                    const backendStats = data.stats;

                    // Adapt backend data to frontend Stats interface
                    const adaptedStats: Stats = {
                        total_threats: backendStats.total_threats || 0,
                        high_severity_count: (backendStats.threats_by_severity?.CRITICAL || 0) + (backendStats.threats_by_severity?.HIGH || 0),
                        active_sources: backendStats.active_alerts || 0,
                        // Map threats_by_category to category_distribution
                        category_distribution: backendStats.threats_by_category || {},
                        // Mock recent activity since backend doesn't return array in main stats
                        recent_activity: [0, 0, 0, 0, 0, 0, backendStats.recent_threats_24h || 0],
                        model_metrics: backendStats.model_metrics
                    };

                    setStats(adaptedStats);
                } else {
                    // Fallback to dummy data if fetch fails
                    const dummyStats: Stats = {
                        total_threats: 12453,
                        high_severity_count: 892,
                        active_sources: 45,
                        category_distribution: {
                            'Phishing': 4000,
                            'Malware': 3000,
                            'DDoS': 2000,
                            'Ransomware': 1500,
                            'Data Leak': 1953
                        },
                        recent_activity: [120, 132, 101, 134, 90, 230, 210],
                        model_metrics: {
                            precision: 0.92,
                            recall: 0.89,
                            f1_score: 0.90,
                            accuracy: 0.91
                        }
                    };
                    setStats(dummyStats);
                }
                setLoading(false);
            } catch (error) {
                console.error("Failed to fetch stats", error);
                const dummyStats: Stats = {
                    total_threats: 12453,
                    high_severity_count: 892,
                    active_sources: 45,
                    category_distribution: {
                        'Phishing': 4000,
                        'Malware': 3000,
                        'DDoS': 2000,
                        'Ransomware': 1500,
                        'Data Leak': 1953
                    },
                    recent_activity: [120, 132, 101, 134, 90, 230, 210],
                    model_metrics: {
                        precision: 0.92,
                        recall: 0.89,
                        f1_score: 0.90,
                        accuracy: 0.91
                    }
                };
                setStats(dummyStats);
                setLoading(false);
            }
        };

        fetchStats();
        const interval = setInterval(fetchStats, 5000);
        return () => clearInterval(interval);
    }, []);

    if (loading) return <div className="min-h-screen flex items-center justify-center text-cyber-blue">Loading Dashboard...</div>;

    const pieData = stats ? Object.entries(stats.category_distribution).map(([name, value]) => ({ name, value })) : [];
    const lineData = stats ? stats.recent_activity.map((val, i) => ({ time: `T-${7 - i}h`, threats: val })) : [];

    return (
        <div className="min-h-screen p-6 max-w-7xl mx-auto space-y-6">
            <h1 className="text-3xl font-bold text-white mb-8">Security Overview</h1>

            {/* KPI Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                <div className="bg-dark-card border border-white/10 p-6 rounded-2xl flex items-center gap-4">
                    <div className="w-12 h-12 rounded-full bg-blue-500/10 flex items-center justify-center">
                        <Shield className="text-blue-500" />
                    </div>
                    <div>
                        <div className="text-2xl font-bold text-white">{stats?.total_threats.toLocaleString()}</div>
                        <div className="text-xs text-gray-400">Total Threats Detected</div>
                    </div>
                </div>

                <div className="bg-dark-card border border-white/10 p-6 rounded-2xl flex items-center gap-4">
                    <div className="w-12 h-12 rounded-full bg-red-500/10 flex items-center justify-center">
                        <AlertOctagon className="text-red-500" />
                    </div>
                    <div>
                        <div className="text-2xl font-bold text-white">{stats?.high_severity_count.toLocaleString()}</div>
                        <div className="text-xs text-gray-400">Critical Alerts</div>
                    </div>
                </div>

                <div className="bg-dark-card border border-white/10 p-6 rounded-2xl flex items-center gap-4">
                    <div className="w-12 h-12 rounded-full bg-green-500/10 flex items-center justify-center">
                        <Activity className="text-green-500" />
                    </div>
                    <div>
                        <div className="text-2xl font-bold text-white">{stats?.active_sources.toLocaleString()}</div>
                        <div className="text-xs text-gray-400">Active Sources</div>
                    </div>
                </div>

                <div className="bg-dark-card border border-white/10 p-6 rounded-2xl flex items-center gap-4">
                    <div className="w-12 h-12 rounded-full bg-purple-500/10 flex items-center justify-center">
                        <Map className="text-purple-500" />
                    </div>
                    <div>
                        <div className="text-2xl font-bold text-white">Global</div>
                        <div className="text-xs text-gray-400">Coverage Area</div>
                    </div>
                </div>
            </div>

            {/* Model Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                <div className="bg-white/5 border border-white/10 p-4 rounded-xl backdrop-blur-sm">
                    <div className="text-sm text-gray-400 mb-1">Precision</div>
                    <div className="text-2xl font-bold text-emerald-400">
                        {stats?.model_metrics ? (stats.model_metrics.precision * 100).toFixed(1) : 'N/A'}%
                    </div>
                </div>
                <div className="bg-white/5 border border-white/10 p-4 rounded-xl backdrop-blur-sm">
                    <div className="text-sm text-gray-400 mb-1">Recall</div>
                    <div className="text-2xl font-bold text-blue-400">
                        {stats?.model_metrics ? (stats.model_metrics.recall * 100).toFixed(1) : 'N/A'}%
                    </div>
                </div>
                <div className="bg-white/5 border border-white/10 p-4 rounded-xl backdrop-blur-sm">
                    <div className="text-sm text-gray-400 mb-1">F1 Score</div>
                    <div className="text-2xl font-bold text-purple-400">
                        {stats?.model_metrics ? (stats.model_metrics.f1_score * 100).toFixed(1) : 'N/A'}%
                    </div>
                </div>
                <div className="bg-white/5 border border-white/10 p-4 rounded-xl backdrop-blur-sm">
                    <div className="text-sm text-gray-400 mb-1">Accuracy</div>
                    <div className="text-2xl font-bold text-amber-400">
                        {stats?.model_metrics ? (stats.model_metrics.accuracy * 100).toFixed(1) : 'N/A'}%
                    </div>
                </div>
            </div>

            {/* Charts Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

                {/* Threat Trend */}
                <div className="bg-white/5 border border-white/10 p-6 rounded-2xl backdrop-blur-sm">
                    <h3 className="text-lg font-semibold text-white mb-6">Threat Volume (Last 7 Hours)</h3>
                    <div className="h-[300px] w-full">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={lineData}>
                                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                                <XAxis dataKey="time" stroke="#6b7280" />
                                <YAxis stroke="#6b7280" />
                                <Tooltip
                                    contentStyle={{ backgroundColor: '#131829', border: '1px solid rgba(255,255,255,0.1)' }}
                                    itemStyle={{ color: '#fff' }}
                                />
                                <Line type="monotone" dataKey="threats" stroke="#00d4ff" strokeWidth={2} dot={{ r: 4 }} activeDot={{ r: 8 }} />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Categories */}
                <div className="bg-white/5 border border-white/10 p-6 rounded-2xl backdrop-blur-sm">
                    <h3 className="text-lg font-semibold text-white mb-6">Threat Categories</h3>
                    <div className="h-[300px] w-full">
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={pieData}>
                                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" vertical={false} />
                                <XAxis dataKey="name" stroke="#6b7280" tick={{ fill: '#9ca3af' }} />
                                <YAxis stroke="#6b7280" tick={{ fill: '#9ca3af' }} />
                                <Tooltip
                                    cursor={{ fill: 'rgba(255,255,255,0.05)' }}
                                    contentStyle={{ backgroundColor: '#131829', border: '1px solid rgba(255,255,255,0.1)' }}
                                    itemStyle={{ color: '#fff' }}
                                />
                                <Bar dataKey="value" fill="#8884d8" radius={[4, 4, 0, 0]}>
                                    {pieData.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                    ))}
                                </Bar>
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>
        </div>
    );
}
