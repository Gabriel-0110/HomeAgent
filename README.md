# Home Agent

Home Agent is an Alexa Custom Skill and local AI gateway that gives Alexa a better natural voice layer for Home Assistant and local models through Ollama.

The goal is simple: Alexa handles polished speech input and output, while a local/private agent layer handles reasoning, model profile selection, and smart-home context.

## What Home Agent Does

Home Assistant voice control is powerful, but it can still feel limited and robotic. Home Agent keeps Alexa as the familiar voice interface and routes requests to a local gateway that can:

- answer general questions through a local Ollama model
- summarize Home Assistant state
- report gateway, Ollama, and Home Assistant health
- switch between local model profiles
- keep Alexa responses short and voice-safe
- preserve safe defaults, especially around smart-home control

The MVP is intentionally conservative. Home Assistant integration starts read-only. Device control must stay disabled unless a later allowlisted, reviewed control phase is explicitly enabled.

## Architecture

```text
Alexa Custom Skill
-> Alexa-hosted Python Lambda
-> Home Agent Gateway
-> Ollama local model
-> Home Assistant REST API / webhooks
```

The Alexa-hosted Lambda cannot call your laptop or local network directly. The gateway must be reachable from AWS over HTTPS through a tunnel or hosted endpoint.

## MVP Features

- Alexa Custom Skill named `Home Agent`
- Invocation name: `home agent`
- Alexa-hosted Python Lambda backend
- Free-form `TalkToAgentIntent`
- Local FastAPI gateway
- Ollama as the first model provider
- Model profiles from `gateway/config/model_profiles.json`
- Home Assistant read-only state summary
- Gateway health and status checks
- Local test fixtures for Alexa request events
- Voice-safe response sanitization
- Bearer-token support for public gateway access

## Future Platform Vision

Home Agent is the first milestone toward a broader private voice-agent platform:

- OpenClaw integration
- Hermes integration
- local and remote API model providers
- local and remote model profiles
- voice profiles
- tool registry
- smart-home automations
- agent memory
- mobile and web app configuration
- safer allowlisted control workflows

## Requirements

- Amazon Developer account
- Alexa-hosted Python custom skill
- Python 3.9 or newer
- Home Assistant with REST API access
- Home Assistant Long-Lived Access Token
- Ollama running locally or on a reachable host
- HTTPS tunnel or hosted gateway for Alexa Lambda access

Recommended tunnel options are documented in [docs/deployment.md](docs/deployment.md).

## Alexa Skill Setup

Create a custom Alexa Skill with:

- Skill name: `Home Agent`
- Invocation name: `home agent`
- Skill type: Custom
- Hosting: Alexa-hosted Python
- Template: Start from Scratch
- Primary locale: `en-US`

The invocation name must remain lowercase and must not include launch words such as `open`, `ask`, `start`, `launch`, or `run`.

## Interaction Model

The interaction model lives at:

```text
skill-package/interactionModels/custom/en-US.json
```

Implemented intents:

- `TalkToAgentIntent`
- `HomeSummaryIntent`
- `AgentStatusIntent`
- `SetModelProfileIntent`
- `RepeatLastResponseIntent`
- `AMAZON.HelpIntent`
- `AMAZON.CancelIntent`
- `AMAZON.StopIntent`
- `AMAZON.FallbackIntent`
- `AMAZON.NavigateHomeIntent`

Free-form speech uses:

```yaml
intent: TalkToAgentIntent
slot_name: userMessage
slot_type: AMAZON.SearchQuery
```

Model profile selection uses:

```yaml
intent: SetModelProfileIntent
slot_name: profileName
slot_type: AMAZON.SearchQuery
```

Example utterances:

```text
Alexa, open home agent
ask home agent what lights are on
ask home agent for a house summary
ask home agent check status
ask home agent switch to fast profile
```

## Gateway Setup

The local gateway is a FastAPI service in `gateway/`.

Create a local environment file from the template:

```bash
cp .env.example .env
```

Minimum gateway variables:

```env
HOME_AGENT_GATEWAY_TOKEN=
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3.1:8b
HOME_ASSISTANT_URL=http://homeassistant.local:8123
HOME_ASSISTANT_TOKEN=
MAX_VOICE_REPLY_CHARS=1200
REQUEST_TIMEOUT_SECONDS=12
ENABLE_HOME_CONTROL=false
HOME_CONTROL_DRY_RUN=true
```

Install and run:

```bash
cd gateway
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8787 --reload
```

Health check:

```bash
curl http://localhost:8787/health
```

Test an Alexa message locally:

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
    "session_id": "local-test",
    "user_id": "local-user"
  }'
```

If `HOME_AGENT_GATEWAY_TOKEN` is empty, auth is skipped for local development. Public deployments must set it.

## Ollama Setup

Install Ollama and pull at least one local model:

```bash
ollama pull llama3.1:8b
ollama pull qwen2.5:3b
```

The default model profiles are configured in:

```text
gateway/config/model_profiles.json
```

Current starter profiles:

- `default`: balanced local assistant profile
- `fast`: shorter responses using a smaller model

Switch profiles from Alexa:

```text
ask home agent switch to fast profile
```

Or through the gateway:

```bash
curl -X POST http://localhost:8787/api/profiles/select \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer replace-me" \
  -d '{"profile": "fast"}'
```

## Home Assistant Setup

Home Agent starts with read-only Home Assistant access.

Create a Long-Lived Access Token:

1. Open Home Assistant.
1. Select your user profile.
1. Scroll to Long-Lived Access Tokens.
1. Create a token named `home-agent`.
1. Copy it once and store it in your local `.env`.

Configure:

```env
HOME_ASSISTANT_URL=http://homeassistant.local:8123
HOME_ASSISTANT_TOKEN=<your-local-token>
```

The read-only summary includes:

- lights currently on
- switches or plugs currently on
- unavailable entities
- open doors, windows, and contact sensors
- unavailable cameras
- motion sensors when active
- climate state and current temperature

No unrestricted `POST /api/services/*` endpoint should be exposed as part of the MVP.

## Security Model

Home Agent assumes the gateway may eventually be reachable from the internet, so the security model is explicit:

- Public gateway access must use `HOME_AGENT_GATEWAY_TOKEN`.
- Lambda sends the token as `Authorization: Bearer <token>`.
- Home Assistant tokens must stay in local `.env` files only.
- Secrets must not be committed.
- Logs should not include Home Assistant tokens, bearer tokens, or user credentials.
- Home Assistant is read-only for the MVP.
- Device control, if enabled later, must be disabled by default, dry-run capable, allowlisted, and safety-reviewed.

Generate a local gateway token:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

Set the same value in:

- Alexa Developer Console: `HOME_AGENT_GATEWAY_TOKEN`
- Gateway `.env`: `HOME_AGENT_GATEWAY_TOKEN`

## Deployment

Alexa-hosted Lambda cannot call `localhost`, LAN IPs, or private Tailscale addresses on your machine. The gateway needs a public HTTPS URL.

Supported documentation paths:

- Cloudflare Tunnel, recommended MVP path
- Tailscale Funnel
- ngrok for development only
- VPS with Tailscale backhaul

Read the full guide:

```text
docs/deployment.md
```

## Local Testing

Install gateway dependencies before running gateway or pytest checks:

```bash
cd gateway
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd ..
```

Run Python syntax checks:

```bash
python3 -m compileall lambda gateway scripts
```

Validate Alexa event fixtures:

```bash
for f in tests/events/*.json; do python3 -m json.tool "$f" >/dev/null; done
```

Run a Lambda fixture locally:

```bash
python3 scripts/test_lambda_event.py tests/events/launch_request.json
python3 scripts/test_lambda_event.py tests/events/talk_to_agent.json
```

The Lambda local runner does not require Alexa credentials. Gateway-backed intents return a safe gateway-not-configured response unless `HOME_AGENT_GATEWAY_URL` is set.

Start the gateway locally:

```bash
cd gateway
source .venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8787 --reload
```

In another shell, test the gateway:

```bash
python3 scripts/test_gateway.py
```

If `HOME_AGENT_GATEWAY_TOKEN` is configured for the gateway, pass the same token to the test script:

```bash
HOME_AGENT_GATEWAY_TOKEN=replace-me python3 scripts/test_gateway.py
```

Run the Home Assistant client helper without committing credentials:

```bash
HOME_ASSISTANT_URL=http://homeassistant.local:8123 \
HOME_ASSISTANT_TOKEN=replace-with-local-token \
python3 scripts/test_ha_client.py
```

Run pytest checks if pytest is installed:

```bash
python3 -m pytest
```

The tests use local fixtures and mocked Home Assistant data where practical. They do not require Alexa credentials or real Home Assistant credentials.

## Troubleshooting

### Alexa says there was a problem

- Confirm the Lambda deployed successfully.
- Confirm `HOME_AGENT_GATEWAY_URL` is set in the Alexa Developer Console.
- Confirm the public gateway URL is HTTPS.
- Confirm the gateway responds to `/health`.
- Check the Lambda timeout. Alexa-hosted Lambda has a tight response window.

### Gateway returns 401 or 403

- Confirm `HOME_AGENT_GATEWAY_TOKEN` matches on both Lambda and gateway.
- Rotate the token if it may have been exposed.
- Restart the gateway after changing `.env`.

### Home Assistant is not connected

- Confirm `HOME_ASSISTANT_URL` is reachable from the gateway host.
- Confirm `HOME_ASSISTANT_TOKEN` is set.
- Confirm the token has not expired or been deleted.
- Start with `scripts/test_ha_client.py` before testing through Alexa.

### Ollama is not reachable

- Confirm Ollama is running.
- Confirm `OLLAMA_BASE_URL` points to the right host and port.
- Run `curl http://localhost:11434/api/tags` from the gateway host.
- Use the `fast` profile if responses are too slow for Alexa.

### Alexa cannot reach the local gateway

- Re-read `docs/deployment.md`.
- Confirm the tunnel is running.
- Confirm the public URL does not require browser-only authentication.
- Confirm the public URL forwards to `localhost:8787`.

## Roadmap

1. Finish certification and privacy readiness review.
1. Improve local simulation and automated tests.
1. Add clearer setup diagnostics in the gateway.
1. Add richer Home Assistant summaries and entity grouping.
1. Expand model profile management.
1. Add OpenClaw and Hermes adapters.
1. Add API provider routing.
1. Add a tool registry and agent memory.
1. Add mobile or web configuration UI.
1. Add safety-reviewed, allowlisted smart-home automation workflows.
