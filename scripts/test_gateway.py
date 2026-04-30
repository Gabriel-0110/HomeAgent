#!/usr/bin/env python3
"""Gateway integration test script.

Calls the gateway's /health and /api/alexa/message endpoints and prints
the results. Does NOT require Alexa credentials - talks directly to
the local FastAPI gateway.

Usage:
    # Start the gateway first:
    cd gateway && uvicorn app.main:app --port 8787 --reload

    # Then from the repo root:
    python scripts/test_gateway.py

    # With auth:
    HOME_AGENT_GATEWAY_TOKEN=my-token python scripts/test_gateway.py
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

GATEWAY_URL = os.environ.get("HOME_AGENT_GATEWAY_URL", "http://localhost:8787").rstrip("/")
GATEWAY_TOKEN = os.environ.get("HOME_AGENT_GATEWAY_TOKEN", "").strip()


def _headers() -> dict:
    h = {"Content-Type": "application/json", "Accept": "application/json"}
    if GATEWAY_TOKEN:
        h["Authorization"] = f"Bearer {GATEWAY_TOKEN}"
    return h


def _get(path: str) -> dict:
    url = f"{GATEWAY_URL}{path}"
    req = urllib.request.Request(url, headers=_headers())
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read())


def _post(path: str, body: dict) -> dict:
    url = f"{GATEWAY_URL}{path}"
    data = json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, headers=_headers(), method="POST")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def _section(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print("=" * 60)


def test_health() -> bool:
    _section("GET /health")
    try:
        data = _get("/health")
        print(json.dumps(data, indent=2))
        return True
    except Exception as exc:
        print(f"  ERROR: {exc}")
        return False


def test_status() -> bool:
    _section("POST /api/alexa/message - AgentStatusIntent")
    try:
        data = _post("/api/alexa/message", {
            "source": "alexa",
            "skill": "home_agent",
            "intent": "AgentStatusIntent",
            "mode": "status",
            "message": "",
            "session_id": "test-session",
            "user_id": "test-user",
        })
        print(json.dumps(data, indent=2))
        return "reply" in data
    except Exception as exc:
        print(f"  ERROR: {exc}")
        return False


def test_home_summary() -> bool:
    _section("POST /api/alexa/message - HomeSummaryIntent")
    try:
        data = _post("/api/alexa/message", {
            "source": "alexa",
            "skill": "home_agent",
            "intent": "HomeSummaryIntent",
            "mode": "home_summary",
            "message": "",
            "session_id": "test-session",
            "user_id": "test-user",
        })
        print(json.dumps(data, indent=2))
        return "reply" in data
    except Exception as exc:
        print(f"  ERROR: {exc}")
        return False


def test_chat() -> bool:
    _section("POST /api/alexa/message - TalkToAgentIntent")
    try:
        data = _post("/api/alexa/message", {
            "source": "alexa",
            "skill": "home_agent",
            "intent": "TalkToAgentIntent",
            "mode": "chat",
            "message": "what is the weather like",
            "session_id": "test-session",
            "user_id": "test-user",
        })
        print(json.dumps(data, indent=2))
        return "reply" in data
    except Exception as exc:
        print(f"  ERROR: {exc}")
        return False


def test_profiles() -> bool:
    _section("GET /api/profiles")
    try:
        data = _get("/api/profiles")
        print(json.dumps(data, indent=2))
        return "profiles" in data
    except Exception as exc:
        print(f"  ERROR: {exc}")
        return False


def main() -> None:
    print(f"Gateway: {GATEWAY_URL}")
    print(f"Token:   {'set' if GATEWAY_TOKEN else 'not set'}")

    results = {
        "health": test_health(),
        "status": test_status(),
        "home_summary": test_home_summary(),
        "chat": test_chat(),
        "profiles": test_profiles(),
    }

    _section("Results")
    all_passed = True
    for name, passed in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"  {status}  {name}")
        if not passed:
            all_passed = False

    if not all_passed:
        print("\n  Some tests failed. Is the gateway running?")
        print(f"  Start it with: cd gateway && uvicorn app.main:app --port 8787 --reload")

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
