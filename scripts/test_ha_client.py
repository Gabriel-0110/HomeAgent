#!/usr/bin/env python3
"""Local test script for the Home Assistant client.

Usage
-----
Set environment variables, then run from the repo root:

    HOME_ASSISTANT_URL=http://homeassistant.local:8123 \
    HOME_ASSISTANT_TOKEN=<long-lived-token> \
    python scripts/test_ha_client.py

Alternatively, copy ``.env.example`` to ``.env``, fill in values, then:

    set -a && source .env && set +a
    python scripts/test_ha_client.py
"""

import json
import os
import sys

# Allow running from repo root without installing the package.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# Set minimal env so the config module loads without error.
os.environ.setdefault("HOME_ASSISTANT_URL", "http://homeassistant.local:8123")
os.environ.setdefault("HOME_ASSISTANT_TOKEN", "")

from gateway.app.clients import home_assistant_client  # noqa: E402


def _section(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print("=" * 60)


def test_health_check() -> bool:
    _section("health_check()")
    result = home_assistant_client.health_check()
    print(json.dumps(result, indent=2))
    if not os.environ.get("HOME_ASSISTANT_TOKEN"):
        return not result["ok"] and "not configured" in result["detail"].lower()
    return result["ok"]


def test_get_states(limit: int = 5) -> bool:
    _section(f"get_states() - first {limit} entities")
    if not os.environ.get("HOME_ASSISTANT_TOKEN"):
        print("  SKIP: HOME_ASSISTANT_TOKEN is not set.")
        return True
    try:
        states = home_assistant_client.get_states()
        for entity in states[:limit]:
            print(
                f"  {entity.get('entity_id', '?'):<50} "
                f"state={entity.get('state', '?')}"
            )
        print(f"\n  Total entities: {len(states)}")
        return True
    except Exception as exc:
        print(f"  ERROR: {exc}")
        return False


def test_summarize_home() -> bool:
    _section("summarize_home()")
    summary = home_assistant_client.summarize_home()
    print(json.dumps(summary, indent=2, default=str))
    if not os.environ.get("HOME_ASSISTANT_TOKEN"):
        return summary.get("error") == "not_configured"
    return summary.get("error") is None


def test_format_voice_summary() -> bool:
    _section("format_voice_summary()")
    summary = home_assistant_client.summarize_home()
    reply = home_assistant_client.format_voice_summary(summary)
    print(f"\n  Voice reply:\n  \"{reply}\"")
    return bool(reply)


def main() -> None:
    token = os.environ.get("HOME_ASSISTANT_TOKEN", "")
    if not token:
        print(
            "\n[WARNING] HOME_ASSISTANT_TOKEN is not set.\n"
            "Tests that need a live Home Assistant will return 'not_configured'.\n"
            "Set the variable and rerun to test against a real instance.\n"
        )

    results = {
        "health_check": test_health_check(),
        "get_states": test_get_states(),
        "summarize_home": test_summarize_home(),
        "format_voice_summary": test_format_voice_summary(),
    }

    _section("Results")
    all_passed = True
    for name, passed in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"  {status}  {name}")
        if not passed:
            all_passed = False

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
