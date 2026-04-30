# SKILLS.md — Home Agent Development Skills

## Purpose

This file defines reusable development skills for coding agents working on Home Agent.

Agents should read this file when a task touches one of these areas:

- Alexa Skill interaction model
- Alexa-hosted Python Lambda
- Home Agent Gateway
- Home Assistant integration
- Ollama/local model integration
- testing and review
- deployment/tunnel docs
- safety/security

A skill is a repeatable workflow. It tells the agent how to work, what to check, and what mistakes to avoid.

---

## Skill 1 — Alexa Skill Interaction Model Editing

### Use when

- Editing `skill-package/interactionModels/`
- Adding intents
- Changing invocation name
- Changing sample utterances
- Fixing Alexa model build errors

### Rules

- Invocation name must be exactly:

```text
home agent
```

- Do not use:
  - `HomeAgent`
  - `homeagent`
  - `open home agent`
  - `ask home agent`
  - `home agent app`
  - `home agent skill`

- Do not include launch words in the invocation name:
  - open
  - ask
  - start
  - launch
  - run
  - tell
  - talk to

### Required intents

```text
TalkToAgentIntent
HomeSummaryIntent
AgentStatusIntent
SetModelProfileIntent
RepeatLastResponseIntent
AMAZON.HelpIntent
AMAZON.CancelIntent
AMAZON.StopIntent
AMAZON.FallbackIntent, if supported
```

### Free-form slot

```yaml
intent: TalkToAgentIntent
slot_name: userMessage
slot_type: AMAZON.SearchQuery
```

### Required checks

```bash
python -m json.tool skill-package/interactionModels/custom/en-US.json >/dev/null
git diff --check
git status --short
```

### Common mistakes

- Using `HomeAgent` as invocation name
- Including “open” in the invocation name
- Forgetting built-in intents
- Adding sample utterances that conflict with built-in launch phrases
- Editing Lambda/gateway files during interaction-model phase

---

## Skill 2 — Alexa-hosted Python Lambda Gateway Client

### Use when

- Editing `lambda/`
- Handling Alexa requests
- Forwarding requests to Home Agent Gateway
- Returning Alexa response JSON

### Rules

- Use Python.
- Prefer standard library HTTP client unless dependencies are already configured.
- Do not expose tracebacks in Alexa speech.
- Keep voice responses short.
- Store last response in session attributes for repeat support.

### Required handlers

```text
LaunchRequest
TalkToAgentIntent
HomeSummaryIntent
AgentStatusIntent
SetModelProfileIntent
RepeatLastResponseIntent
AMAZON.HelpIntent
AMAZON.CancelIntent
AMAZON.StopIntent
AMAZON.FallbackIntent
SessionEndedRequest
```

### Gateway request schema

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

### Gateway response schema

```json
{
  "reply": "Short voice-safe response.",
  "card_text": "Optional longer response.",
  "should_end_session": false
}
```

### Required checks

```bash
python -m compileall lambda
python -m py_compile lambda/lambda_function.py
git diff --check
git status --short
```

### Common mistakes

- Returning invalid Alexa response JSON
- Not handling missing slots
- Ending the session too early
- Speaking raw JSON or markdown
- Letting network exceptions crash the skill
- Logging tokens

---

## Skill 3 — Home Agent Gateway FastAPI Development

### Use when

- Editing `gateway/`
- Adding routes
- Adding config
- Adding auth
- Adding profile management
- Routing Alexa requests

### Required endpoints

```text
GET /health
POST /api/alexa/message
GET /api/profiles
POST /api/profiles/select
```

### Rules

- Public gateway must require bearer token when configured.
- Never log secrets.
- Keep schemas stable between Lambda and Gateway.
- Home Assistant control must remain disabled until Phase 9.
- Voice replies must be short and clean.

### Required checks

```bash
python -m compileall gateway
git diff --check
git status --short
```

### Common mistakes

- Creating unrestricted Home Assistant service-call endpoints
- Hardcoding tokens
- Hardcoding model names everywhere
- Returning long model output directly to Alexa
- Mixing provider logic directly into route handlers

---

## Skill 4 — Home Assistant Read-only Summary

### Use when

- Reading Home Assistant state
- Summarizing devices
- Building smart-home context for the model

### MVP rule

Read-only only.

Allowed:

```text
GET /api/
GET /api/states
```

Not allowed before Phase 9:

```text
POST /api/services/*
unlock locks
open covers/garage doors
disarm alarms
expose camera streams
run shell commands
```

### Summary should include

```text
lights currently on
switches/plugs currently on
unavailable entities
open doors/windows/contact sensors
unavailable cameras
climate states
recent motion if available
```

### Required checks

```bash
python -m compileall gateway
pytest || true
git diff --check
git status --short
```

### Common mistakes

- Treating all binary sensors as doors
- Speaking huge entity lists
- Returning raw Home Assistant JSON to Alexa
- Accidentally adding service-call capability
- Failing when Home Assistant token is missing

---

## Skill 5 — Ollama Local Model Integration

### Use when

- Adding local model support
- Calling Ollama
- Listing models
- Managing profiles

### Expected base URL

```text
http://localhost:11434
```

### Required Ollama operations

```text
GET /api/tags
POST /api/chat with stream=false
POST /api/generate as fallback, if needed
```

### Rules

- Fail gracefully if Ollama is unreachable.
- Fail gracefully if the selected model is not installed.
- Use model profiles.
- Do not return markdown-heavy responses to Alexa.
- Keep spoken answers short.

### Required checks

```bash
python -m compileall gateway
python -m json.tool gateway/config/model_profiles.json >/dev/null
git diff --check
git status --short
```

### Common mistakes

- Streaming responses to Lambda without handling them
- Assuming the model is installed
- Not setting timeouts
- Letting model output control devices directly
- Returning code blocks to Alexa

---

## Skill 6 — Safe Device Control Design

### Use when

Only Phase 9 or later.

### Hard rule

Device control is not part of MVP.

### Required controls

```text
ENABLE_HOME_CONTROL=false by default
HOME_CONTROL_DRY_RUN=true available
allowlist required
dangerous domains blocked
ambiguous target means no execution
LLM cannot directly execute service calls
```

### Allowed first domains

```text
light
switch
scene
script
```

### Blocked examples

```text
lock.unlock
alarm_control_panel.alarm_disarm
cover.open_cover for garage-like targets
camera stream exposure
arbitrary service calls
shell commands
```

### Required review

Before enabling real control:

```text
Claude Opus 4.7 or GPT-5.5 safety review required
```

### Required checks

```bash
python -m compileall gateway
pytest || true
git diff --check
git status --short
```

---

## Skill 7 — Cross-Agent Review

### Use when

- Reviewing another agent's work
- Before moving to the next phase
- Before committing risky work
- Before release/certification

### Reviewer must check

```text
phase scope
do-not-touch boundaries
tests/checks
secret safety
Alexa compatibility
Home Assistant safety
MEMORY.md accuracy
TASKS.md accuracy
commit safety
```

### Reviewer must not

```text
implement new features
rewrite the project
advance phases without user instruction
ignore missing tests
approve secrets in diff
```

### Required checks

```bash
git status --short
git diff --stat
git diff --check
```

---

## Skill 8 — Deployment and Tunnel Documentation

### Use when

- Documenting Cloudflare Tunnel
- Documenting Tailscale Funnel
- Documenting ngrok
- Explaining Alexa-hosted Lambda connectivity

### Required fact

Alexa-hosted Lambda cannot call localhost on the user's machine.

The gateway must be reachable over HTTPS.

### Security rule

Public gateway must require a bearer token.

### Common mistakes

- Telling Lambda to call `http://localhost:8787`
- Forgetting HTTPS
- Exposing gateway without auth
- Exposing Home Assistant token
- Treating CORS as the issue for Lambda-to-server requests

---

## Skill 9 — Commit and Handoff Discipline

### Use when

Every task.

### End-of-task requirements

```text
run checks
inspect diff
update MEMORY.md
update TASKS.md if needed
output handoff block
commit only if safe
```

### Safe commit requirements

```text
scope matches phase
no secrets
checks passed or failures documented
handoff written
shared memory updated
commit message clear
```

### Suggested commit message format

```text
phaseN: short description
docs: short description
review: short description
test: short description
```
