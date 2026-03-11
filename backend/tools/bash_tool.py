"""Bash command execution tool for miniClaw."""

import subprocess
from typing import Optional
from langchain_core.tools import BaseTool
from pydantic import Field

from backend.agent.config import config


class BashTool(BaseTool):
    """Tool for executing bash/terminal commands."""

    name: str = "bash"
    description: str = """Execute bash/shell commands. Use this to run terminal commands.
    Input should be a valid bash command string.
    Returns the command output or error message."""

    allowed_commands: list = Field(default_factory=lambda: config.ALLOWED_BASH_COMMANDS)

    def _run(self, command: str) -> str:
        """Execute a bash command and return the output."""
        # Security: only allow specific commands
        cmd_name = command.strip().split()[0] if command.strip() else ""

        # Check if command is in allowed list (for simple commands)
        # For complex commands, we'll do a basic check
        if cmd_name not in self.allowed_commands:
            # Allow compound commands that start with allowed commands
            allowed_starts = [cmd.strip() for cmd in self.allowed_commands]
            if not any(command.strip().startswith(start) for start in allowed_starts):
                return f"Error: Command '{cmd_name}' is not allowed. Allowed: {', '.join(self.allowed_commands)}"

        try:
            # Execute command
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=None  # Use current directory
            )

            if result.returncode == 0:
                return result.stdout if result.stdout else "Command executed successfully (no output)"
            else:
                return f"Error: {result.stderr}"

        except subprocess.TimeoutExpired:
            return "Error: Command timed out after 30 seconds"
        except Exception as e:
            return f"Error executing command: {str(e)}"


def get_bash_tool() -> BashTool:
    """Get an instance of the bash tool."""
    return BashTool()
