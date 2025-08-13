# backend/app/ai_config.py

from app.config import settings

class AIConfig:
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self.model_name = "gpt-4"
        self.max_tokens = 1000
        self.temperature = 0.7

    def get_headers(self):
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

ai_config = AIConfig()
