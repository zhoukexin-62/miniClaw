from datetime import datetime, timezone
from typing import List, Dict

from sqlalchemy import Column, Integer, String, Text, DateTime, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from backend.agent.config import DATABASE_URL

Base = declarative_base()


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String(255), nullable=False, index=True)
    role = Column(String(50), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


def _get_async_url(url: str) -> str:
    if url.startswith("sqlite:///"):
        return url.replace("sqlite:///", "sqlite+aiosqlite:///", 1)
    return url


async_db_url = _get_async_url(DATABASE_URL)
async_engine = create_async_engine(async_db_url, echo=False)
AsyncSessionLocal = async_sessionmaker(async_engine, expire_on_commit=False)


async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_session_messages(session_id: str) -> List[Dict]:
    async with AsyncSessionLocal() as session:
        from sqlalchemy import select
        result = await session.execute(
            select(ChatMessage)
            .where(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at)
        )
        messages = result.scalars().all()
        return [
            {"role": msg.role, "content": msg.content, "created_at": msg.created_at.isoformat()}
            for msg in messages
        ]


async def save_message(session_id: str, role: str, content: str):
    async with AsyncSessionLocal() as session:
        msg = ChatMessage(session_id=session_id, role=role, content=content)
        session.add(msg)
        await session.commit()


async def delete_session_messages(session_id: str):
    async with AsyncSessionLocal() as session:
        from sqlalchemy import delete
        await session.execute(
            delete(ChatMessage).where(ChatMessage.session_id == session_id)
        )
        await session.commit()
