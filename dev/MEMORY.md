# MEMORY.md — Home Agent Shared Agent Memory

## Purpose

This file is the shared working memory for all coding agents working on the Home Agent project.

Every agent must read this file before starting work and update it after completing work.

This file exists to prevent duplicated effort, lost context, conflicting changes, and repeated debugging across Codex, Claude Code, Copilot, and any other coding assistant.

---

## Rules for All Agents

### Before starting a task

Every agent must:

1. Read `AGENTS.md`.
2. Read `MEMORY.md`.
3. Identify the current project phase.
4. Review recent findings and known issues.
5. Avoid repeating already completed work.
6. Respect any unresolved blockers.
7. Make the smallest safe change for the requested phase.

### After completing a task

Every agent must update this file with:

1. Task completed.
2. Files changed.
3. Important decisions made.
4. Issues found.
5. Issues fixed.
6. Issues still open.
7. Test/check commands run.
8. Test/check results.
9. Recommended next step.
10. Any warnings for the next agent.

### Never store secrets

Do not write secrets into this file.

Never include:

- Home Assistant tokens
- Alexa credentials
- Amazon developer credentials
- Cloudflare tunnel tokens
- API keys
- bearer tokens
- private URLs if sensitive
- personal user data beyond project-relevant technical context

Use placeholders only.

---

## Current Project Summary

Project name: **Home Agent**

Project goal:

Build an Alexa Custom Skill and local AI gateway that turns Alexa into a natural voice interface for Home Assistant and local AI models.

MVP architecture:

```text
Alexa Custom Skill
→ Alexa-hosted Python Lambda
→ Home Agent Gateway
→ Ollama local model
→ Home Assistant REST API / webhooks
```

Primary MVP priority:

```text
Alexa → Python Lambda → Home Agent Gateway → Home Assistant read-only summary + Ollama answer
```

Device control is Phase 2 and must remain disabled or safely allowlisted until explicitly implemented.

---

## Current Skill Configuration

Update this section whenever the Alexa Skill settings change.

```yaml
skill_name: Home Agent
invocation_name: home agent
skill_type: Custom
hosting: Alexa-hosted Python
region: US East / N. Virginia
template: Start from Scratch
primary_locale: en-US
```

Notes:

- Invocation name must remain lowercase: `home agent`
- Do not use: `HomeAgent`, `homeagent`, `open home agent`, `home agent app`, or `home agent skill`
- Alexa-hosted Lambda cannot call localhost directly. Gateway must be publicly reachable over HTTPS or tunneled securely.

---

## Current Development Phase

Update this after every completed phase.

```yaml
current_phase: Phase 0
status: not_started
last_completed_phase: none
next_recommended_phase: Phase 0 — Project inspection
```

Phase checklist:

```text
[ ] Phase 0 — Project inspection / plan only
[ ] Phase 1 — Alexa interaction model
[ ] Phase 2 — Alexa-hosted Python Lambda
[ ] Phase 3 — Home Agent Gateway
[ ] Phase 4 — Home Assistant read-only integration
[ ] Phase 5 — Ollama integration
[ ] Phase 6 — Local testing / simulation
[ ] Phase 7 — Deployment / tunnel docs
[ ] Phase 8 — Certification / privacy review
[ ] Phase 9 — Device control, later / Phase 2 feature
```

---

## Canonical File Map

Agents must update this section as files are created or discovered.

```text
home-agent/
├── AGENTS.md
├── MEMORY.md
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

Actual discovered structure:

```text
TODO: Agent should fill after Phase 0 inspection.
```

---

## Environment Variables

### Alexa Lambda

```env
HOME_AGENT_GATEWAY_URL=
HOME_AGENT_GATEWAY_TOKEN=
REQUEST_TIMEOUT_SECONDS=8
MAX_SPEECH_CHARS=1200
```

### Home Agent Gateway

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

Status:

```yaml
env_example_created: false
lambda_env_configured: false
gateway_env_configured: false
secrets_committed_check: not_run
```

---

## Model Profile Memory

Default planned profile file:

```text
gateway/config/model_profiles.json
```

Initial planned profiles:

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

Installed Ollama models discovered:

```text
TODO: Agent should fill after Ollama integration/health check.
```

Selected default model:

```text
TODO
```

Known model issues:

```text
TODO
```

---

## Home Assistant Integration Memory

Connection status:

```yaml
home_assistant_url_configured: false
home_assistant_token_configured: false
read_only_summary_working: false
device_control_enabled: false
```

Read-only summary should include:

```text
[ ] lights currently on
[ ] switches/plugs currently on
[ ] unavailable entities
[ ] open doors/windows/contact sensors
[ ] unavailable cameras
[ ] climate state/current temperature
[ ] recent motion sensors if available
```

Blocked until Phase 2:

```text
[ ] turn devices on/off
[ ] activate scenes
[ ] run scripts
[ ] unlock locks
[ ] open covers/garage doors
[ ] disarm alarm
[ ] expose camera streams
[ ] arbitrary service calls
```

Known Home Assistant issues:

```text
TODO
```

Entity mapping notes:

```text
TODO
```

---

## Alexa Interaction Model Memory

Expected intents:

```text
[ ] TalkToAgentIntent
[ ] HomeSummaryIntent
[ ] AgentStatusIntent
[ ] SetModelProfileIntent
[ ] RepeatLastResponseIntent
[ ] AMAZON.HelpIntent
[ ] AMAZON.CancelIntent
[ ] AMAZON.StopIntent
[ ] AMAZON.FallbackIntent, if supported
```

Expected free-form slot:

```yaml
intent: TalkToAgentIntent
slot_name: userMessage
slot_type: AMAZON.SearchQuery
```

Expected model profile slot:

```yaml
intent: SetModelProfileIntent
slot_name: profileName
slot_type: AMAZON.SearchQuery or closest compatible slot type
```

Build status:

```yaml
interaction_model_updated: false
interaction_model_build_passed: false
last_build_error: none
```

Known Alexa interaction issues:

```text
TODO
```

---

## Lambda Backend Memory

Expected Lambda behavior:

```text
[ ] LaunchRequest
[ ] TalkToAgentIntent
[ ] HomeSummaryIntent
[ ] AgentStatusIntent
[ ] SetModelProfileIntent
[ ] RepeatLastResponseIntent
[ ] HelpIntent
[ ] CancelIntent
[ ] StopIntent
[ ] FallbackIntent
[ ] SessionEndedRequest
```

Gateway request schema:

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

Gateway response schema:

```json
{
  "reply": "Short voice-safe response.",
  "card_text": "Optional longer response.",
  "should_end_session": false
}
```

Status:

```yaml
lambda_handler_updated: false
gateway_call_implemented: false
session_attributes_working: false
repeat_last_response_working: false
voice_sanitizer_implemented: false
lambda_local_test_working: false
```

Known Lambda issues:

```text
TODO
```

---

## Gateway Memory

Expected endpoints:

```text
[ ] GET /health
[ ] POST /api/alexa/message
[ ] GET /api/profiles
[ ] POST /api/profiles/select
```

Gateway status:

```yaml
gateway_created: false
fastapi_runs_locally: false
auth_implemented: false
health_endpoint_working: false
alexa_message_endpoint_working: false
profiles_endpoint_working: false
profile_select_endpoint_working: false
```

Known Gateway issues:

```text
TODO
```

---

## Deployment / Tunnel Memory

Important constraint:

```text
Alexa-hosted Lambda cannot call localhost on the user’s machine.
```

Gateway must be reachable via HTTPS.

Preferred MVP exposure:

```text
Cloudflare Tunnel → local Home Agent Gateway
```

Possible alternatives:

```text
[ ] Cloudflare Tunnel
[ ] Tailscale Funnel
[ ] ngrok for development only
[ ] VPS with Tailscale backhaul
[ ] AWS deployment later
```

Deployment status:

```yaml
public_https_gateway_configured: false
cloudflare_tunnel_configured: false
tailscale_funnel_configured: false
ngrok_configured: false
gateway_token_required_publicly: false
```

Known deployment issues:

```text
TODO
```

---

## Testing Memory

Required test files:

```text
[ ] tests/events/launch_request.json
[ ] tests/events/talk_to_agent.json
[ ] tests/events/home_summary.json
[ ] tests/events/agent_status.json
[ ] tests/events/set_profile.json
[ ] tests/events/repeat_last_response.json
[ ] tests/events/stop_request.json
[ ] scripts/test_lambda_event.py
[ ] scripts/test_gateway.py
```

Test status:

```yaml
python_syntax_check: not_run
lambda_event_tests: not_run
gateway_health_test: not_run
gateway_message_test: not_run
home_assistant_mock_test: not_run
ollama_health_test: not_run
alexa_console_test: not_run
```

Last test commands run:

```bash
# TODO
```

Last test results:

```text
TODO
```

---

## Known Issues

Agents must keep this list current.

| ID | Severity | Area | Issue | Status | Owner/Agent | Notes |
|---|---|---|---|---|---|---|
| KI-001 | TBD | TBD | TODO | open | TBD | TODO |

Severity values:

```text
critical
high
medium
low
info
```

Status values:

```text
open
in_progress
fixed
deferred
wont_fix
needs_user_input
```

---

## Decisions Log

Agents must add major decisions here.

| Date | Decision | Reason | Made by |
|---|---|---|---|
| TODO | Use `home agent` as invocation name | Lowercase, two-word, Alexa-compatible, readable | User/Assistant |
| TODO | MVP is read-only for Home Assistant | Safety before device control | User/Assistant |
| TODO | Ollama is first model provider | Local-first MVP | User/Assistant |

---

## Task History

Agents must append an entry after each task.

Use this exact format:

```md
## YYYY-MM-DD — Agent/App/Model — Task Name

### Task requested

Brief summary of what the user asked.

### Work completed

- Item 1
- Item 2

### Files changed

- `path/to/file.py` — what changed
- `path/to/file.json` — what changed

### Findings

- Finding 1
- Finding 2

### Issues fixed

- Fixed issue 1

### Issues still open

- Open issue 1

### Tests/checks run

```bash
command here
```

### Test/check results

```text
result here
```

### Next recommended step

One clear next action.

### Notes for next agent

Anything important another agent needs to know.
```

---

## Task History Entries

### 2026-04-30 — Initial Memory File Created

#### Task requested

Create a shared `MEMORY.md` file for all agents to use and update after tasks, including findings, issues, outputs, and coordination notes.

#### Work completed

- Created initial shared memory structure.
- Added project summary, phase tracking, file map, environment variable memory, integration status sections, known issues table, decisions log, and task history template.
- Added rules requiring agents to read and update this file.

#### Files changed

- `MEMORY.md` — initial version.

#### Findings

- Project needs shared coordination because multiple models, sessions, and apps are being used.
- `AGENTS.md` should remain the source of truth for behavior/rules.
- `MEMORY.md` should track evolving state, task outputs, issues, and handoffs.

#### Issues fixed

- Created a central place to prevent duplicated work and lost context.

#### Issues still open

- Actual project structure still needs to be discovered by Phase 0.
- Current implementation status is unknown until agents inspect the repo.

#### Tests/checks run

```bash
not applicable
```

#### Test/check results

```text
not applicable
```

#### Next recommended step

Save this file as `MEMORY.md` in the project root next to `AGENTS.md`, then run Phase 0 project inspection.

#### Notes for next agent

Read `AGENTS.md` first, then this file. Start with Phase 0 only and do not change code during Phase 0.
```

---

## Current Next Prompt

Use this prompt for the next coding agent:

```text
Read AGENTS.md first, then read MEMORY.md.

Follow both files as the project source of truth.

Start with Phase 0 only:
- inspect the project structure
- identify Alexa Skill files
- identify Lambda entry point
- identify interaction model location
- identify deployment/config files
- produce an implementation plan

Do not change files yet.

At the end, update MEMORY.md with:
- findings
- actual file structure
- known issues
- recommended next phase
- any tests/checks run
```
