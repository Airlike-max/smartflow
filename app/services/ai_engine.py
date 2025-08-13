# backend/app/ai_engine.py

import requests
from app.models.ai_config import ai_config

class AIEngine:
    def __init__(self):
        self.url = "https://api.openai.com/v1/chat/completions"
        self.model = ai_config.model_name
        self.headers = ai_config.get_headers()

    def ask(self, prompt: str) -> str:
        data = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": ai_config.max_tokens,
            "temperature": ai_config.temperature
        }

        response = requests.post(self.url, json=data, headers=self.headers)

        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        else:
            return f"Error: {response.status_code} - {response.text}"

ai_engine = AIEngine()
