"""SQLite-based chat memory for conversation history."""

from datetime import datetime
from typing import List, Optional
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import json

from backend.agent.config import config

Base = declarative_base()


class MessageModel(Base):
    """SQLite model for chat messages."""
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String(100), nullable=False, index=True)
    role = Column(String(20), nullable=False)  # 'human' or 'ai'
    content = Column(Text, nullable=False)
    tool_calls = Column(Text, nullable=True)  # JSON string of tool calls
    timestamp = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)


class ChatMemory:
    """Chat memory using SQLite for persistence."""

    def __init__(self, session_id: str = "default"):
        self.session_id = session_id
        self.engine = create_engine(
            config.DATABASE_URL,
            connect_args={"check_same_thread": False} if "sqlite" in config.DATABASE_URL else {}
        )
        Base.metadata.create_all(self.engine)
        self.SessionLocal = sessionmaker(bind=self.engine)

    def _get_session(self) -> Session:
        return self.SessionLocal()

    def add_message(self, role: str, content: str, tool_calls: Optional[List[dict]] = None):
        """Add a message to the conversation history."""
        session = self._get_session()
        try:
            message = MessageModel(
                session_id=self.session_id,
                role=role,
                content=content,
                tool_calls=json.dumps(tool_calls) if tool_calls else None
            )
            session.add(message)
            session.commit()
        finally:
            session.close()

    def get_messages(self, limit: Optional[int] = None) -> List[BaseMessage]:
        """Get conversation history as LangChain messages."""
        session = self._get_session()
        try:
            query = session.query(MessageModel).filter(
                MessageModel.session_id == self.session_id
            ).order_by(MessageModel.timestamp.asc())

            if limit:
                query = query.limit(limit)

            messages = query.all()
            result = []
            for msg in messages:
                if msg.role == "human":
                    result.append(HumanMessage(content=msg.content))
                elif msg.role == "ai":
                    result.append(AIMessage(content=msg.content))
            return result
        finally:
            session.close()

    def get_messages_with_metadata(self, limit: Optional[int] = None) -> List[dict]:
        """Get messages with full metadata."""
        session = self._get_session()
        try:
            query = session.query(MessageModel).filter(
                MessageModel.session_id == self.session_id
            ).order_by(MessageModel.timestamp.asc())

            if limit:
                query = query.limit(limit)

            return [
                {
                    "id": msg.id,
                    "role": msg.role,
                    "content": msg.content,
                    "tool_calls": json.loads(msg.tool_calls) if msg.tool_calls else None,
                    "timestamp": msg.timestamp.isoformat() if msg.timestamp else None
                }
                for msg in query.all()
            ]
        finally:
            session.close()

    def clear(self):
        """Clear conversation history for this session."""
        session = self._get_session()
        try:
            session.query(MessageModel).filter(
                MessageModel.session_id == self.session_id
            ).delete()
            session.commit()
        finally:
            session.close()

    def get_message_count(self) -> int:
        """Get total message count for this session."""
        session = self._get_session()
        try:
            return session.query(MessageModel).filter(
                MessageModel.session_id == self.session_id
            ).count()
        finally:
            session.close()
