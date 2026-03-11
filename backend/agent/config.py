"""Configuration for miniClaw Agent."""
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration."""

    # MiniMax API Configuration
    MINIMAX_API_KEY: str = os.getenv("MINIMAX_API_KEY", "")
    MINIMAX_BASE_URL: str = os.getenv("MINIMAX_BASE_URL", "https://api.minimax.chat/v1")
    MINIMAX_MODEL: str = os.getenv("MINIMAX_MODEL", "MiniMax-Text-01")

    # Database Configuration
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./miniClaw.db")

    # Server Configuration
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))

    # Tool Configuration
    ALLOWED_BASH_COMMANDS: list = os.getenv(
        "ALLOWED_BASH_COMMANDS",
        "ls,dir,pwd,cat,type,echo,mkdir,cd,git status,git log"
    ).split(",")

    # Memory Configuration
    MAX_MEMORY_MESSAGES: int = int(os.getenv("MAX_MEMORY_MESSAGES", "50"))

    @classmethod
    def validate(cls) -> bool:
        """Validate required configuration."""
        if not cls.MINIMAX_API_KEY:
            raise ValueError("MINIMAX_API_KEY is required")
        return True


config = Config()
