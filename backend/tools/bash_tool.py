import subprocess
from langchain_core.tools import tool


@tool
def bash(command: str) -> str:
    """Execute a bash command and return the output. Use this to run system commands, scripts, or terminal operations.
    Note: This tool runs commands with shell=True. Only use in trusted environments."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30,
        )
        output = result.stdout
        if result.stderr:
            output += f"\nSTDERR:\n{result.stderr}"
        return output if output else "(no output)"
    except subprocess.TimeoutExpired:
        return "Error: Command timed out after 30 seconds"
    except Exception as e:
        return f"Error executing command: {str(e)}"


bash_tool = bash
