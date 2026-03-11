"""Pydantic schemas for API."""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Request schema for chat endpoint."""
    message: str = Field(..., description="User message")
    session_id: str = Field(default="default", description="Session ID for conversation")


class ChatResponse(BaseModel):
    """Response schema for chat endpoint."""
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None
    session_id: str


class MessageSchema(BaseModel):
    """Schema for a single message."""
    id: int
    role: str
    content: str
    tool_calls: Optional[List[Dict[str, Any]]] = None
    timestamp: Optional[str] = None


class HistoryResponse(BaseModel):
    """Response schema for history endpoint."""
    session_id: str
    messages: List[MessageSchema]
    total: int


class ClearRequest(BaseModel):
    """Request schema for clearing history."""
    session_id: str = Field(default="default", description="Session ID to clear")


class HealthResponse(BaseModel):
    """Response schema for health check."""
    status: str
    version: str = "1.0.0"
