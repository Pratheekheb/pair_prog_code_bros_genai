from pydantic import BaseModel
class RoomOut(BaseModel):
    roomId:str
    class Config:
        orm_mode=True
class JoinRoomRequest(BaseModel):
    player_name: str

class JoinRoomResponse(BaseModel):
    room_id: str
    player_id: str
    player_name: str