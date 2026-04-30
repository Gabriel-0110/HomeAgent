# Prompt 9 — Build README/Product Documentation

**Recommended model:** GPT-5.4-mini  
**Purpose:** Documentation cleanup.

```text
Create a comprehensive README.md for this project.

Project name:
Home Agent

Short description:
Home Agent is an Alexa Custom Skill and local AI gateway that gives Alexa a better natural voice layer for Home Assistant and local models through Ollama.

Explain the problem:
Home Assistant voice is powerful but still limited and robotic for many users. Home Agent makes Alexa the voice interface, while a local/private AI agent handles reasoning, model selection, and smart-home context.

Explain the architecture:
Alexa Skill
→ Alexa-hosted Python Lambda
→ Home Agent Gateway
→ Ollama local model
→ Home Assistant REST API/webhooks

Sections:
1. What Home Agent does.
2. MVP features.
3. Future platform vision:
   - OpenClaw
   - Hermes
   - API providers
   - local/remote model profiles
   - voice profiles
   - tool registry
   - smart-home automations
   - agent memory
   - mobile/web app
4. Requirements:
   - Amazon Developer account
   - Alexa-hosted Python skill
   - Python
   - Ollama
   - Home Assistant
   - HTTPS tunnel or hosted gateway
5. Alexa Skill setup:
   - Skill name: Home Agent
   - Invocation name: home agent
   - Custom model
   - Alexa-hosted Python
   - Start from scratch
6. Interaction model:
   - intents
   - slots
   - sample utterances
7. Gateway setup:
   - .env
   - install dependencies
   - run locally
   - health check
8. Ollama setup:
   - install
   - pull model
   - choose profile
9. Home Assistant setup:
   - create long-lived access token
   - configure URL
   - start read-only
10. Security model:
   - bearer token
   - no secrets in logs
   - read-only first
   - allowlisted control later
11. Testing:
   - Alexa console
   - curl
   - logs
12. Troubleshooting.
13. Roadmap.

Tone:
Clear, technical, founder/product quality. This is not just a hobby script; it is the first milestone of a potentially serious voice-agent platform.

Do not include fake credentials.
Use placeholders.
```
