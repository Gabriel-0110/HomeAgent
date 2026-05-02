"""Home Assistant read-only client and device control (Phase 2)."""

from __future__ import annotations

import json
import logging
import re
import urllib.error
import urllib.request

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


def _ha_request(path: str, timeout: float | None = None) -> "dict | list":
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


# ─── device control (Phase 2 / ENABLE_HOME_CONTROL=true required) ────────────

# Domains that are never callable regardless of config or allowlist.
_BLOCKED_DOMAINS: frozenset = frozenset({
    "lock",
    "alarm_control_panel",
    "cover",
    "camera",
    "remote",
    "input_button",
})

# Filler words stripped before target matching.
_ARTICLES_RE = re.compile(r"\b(the|a|an|my|our|that|this)\b\s*", re.IGNORECASE)
_MULTI_WS_RE2 = re.compile(r"\s+")

# Ordered action patterns: off before on to avoid substring ambiguity.
_OFF_PATTERNS = [
    re.compile(r"^(?:please\s+)?turn\s+off\s+(?:the\s+)?(.+)$", re.IGNORECASE),
    re.compile(r"^(?:please\s+)?turn\s+(?:the\s+)?(.+?)\s+off$", re.IGNORECASE),
    re.compile(r"^(?:please\s+)?(?:disable|deactivate|stop|switch\s+off)\s+(?:the\s+)?(.+)$", re.IGNORECASE),
]
_ON_PATTERNS = [
    re.compile(r"^(?:please\s+)?turn\s+on\s+(?:the\s+)?(.+)$", re.IGNORECASE),
    re.compile(r"^(?:please\s+)?turn\s+(?:the\s+)?(.+?)\s+on$", re.IGNORECASE),
    re.compile(r"^(?:please\s+)?(?:enable|switch\s+on)\s+(?:the\s+)?(.+)$", re.IGNORECASE),
]
_ACTIVATE_PATTERNS = [
    re.compile(r"^(?:please\s+)?(?:activate|start|run|trigger|use|play|set)\s+(?:the\s+)?(.+)$", re.IGNORECASE),
]


def _normalize_phrase(text: str) -> str:
    """Lowercase, strip article filler words, collapse whitespace."""
    text = _ARTICLES_RE.sub(" ", text.lower())
    return _MULTI_WS_RE2.sub(" ", text).strip()


def _entity_canonical(entity_id: str) -> str:
    """Derive a matchable name from an entity_id, e.g. light.office_floor_lamp → office floor lamp."""
    _, _, name = entity_id.partition(".")
    return name.replace("_", " ")


def _match_target(target_phrase: str, entity_ids: list) -> list:
    """Return entity IDs from *entity_ids* that best match *target_phrase*.

    Priority: exact → contains → all-words-present (subset).
    Returns a list — empty=no match, 1=unambiguous, 2+=ambiguous.
    """
    norm = _normalize_phrase(target_phrase)
    exact: list = []
    contains: list = []
    subset: list = []
    words = set(norm.split())

    for eid in entity_ids:
        canonical = _normalize_phrase(_entity_canonical(eid))
        if canonical == norm:
            exact.append(eid)
        elif norm in canonical or canonical in norm:
            contains.append(eid)
        elif words and words.issubset(set(canonical.split())):
            subset.append(eid)

    return exact or contains or subset


def is_control_like(message: str) -> bool:
    """Quick pre-check: does the message look like a device control request?"""
    lowered = message.lower()
    triggers = (
        "turn on ", "turn off ", "switch on ", "switch off ",
        " on\n", " off\n",  # end-of-string variants handled by patterns
        "enable ", "disable ", "activate ", "deactivate ",
        "start the ", "stop the ", "run the ",
    )
    # Also catch "turn X off" / "turn X on" at end of message.
    if re.search(r"\bturn\s+\S.*\s+(on|off)$", lowered):
        return True
    return any(t in lowered for t in triggers)


def parse_control_intent(message: str) -> dict:
    """Parse a natural-language control message deterministically.

    Returns a dict:
        action        : "turn_on" | "turn_off" | "activate" | None
        target_phrase : str — extracted target text
        candidates    : list[str] — matching allowlisted entity IDs
        error         : "no_control_intent" | "no_match" | None
    """
    msg = message.strip()
    action: str | None = None
    target_phrase = ""

    for pat in _OFF_PATTERNS:
        m = pat.match(msg)
        if m:
            action = "turn_off"
            target_phrase = m.group(1)
            break

    if not action:
        for pat in _ON_PATTERNS:
            m = pat.match(msg)
            if m:
                action = "turn_on"
                target_phrase = m.group(1)
                break

    if not action:
        for pat in _ACTIVATE_PATTERNS:
            m = pat.match(msg)
            if m:
                action = "activate"
                target_phrase = m.group(1)
                break

    if not action or not target_phrase:
        return {"action": None, "target_phrase": target_phrase, "candidates": [], "error": "no_control_intent"}

    # Build the allowed entity ID pool from the allowlist, filtered by domain config.
    allowlist = config.load_home_control_allowlist()
    pool: list = []
    for eid in allowlist.get("entities", []):
        domain = eid.split(".")[0] if "." in eid else ""
        if domain in config.HOME_CONTROL_ALLOWED_DOMAINS and domain not in _BLOCKED_DOMAINS:
            pool.append(eid)
    if "scene" in config.HOME_CONTROL_ALLOWED_DOMAINS:
        pool.extend(allowlist.get("scenes", []))
    if "script" in config.HOME_CONTROL_ALLOWED_DOMAINS:
        pool.extend(allowlist.get("scripts", []))

    candidates = _match_target(target_phrase, pool)
    return {
        "action": action,
        "target_phrase": target_phrase,
        "candidates": candidates,
        "error": None if candidates else "no_match",
    }


def call_service(domain: str, service: str, entity_id: str) -> dict:
    """Call a Home Assistant service endpoint.

    Respects ENABLE_HOME_CONTROL and HOME_CONTROL_DRY_RUN.
    Returns ``{"ok": bool, "detail": str, "dry_run": bool}``.
    Does NOT log the token or entity details at warning level.
    """
    if not config.ENABLE_HOME_CONTROL:
        return {"ok": False, "detail": "device_control_disabled", "dry_run": False}

    if domain in _BLOCKED_DOMAINS:
        return {"ok": False, "detail": "domain_blocked", "dry_run": False}

    if domain not in config.HOME_CONTROL_ALLOWED_DOMAINS:
        return {"ok": False, "detail": "domain_not_allowed", "dry_run": False}

    if config.HOME_CONTROL_DRY_RUN:
        logger.info("DRY RUN: would call service %s.%s on %s", domain, service, entity_id)
        return {"ok": True, "detail": "dry_run", "dry_run": True}

    url = f"{config.HOME_ASSISTANT_URL}/api/services/{domain}/{service}"
    body = json.dumps({"entity_id": entity_id}).encode()
    headers = {
        "Authorization": f"Bearer {config.HOME_ASSISTANT_TOKEN}",
        "Content-Type": "application/json",
    }
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=config.REQUEST_TIMEOUT_SECONDS) as resp:
            resp.read()
        return {"ok": True, "detail": "called", "dry_run": False}
    except urllib.error.HTTPError as exc:
        logger.warning("HA call_service HTTP %s: %s.%s", exc.code, domain, service)
        return {"ok": False, "detail": f"http_error_{exc.code}", "dry_run": False}
    except Exception as exc:
        logger.warning("HA call_service error: %s", type(exc).__name__)
        return {"ok": False, "detail": "network_error", "dry_run": False}
