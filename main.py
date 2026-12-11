from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Peter"}

@app.get("/frog")
def frog():
    return {
        "message": "I am the Giant Frog Victor!! RIBBBITT"
    }

