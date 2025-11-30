from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.room_schema import RoomOut,JoinRoomRequest,JoinRoomResponse
from utils.db import get_session
from services import create_room_in_db,get_room_code,update_room_code,get_all_rooms,get_all_players_room,join_room
router=APIRouter(tags=["rooms"])
@router.post("/rooms",response_model=RoomOut)
async def create_room(session:AsyncSession=Depends(get_session)):
    try:
        room_id=await create_room_in_db(session)
        return {"roomId":room_id}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
@router.get("/rooms/{room_id}")
async def get_room_code_endpoint(room_id:str,session:AsyncSession=Depends(get_session)):
    try:
        room_code=await get_room_code(session,room_id)
        return{"room_code":room_code}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
@router.put("/rooms/{room_id}")
async def update_room_code_endpoint(room_id:str,new_code:str,sesssion:AsyncSession=Depends(get_session)):
    try:
        update_code=await update_room_code(sesssion,room_id,new_code)
        return {"updated_code":update_code}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
@router.get("/rooms")
async def list_rooms(session:AsyncSession=Depends(get_session)):
    try:
        rooms=await get_all_rooms(session)
        return {"rooms":rooms}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
@router.get("/rooms/{room_id}/players")
async def get_all_players_rooms_endpoint(room_id:str,session:AsyncSession=Depends(get_session)):
    try:
        players=await get_all_players_room(session,room_id)
        return{
            "room_id":room_id,
            "players":players
        }
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
@router.post("/rooms/{room_id}/join",response_model=JoinRoomResponse)
async def join_room_endpoint(room_id:str,data:JoinRoomRequest,session:AsyncSession=Depends(get_session)):
    player,error=await join_room(session,room_id,data.player_name)
    if error:
        raise HTTPException(status_code=400,detail=error)
    return{
        "room_id":room_id,
        "player_id":player.id,
        "player_name":player.name
    }