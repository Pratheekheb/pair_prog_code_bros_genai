"use client";

import { useEffect, useRef, useState } from "react";

export function useRoomSocket(roomId: string, playerId: string) {
  const socketRef = useRef<WebSocket | null>(null);
  const [code, setCode] = useState("");
  const [players, setPlayers] = useState<any[]>([]);
  const [typingUser, setTypingUser] = useState<string | null>(null);

  useEffect(() => {
    const ws = new WebSocket(`ws://localhost:8000/ws/${roomId}/${playerId}`);
    socketRef.current = ws;

    ws.onopen = () => {
      ws.send(JSON.stringify({ type: "get_players" }));
    };

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);

      switch (data.type) {
        case "init":
          setCode(data.code);
          break;

        case "update":
          setCode(data.code);
          break;

        case "players":
          setPlayers(data.players);
          break;

        case "player_joined":
          setPlayers((prev) => [
            ...prev,
            {
              id: data.player_id,
              name: data.player_name, // IMPORTANT FIX
            }
          ]);
          break;

        case "player_left":
          setPlayers((prev) => prev.filter((p) => p.id !== data.player_id));
          break;

        case "typing":
          setTypingUser(data.player_id);
          setTimeout(() => setTypingUser(null), 800);
          break;
      }
    };

    return () => ws.close();
  }, [roomId, playerId]);

  const sendCode = (newCode: string) => {
    if (!socketRef.current) return;
    socketRef.current.send(JSON.stringify({ type: "update", code: newCode }));
  };

  const sendTyping = () => {
    if (!socketRef.current) return;
    socketRef.current.send(JSON.stringify({ type: "typing", isTyping: true }));
  };

  return { code, sendCode, sendTyping, players, typingUser };
}
