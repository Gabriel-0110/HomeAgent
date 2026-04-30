# Prompt 4 — Add a Local Home Agent Gateway Service

**Recommended model:** GPT-5.5  
**Purpose:** Main local gateway service.

```text
Create a new Python FastAPI service named “home-agent-gateway” inside this workspace if it does not already exist.

Purpose:
This service receives requests from the Alexa Skill backend and routes them to:
1. Ollama local model provider.
2. Home Assistant REST API.
3. Future OpenClaw/Hermes agent routes.

MVP architecture:
Alexa-hosted Lambda
→ HTTPS POST /api/alexa/message
→ Home Agent Gateway
→ Ollama
→ Home Assistant REST API or webhook
→ response back to Alexa

Build using Python.

Required endpoints:
1. GET /health
Returns:
{
  "ok": true,
  "service": "home-agent-gateway",
  "ollama": "<ok|error|disabled>",
  "home_assistant": "<ok|error|disabled>"
}

2. POST /api/alexa/message
Input:
{
  "source": "alexa",
  "skill": "home_agent",
  "intent": "TalkToAgentIntent",
  "mode": "chat",
  "message": "what lights are on",
  "profile": null,
  "session_id": "...",
  "user_id": "..."
}

Output:
{
  "reply": "Short voice-safe response.",
  "card_text": "Optional longer text.",
  "should_end_session": false
}

3. GET /api/profiles
Returns available local model profiles.

4. POST /api/profiles/select
Selects active profile.

Configuration via .env:
HOME_AGENT_GATEWAY_TOKEN=
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3.1:8b
HOME_ASSISTANT_URL=http://homeassistant.local:8123
HOME_ASSISTANT_TOKEN=
HOME_ASSISTANT_WEBHOOK_URL=
MAX_VOICE_REPLY_CHARS=1200
REQUEST_TIMEOUT_SECONDS=12

Model profiles:
Create config/model_profiles.json:
{
  "default": {
    "provider": "ollama",
    "model": "llama3.1:8b",
    "temperature": 0.4,
    "system_prompt": "You are Home Agent, a concise voice assistant for smart home control and status."
  },
  "fast": {
    "provider": "ollama",
    "model": "qwen2.5:3b",
    "temperature": 0.3,
    "system_prompt": "You are Home Agent in fast mode. Be brief and action-oriented."
  }
}

Ollama integration:
- Implement a client for /api/chat or /api/generate.
- Support non-streaming response.
- Timeout safely.
- Return clean text.

Home Assistant integration:
- Implement a client using REST API.
- GET /api/states for summary.
- Optionally call services later.
- For MVP, implement safe read-only functions:
  - get entities
  - summarize lights on
  - summarize unavailable entities
  - summarize doors/windows if entity names imply contact/door/window
- Do not perform destructive actions yet unless explicitly allowed by config.

Agent routing:
- mode=status:
  Check Ollama and Home Assistant.
- mode=home_summary:
  Pull Home Assistant states and summarize them.
- mode=set_profile:
  Select a profile by name.
- mode=chat:
  Build a context prompt with:
  - user message
  - selected profile
  - optional Home Assistant snapshot
  - instructions to keep voice answer short

Voice constraints:
- Return short response.
- No markdown.
- No bullet lists unless very short.
- Avoid raw JSON in spoken reply.
- Prefer “I found...” style summaries.

Security:
- Require Authorization Bearer token if HOME_AGENT_GATEWAY_TOKEN is set.
- Never log HOME_ASSISTANT_TOKEN.
- Never return secrets.
- Add CORS only if needed.

Deliverables:
- FastAPI app.
- requirements.txt or pyproject.toml.
- .env.example.
- README.md with local run instructions.
- curl examples.
- clear file structure.

Do not over-engineer.
Build the cleanest MVP that can later expand into OpenClaw/Hermes.
```
