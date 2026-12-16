"use client";

import { Mail, MapPin, Send } from "lucide-react";
import { useState } from "react";

export default function Contact() {
    const [status, setStatus] = useState<'idle' | 'sending' | 'sent'>('idle');

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        setStatus('sending');
        // Simulate API call
        setTimeout(() => setStatus('sent'), 1500);
    };

    return (
        <div className="min-h-screen py-24 px-6">
            <div className="max-w-4xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-12">

                {/* Contact Info */}
                <div className="space-y-8">
                    <div>
                        <h1 className="text-4xl font-bold text-white mb-4">Get in Touch</h1>
                        <p className="text-gray-400">
                            Have questions about the system or want to report a bug? Reach out to the development team.
                        </p>
                    </div>

                    <div className="space-y-6">
                        <div className="flex items-start gap-4">
                            <div className="w-10 h-10 rounded-lg bg-cyber-blue/10 flex items-center justify-center shrink-0">
                                <Mail className="w-5 h-5 text-cyber-blue" />
                            </div>
                            <div>
                                <h3 className="font-semibold text-white">Email Us</h3>
                                <p className="text-sm text-gray-400">support@threatmon.mbu.asia</p>
                            </div>
                        </div>
                        <div className="flex items-start gap-4">
                            <div className="w-10 h-10 rounded-lg bg-cyber-blue/10 flex items-center justify-center shrink-0">
                                <MapPin className="w-5 h-5 text-cyber-blue" />
                            </div>
                            <div>
                                <h3 className="font-semibold text-white">Location</h3>
                                <p className="text-sm text-gray-400">
                                    Mohan Babu University<br />
                                    Tirupati, India
                                </p>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Form */}
                <div className="bg-white/5 border border-white/10 p-8 rounded-2xl backdrop-blur-sm">
                    <form onSubmit={handleSubmit} className="space-y-6">
                        <div>
                            <label className="block text-sm font-medium text-gray-300 mb-2">Name</label>
                            <input
                                type="text"
                                required
                                className="w-full bg-dark-bg border border-white/10 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-cyber-blue/50 transition-colors"
                                placeholder="John Doe"
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-medium text-gray-300 mb-2">Email</label>
                            <input
                                type="email"
                                required
                                className="w-full bg-dark-bg border border-white/10 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-cyber-blue/50 transition-colors"
                                placeholder="john@example.com"
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-medium text-gray-300 mb-2">Message</label>
                            <textarea
                                required
                                rows={4}
                                className="w-full bg-dark-bg border border-white/10 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-cyber-blue/50 transition-colors"
                                placeholder="Your message..."
                            />
                        </div>

                        <button
                            type="submit"
                            disabled={status !== 'idle'}
                            className="w-full bg-cyber-blue text-dark-bg font-bold py-3 rounded-lg hover:bg-cyber-blue/90 transition-all flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            {status === 'idle' && <><Send className="w-4 h-4" /> Send Message</>}
                            {status === 'sending' && 'Sending...'}
                            {status === 'sent' && 'Message Sent!'}
                        </button>
                    </form>
                </div>

            </div>
        </div>
    );
}
