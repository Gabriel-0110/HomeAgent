"""Tests for the gateway voice sanitizer."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from gateway.app.voice import sanitize_for_voice


def test_strips_code_fences():
    text = "Here is code:\n```python\nprint('hi')\n```\nDone."
    result = sanitize_for_voice(text)
    assert "```" not in result
    assert "print" not in result


def test_strips_inline_code():
    assert sanitize_for_voice("Run `pip install`") == "Run pip install"


def test_strips_urls():
    result = sanitize_for_voice("Visit https://example.com for details.")
    assert "https" not in result
    assert "example.com" not in result


def test_strips_markdown_bold():
    assert sanitize_for_voice("This is **important**") == "This is important"


def test_strips_markdown_headings():
    result = sanitize_for_voice("## Title\nSome text")
    assert "#" not in result
    assert "Title" in result


def test_strips_markdown_list_markers():
    result = sanitize_for_voice("- item one\n- item two")
    assert result.startswith("item one")
    assert "- " not in result


def test_truncates_long_text():
    long_text = "a " * 1000
    result = sanitize_for_voice(long_text, max_chars=50)
    assert len(result) <= 50
    assert result.endswith("…")


def test_empty_input():
    assert sanitize_for_voice("") == ""
    assert sanitize_for_voice(None) == ""


def test_collapses_whitespace():
    result = sanitize_for_voice("too   many    spaces")
    assert "  " not in result
