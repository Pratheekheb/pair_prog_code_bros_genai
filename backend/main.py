from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from utils.db import create_db_and_tables
from utils.db import get_session
from services import get_room_code, update_room_code, get_all_players_room
from ws_manager import manager
from routers import rooms,autocomplete
from models import Player
import json
from sqlalchemy import delete, select

app = FastAPI(title="PairProg Code Bros")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
    print("🚀 Creating tables if not exists...")
    await create_db_and_tables()
    print("✅ Tables ready!")

app.include_router(rooms.router)
app.include_router(autocomplete.router)
@app.get("/")
async def root():
    return {"message": "PairProg Code Bros Backend Running!"}

@app.websocket("/ws/{room_id}/{player_id}")
async def websocket_endpoint(websocket: WebSocket, room_id: str, player_id: str, session=Depends(get_session)):
    await manager.connect(room_id, websocket)

    code = await get_room_code(session, room_id)
    if code is None:
        await websocket.send_text(json.dumps({"error": "Invalid room_id"}))
        await websocket.close()
        return

    # Send initial code
    await websocket.send_text(json.dumps({"type": "init", "code": code}))

    # Get player name from DB (IMPORTANT FIX)
    result = await session.execute(select(Player).where(Player.id == player_id))
    player_obj = result.scalar_one_or_none()
    player_name = player_obj.name if player_obj else "Unknown"

    # Notify others that a new player joined
    await manager.broadcast(
        room_id,
        {
            "type": "player_joined",
            "player_id": player_id,
            "player_name": player_name
        },
        sender=websocket
    )

    try:
        while True:
            raw = await websocket.receive_text()
            data = json.loads(raw)

            event_type = data.get("type")

            if event_type == "update":
                new_code = data.get("code", "")
                await update_room_code(session, room_id, new_code)

                await manager.broadcast(
                    room_id,
                    {"type": "update", "code": new_code},
                    sender=websocket
                )

            elif event_type == "typing":
                await manager.broadcast(
                    room_id,
                    {
                        "type": "typing",
                        "player_id": player_id,
                        "isTyping": data.get("isTyping", False)
                    },
                    sender=websocket
                )

            elif event_type == "get_players":
                players = await get_all_players_room(session, room_id)
                await websocket.send_text(json.dumps({
                    "type": "players",
                    "players": players
                }))

    except WebSocketDisconnect:
        await session.execute(delete(Player).where(Player.id == player_id))
        await session.commit()

        await manager.disconnect(room_id, websocket)

        await manager.broadcast(
            room_id,
            {
                "type": "player_left",
                "player_id": player_id
            },
            sender=websocket
        )

        print(f"Player {player_id} disconnected and removed")
