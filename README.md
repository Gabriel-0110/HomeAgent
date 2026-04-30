# Home Agent

Alexa Custom Skill plus a local Home Agent Gateway for Home Assistant status and local Ollama responses.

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

The Lambda local runner does not require Alexa credentials. Gateway-backed intents return a safe "gateway not configured" response unless `HOME_AGENT_GATEWAY_URL` is set.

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

## Deployment

Alexa-hosted Lambda cannot call `localhost`. The gateway must be reachable over HTTPS via a tunnel or public server.

See **[docs/deployment.md](docs/deployment.md)** for full setup instructions covering:

- Cloudflare Tunnel (recommended MVP)
- Tailscale Funnel
- ngrok (dev only)
- VPS with Tailscale backhaul
- Security requirements (bearer token, token rotation)
- Setting Lambda environment variables
- Testing the connection
- Troubleshooting
