"""Profile management routes."""

from fastapi import APIRouter, Depends

from .. import profiles as profile_manager
from ..auth import verify_token
from ..clients import ollama_client

router = APIRouter(prefix="/api/profiles", dependencies=[Depends(verify_token)])


@router.get("")
async def list_profiles():
    all_profiles = profile_manager.list_profiles()
    installed = ollama_client.list_models()
    return {
        "profiles": list(all_profiles.keys()),
        "active": profile_manager.get_active_profile_name(),
        "installed_models": installed,
    }


@router.post("/select")
async def select_profile(body: dict):
    name = body.get("profile", "").strip()
    if not name:
        return {"ok": False, "reply": "No profile name provided."}

    result = profile_manager.set_active_profile(name)
    if result is None:
        available = list(profile_manager.list_profiles().keys())
        return {
            "ok": False,
            "reply": f"Profile '{name}' not found. Available: {', '.join(available) or 'none'}.",
        }

    return {
        "ok": True,
        "reply": f"Switched to {name} profile.",
        "profile_active": name,
    }
