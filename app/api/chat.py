from fastapi import APIRouter, HTTPException

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.ollama_service import (
    generate_response,
    OLLAMA_MODEL
)


router = APIRouter(
    prefix="/api",
    tags=["Chat"]
)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        answer = await generate_response(request.message)

        return ChatResponse(
            message=request.message,
            response=answer,
            model=OLLAMA_MODEL
        )

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Unable to communicate with Ollama: {str(error)}"
        )