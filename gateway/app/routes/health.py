"""Health check route."""

from fastapi import APIRouter

from ..clients import home_assistant_client, ollama_client

router = APIRouter()


@router.get("/health")
async def health():
    ollama = ollama_client.health_check()
    ha = home_assistant_client.health_check()
    all_ok = ollama["ok"] and ha["ok"]
    return {
        "status": "ok" if all_ok else "degraded",
        "ollama": ollama,
        "home_assistant": ha,
    }
