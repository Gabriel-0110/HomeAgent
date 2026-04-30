# Deployment Guide

How to connect the Alexa-hosted Lambda to the local Home Agent Gateway.

## 1. Run the Gateway Locally

Before setting up a tunnel the gateway must be running on your machine.

### Install and start

```bash
cd gateway
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8787 --reload
```

### Configure the environment

Copy the template and fill in your values:

```bash
cp .env.example .env
```

Minimum required variables:

```env
HOME_AGENT_GATEWAY_TOKEN=<strong-random-token>   # must match Lambda env var
HOME_ASSISTANT_URL=http://homeassistant.local:8123
HOME_ASSISTANT_TOKEN=<your-ha-long-lived-token>
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3.1:8b
```

Verify the gateway is up:

```bash
curl http://localhost:8787/health
```

You should see `"ok": true` or `"ok": false` with a JSON body. A response at all means the gateway is running.

---

## The Problem

Alexa-hosted Lambda runs in AWS. It cannot call `localhost`, a LAN IP, or any private address on your machine. The Home Agent Gateway must be reachable over the public internet via HTTPS for the Lambda to forward requests to it.

```
Alexa cloud  ──HTTPS──>  public URL  ──tunnel──>  localhost:8787 (gateway)
```

## Recommended MVP: Cloudflare Tunnel

Cloudflare Tunnel creates a secure outbound connection from your machine to Cloudflare's edge, giving you a public HTTPS URL with no port forwarding or firewall changes.

### Prerequisites

- A free Cloudflare account
- A domain managed by Cloudflare (free tier works)
- `cloudflared` installed: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/

### Setup

1. Authenticate cloudflared:

```bash
cloudflared tunnel login
```

2. Create a tunnel:

```bash
cloudflared tunnel create home-agent
```

3. Add a DNS route (replace `yourdomain.com`):

```bash
cloudflared tunnel route dns home-agent home-agent.yourdomain.com
```

4. Create a config file at `~/.cloudflared/config.yml`:

```yaml
tunnel: home-agent
credentials-file: ~/.cloudflared/<TUNNEL_ID>.json

ingress:
  - hostname: home-agent.yourdomain.com
    service: http://localhost:8787
  - service: http_status:404
```

5. Start the tunnel:

```bash
cloudflared tunnel run home-agent
```

6. Verify:

```bash
curl https://home-agent.yourdomain.com/health
```

### Set the Lambda environment variable

In the Alexa Developer Console, go to the **Code** tab and set:

```
HOME_AGENT_GATEWAY_URL=https://home-agent.yourdomain.com
HOME_AGENT_GATEWAY_TOKEN=<generate-a-strong-random-token>
```

Set the same token in your gateway `.env`:

```
HOME_AGENT_GATEWAY_TOKEN=<same-token>
```

## Alternative: Tailscale Funnel

Tailscale Funnel exposes a local port over HTTPS via Tailscale's network. No custom domain required.

### Setup

1. Install Tailscale and log in
2. Enable Funnel in Tailscale admin (requires MagicDNS)
3. Expose the gateway:

```bash
tailscale funnel 8787
```

4. Tailscale provides a URL like:

```
https://your-machine.tail12345.ts.net/
```

5. Set the Lambda environment variable:

```
HOME_AGENT_GATEWAY_URL=https://your-machine.tail12345.ts.net
```

### Limitations

- Funnel must be enabled in the Tailscale admin console
- URL changes if you rename the machine
- Free tier may have bandwidth limits

## Alternative: ngrok (Development Only)

ngrok is quick for testing but not suitable for production. URLs change on each restart unless you have a paid plan.

### Setup

1. Install ngrok: https://ngrok.com/download
2. Start the tunnel:

```bash
ngrok http 8787
```

3. Copy the `https://xxxx.ngrok-free.app` URL from the terminal
4. Set the Lambda environment variable:

```
HOME_AGENT_GATEWAY_URL=https://xxxx.ngrok-free.app
```

### Limitations

- Free URLs change on every restart
- Free tier adds an interstitial page for browser requests (doesn't affect API calls)
- Not recommended for anything beyond quick testing

## Alternative: VPS with Tailscale Backhaul

For a more permanent setup without exposing your home network:

1. Run the gateway on a small VPS (e.g., $5/mo Hetzner, DigitalOcean, Linode)
2. Install Tailscale on both the VPS and your home machine
3. The gateway on the VPS calls Home Assistant and Ollama over the Tailscale network
4. Point `HOME_ASSISTANT_URL` to the Tailscale IP of your Home Assistant machine
5. Point `OLLAMA_BASE_URL` to the Tailscale IP of your Ollama host
6. Use a real domain or the VPS IP with a reverse proxy (caddy/nginx) for HTTPS

This option gives you a stable public endpoint and keeps home services on a private Tailscale mesh.

## Security Requirements

### Bearer token is mandatory for public deployments

When the gateway is reachable from the internet, `HOME_AGENT_GATEWAY_TOKEN` **must** be set. Without it, anyone who discovers the URL can send requests to your gateway.

The Lambda sends this token in the `Authorization: Bearer <token>` header. The gateway validates it on every request.

### Generating a token

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

Set the same value in both places:
- Alexa Developer Console: `HOME_AGENT_GATEWAY_TOKEN`
- Gateway `.env`: `HOME_AGENT_GATEWAY_TOKEN`

### Rotating the token

1. Generate a new token
2. Update the gateway `.env` and restart
3. Update the Alexa Developer Console environment variable and deploy
4. Both sides must match or Lambda will get 403 errors

### What NOT to expose

- Do not expose `HOME_ASSISTANT_TOKEN` in any public URL, log, or error message
- Do not expose the gateway without a bearer token
- Do not create unrestricted Home Assistant service-call endpoints
- Home control is disabled by default (`ENABLE_HOME_CONTROL=false`)

## Setting Lambda Environment Variables

In the Alexa Developer Console:

1. Go to your skill > **Code** tab
2. Scroll down to **Environment Variables** (below the code editor)
3. Add:

| Key | Value |
|---|---|
| `HOME_AGENT_GATEWAY_URL` | `https://home-agent.yourdomain.com` |
| `HOME_AGENT_GATEWAY_TOKEN` | `<your-token>` |
| `REQUEST_TIMEOUT_SECONDS` | `8` (default) |
| `MAX_SPEECH_CHARS` | `1200` (default) |

4. Click **Deploy** to apply

## Testing the Connection

After setting up the tunnel and environment variables:

### Test gateway health

```bash
curl https://home-agent.yourdomain.com/health
```

### Test with bearer token

```bash
curl -X POST https://home-agent.yourdomain.com/api/alexa/message \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-token>" \
  -d '{
    "source": "alexa",
    "skill": "home_agent",
    "intent": "AgentStatusIntent",
    "mode": "status",
    "message": "",
    "session_id": "test",
    "user_id": "test"
  }'
```

### Test from Alexa

Say: "Alexa, open home agent" — you should hear "Home Agent is online. What should I check?"

Then: "Check the status" — you should hear Ollama and Home Assistant connection status.

## Troubleshooting

### Lambda times out (Alexa says "there was a problem")

- The Alexa-hosted Lambda has an 8-second hard timeout
- Check your tunnel latency: `curl -w '%{time_total}' https://home-agent.yourdomain.com/health`
- Use a small/fast Ollama model (e.g., `qwen2.5:3b` fast profile)
- If the round-trip exceeds 6 seconds, consider moving the gateway to a VPS closer to AWS

### SSL/certificate errors

- Cloudflare Tunnel and Tailscale Funnel handle TLS automatically
- ngrok handles TLS automatically
- If self-hosting, use Caddy (auto-HTTPS) or certbot with nginx
- The Lambda uses HTTPS only; HTTP will fail

### Home Assistant unreachable from gateway

- Verify `HOME_ASSISTANT_URL` points to a reachable address from the gateway host
- Verify `HOME_ASSISTANT_TOKEN` is a valid long-lived access token
- Test: `curl -H "Authorization: Bearer <token>" http://homeassistant.local:8123/api/`
- If the gateway is on a VPS, Home Assistant must be reachable via Tailscale or public URL

### Ollama unreachable

- Verify Ollama is running: `curl http://localhost:11434/api/tags`
- Verify `OLLAMA_BASE_URL` is correct in the gateway `.env`
- If the gateway is on a VPS, Ollama must be reachable via Tailscale IP

### Model not installed

- The gateway returns "Model 'X' is not installed in Ollama"
- Fix: `ollama pull llama3.1:8b` (or whatever model the profile uses)

### Alexa says a generic error

- Check CloudWatch logs in the Alexa Developer Console (Test tab > Device Log)
- Check gateway logs for the incoming request
- Common cause: `HOME_AGENT_GATEWAY_URL` not set or wrong

### "CORS error" confusion

- CORS does not apply here. Lambda-to-gateway is a server-to-server HTTPS call, not a browser request
- If you see CORS errors, you're testing from a browser, not from Lambda

### "localhost not reachable"

- This means the Lambda is trying to call `localhost` or a private IP
- Alexa-hosted Lambda runs in AWS — it cannot reach your home network
- Set `HOME_AGENT_GATEWAY_URL` to your public tunnel URL, not `http://localhost:8787`
