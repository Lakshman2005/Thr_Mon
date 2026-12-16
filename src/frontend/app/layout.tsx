import type { Metadata } from 'next'
import './globals.css'
import Navbar from '@/components/Navbar'
import Footer from '@/components/Footer'

import Providers from '@/components/Providers'

export const metadata: Metadata = {
  title: 'ThreatMon - Real-Time Cybersecurity Monitoring',
  description: 'Advanced real-time cybersecurity threat monitoring and classification system powered by AI and OSINT.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet" />
      </head>
      <body className="animated-bg text-white min-h-screen flex flex-col font-sans antialiased selection:bg-cyber-blue/30 selection:text-cyber-blue">
        <Providers>
          <Navbar />
          <main className="flex-grow pt-16">
            {children}
          </main>
          <Footer />
        </Providers>
      </body>
    </html>
  )
}
