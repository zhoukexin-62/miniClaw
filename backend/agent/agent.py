"""Main Agent implementation for miniClaw."""

from typing import Optional, Dict, Any, List
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence
from langchain_core.messages import HumanMessage, AIMessage
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from backend.agent.config import config
from backend.agent.prompts import SYSTEM_PROMPT
from backend.tools import get_all_tools
from backend.memory.memory_manager import memory_manager


class MiniClawAgent:
    """Main Agent class for miniClaw desktop assistant."""

    def __init__(self, session_id: str = "default"):
        self.session_id = session_id

        # Initialize the LLM (using OpenAI-compatible interface for MiniMax)
        self.llm = ChatOpenAI(
            model=config.MINIMAX_MODEL,
            api_key=config.MINIMAX_API_KEY,
            base_url=config.MINIMAX_BASE_URL,
            temperature=0.7,
            max_tokens=4096,
        )

        # Get tools
        self.tools = get_all_tools()

        # Create prompt template
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad", optional=True),
        ])

        # Create agent
        self.agent = create_openai_functions_agent(
            llm=self.llm,
            prompt=self.prompt,
            tools=self.tools
        )

        # Create agent executor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            max_iterations=20,
            handle_parsing_errors="I encountered an error processing your request. Please try again.",
        )

    def run(self, user_input: str) -> Dict[str, Any]:
        """Run the agent with user input."""
        # Get chat history
        chat_history = memory_manager.get_history(self.session_id)

        # Convert history to LangChain format
        history_messages = []
        for msg in chat_history:
            if isinstance(msg, HumanMessage):
                history_messages.append(("human", msg.content))
            elif isinstance(msg, AIMessage):
                history_messages.append(("ai", msg.content))

        # Execute agent
        try:
            response = self.agent_executor.invoke({
                "input": user_input,
                "chat_history": history_messages,
            })

            # Save to memory
            memory_manager.add_user_message(self.session_id, user_input)
            memory_manager.add_ai_message(
                self.session_id,
                response.get("output", ""),
                tool_calls=None  # Could extract tool calls here if needed
            )

            return {
                "success": True,
                "output": response.get("output", ""),
                "session_id": self.session_id,
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "session_id": self.session_id,
            }

    def get_history(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get conversation history."""
        memory = memory_manager.get_memory(self.session_id)
        return memory.get_messages_with_metadata(limit=limit)

    def clear_history(self):
        """Clear conversation history."""
        memory_manager.clear_session(self.session_id)


# Global agent cache
_agents: Dict[str, MiniClawAgent] = {}


def get_agent(session_id: str = "default") -> MiniClawAgent:
    """Get or create an agent for a session."""
    if session_id not in _agents:
        _agents[session_id] = MiniClawAgent(session_id)
    return _agents[session_id]
