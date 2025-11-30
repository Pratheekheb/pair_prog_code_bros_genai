from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Room,Player
ROOM_CACHE={}
async def create_room_in_db(session:AsyncSession):
    """Insert a new room into DB and return roomID"""
    new_room=Room()
    session.add(new_room)
    await session.commit()
    await session.refresh(new_room)
    ROOM_CACHE[new_room.id]=new_room.code
    return new_room.id
async def get_room_code(session:AsyncSession,room_id:str):
    """fetch latest code state from a room.
    Used when Websockets clients joins the rooms"""
    if room_id in ROOM_CACHE:
        return ROOM_CACHE[room_id]
    #fetch from db if not found in cache 
    result=await session.execute(select(Room).where(Room.id==room_id))
    room=result.scalar_one_or_none()
    if room:
        ROOM_CACHE[room.id]=room.code or ""
        return room.code or ""
    return None 
async def update_room_code(session:AsyncSession,room_id:str,new_code:str):
    """Updates the code in cache +Databases
    Used when Websocket client sends new changes 
    """
    result=await session.execute(select(Room).where(Room.id==room_id))
    room=result.scalar_one_or_none()
    if room is None:
        return False
    room.code=new_code
    await session.commit()
    ROOM_CACHE[room_id]=new_code
    return True
async def get_all_rooms(session:AsyncSession):
    """returns the list of all room ID's"""
    result=await session.execute(select(Room))
    rooms=result.scalars().all()
    return [{"room_id":r.id,"updated_at":r.updated_at}for r in rooms]
async def get_all_players_room(session:AsyncSession,room_id:str):
    """returns list of all players for the given room_id
    Each item is a dict :{"id":...,"name":...,"joined_at":...}"""
    result=await session.execute(select(Player).where(Player.room_id==room_id))
    players=result.scalars().all()
    return [{
            "id":p.id,
            "name":p.name,
            "joined_at":p.joined_at.isoformat() if p.joined_at is not None else None
        }
        for p in players]
async def join_room(session:AsyncSession,room_id:str,player_name:str):
    result=await session.execute(select(Room).where(Room.id==room_id))
    room=result.scalar_one_or_none()
    if room is None:
        return None,"Room Doesnt Exists"
    result=await session.execute(select(Player).where(Player.room_id == room_id, Player.name == player_name))
    existing=result.scalar_one_or_none()
    if existing:
        return None, "Name already taken in this room"
    new_player=Player(room_id=room_id,name=player_name)
    session.add(new_player)
    await session.commit()
    await session.refresh(new_player)
    return new_player,None