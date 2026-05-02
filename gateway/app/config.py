"""Gateway configuration loaded from environment variables."""

import json
import os
from pathlib import Path

_GATEWAY_DIR = Path(__file__).resolve().parent.parent
_ROOT_DIR = _GATEWAY_DIR.parent

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

if load_dotenv is not None:
    load_dotenv(_ROOT_DIR / ".env")
    load_dotenv(_GATEWAY_DIR / ".env", override=True)

GATEWAY_TOKEN = os.environ.get("HOME_AGENT_GATEWAY_TOKEN", "").strip()

OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_DEFAULT_MODEL = os.environ.get("OLLAMA_DEFAULT_MODEL", "deckard-gemma4e4b")

# LLM provider selection
MODEL_PROVIDER = os.environ.get("MODEL_PROVIDER", "ollama").strip().lower()
LLM_FALLBACK_PROVIDER = os.environ.get("LLM_FALLBACK_PROVIDER", "").strip().lower()

# Amazon Bedrock
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1").strip()
BEDROCK_MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "us.anthropic.claude-3-5-haiku-20241022-v1:0").strip()
BEDROCK_MAX_TOKENS = int(os.environ.get("BEDROCK_MAX_TOKENS", "350"))
BEDROCK_TEMPERATURE = float(os.environ.get("BEDROCK_TEMPERATURE", "0.7"))
BEDROCK_REQUEST_TIMEOUT_SECONDS = int(os.environ.get("BEDROCK_REQUEST_TIMEOUT_SECONDS", "18"))

HOME_ASSISTANT_URL = os.environ.get("HOME_ASSISTANT_URL", "http://homeassistant.local:8123").rstrip("/")
HOME_ASSISTANT_TOKEN = os.environ.get("HOME_ASSISTANT_TOKEN", "").strip()
HOME_ASSISTANT_WEBHOOK_URL = os.environ.get("HOME_ASSISTANT_WEBHOOK_URL", "").strip()

MAX_VOICE_REPLY_CHARS = int(os.environ.get("MAX_VOICE_REPLY_CHARS", "1200"))
REQUEST_TIMEOUT_SECONDS = float(os.environ.get("REQUEST_TIMEOUT_SECONDS", "12"))

ENABLE_HOME_CONTROL = os.environ.get("ENABLE_HOME_CONTROL", "false").lower() == "true"
HOME_CONTROL_DRY_RUN = os.environ.get("HOME_CONTROL_DRY_RUN", "true").lower() == "true"
HOME_CONTROL_ALLOWED_DOMAINS: frozenset = frozenset(
    d.strip()
    for d in os.environ.get("HOME_CONTROL_ALLOWED_DOMAINS", "light,switch,scene,script").split(",")
    if d.strip()
)
HOME_CONTROL_ALLOWLIST_PATH = Path(
    os.environ.get(
        "HOME_CONTROL_ALLOWLIST",
        str(_GATEWAY_DIR / "config" / "home_control_allowlist.json"),
    )
)

MODEL_PROFILES_PATH = _GATEWAY_DIR / "config" / "model_profiles.json"


def load_model_profiles() -> dict:
    if not MODEL_PROFILES_PATH.exists():
        return {}
    with open(MODEL_PROFILES_PATH) as f:
        data = json.load(f)
    if not isinstance(data, dict):
        return {}
    return data


def load_home_control_allowlist() -> dict:
    """Load the device control allowlist.

    Returns a dict with keys ``entities``, ``scenes``, ``scripts`` (all lists).
    Returns empty lists if the file is missing or malformed.
    """
    empty: dict = {"entities": [], "scenes": [], "scripts": []}
    if not HOME_CONTROL_ALLOWLIST_PATH.exists():
        return empty
    try:
        with open(HOME_CONTROL_ALLOWLIST_PATH) as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return empty
        return {
            "entities": data.get("entities", []),
            "scenes": data.get("scenes", []),
            "scripts": data.get("scripts", []),
        }
    except Exception:
        return empty
