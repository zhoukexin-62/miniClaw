"""Prompt templates for miniClaw Agent."""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.system_message import SystemMessage

# System prompt for the agent
SYSTEM_PROMPT = """You are miniClaw, a helpful AI desktop assistant powered by MiniMax.

You have access to various tools to help you accomplish tasks:
- Bash tool: Execute terminal commands
- File tool: Read files from the filesystem
- Search tool: Search the web for information
- HTTP tool: Make HTTP requests to APIs

When you need to use a tool, use the tool_calls format to invoke the appropriate function.
Think step by step and use tools when necessary.

Guidelines:
1. Be helpful and concise in your responses
2. If you need to execute a command, explain what you're doing first
3. When reading files, show relevant content
4. For web searches, summarize the key findings
5. If a tool fails, explain the error and try an alternative approach

You have memory of our conversation, so you can reference previous messages."""


def create_prompt_template() -> ChatPromptTemplate:
    """Create the main chat prompt template."""
    return ChatPromptTemplate.from_messages([
        SystemMessage(content=SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad", optional=True),
    ])


# User message template for specific tasks
USER_TASK_TEMPLATE = """{task}"""


def create_task_prompt(task: str) -> str:
    """Create a task-specific prompt."""
    return USER_TASK_TEMPLATE.format(task=task)
