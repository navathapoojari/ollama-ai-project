from fastapi import FastAPI

from app.api.chat import router as chat_router


app = FastAPI(
    title="Ollama AI Chatbot",
    description="AI chatbot using FastAPI and Ollama Llama 3.2",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to Ollama AI Chatbot",
        "model": "llama3.2",
        "status": "running"
    }


app.include_router(chat_router)