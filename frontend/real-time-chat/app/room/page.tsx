"use client";

import Editor from "@monaco-editor/react";
import { useSearchParams } from "next/navigation";
import { Card, CardContent } from "@/components/ui/card";
import { ParticipantList } from "@/components/custom/ParticipantsList";
import { Button } from "@/components/ui/button";
import { useRoomSocket } from "@/lib/useRoomSocket";
import { useState } from "react";

export default function RoomPage() {
  const params = useSearchParams();
  const roomId = params.get("roomId") || "";
  const playerId = params.get("playerId") || "";

  const { code, sendCode, sendTyping, players, typingUser } =
    useRoomSocket(roomId, playerId);

  // Ask AI States
  const [aiInput, setAiInput] = useState("");
  const [aiResponse, setAiResponse] = useState("");

  // Ask AI Handler
  const askAI = async () => {
    if (!aiInput.trim()) return;

    const res = await fetch("http://localhost:8000/ask-ai", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt: aiInput }),
    });

    const data = await res.json();
    setAiResponse(data.response);
  };

  return (
    <div className="p-0 m-0 h-screen">
      <div className="max-w-[1300px] mx-auto py-4">
        <div className="flex py-2 gap-2">
          {/* Code Editor */}
          <Card className="m-0 p-0 bg-black">
            <Editor
              width="950px"
              height="700px"
              theme="vs-dark"
              language="javascript"
              value={code}
              onChange={(newValue) => {
                sendCode(newValue || "");
                sendTyping();
              }}
            />
          </Card>

          {/* Right Panel */}
          <div className="w-full flex flex-col gap-2">
            {/* Participants */}
            {/* Room ID Display */}
            <Card className="w-full h-fit p-4 pt-6 m-0">
            <CardContent className="p-0 flex justify-between items-center">
            <div>
            <h1 className="font-semibold text-lg">Match ID</h1>
            <span className="text-gray-600">{roomId}</span>
          </div>

    <Button
      variant="outline"
      onClick={() => navigator.clipboard.writeText(roomId)}
    >
      Copy
    </Button>
  </CardContent>
</Card>

            <Card className="w-full h-fit p-4 pt-6 m-0">
              <CardContent className="p-0">
                <h1 className="font-semibold text-lg">Participants</h1>
                <ParticipantList players={players} typingUser={typingUser} />
              </CardContent>
            </Card>

            {/* Ask AI */}
            <Card className="w-full h-fit p-4 pt-6 m-0">
              <CardContent className="p-0 flex flex-col gap-2">
                <span className="font-medium">Ask AI</span>

                {/* User Input */}
                <textarea
                  className="border rounded-lg p-2"
                  value={aiInput}
                  onChange={(e) => setAiInput(e.target.value)}
                  placeholder="Ask anything about your code..."
                />

                {/* Ask Button */}
                <Button className="w-full" onClick={askAI}>
                  Ask AI
                </Button>

                {/* AI Response */}
                {aiResponse && (
                  <div className="mt-3 p-3 bg-gray-100 rounded-lg whitespace-pre-wrap text-sm">
                    {aiResponse}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
