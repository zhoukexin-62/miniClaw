from fastapi import APIRouter, HTTPException

from backend.api.schemas import (
    ChatRequest,
    ChatResponse,
    ClearRequest,
    HistoryResponse,
    HistoryMessage,
)
from backend.agent.agent import MiniClawAgent

router = APIRouter()
agent = MiniClawAgent()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = await agent.chat(request.session_id, request.message)
        return ChatResponse(session_id=request.session_id, response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history/{session_id}", response_model=HistoryResponse)
async def get_history(session_id: str):
    try:
        messages = await agent.memory_manager.get_history(session_id)
        return HistoryResponse(
            session_id=session_id,
            messages=[HistoryMessage(**m) for m in messages],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/clear")
async def clear_history(request: ClearRequest):
    try:
        await agent.clear_history(request.session_id)
        return {"message": "History cleared", "session_id": request.session_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    return {"status": "ok"}
