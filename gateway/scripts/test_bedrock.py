#!/usr/bin/env python3
"""Local test script for the Amazon Bedrock client.

Usage:
    cd /Users/gabrielchiappa/Coding/home-agent/alexa-skills/HomeAgent
    uv run python gateway/scripts/test_bedrock.py

Requires:
    - AWS credentials configured (env vars, ~/.aws/credentials, or IAM role)
    - BEDROCK_MODEL_ID model access enabled in the AWS Bedrock console
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Allow running from the repo root without installing the package.
_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(_ROOT))

try:
    from dotenv import load_dotenv
    load_dotenv(_ROOT / ".env")
    load_dotenv(_ROOT / "gateway" / ".env", override=True)
except ImportError:
    pass

from gateway.app.llm.bedrock_client import BedrockClient

AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")
BEDROCK_MODEL_ID = os.environ.get(
    "BEDROCK_MODEL_ID", "us.anthropic.claude-3-5-haiku-20241022-v1:0"
)
BEDROCK_REQUEST_TIMEOUT_SECONDS = int(
    os.environ.get("BEDROCK_REQUEST_TIMEOUT_SECONDS", "18")
)

PROMPT = (
    "Say one short sentence confirming Bedrock is connected to Home Assistant."
)

SYSTEM_PROMPT = (
    "You are Home Agent, a concise voice assistant. "
    "Answer in one short sentence. No markdown."
)


def main() -> int:
    print(f"Region:  {AWS_REGION}")
    print(f"Model:   {BEDROCK_MODEL_ID}")
    print(f"Prompt:  {PROMPT}")
    print()

    client = BedrockClient(
        region_name=AWS_REGION,
        model_id=BEDROCK_MODEL_ID,
        request_timeout_seconds=BEDROCK_REQUEST_TIMEOUT_SECONDS,
    )

    try:
        reply = client.chat(
            prompt=PROMPT,
            system_prompt=SYSTEM_PROMPT,
            max_tokens=100,
            temperature=0.5,
        )
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if not reply or not reply.strip():
        print("ERROR: Bedrock returned an empty response.", file=sys.stderr)
        return 1

    print(f"Response: {reply}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
