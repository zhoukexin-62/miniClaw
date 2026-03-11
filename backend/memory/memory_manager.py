from typing import List, Dict

from backend.memory.chat_memory import (
    init_db,
    get_session_messages,
    save_message,
    delete_session_messages,
)


class MemoryManager:
    def __init__(self):
        pass

    async def initialize(self):
        await init_db()

    async def get_history(self, session_id: str) -> List[Dict]:
        return await get_session_messages(session_id)

    async def add_message(self, session_id: str, role: str, content: str):
        await save_message(session_id, role, content)

    async def clear_history(self, session_id: str):
        await delete_session_messages(session_id)
