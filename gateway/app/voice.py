"""Voice-safe text sanitizer for gateway responses."""

from __future__ import annotations

import re

from . import config

_CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
_INLINE_CODE_RE = re.compile(r"`([^`]*)`")
_URL_RE = re.compile(r"https?://\S+")
_MD_HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s*", re.MULTILINE)
_MD_BOLD_RE = re.compile(r"\*\*(.*?)\*\*", re.DOTALL)
_MD_ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)([^*\n]+)\*(?!\*)")
_MD_LIST_RE = re.compile(r"^\s*[-*+]\s+", re.MULTILINE)
_MULTI_WS_RE = re.compile(r"\s+")


def sanitize_for_voice(text: str, max_chars: int | None = None) -> str:
    if not text:
        return ""
    if max_chars is None:
        max_chars = config.MAX_VOICE_REPLY_CHARS

    cleaned = str(text)
    cleaned = _CODE_FENCE_RE.sub(" ", cleaned)
    cleaned = _INLINE_CODE_RE.sub(r"\1", cleaned)
    cleaned = _URL_RE.sub("", cleaned)
    cleaned = _MD_HEADING_RE.sub("", cleaned)
    cleaned = _MD_BOLD_RE.sub(r"\1", cleaned)
    cleaned = _MD_ITALIC_RE.sub(r"\1", cleaned)
    cleaned = _MD_LIST_RE.sub("", cleaned)
    cleaned = _MULTI_WS_RE.sub(" ", cleaned).strip()

    if len(cleaned) > max_chars:
        cleaned = cleaned[: max_chars - 1].rstrip() + "…"
    return cleaned
