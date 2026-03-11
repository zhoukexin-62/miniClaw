"""Agent module for miniClaw."""

from backend.agent.agent import MiniClawAgent, get_agent
from backend.agent.config import config
from backend.agent.prompts import SYSTEM_PROMPT, create_prompt_template

__all__ = ["MiniClawAgent", "get_agent", "config", "SYSTEM_PROMPT", "create_prompt_template"]
