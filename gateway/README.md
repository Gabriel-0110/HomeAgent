# Home Agent Gateway

Local FastAPI service for the Alexa skill. It receives Lambda requests, checks local service health, manages model profiles, and provides the routing surface for Home Assistant and Ollama.

## Run Locally

From the repository root:

```bash
cd gateway
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8787 --reload
```

The gateway loads environment variables from either the repository root `.env` or `gateway/.env` when `python-dotenv` is installed.

## Environment

Use the root `.env.example` as the template.

```env
HOME_AGENT_GATEWAY_TOKEN=
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3.1:8b
HOME_ASSISTANT_URL=http://homeassistant.local:8123
HOME_ASSISTANT_TOKEN=
HOME_ASSISTANT_WEBHOOK_URL=
MAX_VOICE_REPLY_CHARS=1200
REQUEST_TIMEOUT_SECONDS=12
ENABLE_HOME_CONTROL=false
HOME_CONTROL_DRY_RUN=true
```

Keep `ENABLE_HOME_CONTROL=false` for the MVP. This gateway must not expose Home Assistant service-call control endpoints before the later device-control phase.

## Endpoints

### `GET /health`

Returns gateway health plus Ollama and Home Assistant status.

```bash
curl http://localhost:8787/health
```

Example response:

```json
{
  "ok": false,
  "service": "home-agent-gateway",
  "status": "degraded",
  "ollama": "error",
  "home_assistant": "disabled",
  "details": {
    "ollama": "Ollama is not reachable.",
    "home_assistant": "Home Assistant token is not configured."
  }
}
```

### `POST /api/alexa/message`

Receives Alexa Lambda messages.

```bash
curl -X POST http://localhost:8787/api/alexa/message \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer replace-me" \
  -d '{
    "source": "alexa",
    "skill": "home_agent",
    "intent": "AgentStatusIntent",
    "mode": "status",
    "message": "",
    "profile": null,
    "session_id": "local-test",
    "user_id": "local-user"
  }'
```

If `HOME_AGENT_GATEWAY_TOKEN` is empty, bearer-token verification is skipped for local development. Public deployments must set the token.

### `GET /api/profiles`

Lists available model profiles.

```bash
curl http://localhost:8787/api/profiles \
  -H "Authorization: Bearer replace-me"
```

### `POST /api/profiles/select`

Selects the active model profile.

```bash
curl -X POST http://localhost:8787/api/profiles/select \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer replace-me" \
  -d '{"profile": "fast"}'
```

## Notes

- Alexa-hosted Lambda cannot reach `localhost`; Phase 7 documents HTTPS tunnel options.
- Home Assistant access is read-only in the MVP.
- Ollama model listing and full chat handling are expanded in the Ollama integration phase.
