from fastapi import APIRouter, Depends
from typing import Dict


router = APIRouter()


@router.post("/ai-config")
def update_ai_config(config: Dict[str, str]): # konfiguraciis Senaxvis logika
    return {"status": "AI Config Update", "config": config}

