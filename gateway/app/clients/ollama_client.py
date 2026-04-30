"""Ollama local model client."""

from __future__ import annotations

import json
import logging
import urllib.error
import urllib.request

from .. import config

logger = logging.getLogger(__name__)

_VOICE_SYSTEM_PROMPT = (
    "You are Home Agent, a concise voice assistant connected to Home Assistant. "
    "Answer in a way that sounds natural when spoken by Alexa. "
    "Keep responses short, direct, and helpful. "
    "Do not use markdown, code fences, URLs, tables, or long lists. "
    "If the user asks to control devices and device control is not enabled, "
    "explain that control is not enabled yet."
)


def health_check() -> dict:
    """Check if Ollama is reachable. Returns {"ok": bool, "detail": str, "models": list}."""
    url = f"{config.OLLAMA_BASE_URL}/api/tags"
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            data = json.loads(resp.read())
        models = [m.get("name", "?") for m in data.get("models", [])]
        return {
            "ok": True,
            "detail": f"Ollama online, {len(models)} model(s) installed.",
            "models": models,
        }
    except Exception as exc:
        logger.warning("Ollama health check failed: %s", exc)
        return {"ok": False, "detail": "Ollama is not reachable.", "models": []}


def list_models() -> list[str]:
    """Return names of installed Ollama models, or empty list on failure."""
    result = health_check()
    return result.get("models", [])


def chat(message: str, profile: dict | None = None, context: str | None = None) -> str:
    """Send a chat request to Ollama via /api/chat (non-streaming).

    Parameters
    ----------
    message : str
        The user's spoken text.
    profile : dict or None
        Model profile with keys: model, system_prompt, temperature.
    context : str or None
        Optional Home Assistant context to inject into the system prompt.
    """
    model = (profile or {}).get("model", config.OLLAMA_DEFAULT_MODEL)
    system_prompt = (profile or {}).get("system_prompt", _VOICE_SYSTEM_PROMPT)
    temperature = (profile or {}).get("temperature", 0.4)

    if context:
        system_prompt = f"{system_prompt}\n\nCurrent home status:\n{context}"

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": message},
    ]

    url = f"{config.OLLAMA_BASE_URL}/api/chat"
    body = json.dumps({
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
    }).encode()

    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=config.REQUEST_TIMEOUT_SECONDS) as resp:
            data = json.loads(resp.read())
        reply = data.get("message", {}).get("content", "")
        if not reply:
            return "The model returned an empty response."
        return reply
    except urllib.error.HTTPError as exc:
        logger.warning("Ollama /api/chat HTTPError: %s", exc.code)
        if exc.code == 404:
            return f"Model '{model}' is not installed in Ollama. Pull it with: ollama pull {model}"
        return "Ollama returned an error."
    except Exception as exc:
        logger.warning("Ollama /api/chat error: %s", exc)
        return _generate_fallback(message, model, system_prompt, temperature)


def _generate_fallback(message: str, model: str, system_prompt: str, temperature: float) -> str:
    """Fallback to /api/generate if /api/chat fails."""
    url = f"{config.OLLAMA_BASE_URL}/api/generate"
    prompt = f"{system_prompt}\n\nUser: {message}\nAssistant:"
    body = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }).encode()

    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=config.REQUEST_TIMEOUT_SECONDS) as resp:
            data = json.loads(resp.read())
        reply = data.get("response", "")
        if not reply:
            return "The model returned an empty response."
        return reply
    except urllib.error.HTTPError as exc:
        logger.warning("Ollama /api/generate HTTPError: %s", exc.code)
        if exc.code == 404:
            return f"Model '{model}' is not installed in Ollama."
        return "Ollama returned an error."
    except Exception as exc:
        logger.warning("Ollama /api/generate error: %s", exc)
        return "I couldn't reach Ollama right now."
