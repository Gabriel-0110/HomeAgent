"""Alexa message route — the main entry point for Lambda requests."""

from __future__ import annotations

import logging

from fastapi import APIRouter, Depends

from .. import profiles as profile_manager
from ..auth import verify_token
from ..clients import home_assistant_client, ollama_client
from ..voice import sanitize_for_voice

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/alexa", dependencies=[Depends(verify_token)])


@router.post("/message")
async def alexa_message(body: dict):
    intent = body.get("intent", "")
    mode = body.get("mode", "")
    message = body.get("message", "")
    profile_name = body.get("profile")

    logger.info("Alexa message: intent=%s mode=%s message_len=%d", intent, mode, len(message))

    if mode == "status" or intent == "AgentStatusIntent":
        return _handle_status()

    if mode == "home_summary" or intent == "HomeSummaryIntent":
        return _handle_home_summary()

    if mode == "set_profile" or intent == "SetModelProfileIntent":
        return _handle_set_profile(message)

    if mode == "chat" or intent == "TalkToAgentIntent":
        return _handle_chat(message, profile_name)

    return {
        "reply": "I'm not sure how to handle that request.",
        "should_end_session": False,
    }


def _handle_status() -> dict:
    ollama = ollama_client.health_check()
    ha = home_assistant_client.health_check()

    parts = []
    parts.append("Ollama is online." if ollama["ok"] else "Ollama is not reachable.")
    if ollama["ok"]:
        models = ollama.get("models", [])
        if models:
            parts.append(f"Models installed: {', '.join(models[:5])}.")
    parts.append("Home Assistant is online." if ha["ok"] else "Home Assistant is not reachable.")
    parts.append(f"Active profile: {profile_manager.get_active_profile_name()}.")

    return {
        "reply": " ".join(parts),
        "card_text": f"Ollama: {ollama['detail']}\nHA: {ha['detail']}\nProfile: {profile_manager.get_active_profile_name()}",
        "should_end_session": False,
    }


def _handle_home_summary() -> dict:
    summary = home_assistant_client.summarize_home()
    voice_reply = home_assistant_client.format_voice_summary(summary)
    card_lines = []
    for key in ("lights_on", "switches_on", "open_doors_windows", "cameras_unavailable", "motion_active"):
        items = summary.get(key, [])
        if items:
            label = key.replace("_", " ").title()
            card_lines.append(f"{label}: {', '.join(str(i) for i in items)}")
    for c in summary.get("climate", []):
        temp = c.get("current_temperature")
        temp_str = f" at {temp}°" if temp is not None else ""
        card_lines.append(f"Climate — {c['name']}: {c.get('hvac_action') or c.get('state', '')}{temp_str}")
    unavail = summary.get("unavailable", [])
    if unavail:
        card_lines.append(f"Unavailable ({len(unavail)}): {', '.join(unavail[:5])}")
    card_text = "\n".join(card_lines) if card_lines else voice_reply
    return {
        "reply": sanitize_for_voice(voice_reply),
        "card_text": card_text,
        "should_end_session": False,
    }


def _handle_set_profile(profile_name: str) -> dict:
    if not profile_name:
        return {"reply": "Which profile should I switch to?", "should_end_session": False}

    result = profile_manager.set_active_profile(profile_name)
    if result is None:
        available = list(profile_manager.list_profiles().keys())
        return {
            "reply": f"Profile '{profile_name}' not found. Available: {', '.join(available) or 'none'}.",
            "should_end_session": False,
        }

    model = result.get("model", "unknown")
    return {
        "reply": f"Switched to {profile_name} profile using model {model}.",
        "profile_active": profile_name,
        "should_end_session": False,
    }


def _build_ha_context() -> str | None:
    """Build a short HA context string for the model, or None if unavailable."""
    try:
        summary = home_assistant_client.summarize_home()
        if summary.get("error"):
            return None
        voice = home_assistant_client.format_voice_summary(summary)
        return voice if voice and voice != "The house looks normal." else None
    except Exception:
        return None


def _handle_chat(message: str, profile_name: str | None) -> dict:
    if not message:
        return {"reply": "What would you like to ask?", "should_end_session": False}

    profile = None
    if profile_name:
        profiles = profile_manager.list_profiles()
        profile = profiles.get(profile_name)
    if profile is None:
        profile = profile_manager.get_active_profile()

    ha_context = _build_ha_context()
    reply = ollama_client.chat(message, profile=profile, context=ha_context)
    return {
        "reply": sanitize_for_voice(reply),
        "card_text": reply,
        "should_end_session": False,
    }
