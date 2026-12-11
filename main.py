from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

import requests

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return FileResponse("FrogChat.html")

@app.post("/chat")
def chat(request: ChatRequest):
    prompt = request.message

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:0.5b",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    return {
        "message": result["response"]
    }

