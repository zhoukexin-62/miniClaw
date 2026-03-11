"""File reading tool for miniClaw."""

import os
from typing import Optional
from langchain_core.tools import BaseTool
from pydantic import Field


class FileTool(BaseTool):
    """Tool for reading files from the filesystem."""

    name: str = "file_read"
    description: str = """Read the contents of a file. Input should be a valid file path.
    Returns the file contents or an error message if the file cannot be read."""

    allowed_directories: list = Field(default_factory=lambda: [os.getcwd()])

    def _run(self, file_path: str) -> str:
        """Read a file and return its contents."""
        if not file_path:
            return "Error: No file path provided"

        # Resolve the absolute path
        abs_path = os.path.abspath(file_path)

        # Security check: ensure path is within allowed directories
        if not any(abs_path.startswith(allowed) for allowed in self.allowed_directories):
            return f"Error: Access denied. Path '{file_path}' is not in allowed directories."

        if not os.path.exists(abs_path):
            return f"Error: File '{file_path}' does not exist"

        if not os.path.isfile(abs_path):
            return f"Error: '{file_path}' is not a file"

        # Check file size (limit to 1MB)
        file_size = os.path.getsize(abs_path)
        if file_size > 1024 * 1024:
            return f"Error: File is too large ({file_size} bytes). Maximum size is 1MB."

        try:
            # Try to read as text
            with open(abs_path, "r", encoding="utf-8") as f:
                content = f.read()
            return content
        except UnicodeDecodeError:
            # Try with different encoding
            try:
                with open(abs_path, "r", encoding="latin-1") as f:
                    content = f.read()
                return content
            except Exception as e:
                return f"Error: Cannot read file as text: {str(e)}"
        except Exception as e:
            return f"Error reading file: {str(e)}"


class FileListTool(BaseTool):
    """Tool for listing files in a directory."""

    name: str = "file_list"
    description: str = """List files in a directory. Input should be a directory path.
    Returns a list of files and directories, or an error message."""

    def _run(self, directory: str = ".") -> str:
        """List files in a directory."""
        if not directory:
            directory = "."

        abs_path = os.path.abspath(directory)

        if not os.path.exists(abs_path):
            return f"Error: Directory '{directory}' does not exist"

        if not os.path.isdir(abs_path):
            return f"Error: '{directory}' is not a directory"

        try:
            entries = os.listdir(abs_path)
            result = []
            for entry in entries:
                full_path = os.path.join(abs_path, entry)
                if os.path.isdir(full_path):
                    result.append(f"{entry}/")
                else:
                    size = os.path.getsize(full_path)
                    result.append(f"{entry} ({size} bytes)")
            return "\n".join(result) if result else "Empty directory"
        except Exception as e:
            return f"Error listing directory: {str(e)}"


def get_file_tools() -> list[BaseTool]:
    """Get instances of file tools."""
    return [FileTool(), FileListTool()]
