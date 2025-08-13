# backend/app/main.py

from fastapi import FastAPI, Depends
from app.routes.ai_interaction import process_user_message
from app.utils.security import create_access_token
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"message": "AI assistant is running"}

@app.post("/ask")
def ask_ai(question: str):
    response = process_user_message(question)
    return {"response": response}

@app.post("/token")
def generate_token(user_id: str):
    token = create_access_token({"sub": user_id})
    return {"access_token": token}

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    user_message = request.message
    # აქ შეიძლება AI მოდელის ინტეგრაცია
    return {"reply": f"You said: {user_message}"}