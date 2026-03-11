"""Tool registry for miniClaw."""

from typing import List
from langchain_core.tools import BaseTool

from backend.tools.bash_tool import get_bash_tool
from backend.tools.file_tool import get_file_tools
from backend.tools.search_tool import get_search_tools
from backend.tools.http_tool import get_http_tools


def get_all_tools() -> List[BaseTool]:
    """Get all available tools for the agent."""
    tools = []

    # Add bash tool
    tools.append(get_bash_tool())

    # Add file tools
    tools.extend(get_file_tools())

    # Add search tools
    tools.extend(get_search_tools())

    # Add HTTP tools
    tools.extend(get_http_tools())

    return tools


__all__ = ["get_all_tools"]
