# backend/app/api/v1/chat.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import AsyncGenerator
import json

from app.services.rag_service import RAGService
from app.core.security import get_current_user

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None
    source_filters: list[str] | None = None

async def stream_response(generator: AsyncGenerator) -> AsyncGenerator[str, None]:
    async for chunk in generator:
        yield f"data: {json.dumps(chunk)}\n\n"
    yield "data: [DONE]\n\n"

@router.post("/chat")
async def chat(
    request: ChatRequest,
    current_user=Depends(get_current_user),
    rag: RAGService = Depends(),
):
    """Stream a RAG-powered answer with source citations."""
    return StreamingResponse(
        stream_response(rag.stream_answer(request.message, current_user.id)),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )