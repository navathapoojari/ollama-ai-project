import os

from dotenv import load_dotenv
from ollama import AsyncClient


load_dotenv()

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)

client = AsyncClient(host=OLLAMA_HOST)


async def generate_response(message: str) -> str:

    response = await client.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response.message.content