"use client";

import { io } from "socket.io-client";

// In production, this should be an environment variable
const SOCKET_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000";

export const socket = io(SOCKET_URL, {
    autoConnect: true,
    reconnection: true,
    transports: ['websocket'], // Force WebSocket to avoid polling issues
    reconnectionDelay: 1000,
});
