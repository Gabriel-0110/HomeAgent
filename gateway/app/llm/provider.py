"""LLM provider dispatcher for Home Agent Gateway.

Routes chat requests to the configured provider (Ollama or Bedrock)
with optional fallback and safe error handling.
"""

from __future__ import annotations

import logging

from .. import config
from ..clients import ollama_client
from .bedrock_client import BedrockClient

logger = logging.getLogger(__name__)

_VOICE_SYSTEM_PROMPT = (
    "You are Home Agent, a concise voice assistant connected to Home Assistant. "
    "Answer in a way that sounds natural when spoken by Alexa. "
    "Keep responses short, direct, and helpful. "
    "Do not use markdown, code fences, URLs, tables, or long lists. "
    "If the user asks to control devices and device control is not enabled, "
    "explain that control is not enabled yet."
)

_FALLBACK_REPLY = (
    "I had trouble reaching the AI model, but Home Assistant is still connected."
)

# Lazily instantiated Bedrock client (one per process).
_bedrock_client: BedrockClient | None = None


def _get_bedrock_client() -> BedrockClient:
    global _bedrock_client
    if _bedrock_client is None:
        _bedrock_client = BedrockClient(
            region_name=config.AWS_REGION,
            model_id=config.BEDROCK_MODEL_ID,
            request_timeout_seconds=config.BEDROCK_REQUEST_TIMEOUT_SECONDS,
        )
    return _bedrock_client


def _resolve_provider(profile: dict | None) -> str:
    """Return the effective provider name for this request.

    Priority:
    1. profile-level ``provider`` field
    2. ``MODEL_PROVIDER`` env var
    3. default to ``ollama``
    """
    if profile:
        p = profile.get("provider", "").strip().lower()
        if p:
            return p
    return config.MODEL_PROVIDER or "ollama"


def _call_ollama(message: str, profile: dict | None, context: str | None) -> str:
    return ollama_client.chat(message, profile=profile, context=context)


def _call_bedrock(message: str, profile: dict | None, context: str | None) -> str:
    system_prompt = (profile or {}).get("system_prompt", _VOICE_SYSTEM_PROMPT)
    if context:
        system_prompt = f"{system_prompt}\n\nCurrent home status:\n{context}"

    temperature = float((profile or {}).get("temperature", config.BEDROCK_TEMPERATURE))
    max_tokens = int((profile or {}).get("max_tokens", config.BEDROCK_MAX_TOKENS))
    # Use profile model if it's a Bedrock model ID, else fall back to config
    profile_model = (profile or {}).get("model", "").strip()
    model_id = profile_model if profile_model and profile_model != config.OLLAMA_DEFAULT_MODEL else config.BEDROCK_MODEL_ID

    client = _get_bedrock_client()
    # If profile specifies a different Bedrock model, build a one-off client
    if model_id != client.model_id:
        client = BedrockClient(
            region_name=config.AWS_REGION,
            model_id=model_id,
            request_timeout_seconds=config.BEDROCK_REQUEST_TIMEOUT_SECONDS,
        )

    return client.chat(
        prompt=message,
        system_prompt=system_prompt,
        max_tokens=max_tokens,
        temperature=temperature,
    )


def _call_provider(provider: str, message: str, profile: dict | None, context: str | None) -> str:
    if provider == "bedrock":
        return _call_bedrock(message, profile, context)
    return _call_ollama(message, profile, context)


def chat(message: str, profile: dict | None = None, context: str | None = None) -> str:
    """Send a message to the configured LLM provider with fallback.

    Parameters
    ----------
    message : str
        The user's spoken text.
    profile : dict or None
        Model profile (may include ``provider``, ``model``, ``system_prompt``,
        ``temperature``, ``max_tokens``).
    context : str or None
        Optional Home Assistant context injected into the system prompt.
    """
    provider = _resolve_provider(profile)
    fallback = config.LLM_FALLBACK_PROVIDER

    try:
        reply = _call_provider(provider, message, profile, context)
        if not reply or not reply.strip():
            raise RuntimeError("Provider returned empty reply")
        return reply
    except Exception as primary_exc:
        logger.warning("Primary provider '%s' failed: %s", provider, primary_exc)

        if fallback and fallback != provider:
            logger.info("Attempting fallback provider '%s'", fallback)
            try:
                reply = _call_provider(fallback, message, profile, context)
                if reply and reply.strip():
                    return reply
            except Exception as fallback_exc:
                logger.warning("Fallback provider '%s' also failed: %s", fallback, fallback_exc)

        return _FALLBACK_REPLY
