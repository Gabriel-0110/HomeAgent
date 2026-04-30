# Prompt 8 — Build Deployment/Tunnel Strategy

**Recommended model:** GPT-5.4  
**Purpose:** Deployment docs and secure connectivity plan.

```text
Create deployment guidance and supporting config for connecting the Alexa-hosted Python Skill to the local Home Agent Gateway.

Problem:
Alexa-hosted Lambda runs in Amazon infrastructure and cannot directly call localhost on the user’s Mac/Home Assistant machine. The gateway must be reachable over HTTPS.

MVP options:
1. Cloudflare Tunnel
2. Tailscale Funnel if available
3. ngrok for development only
4. Deploy gateway to a small VPS and connect back to home over Tailscale
5. AWS Lambda/API Gateway production deployment later

Your task:
Add a docs/deployment.md file explaining the recommended setup.

Recommended MVP:
Cloudflare Tunnel to expose:
https://home-agent.<domain>/api/alexa/message
to local:
http://localhost:<gateway_port>/api/alexa/message

Docs should include:
- local gateway run command
- Cloudflare Tunnel command/config example
- required environment variables
- how to set HOME_AGENT_GATEWAY_URL in Alexa-hosted skill
- how to rotate HOME_AGENT_GATEWAY_TOKEN
- how to test /health
- how to test /api/alexa/message
- troubleshooting:
  - Lambda timeout
  - SSL/cert errors
  - Home Assistant unreachable
  - Ollama unreachable
  - model not installed
  - Alexa says generic error
  - CORS misunderstanding
  - localhost not reachable from Lambda

Security:
- Public gateway must require bearer token.
- Do not expose Home Assistant token.
- Do not expose unrestricted Home Assistant service calls.
- Recommend read-only first.

Also add .env.example values for gateway and Alexa Lambda.
```
