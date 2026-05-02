# Amazon Bedrock — Home Agent Gateway Integration

The Home Agent Gateway supports Amazon Bedrock as a first-class LLM provider alongside Ollama.

---

## Required AWS Permission

Your IAM user or role must have the following permission:

```json
{
  "Effect": "Allow",
  "Action": [
    "bedrock:InvokeModel"
  ],
  "Resource": "*"
}
```

---

## Model Access

Before using a Bedrock model, you must **enable model access** in the AWS Bedrock console:

1. Sign in to the [AWS Bedrock console](https://console.aws.amazon.com/bedrock).
2. Go to **Model access** in the left sidebar.
3. Find your model (e.g., `Claude 3.5 Haiku`) and click **Request access**.
4. Wait for access to be granted (usually instant for Anthropic models).

---

## Required Environment Variables

Add these to your `.env` file (see `.env.example`):

```env
# LLM provider: ollama or bedrock
MODEL_PROVIDER=bedrock

# Amazon Bedrock
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=us.anthropic.claude-3-5-haiku-20241022-v1:0
BEDROCK_MAX_TOKENS=350
BEDROCK_TEMPERATURE=0.7
BEDROCK_REQUEST_TIMEOUT_SECONDS=18

# Optional: fall back to Ollama if Bedrock fails
LLM_FALLBACK_PROVIDER=ollama
```

**Never put `AWS_SECRET_ACCESS_KEY` in the `.env` file or this repo.**

The gateway uses the standard AWS credential chain:

- `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` environment variables
- `~/.aws/credentials` profile
- IAM role attached to the container or Lambda function
- EC2/ECS instance metadata

---

## Recommended Model

| Model | Bedrock Model ID | Notes |
| --- | --- | --- |
| Claude 3.5 Haiku | `us.anthropic.claude-3-5-haiku-20241022-v1:0` | Fast, low cost, great for voice |
| Claude 3.5 Sonnet | `us.anthropic.claude-3-5-sonnet-20241022-v2:0` | Higher quality, slower |

---

## Model Profiles

The `gateway/config/model_profiles.json` file includes a `bedrock-haiku` profile:

```json
{
  "bedrock-haiku": {
    "provider": "bedrock",
    "model": "us.anthropic.claude-3-5-haiku-20241022-v1:0",
    "temperature": 0.7,
    "system_prompt": "Keep responses short, under 150 words. No markdown, no code fences, no URLs, no emojis. Your responses are spoken aloud by Alexa."
  }
}
```

To activate this profile at runtime, ask Alexa:
> "Home Agent, set profile to Bedrock Haiku."

Or set it via the API:

```bash
curl -s -X POST http://localhost:8787/api/profiles/set \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"profile": "bedrock-haiku"}'
```

---

## Provider Selection Priority

1. Profile-level `provider` field (if the active profile specifies `"provider": "bedrock"`)
2. `MODEL_PROVIDER` environment variable
3. Default: `ollama`

---

## Testing Locally

Install dependencies:

```bash
cd /Users/gabrielchiappa/Coding/home-agent/alexa-skills/HomeAgent
pip install -r gateway/requirements.txt
```

Run the Bedrock test script:

```bash
uv run python gateway/scripts/test_bedrock.py
```

Expected output:

```text
Region:  us-east-1
Model:   us.anthropic.claude-3-5-haiku-20241022-v1:0
Prompt:  Say one short sentence confirming Bedrock is connected to Home Assistant.

Response: Bedrock is successfully connected and ready to assist with Home Assistant queries.
```

Test the Alexa route end-to-end (with `MODEL_PROVIDER=bedrock` set):

```bash
curl -s -X POST http://localhost:8787/api/alexa/message \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"message":"what is going on at home","mode":"home_summary"}'
```

---

## Switching Back to Ollama

Set in `.env`:

```env
MODEL_PROVIDER=ollama
```

Restart the gateway. No code changes required.

---

## Fallback Behavior

If Bedrock fails (timeout, credential error, empty response):

1. The error is logged.
2. If `LLM_FALLBACK_PROVIDER=ollama` is set, the request retries with Ollama.
3. If the fallback also fails, Alexa receives:
   > "I had trouble reaching the AI model, but Home Assistant is still connected."

---

## Voice Safety

All Bedrock responses pass through the same `sanitize_for_voice` function used for Ollama:

- No markdown
- No code fences
- No URLs
- Truncated to `MAX_VOICE_REPLY_CHARS` (default 1200)
