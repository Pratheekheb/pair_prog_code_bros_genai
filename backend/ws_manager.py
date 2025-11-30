from typing import Dict,Set
from fastapi import WebSocket
import asyncio
import json
class ConnectionManager:
    def __init__(self):
        self.active_rooms:Dict[str,set[WebSocket]]={}
        self.lock=asyncio.Lock()
    async def connect(self,room_id:str,websocket:WebSocket):
        await websocket.accept()
        async with self.lock:
            if room_id not in self.active_rooms:
                self.active_rooms[room_id]=set()
            self.active_rooms[room_id].add(websocket)
    async def disconnect(self,room_id:str,websocket:WebSocket):
        async with self.lock:
            if room_id in self.active_rooms:
                self.active_rooms[room_id].discard(websocket)
                if not self.active_rooms[room_id]:
                    del self.active_rooms[room_id]
    async def broadcast(self,room_id:str,message:dict,sender:WebSocket=None):
        async with self.lock:
            connections=list(self.active_rooms.get(room_id,[]))
        payload=json.dumps(message)
        for ws in connections:
            if ws is sender:
                continue
            try:
                await ws.send_text(payload)
            except:
                pass
manager=ConnectionManager()