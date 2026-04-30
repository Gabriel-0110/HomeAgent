"""Gateway configuration loaded from environment variables."""

import json
import os
from pathlib import Path

GATEWAY_TOKEN = os.environ.get("HOME_AGENT_GATEWAY_TOKEN", "").strip()

OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_DEFAULT_MODEL = os.environ.get("OLLAMA_DEFAULT_MODEL", "llama3.1:8b")

HOME_ASSISTANT_URL = os.environ.get("HOME_ASSISTANT_URL", "http://homeassistant.local:8123").rstrip("/")
HOME_ASSISTANT_TOKEN = os.environ.get("HOME_ASSISTANT_TOKEN", "").strip()

MAX_VOICE_REPLY_CHARS = int(os.environ.get("MAX_VOICE_REPLY_CHARS", "1200"))
REQUEST_TIMEOUT_SECONDS = float(os.environ.get("REQUEST_TIMEOUT_SECONDS", "12"))

ENABLE_HOME_CONTROL = os.environ.get("ENABLE_HOME_CONTROL", "false").lower() == "true"
HOME_CONTROL_DRY_RUN = os.environ.get("HOME_CONTROL_DRY_RUN", "true").lower() == "true"

MODEL_PROFILES_PATH = Path(__file__).resolve().parent.parent / "config" / "model_profiles.json"


def load_model_profiles() -> dict:
    if not MODEL_PROFILES_PATH.exists():
        return {}
    with open(MODEL_PROFILES_PATH) as f:
        data = json.load(f)
    if not isinstance(data, dict):
        return {}
    return data
