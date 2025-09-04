# backend/app/api/chat.py
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, HTTPException
from ..services.session_manager import session_manager
from ..config import settings
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    session_id: str | None = None
    user_id: str | None = None
    message: str
    metadata: dict | None = None

@router.post("/chat")
async def chat_post(req: ChatRequest):
    """
    Simple POST chat: create/resume session, run one cycle, return final outputs.
    """
    sid = req.session_id
    if not sid:
        sid = await session_manager.new_session(req.user_id)
    out = await session_manager.run_session_once(sid, req.message, metadata=req.metadata or {})
    return {"session_id": sid, "result": out}

@router.websocket("/ws/chat/{session_id}")
async def websocket_chat(websocket: WebSocket, session_id: str):
    """
    WebSocket mode: receives messages and responds with the final answer.
    This is lightweight: for true streaming you'd instrument LangGraph to emit interim events.
    """
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_json()
            msg = data.get("message")
            user_id = data.get("user_id")
            metadata = data.get("metadata", {})
            if not msg:
                await websocket.send_json({"error": "message required"})
                continue
            # run graph once and send result back
            res = await session_manager.run_session_once(session_id, msg, metadata={**metadata, "user_id": user_id})
            await websocket.send_json({"type": "response", "data": res})
    except WebSocketDisconnect:
        return
    except Exception as e:
        await websocket.send_json({"error": str(e)})
        return
