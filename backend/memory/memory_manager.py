"""Memory manager for handling multiple session memories."""

from typing import Dict, Optional
from langchain_core.messages import BaseMessage

from backend.memory.chat_memory import ChatMemory
from backend.agent.config import config


class MemoryManager:
    """Manages multiple conversation memories."""

    def __init__(self):
        self._memories: Dict[str, ChatMemory] = {}

    def get_memory(self, session_id: str = "default") -> ChatMemory:
        """Get or create a memory for a session."""
        if session_id not in self._memories:
            self._memories[session_id] = ChatMemory(session_id)
        return self._memories[session_id]

    def add_user_message(self, session_id: str, content: str):
        """Add a user message to the session."""
        memory = self.get_memory(session_id)
        memory.add_message("human", content)

    def add_ai_message(self, session_id: str, content: str, tool_calls: Optional[list] = None):
        """Add an AI message to the session."""
        memory = self.get_memory(session_id)
        memory.add_message("ai", content, tool_calls)

    def get_history(self, session_id: str, limit: Optional[int] = None) -> list[BaseMessage]:
        """Get conversation history for a session."""
        memory = self.get_memory(session_id)
        return memory.get_messages(limit=limit or config.MAX_MEMORY_MESSAGES)

    def clear_session(self, session_id: str):
        """Clear memory for a session."""
        if session_id in self._memories:
            self._memories[session_id].clear()

    def get_all_sessions(self) -> list[str]:
        """Get all active session IDs."""
        return list(self._memories.keys())


# Global memory manager instance
memory_manager = MemoryManager()
