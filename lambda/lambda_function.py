import json
import logging
import os
import re
import urllib.error
import urllib.request

import ask_sdk_core.utils as ask_utils
from ask_sdk_core.dispatch_components import (
    AbstractExceptionHandler,
    AbstractRequestHandler,
)
from ask_sdk_core.handler_input import HandlerInput
from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_model import Response

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

GATEWAY_URL = os.environ.get("HOME_AGENT_GATEWAY_URL", "https://homeagent.uxnify.com").rstrip("/")
GATEWAY_TOKEN = os.environ.get("HOME_AGENT_GATEWAY_TOKEN", "c93026abbe9fedfa50b1e563496e260315d95c103f998a0fe12daf7237ca07cb").strip()

try:
    REQUEST_TIMEOUT_SECONDS = float(os.environ.get("REQUEST_TIMEOUT_SECONDS", "8"))
except ValueError:
    REQUEST_TIMEOUT_SECONDS = 8.0

try:
    MAX_SPEECH_CHARS = int(os.environ.get("MAX_SPEECH_CHARS", "1200"))
except ValueError:
    MAX_SPEECH_CHARS = 1200

SKILL_ID = "home_agent"

# Session attribute keys
SA_LAST_RESPONSE = "last_response"
SA_LAST_PROFILE = "last_profile"


# ---------------------------------------------------------------------------
# Voice-safe text utilities
# ---------------------------------------------------------------------------

_CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
_INLINE_CODE_RE = re.compile(r"`([^`]*)`")
_URL_RE = re.compile(r"https?://\S+")
_MD_HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s*", re.MULTILINE)
_MD_BOLD_RE = re.compile(r"\*\*(.*?)\*\*", re.DOTALL)
_MD_ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)([^*\n]+)\*(?!\*)")
_MD_LIST_RE = re.compile(r"^\s*[-*+]\s+", re.MULTILINE)
_SSML_RE = re.compile(r"<[^>]+>")
_MULTI_WS_RE = re.compile(r"\s+")


def sanitize_for_voice(text, max_chars=None):
    """Strip markdown, code, URLs, and SSML; collapse whitespace; truncate."""
    if not text:
        return ""
    if max_chars is None:
        max_chars = MAX_SPEECH_CHARS

    cleaned = str(text)
    cleaned = _CODE_FENCE_RE.sub(" ", cleaned)
    cleaned = _INLINE_CODE_RE.sub(r"\1", cleaned)
    cleaned = _URL_RE.sub("", cleaned)
    cleaned = _MD_HEADING_RE.sub("", cleaned)
    cleaned = _MD_BOLD_RE.sub(r"\1", cleaned)
    cleaned = _MD_ITALIC_RE.sub(r"\1", cleaned)
    cleaned = _MD_LIST_RE.sub("", cleaned)
    cleaned = _SSML_RE.sub("", cleaned)
    cleaned = _MULTI_WS_RE.sub(" ", cleaned).strip()

    if len(cleaned) > max_chars:
        cleaned = cleaned[: max_chars - 1].rstrip() + "…"
    return cleaned


# ---------------------------------------------------------------------------
# Daemon SSML utilities
# ---------------------------------------------------------------------------

_SSML_ESCAPE = str.maketrans({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&apos;"})

_DAEMON_KEYWORDS_DRAMATIC = frozenset(["turn off", "lock", "shut", "close", "disable", "stop", "dark", "silence"])
_DAEMON_KEYWORDS_PLAYFUL = frozenset(["music", "play", "good", "love", "bedroom", "relax", "beautiful", "wonderful"])
_DAEMON_KEYWORDS_DEMONIC = frozenset(["hell", "power", "ultimate", "command", "rule", "destroy", "dominate", "obey"])


def _escape_ssml(text):
    """Escape XML special characters for safe SSML embedding."""
    return str(text).translate(_SSML_ESCAPE)


def _choose_daemon_ssml(text, query):
    """Wrap LLM text in Daemon-flavoured SSML based on query keywords.

    Flavor selection (first match wins):
      dramatic  → query mentions commands like lock / turn off / dark
      playful   → query mentions leisure / affection / music
      demonic   → query invokes power / domination themes
      default   → Daemon's signature low, slow Matthew voice
    """
    safe_text = _escape_ssml(sanitize_for_voice(text))
    q = (query or "").lower()

    if any(kw in q for kw in _DAEMON_KEYWORDS_DRAMATIC):
        # Commanding, dark delivery
        return (
            '<speak><voice name="Matthew">'
            '<prosody pitch="-25%" rate="slow">'
            "{text}"
            "</prosody></voice></speak>"
        ).format(text=safe_text)

    if any(kw in q for kw in _DAEMON_KEYWORDS_PLAYFUL):
        # Flirtatious, energetic delivery
        return (
            '<speak><voice name="Matthew">'
            '<prosody pitch="+5%" rate="fast">'
            "{text}"
            "</prosody></voice></speak>"
        ).format(text=safe_text)

    if any(kw in q for kw in _DAEMON_KEYWORDS_DEMONIC):
        # Full demonic gravitas
        return (
            '<speak><voice name="Matthew">'
            '<prosody pitch="-30%" rate="x-slow">'
            '<emphasis level="strong">{text}</emphasis>'
            "</prosody></voice></speak>"
        ).format(text=safe_text)

    # Default Daemon signature voice — low and theatrical
    return (
        '<speak><voice name="Matthew">'
        '<prosody pitch="-10%" rate="slow">'
        "{text}"
        "</prosody></voice></speak>"
    ).format(text=safe_text)


# ---------------------------------------------------------------------------
# Gateway client
# ---------------------------------------------------------------------------

class GatewayError(Exception):
    """Raised when the gateway call fails. Message must be voice-safe."""


def _redact_token(headers):
    """Return a copy of headers with the Authorization value redacted."""
    redacted = dict(headers)
    if "Authorization" in redacted:
        redacted["Authorization"] = "Bearer ***"
    return redacted


def call_gateway(payload):
    """POST a payload to the gateway and return the parsed JSON response.

    Raises GatewayError with a short, voice-safe message on any failure.
    """
    if not GATEWAY_URL:
        raise GatewayError(
            "The Home Agent gateway is not configured yet. "
            "Please set the gateway address in the skill settings."
        )

    url = "{base}/api/alexa/message".format(base=GATEWAY_URL)
    body = json.dumps(payload).encode("utf-8")

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "HomeAgent-AlexaLambda/1.0",
    }
    if GATEWAY_TOKEN:
        headers["Authorization"] = "Bearer {t}".format(t=GATEWAY_TOKEN)

    logger.info(
        "Calling gateway url=%s headers=%s payload_keys=%s",
        url,
        _redact_token(headers),
        sorted(payload.keys()),
    )

    request = urllib.request.Request(url, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as resp:
            raw = resp.read()
            status = resp.getcode()
    except urllib.error.HTTPError as exc:
        logger.warning("Gateway HTTPError status=%s reason=%s", exc.code, exc.reason)
        raise GatewayError(
            "The Home Agent gateway returned an error. Please try again in a moment."
        )
    except urllib.error.URLError as exc:
        logger.warning("Gateway URLError reason=%s", getattr(exc, "reason", exc))
        raise GatewayError(
            "I couldn't reach the Home Agent gateway. "
            "Please check that it's online and try again."
        )
    except Exception as exc:  # pylint: disable=broad-except
        logger.exception("Unexpected gateway error: %s", type(exc).__name__)
        raise GatewayError(
            "Something went wrong contacting the Home Agent gateway."
        )

    if status >= 400:
        logger.warning("Gateway returned non-success status=%s", status)
        raise GatewayError(
            "The Home Agent gateway returned an error. Please try again in a moment."
        )

    try:
        data = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        logger.warning("Gateway returned non-JSON response.")
        raise GatewayError(
            "The Home Agent gateway sent an unexpected response."
        )

    if not isinstance(data, dict):
        raise GatewayError(
            "The Home Agent gateway sent an unexpected response."
        )

    return data


def build_payload(handler_input, intent_name, mode, message, profile=None):
    """Construct the JSON body for the gateway."""
    request_envelope = handler_input.request_envelope
    session = request_envelope.session
    context = request_envelope.context

    session_id = None
    user_id = None
    try:
        session_id = session.session_id if session else None
    except AttributeError:
        session_id = None
    try:
        user_id = context.system.user.user_id if context else None
    except AttributeError:
        user_id = None

    return {
        "source": "alexa",
        "skill": SKILL_ID,
        "intent": intent_name,
        "mode": mode,
        "message": message or "",
        "profile": profile,
        "session_id": session_id,
        "user_id": user_id,
    }


# ---------------------------------------------------------------------------
# Response helpers
# ---------------------------------------------------------------------------

def _store_last(handler_input, reply):
    attrs = handler_input.attributes_manager.session_attributes or {}
    attrs[SA_LAST_RESPONSE] = reply
    handler_input.attributes_manager.session_attributes = attrs


def _speak(handler_input, reply, card_text=None, reprompt=None, end_session=False):
    """Build an Alexa response with sanitized text."""
    safe_reply = sanitize_for_voice(reply) or "I'm not sure how to answer that."
    builder = handler_input.response_builder.speak(safe_reply)

    if not end_session:
        prompt = sanitize_for_voice(reprompt) if reprompt else "What else would you like to check?"
        builder = builder.ask(prompt)

    if card_text:
        builder = builder.set_card(_simple_card(card_text))

    builder = builder.set_should_end_session(bool(end_session))
    _store_last(handler_input, safe_reply)
    return builder.response


def _speak_ssml(handler_input, ssml, plain_text, reprompt=None, end_session=False):
    """Build an Alexa response with raw SSML speech.

    ``ssml`` is passed directly to Alexa (must be a valid ``<speak>…</speak>``
    string).  ``plain_text`` is the sanitized version stored for RepeatLastResponseIntent.
    """
    builder = handler_input.response_builder.speak(ssml)

    if not end_session:
        prompt = sanitize_for_voice(reprompt) if reprompt else "What else do you need, darling?"
        builder = builder.ask(prompt)

    builder = builder.set_should_end_session(bool(end_session))
    _store_last(handler_input, plain_text)
    return builder.response


def _simple_card(text):
    """Build a SimpleCard if the SDK supports it; otherwise return None."""
    try:
        from ask_sdk_model.ui import SimpleCard  # type: ignore

        return SimpleCard(title="Home Agent", content=str(text)[:1800])
    except Exception:  # pylint: disable=broad-except
        return None


def _handle_gateway_call(handler_input, intent_name, mode, message, profile=None):
    """Common gateway-call wrapper used by intent handlers."""
    payload = build_payload(handler_input, intent_name, mode, message, profile)
    try:
        data = call_gateway(payload)
    except GatewayError as exc:
        return _speak(handler_input, str(exc))

    reply = data.get("reply") or "I didn't get a response from the agent."
    card_text = data.get("card_text")
    end_session = bool(data.get("should_end_session", False))
    return _speak(handler_input, reply, card_text=card_text, end_session=end_session)


def _get_slot_value(handler_input, slot_name):
    try:
        slots = handler_input.request_envelope.request.intent.slots or {}
    except AttributeError:
        return None
    slot = slots.get(slot_name)
    if not slot:
        return None
    value = getattr(slot, "value", None)
    if value is None and isinstance(slot, dict):
        value = slot.get("value")
    if value:
        value = str(value).strip()
    return value or None


# ---------------------------------------------------------------------------
# Request handlers
# ---------------------------------------------------------------------------

class LaunchRequestHandler(AbstractRequestHandler):
    """Handler for Skill Launch."""

    def can_handle(self, handler_input):
        return ask_utils.is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        speak_output = "Home Agent is online. What should I check?"
        return _speak(handler_input, speak_output, reprompt=speak_output)


class TalkToAgentIntentHandler(AbstractRequestHandler):
    """Free-form chat — forwards spoken text to the gateway."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("TalkToAgentIntent")(handler_input)

    def handle(self, handler_input):
        message = _get_slot_value(handler_input, "userMessage")
        if not message:
            return _speak(
                handler_input,
                "What would you like me to check?",
                reprompt="What would you like me to check?",
            )

        attrs = handler_input.attributes_manager.session_attributes or {}
        profile = attrs.get(SA_LAST_PROFILE)
        return _handle_gateway_call(
            handler_input,
            intent_name="TalkToAgentIntent",
            mode="chat",
            message=message,
            profile=profile,
        )


class DaemonIntentHandler(AbstractRequestHandler):
    """Daemon persona — routes to the daemon profile and wraps reply in SSML."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("DaemonIntent")(handler_input)

    def handle(self, handler_input):
        query = _get_slot_value(handler_input, "query")
        if not query:
            ssml = '<speak><voice name="Matthew"><prosody pitch="-10%" rate="slow">Yes? What do you need from me?</prosody></voice></speak>'
            return _speak_ssml(handler_input, ssml, "Yes? What do you need from me?")

        payload = build_payload(
            handler_input,
            intent_name="DaemonIntent",
            mode="daemon",
            message=query,
            profile="daemon",
        )
        try:
            data = call_gateway(payload)
        except GatewayError as exc:
            return _speak(handler_input, str(exc))

        reply = data.get("reply") or "I had nothing to say about that. Surprising, I know."
        end_session = bool(data.get("should_end_session", False))

        ssml = _choose_daemon_ssml(reply, query)
        plain_text = sanitize_for_voice(reply)
        return _speak_ssml(handler_input, ssml, plain_text, end_session=end_session)


class HomeSummaryIntentHandler(AbstractRequestHandler):
    """Ask the gateway to summarize the home."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("HomeSummaryIntent")(handler_input)

    def handle(self, handler_input):
        return _handle_gateway_call(
            handler_input,
            intent_name="HomeSummaryIntent",
            mode="home_summary",
            message="",
        )


class AgentStatusIntentHandler(AbstractRequestHandler):
    """Ask the gateway for its health/status."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AgentStatusIntent")(handler_input)

    def handle(self, handler_input):
        return _handle_gateway_call(
            handler_input,
            intent_name="AgentStatusIntent",
            mode="status",
            message="",
        )


class SetModelProfileIntentHandler(AbstractRequestHandler):
    """Switch the active model profile via the gateway."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("SetModelProfileIntent")(handler_input)

    def handle(self, handler_input):
        profile = _get_slot_value(handler_input, "profileName")
        if not profile:
            return _speak(
                handler_input,
                "Which profile should I switch to?",
                reprompt="Which profile should I switch to?",
            )

        payload = build_payload(
            handler_input,
            intent_name="SetModelProfileIntent",
            mode="set_profile",
            message=profile,
            profile=profile,
        )
        try:
            data = call_gateway(payload)
        except GatewayError as exc:
            return _speak(handler_input, str(exc))

        reply = data.get("reply") or "Profile updated."
        # Only persist the profile if the gateway accepted the change.
        if data.get("profile_active") or data.get("ok") or "switched" in reply.lower():
            attrs = handler_input.attributes_manager.session_attributes or {}
            attrs[SA_LAST_PROFILE] = profile
            handler_input.attributes_manager.session_attributes = attrs

        return _speak(
            handler_input,
            reply,
            card_text=data.get("card_text"),
            end_session=bool(data.get("should_end_session", False)),
        )


class RepeatLastResponseIntentHandler(AbstractRequestHandler):
    """Repeat the last spoken reply stored in session attributes."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("RepeatLastResponseIntent")(handler_input)

    def handle(self, handler_input):
        attrs = handler_input.attributes_manager.session_attributes or {}
        last = attrs.get(SA_LAST_RESPONSE)
        if not last:
            return _speak(
                handler_input,
                "I don't have a previous response yet.",
                reprompt="What would you like me to check?",
            )
        return _speak(handler_input, last, reprompt="What else would you like to check?")


class HelpIntentHandler(AbstractRequestHandler):
    """Handler for AMAZON.HelpIntent."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = (
            "You can ask me to summarize the house, check Home Assistant, "
            "check Ollama, or ask your local model a question."
        )
        return _speak(handler_input, speak_output, reprompt=speak_output)


class CancelOrStopIntentHandler(AbstractRequestHandler):
    """Single handler for Cancel and Stop Intent."""

    def can_handle(self, handler_input):
        return (
            ask_utils.is_intent_name("AMAZON.CancelIntent")(handler_input)
            or ask_utils.is_intent_name("AMAZON.StopIntent")(handler_input)
        )

    def handle(self, handler_input):
        return _speak(handler_input, "Home Agent stopped.", end_session=True)


class FallbackIntentHandler(AbstractRequestHandler):
    """Handler for AMAZON.FallbackIntent."""

    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        speak_output = (
            "I didn't catch that. Try asking me to summarize the house "
            "or check Home Assistant."
        )
        return _speak(handler_input, speak_output, reprompt=speak_output)


class SessionEndedRequestHandler(AbstractRequestHandler):
    """Handler for SessionEndedRequest (cleanup only)."""

    def can_handle(self, handler_input):
        return ask_utils.is_request_type("SessionEndedRequest")(handler_input)

    def handle(self, handler_input):
        try:
            reason = handler_input.request_envelope.request.reason
            logger.info("Session ended. reason=%s", reason)
        except AttributeError:
            pass
        return handler_input.response_builder.response


class CatchAllExceptionHandler(AbstractExceptionHandler):
    """Generic error handling — never expose tracebacks to Alexa speech."""

    def can_handle(self, handler_input, exception):
        return True

    def handle(self, handler_input, exception):
        logger.error("Unhandled exception: %s", type(exception).__name__, exc_info=True)
        speak_output = (
            "Sorry, I had trouble doing what you asked. Please try again."
        )
        return (
            handler_input.response_builder
            .speak(speak_output)
            .ask(speak_output)
            .set_should_end_session(False)
            .response
        )


# ---------------------------------------------------------------------------
# Skill builder
# ---------------------------------------------------------------------------

sb = SkillBuilder()

sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(TalkToAgentIntentHandler())
sb.add_request_handler(DaemonIntentHandler())
sb.add_request_handler(HomeSummaryIntentHandler())
sb.add_request_handler(AgentStatusIntentHandler())
sb.add_request_handler(SetModelProfileIntentHandler())
sb.add_request_handler(RepeatLastResponseIntentHandler())
sb.add_request_handler(HelpIntentHandler())
sb.add_request_handler(CancelOrStopIntentHandler())
sb.add_request_handler(FallbackIntentHandler())
sb.add_request_handler(SessionEndedRequestHandler())

sb.add_exception_handler(CatchAllExceptionHandler())

lambda_handler = sb.lambda_handler()
