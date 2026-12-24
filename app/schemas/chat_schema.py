from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        description="Question asked by the user"
    )


class ChatResponse(BaseModel):
    message: str
    response: str
    model: str