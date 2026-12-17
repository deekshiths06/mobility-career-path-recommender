import json
from typing import Any

from fastapi import APIRouter, Depends, Request
from fastapi.responses import StreamingResponse

from app.auth import get_optional_user
from app.errors import AppError
from app.schemas import ChatRequest, ChatResponse
from app.services.chat import chat_rate_limiter, create_reply, stream_reply

router = APIRouter(prefix="/api/v1", tags=["ai-chat"])


def _rate_limit_key(request: Request, user: dict[str, Any] | None) -> str:
    if user:
        return f"user:{user['id']}"
    client = request.client.host if request.client else "unknown"
    return f"guest:{client}"


@router.post("/chat", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    request: Request,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, str]:
    await chat_rate_limiter.check(_rate_limit_key(request, user))
    return await create_reply(payload, user)


@router.post("/chat/stream")
async def chat_stream(
    payload: ChatRequest,
    request: Request,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> StreamingResponse:
    await chat_rate_limiter.check(_rate_limit_key(request, user))

    async def events():
        try:
            async for event in stream_reply(payload, user):
                yield f"data: {json.dumps(event, ensure_ascii=False)}\n\n"
        except AppError as error:
            payload_error = {"type": "error", "error": error.code, "detail": error.message}
            yield f"data: {json.dumps(payload_error, ensure_ascii=False)}\n\n"
        except Exception:
            yield (
                'data: {"type":"error","error":"chat_provider_error",'
                '"detail":"An unexpected AI service error occurred. Please try again."}\n\n'
            )

    return StreamingResponse(
        events(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache, no-transform",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
