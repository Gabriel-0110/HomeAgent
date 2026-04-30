"""Home Assistant read-only client."""

import json
import logging
import urllib.error
import urllib.request
from typing import Optional

from .. import config

logger = logging.getLogger(__name__)

# Binary sensor device classes treated as contact/opening sensors.
_CONTACT_CLASSES = {"door", "window", "opening", "garage_door"}
# Binary sensor device classes treated as motion sensors.
_MOTION_CLASSES = {"motion", "occupancy", "presence"}
# Keywords used to infer sensor type from entity_id / friendly_name when
# device_class is not set.
_CONTACT_KEYWORDS = ("door", "window", "contact", "opening")
_MOTION_KEYWORDS = ("motion", "occupancy", "presence")


# ─── internal helper ─────────────────────────────────────────────────────────


def _ha_request(path: str, timeout: Optional[float] = None) -> "dict | list":
    """Make an authenticated GET request to Home Assistant.

    Raises urllib.error.URLError / OSError on network failure.
    Does NOT log the token.
    """
    if timeout is None:
        timeout = config.REQUEST_TIMEOUT_SECONDS
    url = f"{config.HOME_ASSISTANT_URL}{path}"
    headers = {
        "Authorization": f"Bearer {config.HOME_ASSISTANT_TOKEN}",
        "Content-Type": "application/json",
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


def _join_names(names: list, limit: int = 5) -> str:
    """Join a list of names, truncating with '…and N more' when over limit."""
    shown = names[:limit]
    extra = len(names) - limit
    text = ", ".join(shown)
    if extra > 0:
        text += f", and {extra} more"
    return text


# ─── public API ──────────────────────────────────────────────────────────────


def health_check() -> dict:
    """Check if Home Assistant is reachable.

    Returns ``{"ok": bool, "detail": str}``.
    """
    if not config.HOME_ASSISTANT_TOKEN:
        return {"ok": False, "detail": "Home Assistant token is not configured."}
    try:
        data = _ha_request("/api/", timeout=5)
        msg = data.get("message", "ok") if isinstance(data, dict) else "ok"
        return {"ok": True, "detail": f"Home Assistant online: {msg}"}
    except Exception as exc:
        logger.warning("Home Assistant health check failed: %s", type(exc).__name__)
        return {"ok": False, "detail": "Home Assistant is not reachable."}


def get_states() -> list:
    """Fetch all entity states from Home Assistant.

    Returns a list of entity state dicts.
    Raises on network or HTTP errors — callers should handle.
    """
    result = _ha_request("/api/states")
    if not isinstance(result, list):
        raise ValueError("Unexpected response format from /api/states")
    return result


def summarize_home() -> dict:
    """Fetch states and categorise them into a structured summary dict.

    The returned dict is machine-readable and can be passed directly to
    ``format_voice_summary()`` or to a local model as context.

    Keys
    ----
    error : str or None
        ``"not_configured"`` | ``"unreachable"`` | ``None``
    lights_on : list[str]
        Friendly names of lights that are on.
    switches_on : list[str]
        Friendly names of switches / smart-plugs that are on.
    open_doors_windows : list[str]
        Friendly names of open door / window / contact sensors.
    cameras_unavailable : list[str]
        Friendly names of cameras with state ``unavailable``.
    motion_active : list[str]
        Friendly names of motion sensors currently triggered.
    climate : list[dict]
        Climate entities with keys ``name``, ``state``,
        ``current_temperature``, ``hvac_action``.
    unavailable : list[str]
        Friendly names of non-camera unavailable entities.
    """
    if not config.HOME_ASSISTANT_TOKEN:
        return {"error": "not_configured"}

    try:
        states = get_states()
    except Exception as exc:
        logger.warning("Home Assistant states fetch failed: %s", type(exc).__name__)
        return {"error": "unreachable"}

    lights_on: list = []
    switches_on: list = []
    open_doors_windows: list = []
    cameras_unavailable: list = []
    motion_active: list = []
    climate_entities: list = []
    unavailable: list = []

    for entity in states:
        entity_id: str = entity.get("entity_id", "")
        state: str = entity.get("state", "")
        attrs: dict = entity.get("attributes", {})
        friendly_name: str = attrs.get("friendly_name") or entity_id
        domain: str = entity_id.split(".")[0] if "." in entity_id else ""
        device_class: str = attrs.get("device_class", "")

        # Unavailable entities — bucket by domain.
        if state == "unavailable":
            if domain == "camera":
                cameras_unavailable.append(friendly_name)
            else:
                unavailable.append(friendly_name)
            continue

        if domain == "light" and state == "on":
            lights_on.append(friendly_name)

        elif domain == "switch" and state == "on":
            switches_on.append(friendly_name)

        elif domain == "binary_sensor":
            eid_lower = entity_id.lower()
            fname_lower = friendly_name.lower()

            if device_class in _CONTACT_CLASSES:
                if state == "on":  # binary_sensor on = open
                    open_doors_windows.append(friendly_name)
            elif device_class in _MOTION_CLASSES:
                if state == "on":
                    motion_active.append(friendly_name)
            else:
                # Infer from entity_id / friendly name when device_class absent.
                if any(kw in eid_lower or kw in fname_lower for kw in _CONTACT_KEYWORDS):
                    if state == "on":
                        open_doors_windows.append(friendly_name)
                elif any(kw in eid_lower or kw in fname_lower for kw in _MOTION_KEYWORDS):
                    if state == "on":
                        motion_active.append(friendly_name)

        elif domain == "climate":
            temp = attrs.get("current_temperature")
            hvac_action = attrs.get("hvac_action") or state
            climate_entities.append(
                {
                    "name": friendly_name,
                    "state": state,
                    "current_temperature": temp,
                    "hvac_action": hvac_action,
                }
            )

    return {
        "error": None,
        "lights_on": lights_on,
        "switches_on": switches_on,
        "open_doors_windows": open_doors_windows,
        "cameras_unavailable": cameras_unavailable,
        "motion_active": motion_active,
        "climate": climate_entities,
        "unavailable": unavailable,
    }


def format_voice_summary(summary: dict) -> str:
    """Convert a ``summarize_home()`` dict into a short Alexa-friendly reply."""
    error = summary.get("error")
    if error == "not_configured":
        return "Home Assistant is not connected yet."
    if error:
        return "I could not reach Home Assistant right now."

    parts: list = []

    lights_on = summary.get("lights_on", [])
    if lights_on:
        count = len(lights_on)
        names = _join_names(lights_on, limit=5)
        parts.append(f"{count} light{'s' if count != 1 else ''} on: {names}.")
    else:
        parts.append("No lights are on.")

    switches_on = summary.get("switches_on", [])
    if switches_on:
        count = len(switches_on)
        names = _join_names(switches_on, limit=4)
        parts.append(f"{count} switch{'es' if count != 1 else ''} on: {names}.")

    open_dw = summary.get("open_doors_windows", [])
    if open_dw:
        names = _join_names(open_dw, limit=4)
        parts.append(f"Open: {names}.")
    else:
        parts.append("All doors and windows appear closed.")

    cameras_unavailable = summary.get("cameras_unavailable", [])
    if cameras_unavailable:
        count = len(cameras_unavailable)
        parts.append(f"{count} camera{'s' if count != 1 else ''} unavailable.")

    motion_active = summary.get("motion_active", [])
    if motion_active:
        names = _join_names(motion_active, limit=3)
        parts.append(f"Motion detected: {names}.")

    for entry in summary.get("climate", [])[:2]:
        name = entry["name"]
        temp = entry.get("current_temperature")
        action = entry.get("hvac_action") or entry.get("state", "")
        if temp is not None:
            parts.append(f"{name} is {action} at {temp} degrees.")
        else:
            parts.append(f"{name} is {action}.")

    unavailable = summary.get("unavailable", [])
    if unavailable:
        count = len(unavailable)
        parts.append(f"{count} entit{'ies' if count != 1 else 'y'} unavailable.")

    return " ".join(parts) if parts else "The house looks normal."
