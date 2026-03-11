from langchain_core.messages import HumanMessage, AIMessage
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from backend.agent.config import MINIMAX_API_KEY, MINIMAX_BASE_URL, MINIMAX_MODEL
from backend.agent.prompts import SYSTEM_PROMPT
from backend.tools.bash_tool import bash_tool
from backend.tools.file_tool import file_read_tool, file_list_tool
from backend.tools.http_tool import fetch_tool, http_request_tool
from backend.tools.search_tool import search_tool
from backend.memory.memory_manager import MemoryManager


class MiniClawAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=MINIMAX_API_KEY,
            base_url=MINIMAX_BASE_URL,
            model=MINIMAX_MODEL,
            temperature=0.7,
        )
        self.tools = [
            bash_tool,
            file_read_tool,
            file_list_tool,
            search_tool,
            fetch_tool,
            http_request_tool,
        ]
        self.memory_manager = MemoryManager()
        self._setup_agent()

    def _setup_agent(self):
        self.agent_executor = create_agent(
            self.llm,
            tools=self.tools,
            system_prompt=SYSTEM_PROMPT,
        )

    async def chat(self, session_id: str, user_message: str) -> str:
        history = await self.memory_manager.get_history(session_id)
        messages = []
        for msg in history:
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            elif msg["role"] == "assistant":
                messages.append(AIMessage(content=msg["content"]))
        messages.append(HumanMessage(content=user_message))

        result = await self.agent_executor.ainvoke({"messages": messages})
        output_messages = result.get("messages", [])
        response = ""
        for m in reversed(output_messages):
            if isinstance(m, AIMessage) and m.content:
                response = m.content if isinstance(m.content, str) else str(m.content)
                break

        await self.memory_manager.add_message(session_id, "user", user_message)
        await self.memory_manager.add_message(session_id, "assistant", response)

        return response

    async def clear_history(self, session_id: str):
        await self.memory_manager.clear_history(session_id)
