"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useRouter } from "next/navigation";

export function CreateRoom() {
  const router = useRouter();

  // Create Room states
  const [createName, setCreateName] = useState("");

  // Join Room states
  const [joinName, setJoinName] = useState("");
  const [joinRoomId, setJoinRoomId] = useState("");

  // ---------------------------
  // CREATE ROOM LOGIC
  // ---------------------------
  const handleCreateRoom = async () => {
    if (!createName.trim()) {
      alert("Please enter your name");
      return;
    }

    // 1️⃣ Create backend room
    const res = await fetch("http://localhost:8000/rooms", {
      method: "POST",
    });
    const data = await res.json();
    const roomId = data.roomId;

    // 2️⃣ Join room
    const joinRes = await fetch(
      `http://localhost:8000/rooms/${roomId}/join`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ player_name: createName }),
      }
    );

    const joinData = await joinRes.json();
    const playerId = joinData.player_id;

    // 3️⃣ Redirect
    router.push(`/room?page&roomId=${roomId}&playerId=${playerId}`);
  };

  // ---------------------------
  // JOIN ROOM LOGIC
  // ---------------------------
  const handleJoinRoom = async () => {
    if (!joinName.trim() || !joinRoomId.trim()) {
      alert("Enter both name & room ID");
      return;
    }

    const joinRes = await fetch(
      `http://localhost:8000/rooms/${joinRoomId}/join`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ player_name: joinName }),
      }
    );

    const joinData = await joinRes.json();

    if (joinData.detail) {
      alert(joinData.detail);
      return;
    }

    const playerId = joinData.player_id;

    router.push(`/room?page&roomId=${joinRoomId}&playerId=${playerId}`);
  };

  return (
    <div className="flex w-full max-w-sm flex-col gap-6 mt-4">
      <Tabs defaultValue="create">
        <TabsList className="w-full">
          <TabsTrigger value="create">Create Room</TabsTrigger>
          <TabsTrigger value="join">Join Room</TabsTrigger>
        </TabsList>

        {/* CREATE ROOM TAB */}
        <TabsContent value="create">
          <Card>
            <CardHeader>
              <CardTitle>Create Room</CardTitle>
              <CardDescription>
                Enter your name to create a new coding room.
              </CardDescription>
            </CardHeader>

            <CardContent className="grid gap-6">
              <div className="grid gap-3">
                <Label>Your Name</Label>
                <Input
                  placeholder="Enter Name"
                  value={createName}
                  onChange={(e) => setCreateName(e.target.value)}
                />
              </div>
            </CardContent>

            <CardFooter>
              <Button onClick={handleCreateRoom}>Create Room</Button>
            </CardFooter>
          </Card>
        </TabsContent>

        {/* JOIN ROOM TAB */}
        <TabsContent value="join">
          <Card>
            <CardHeader>
              <CardTitle>Join Room</CardTitle>
              <CardDescription>
                Enter your name and room ID to join an existing session.
              </CardDescription>
            </CardHeader>

            <CardContent className="grid gap-6">
              <div className="grid gap-3">
                <Label>Your Name</Label>
                <Input
                  placeholder="Enter Name"
                  value={joinName}
                  onChange={(e) => setJoinName(e.target.value)}
                />
              </div>

              <div className="grid gap-3">
                <Label>Room ID</Label>
                <Input
                  placeholder="Enter Room ID"
                  value={joinRoomId}
                  onChange={(e) => setJoinRoomId(e.target.value)}
                />
              </div>
            </CardContent>

            <CardFooter>
              <Button onClick={handleJoinRoom}>Join Room</Button>
            </CardFooter>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
