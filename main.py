from fastapi import FastAPI
from fastapi.responses import FileResponse
import requests

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("FrogChat.html")

@app.get("/frog")
def frog():
    return {
        "message": "I am the Giant Frog Victor!! RIBBBITT"
    }

