from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker,declarative_base
import os
DATABASE_URL="mysql+asyncmy://root:Lambu%40pulvo01@localhost:3306/pairprog"
Base=declarative_base()
engine=create_async_engine(
    DATABASE_URL,
    echo=False,
    future=True
)
async_session=sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)
async def get_session():
    async with async_session() as session:
        yield session
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)