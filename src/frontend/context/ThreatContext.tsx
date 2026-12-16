"use client";

import React, { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { socket } from '@/lib/socket';
import { Threat } from '@/types';

interface ThreatContextType {
    threats: Threat[];
    eventCount: number;
    isConnected: boolean;
}

const ThreatContext = createContext<ThreatContextType | undefined>(undefined);

export function ThreatProvider({ children }: { children: ReactNode }) {
    const [threats, setThreats] = useState<Threat[]>([]);
    const [eventCount, setEventCount] = useState(0);
    const [isConnected, setIsConnected] = useState(false);

    useEffect(() => {
        function onConnect() {
            setIsConnected(true);
        }

        function onDisconnect() {
            setIsConnected(false);
        }

        function onNewThreat(threat: Threat) {
            console.log('Context received threat:', threat);
            setEventCount(prev => prev + 1);
            setThreats(prev => {
                // Keep last 100 threats
                const updated = [threat, ...prev].slice(0, 100);
                return updated;
            });
        }

        if (socket.connected) {
            onConnect();
        }

        socket.on('connect', onConnect);
        socket.on('disconnect', onDisconnect);
        socket.on('new_threat', onNewThreat);

        return () => {
            socket.off('connect', onConnect);
            socket.off('disconnect', onDisconnect);
            socket.off('new_threat', onNewThreat);
        };
    }, []);

    return (
        <ThreatContext.Provider value={{ threats, eventCount, isConnected }}>
            {children}
        </ThreatContext.Provider>
    );
}

export function useThreats() {
    const context = useContext(ThreatContext);
    if (context === undefined) {
        throw new Error('useThreats must be used within a ThreatProvider');
    }
    return context;
}
