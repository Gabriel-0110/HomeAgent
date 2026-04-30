"""Ollama client stub — full implementation is Phase 5."""

from __future__ import annotations

import json
import logging
import urllib.error
import urllib.request

from .. import config

logger = logging.getLogger(__name__)


def health_check() -> dict:
    """Check if Ollama is reachable. Returns {"ok": bool, "detail": str}."""
    url = f"{config.OLLAMA_BASE_URL}/api/tags"
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            data = json.loads(resp.read())
        models = [m.get("name", "?") for m in data.get("models", [])]
        return {"ok": True, "detail": f"Ollama online, {len(models)} model(s) installed."}
    except Exception as exc:
        logger.warning("Ollama health check failed: %s", exc)
        return {"ok": False, "detail": "Ollama is not reachable."}


def chat(message: str, profile: dict | None = None) -> str:
    """Send a chat request to Ollama. Returns the model's reply text.

    Stub: full streaming/non-streaming implementation in Phase 5.
    """
    model = (profile or {}).get("model", config.OLLAMA_DEFAULT_MODEL)
    system_prompt = (profile or {}).get(
        "system_prompt",
        "You are Home Agent, a concise voice assistant. Keep responses short.",
    )
    temperature = (profile or {}).get("temperature", 0.4)

    url = f"{config.OLLAMA_BASE_URL}/api/chat"
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message},
        ],
        "stream": False,
        "options": {"temperature": temperature},
    }).encode()

    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=config.REQUEST_TIMEOUT_SECONDS) as resp:
            data = json.loads(resp.read())
        return data.get("message", {}).get("content", "No response from the model.")
    except urllib.error.HTTPError as exc:
        logger.warning("Ollama chat HTTPError: %s", exc.code)
        if exc.code == 404:
            return f"Model '{model}' is not installed in Ollama."
        return "Ollama returned an error."
    except Exception as exc:
        logger.warning("Ollama chat error: %s", exc)
        return "I couldn't reach Ollama right now."
