from sqlalchemy import Column, String, Text, DateTime,ForeignKey
from sqlalchemy.sql import func
from utils.db import Base
import uuid

class Room(Base):
    __tablename__ = "rooms"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    code = Column(Text, default="")
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
class Player(Base):
    __tablename__ = "players"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    room_id = Column(String(36), ForeignKey("rooms.id"), nullable=False)
    name = Column(String(100), nullable=False)
    joined_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )