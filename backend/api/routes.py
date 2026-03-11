"""API routes for miniClaw."""

from typing import Optional
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse

from backend.api.schemas import (
    ChatRequest,
    ChatResponse,
    HistoryResponse,
    ClearRequest,
    HealthResponse,
    MessageSchema
)
from backend.agent.agent import get_agent

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """Handle chat messages."""
    try:
        agent = get_agent(request.session_id)
        result = agent.run(request.message)

        if result["success"]:
            return ChatResponse(
                success=True,
                output=result["output"],
                session_id=result["session_id"]
            )
        else:
            return ChatResponse(
                success=False,
                error=result.get("error", "Unknown error"),
                session_id=result["session_id"]
            )
    except Exception as e:
        return ChatResponse(
            success=False,
            error=str(e),
            session_id=request.session_id
        )


@router.get("/history/{session_id}", response_model=HistoryResponse)
async def get_history(session_id: str, limit: Optional[int] = None) -> HistoryResponse:
    """Get conversation history."""
    try:
        agent = get_agent(session_id)
        messages = agent.get_history(limit=limit)

        return HistoryResponse(
            session_id=session_id,
            messages=[MessageSchema(**msg) for msg in messages],
            total=len(messages)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/clear")
async def clear_history(request: ClearRequest) -> JSONResponse:
    """Clear conversation history."""
    try:
        agent = get_agent(request.session_id)
        agent.clear_history()
        return JSONResponse({"success": True, "message": "History cleared"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint."""
    return HealthResponse(status="ok")
