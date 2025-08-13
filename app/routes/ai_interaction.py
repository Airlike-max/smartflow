# backend/app/ai_interaction.py

from app.services.ai_engine import ai_engine

def process_user_message(user_input: str) -> str:
    prompt = f"Act as a helpful assistant. Answer this question: {user_input}"
    answer = ai_engine.ask(prompt)
    return answer
