"use client";

import { ThreatProvider } from '@/context/ThreatContext';
import { ReactNode } from 'react';

export default function Providers({ children }: { children: ReactNode }) {
    return (
        <ThreatProvider>
            {children}
        </ThreatProvider>
    );
}
