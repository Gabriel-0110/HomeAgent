#!/usr/bin/env python3
"""Local Lambda event runner.

Loads a JSON event from tests/events/ and invokes the Alexa lambda_handler
locally. Useful for fast iteration without deploying the skill.

Usage:
    # From the repo root:
    python scripts/test_lambda_event.py tests/events/launch_request.json

    # With a real gateway:
    HOME_AGENT_GATEWAY_URL=https://example.com \
    HOME_AGENT_GATEWAY_TOKEN=replace-me \
        python scripts/test_lambda_event.py tests/events/talk_to_agent.json

Notes:
    - Requires `ask-sdk-core` to be installed locally:
        pip install -r lambda/requirements.txt
    - If HOME_AGENT_GATEWAY_URL is not set, gateway-bound intents will return
      a friendly "gateway not configured" voice reply.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LAMBDA_DIR = REPO_ROOT / "lambda"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run an Alexa event against the lambda handler.")
    parser.add_argument("event_path", help="Path to a JSON Alexa request envelope.")
    args = parser.parse_args()

    event_path = Path(args.event_path)
    if not event_path.is_file():
        print(f"Event file not found: {event_path}", file=sys.stderr)
        return 2

    with event_path.open("r", encoding="utf-8") as fh:
        event = json.load(fh)

    # Make the lambda module importable.
    sys.path.insert(0, str(LAMBDA_DIR))
    try:
        import lambda_function  # type: ignore  # noqa: E402
    except ImportError as exc:
        print(f"Could not import lambda_function: {exc}", file=sys.stderr)
        print("Install dependencies first: pip install -r lambda/requirements.txt", file=sys.stderr)
        return 3

    print(f"--- Event: {event_path.name} ---")
    print(f"Gateway URL: {os.environ.get('HOME_AGENT_GATEWAY_URL', '(not set)')}")
    print(f"Gateway token: {'set' if os.environ.get('HOME_AGENT_GATEWAY_TOKEN') else 'not set'}")
    print()

    response = lambda_function.lambda_handler(event, None)
    print(json.dumps(response, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
