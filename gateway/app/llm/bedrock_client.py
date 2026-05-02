"""Amazon Bedrock LLM client for Home Agent Gateway."""

from __future__ import annotations

import json
import logging
from typing import Optional

import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

logger = logging.getLogger(__name__)


class BedrockClient:
    def __init__(
        self,
        region_name: str,
        model_id: str,
        request_timeout_seconds: int = 18,
    ):
        self.model_id = model_id
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=region_name,
            config=Config(
                connect_timeout=5,
                read_timeout=request_timeout_seconds,
                retries={"max_attempts": 1},
            ),
        )

    def chat(
        self,
        prompt: str,
        system_prompt: str = "",
        max_tokens: int = 350,
        temperature: float = 0.7,
    ) -> str:
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": max_tokens,
            "temperature": temperature,
            "system": system_prompt or "",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt,
                        }
                    ],
                }
            ],
        }

        try:
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(body),
                contentType="application/json",
                accept="application/json",
            )
            payload = json.loads(response["body"].read())

            text_parts = []
            for item in payload.get("content", []):
                if item.get("type") == "text":
                    text_parts.append(item.get("text", ""))

            return "".join(text_parts).strip()

        except (BotoCoreError, ClientError, json.JSONDecodeError, KeyError) as exc:
            logger.exception("Bedrock chat request failed")
            raise RuntimeError(f"Bedrock chat request failed: {exc}") from exc
