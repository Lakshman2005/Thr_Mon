const Footer = () => {
    return (
        <footer className="bg-dark-bg border-t border-white/5 py-8 mt-auto">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="flex flex-col md:flex-row justify-between items-center">
                    <div className="mb-4 md:mb-0">
                        <p className="text-gray-400 text-sm">
                            &copy; {new Date().getFullYear()} ThreatMon. <span className="text-cyber-blue/80">Active Defense System</span>
                        </p>
                    </div>
                    <div className="flex space-x-6">
                        <span className="text-gray-500 text-sm">Real-Time NLP & OSINT Monitoring</span>
                    </div>
                </div>
            </div>
        </footer>
    );
};

export default Footer;
