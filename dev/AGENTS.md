# AGENTS.md — Home Agent Development Hub

## Project Identity

Project name: **Home Agent**

Home Agent is an Alexa Custom Skill and local AI gateway that turns Alexa into a natural voice interface for Home Assistant and local AI models.

The MVP connects:

```text
Alexa Custom Skill
→ Alexa-hosted Python backend
→ Home Agent Gateway
→ Ollama local model
→ Home Assistant REST API / webhooks
```

This project is the first milestone toward a larger voice-agent platform with OpenClaw, Hermes, model profiles, provider routing, smart-home tools, voice profiles, and private/local-first automation.

---

## Core Product Vision

Home Assistant’s current voice modality is useful but limited and robotic for many users. Home Agent improves the voice experience by using Alexa as the polished speech interface while routing user requests to an AI agent layer.

The long-term vision:

1. User installs the Alexa Skill.
2. User configures a local model provider, starting with Ollama.
3. User chooses/downloads a model.
4. User saves model/profile preferences.
5. User connects Home Agent to Home Assistant.
6. Alexa becomes the voice layer.
7. The agent becomes the reasoning layer.
8. Home Assistant becomes the smart-home action/status layer.
9. Future versions add OpenClaw, Hermes, API providers, model profiles, tool routing, memory, and a full app/platform.

---

## Current MVP Scope

The MVP should support:

- Alexa Custom Skill named `Home Agent`
- Invocation name: `home agent`
- Alexa-hosted Python backend
- Free-form user speech through `TalkToAgentIntent`
- Local Home Agent Gateway service
- Ollama as the first model provider
- Home Assistant read-only status integration
- Short Alexa-safe spoken responses
- Session support for follow-up prompts
- Basic model/profile selection stubs
- Health/status checks

Device control is **Phase 2**, not MVP.

---

## Non-Negotiable Safety Rules

### 1. Read-only first

The MVP must not freely control devices.

Allowed in MVP:

- Read Home Assistant states
- Summarize lights, switches, sensors, cameras, and climate entities
- Check Ollama status
- Check gateway status
- Select model profiles
- Answer general questions through the local model

Not allowed in MVP unless explicitly implementing Phase 2:

- Turning devices on/off
- Unlocking doors
- Opening garage doors
- Disabling alarms
- Exposing camera streams
- Running arbitrary Home Assistant service calls
- Executing shell commands from user speech

### 2. No dangerous broad automation

Do not create unrestricted endpoints like:

```text
POST /api/homeassistant/call_service
```

unless protected by:

- explicit allowlist
- disabled-by-default config
- dry-run mode
- confirmation strategy
- safe domain restrictions

### 3. Secrets must never be committed

Never commit:

- Home Assistant long-lived access tokens
- Alexa credentials
- Amazon developer tokens
- Ollama private network addresses if sensitive
- Cloudflare tunnel tokens
- API provider keys
- bearer tokens

Use `.env.example` only.

---

## Development Style

Preferred language: **Python**.

Use simple, maintainable architecture. Do not over-engineer.

Prioritize:

1. Working MVP
2. Clear boundaries
3. Safe defaults
4. Good logging
5. Local testing
6. Expandability

Avoid:

- huge rewrites
- unnecessary frameworks
- hidden magic
- fake credentials
- committing generated clutter
- building all future platform features before the MVP works

---

## Agent Working Rules

Every coding agent must follow this workflow:

1. Read `AGENTS.md` first.
2. Inspect the existing project structure before changing files.
3. Summarize the intended change.
4. Make the smallest safe file changes.
5. Run available tests or syntax checks.
6. Stop after the requested phase.
7. Report:
   - files changed
   - what changed
   - tests/checks run
   - known issues
   - next recommended step

Do not implement multiple phases unless explicitly instructed.

---

## Model Routing Guidance

Use stronger models for architecture, safety, and integration review.

| Work Type | Recommended Model |
|---|---|
| Architecture planning | GPT-5.5 |
| Alexa Lambda backend | GPT-5.5 |
| Gateway service architecture | GPT-5.5 |
| Safety/device-control design | GPT-5.5 |
| Certification/privacy review | GPT-5.5 |
| Interaction model JSON | GPT-5.4 |
| Home Assistant read-only API integration | GPT-5.4 |
| Ollama API integration | GPT-5.4 |
| Tests and local simulation | GPT-5.4 |
| README/docs cleanup | GPT-5.4-mini |

---

## Controlled Phase Plan

### Phase 0 — Project inspection

Goal:

- Understand current Alexa Skill project structure.
- Identify Lambda entry point.
- Identify skill package files.
- Identify interaction model.
- Identify deployment files.
- Produce plan only.

No code changes.

---

### Phase 1 — Alexa interaction model

Goal:

- Configure invocation name: `home agent`
- Add core intents:
  - `TalkToAgentIntent`
  - `HomeSummaryIntent`
  - `AgentStatusIntent`
  - `SetModelProfileIntent`
  - `RepeatLastResponseIntent`
  - `AMAZON.HelpIntent`
  - `AMAZON.CancelIntent`
  - `AMAZON.StopIntent`
  - `AMAZON.FallbackIntent` if supported

Important:

- Use `AMAZON.SearchQuery` for free-form speech where appropriate.
- Keep invocation name lowercase.
- Do not include launch words like `open`, `ask`, `start`, `launch`, `run`.
- Do not include `app` or `skill` in invocation name.

---

### Phase 2 — Alexa-hosted Python Lambda

Goal:

Implement Alexa backend handlers:

- `LaunchRequest`
- `TalkToAgentIntent`
- `HomeSummaryIntent`
- `AgentStatusIntent`
- `SetModelProfileIntent`
- `RepeatLastResponseIntent`
- `HelpIntent`
- `CancelIntent`
- `StopIntent`
- `FallbackIntent`
- `SessionEndedRequest`

Lambda should call:

```text
POST {HOME_AGENT_GATEWAY_URL}/api/alexa/message
```

Expected request:

```json
{
  "source": "alexa",
  "skill": "home_agent",
  "intent": "TalkToAgentIntent",
  "mode": "chat",
  "message": "what lights are on",
  "profile": null,
  "session_id": "alexa-session-id",
  "user_id": "amazon-user-id"
}
```

Expected response:

```json
{
  "reply": "Short voice-safe response.",
  "card_text": "Optional longer response.",
  "should_end_session": false
}
```

Voice response rules:

- Keep spoken response short.
- Strip markdown.
- No raw JSON.
- No URLs unless necessary.
- No code fences.
- No secrets.
- Graceful error messages only.

---

### Phase 3 — Home Agent Gateway

Goal:

Create a local Python gateway service.

Preferred framework:

```text
FastAPI
```

Required endpoints:

```text
GET /health
POST /api/alexa/message
GET /api/profiles
POST /api/profiles/select
```

The gateway routes requests to:

- Ollama
- Home Assistant
- profile manager
- future OpenClaw/Hermes adapters

---

### Phase 4 — Home Assistant read-only integration

Goal:

Implement safe Home Assistant state reading.

Required functions:

- health check
- get all states
- summarize lights on
- summarize unavailable entities
- summarize open doors/windows/contact sensors
- summarize cameras unavailable
- summarize climate state if available

Do not control devices in this phase.

---

### Phase 5 — Ollama integration

Goal:

Implement local model support through Ollama.

Required functions:

- check Ollama health
- list installed models
- chat/generate with selected profile
- support model profiles from config
- return short voice-friendly text

Default provider:

```text
ollama
```

Default local URL:

```text
http://localhost:11434
```

---

### Phase 6 — Local testing

Goal:

Allow testing without constantly using Alexa Developer Console.

Add:

```text
tests/events/launch_request.json
tests/events/talk_to_agent.json
tests/events/home_summary.json
tests/events/agent_status.json
tests/events/set_profile.json
tests/events/repeat_last_response.json
tests/events/stop_request.json
scripts/test_lambda_event.py
scripts/test_gateway.py
```

---

### Phase 7 — Deployment/tunnel docs

Goal:

Document how Alexa-hosted Lambda reaches the local gateway.

Important fact:

Alexa-hosted Lambda cannot call `localhost` on the user’s computer.

Gateway must be reachable through HTTPS.

Recommended MVP options:

1. Cloudflare Tunnel
2. Tailscale Funnel
3. ngrok for development only
4. VPS with Tailscale backhaul
5. AWS production deployment later

Public gateway must require bearer token.

---

### Phase 8 — Certification/privacy readiness

Goal:

Review Alexa certification risks and privacy issues.

Check:

- invocation name
- valid interaction model
- graceful Lambda errors
- privacy disclosures
- data flow clarity
- no secrets in logs
- short responses
- safe smart-home behavior

---

### Phase 9 — Device control, later

Device control is not MVP.

When implemented, it must be:

- disabled by default
- allowlisted
- dry-run capable
- limited to safe domains first
- protected from arbitrary service calls

Initial safe domains:

```text
light
switch
scene
script
```

Blocked high-risk actions:

```text
lock.unlock
cover.open_cover for garage-like targets
alarm_control_panel.alarm_disarm
camera stream exposure
arbitrary shell commands
```

---

## Suggested Repository Structure

Target structure may look like:

```text
home-agent/
├── AGENTS.md
├── README.md
├── .gitignore
├── .env.example
├── ask-resources.json
├── skill-package/
│   └── interactionModels/
│       └── custom/
│           └── en-US.json
├── lambda/
│   └── lambda_function.py
├── gateway/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── auth.py
│   │   ├── profiles.py
│   │   ├── voice.py
│   │   ├── clients/
│   │   │   ├── ollama_client.py
│   │   │   └── home_assistant_client.py
│   │   └── routes/
│   │       ├── health.py
│   │       ├── alexa.py
│   │       └── profiles.py
│   ├── config/
│   │   └── model_profiles.json
│   ├── requirements.txt
│   └── README.md
├── tests/
│   └── events/
└── scripts/
    ├── test_lambda_event.py
    └── test_gateway.py
```

Agents may adapt to the actual project structure after inspection.

---

## Environment Variables

Alexa Lambda:

```text
HOME_AGENT_GATEWAY_URL=
HOME_AGENT_GATEWAY_TOKEN=
REQUEST_TIMEOUT_SECONDS=8
MAX_SPEECH_CHARS=1200
```

Gateway:

```text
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

---

## Default Model Profiles

Create or maintain:

```text
gateway/config/model_profiles.json
```

Suggested starter content:

```json
{
  "default": {
    "provider": "ollama",
    "model": "llama3.1:8b",
    "temperature": 0.4,
    "system_prompt": "You are Home Agent, a concise voice assistant for Home Assistant. Answer naturally for Alexa speech. Keep responses short, direct, and useful."
  },
  "fast": {
    "provider": "ollama",
    "model": "qwen2.5:3b",
    "temperature": 0.3,
    "system_prompt": "You are Home Agent in fast mode. Be brief, practical, and action-oriented."
  }
}
```

Do not assume these models are installed. Check Ollama first.

---

## Alexa Voice UX Rules

Good spoken response:

```text
The house looks normal. Three lights are on: bedroom vanity, office floor lamp, and hallway. The entrance door is closed.
```

Bad spoken response:

```text
Here is the JSON response: open bracket quote entities quote colon...
```

Good failure response:

```text
I could not reach Home Assistant right now.
```

Bad failure response:

```text
ConnectionError traceback line 87 requests exceptions max retries exceeded...
```

---

## Common Commands

Install gateway dependencies:

```bash
cd gateway
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run gateway:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8787 --reload
```

Health check:

```bash
curl http://localhost:8787/health
```

Test Alexa message:

```bash
curl -X POST http://localhost:8787/api/alexa/message \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer replace-me" \
  -d '{
    "source": "alexa",
    "skill": "home_agent",
    "intent": "TalkToAgentIntent",
    "mode": "chat",
    "message": "summarize the house",
    "session_id": "local-test",
    "user_id": "local-user"
  }'
```

---

## Commit / Change Discipline

Agents should prefer small commits or clearly separated change sets.

Recommended commit style:

```text
phase1: add alexa interaction model
phase2: implement lambda gateway client
phase3: add home agent gateway skeleton
phase4: add home assistant read-only summary
phase5: add ollama profile integration
phase6: add local tests
docs: add deployment guide
security: add certification and privacy review
```

---

## Definition of Done for MVP

MVP is complete when:

1. Alexa skill builds successfully.
2. Invocation name is `home agent`.
3. Launch request works.
4. Free-form speech reaches Lambda.
5. Lambda calls the gateway.
6. Gateway health endpoint works.
7. Gateway can check Ollama.
8. Gateway can check Home Assistant.
9. Alexa can speak a short Home Assistant summary.
10. Alexa can ask the local model a question.
11. Secrets are not committed.
12. README explains setup.
13. Local test scripts work.
14. Device control remains disabled or safely allowlisted.

---

## What Not To Do

Do not:

- Build the entire future platform at once.
- Add cloud LLM providers before Ollama MVP works.
- Add arbitrary Home Assistant service calls.
- Add payment/subscription code.
- Add user accounts.
- Add mobile app code.
- Add OpenClaw/Hermes deep integration before the basic Alexa → Gateway → Ollama/Home Assistant path works.
- Store spoken user data by default.
- Commit `.env`.
- Return long markdown responses to Alexa.

---

## Current Development Priority

The current priority is:

```text
Alexa → Python Lambda → Home Agent Gateway → Home Assistant read-only summary + Ollama answer
```

Everything else is secondary.

---

## Kickoff Prompt for Any Coding Agent

Use this when starting a new Codex, Claude Code, Copilot, or other coding-agent session:

```text
Read AGENTS.md first and follow it as the source of truth. Do not implement multiple phases at once. Start with Phase 0 only: inspect the project, identify the current structure, and produce an implementation plan without changing files.
```

## Next-Phase Prompt Template

Use this after a phase is complete:

```text
Read AGENTS.md first. Proceed only with Phase [NUMBER]: [PHASE NAME]. Make the smallest safe changes, then stop and summarize files changed, tests/checks run, known issues, and the next recommended step.
```
