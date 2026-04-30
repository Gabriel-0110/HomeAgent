"""Health check route."""

from fastapi import APIRouter

from .. import config
from ..clients import home_assistant_client, ollama_client

router = APIRouter()


def _status(result: dict, disabled: bool = False) -> str:
    if disabled:
        return "disabled"
    return "ok" if result.get("ok") else "error"


@router.get("/health")
async def health():
    ollama = ollama_client.health_check()
    ha = home_assistant_client.health_check()
    all_ok = ollama["ok"] and ha["ok"]
    ha_disabled = not bool(config.HOME_ASSISTANT_TOKEN)
    return {
        "ok": all_ok,
        "service": "home-agent-gateway",
        "status": "ok" if all_ok else "degraded",
        "ollama": _status(ollama),
        "home_assistant": _status(ha, disabled=ha_disabled),
        "details": {
            "ollama": ollama["detail"],
            "home_assistant": ha["detail"],
        },
    }
