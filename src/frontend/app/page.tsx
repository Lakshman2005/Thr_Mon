"use client";

import Link from "next/link";
import { Shield, Activity, Lock, Globe, Zap, Cpu } from "lucide-react";

export default function Home() {
  return (
    <div className="flex flex-col items-center">
      {/* Hero Section */}
      <section className="w-full relative overflow-hidden py-24 sm:py-32 flex flex-col items-center text-center px-6">
        <div className="absolute inset-0 bg-[url('/grid.svg')] bg-center [mask-image:linear-gradient(180deg,white,rgba(255,255,255,0))] opacity-20" />
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[600px] h-[300px] bg-cyber-blue/20 blur-[100px] rounded-full" />

        <div className="relative z-10 max-w-4xl mx-auto space-y-8">
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/5 border border-white/10 backdrop-blur-sm">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-cyber-green opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-cyber-green"></span>
            </span>
            <span className="text-sm text-gray-300">System Status: Active & Monitoring</span>
          </div>

          <h1 className="text-5xl md:text-7xl font-bold tracking-tight bg-clip-text text-transparent bg-gradient-to-br from-white via-blue-100 to-cyber-blue/50">
            Advanced Real-Time <br />
            <span className="text-cyber-blue">Threat Intelligence</span>
          </h1>

          <p className="text-lg md:text-xl text-gray-400 max-w-2xl mx-auto leading-relaxed">
            Harness the power of NLP and OSINT to detect, classify, and mitigate cybersecurity threats before they strike. Built for speed, precision, and scale.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
            <Link
              href="/monitor"
              className="px-8 py-3.5 rounded-full bg-cyber-blue text-dark-bg font-bold hover:bg-cyber-blue/90 hover:scale-105 transition-all shadow-[0_0_20px_rgba(0,212,255,0.3)] flex items-center gap-2"
            >
              <Activity className="w-5 h-5" /> Start Monitoring
            </Link>
            <Link
              href="/about"
              className="px-8 py-3.5 rounded-full bg-white/5 border border-white/10 hover:bg-white/10 hover:border-white/20 hover:scale-105 transition-all backdrop-blur-sm flex items-center gap-2"
            >
              <Shield className="w-5 h-5" /> How it Works
            </Link>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="w-full py-12 border-y border-white/5 bg-white/5 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-6 grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
          {[
            { label: "Sources Monitored", value: "50+" },
            { label: "Threats Detected", value: "12K+" },
            { label: "Accuracy Rate", value: "98.5%" },
            { label: "Response Time", value: "<100ms" },
          ].map((stat, i) => (
            <div key={i} className="space-y-2">
              <div className="text-3xl md:text-4xl font-bold text-white">{stat.value}</div>
              <div className="text-sm text-cyber-blue uppercase tracking-wider">{stat.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Features Grid */}
      <section className="w-full py-24 px-6 max-w-7xl mx-auto">
        <div className="text-center mb-16 space-y-4">
          <h2 className="text-3xl md:text-4xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-gray-400">
            Intelligent Defense Matrix
          </h2>
          <p className="text-gray-400 max-w-2xl mx-auto">
            Our system leverages cutting-edge algorithms to provide comprehensive security coverage across multiple vectors.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {[
            {
              icon: Globe,
              title: "OSINT Collection",
              description: "Continuously scrapes and analyzes data from open sources like Twitter, Reddit, and security forums."
            },
            {
              icon: Cpu,
              title: "AI Classification",
              description: "Utilizes advanced NLP models (BERT) to categorize threats with high precision and low false positives."
            },
            {
              icon: Zap,
              title: "Real-Time Alerts",
              description: "Instant notification system that pushes critical alerts to security teams via WebSocket."
            },
          ].map((feature, i) => (
            <div key={i} className="group p-8 rounded-2xl bg-white/5 border border-white/10 hover:border-cyber-blue/50 hover:bg-white/10 transition-all duration-300">
              <div className="w-12 h-12 rounded-lg bg-cyber-blue/10 flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                <feature.icon className="w-6 h-6 text-cyber-blue" />
              </div>
              <h3 className="text-xl font-semibold text-white mb-3">{feature.title}</h3>
              <p className="text-gray-400 leading-relaxed">{feature.description}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
