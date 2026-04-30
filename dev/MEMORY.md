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
current_phase: Phase 1
status: complete
last_completed_phase: Phase 1 — Alexa interaction model
next_recommended_phase: Phase 2 — Alexa-hosted Python Lambda
```

Phase checklist:

```text
[x] Phase 0 — Project inspection / plan only
[x] Phase 1 — Alexa interaction model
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
HomeAgent/
├── .ask/
│   ├── ask-states.json          ← ASK Toolkit local state (skillId, eTag)
│   └── schema/
│       └── skillPackageSchema.json
├── .git/                        ← Git repo, branches: master, prod, remote dev
├── .gitignore                   ← ignores ask-resources.json, .ask, .vscode, lambda/node_modules
├── CLAUDE.md                    ← Claude Code bootstrap instructions
├── ask-resources.json           ← ASK CLI deploy config (hosted-skill-deployer)
├── dev/
│   ├── AGENTS.md                ← project identity, MVP scope, safety rules
│   ├── MEMORY.md                ← this file
│   ├── TASKS.md                 ← phase queue, status, allowed paths
│   ├── ROUTINE.md               ← one-phase-per-run rule, roles, handoff format
│   └── SKILLS.md                ← reusable dev skills per area
├── lambda/
│   ├── lambda_function.py       ← hello-world template, no custom logic
│   ├── utils.py                 ← S3 presigned URL helper (unused boilerplate)
│   └── requirements.txt         ← boto3==1.28.78, ask-sdk-core==1.19.0
└── skill-package/
    ├── skill.json               ← manifest, placeholder descriptions
    └── interactionModels/
        └── custom/
            └── en-US.json       ← invocationName: "change me", HelloWorldIntent only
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
[x] TalkToAgentIntent
[x] HomeSummaryIntent
[x] AgentStatusIntent
[x] SetModelProfileIntent
[x] RepeatLastResponseIntent
[x] AMAZON.HelpIntent
[x] AMAZON.CancelIntent
[x] AMAZON.StopIntent
[x] AMAZON.FallbackIntent
[x] AMAZON.NavigateHomeIntent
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
interaction_model_updated: true
interaction_model_build_passed: json_valid (Alexa console build not run)
last_build_error: none
```

Known Alexa interaction issues:

```text
- AMAZON.SearchQuery can only appear once per intent. TalkToAgentIntent and SetModelProfileIntent each use one — this is fine since they are separate intents.
- Some short utterances like "again" or "repeat" may collide with built-in intents. Monitor during testing.
- Alexa console build has not been run yet. JSON validates locally but model build may surface additional errors.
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
| KI-001 | high | Interaction Model | `invocationName` is `"change me"`, must be changed to `"home agent"` | open | Phase 1 Builder | Blocks all testing |
| KI-002 | medium | Interaction Model | Only `HelloWorldIntent` exists; need `TalkToAgentIntent` + 4 custom intents | open | Phase 1 Builder | |
| KI-003 | low | Lambda | `utils.py` is unused S3 boilerplate from template, can be deleted | open | Phase 2 Builder | |
| KI-004 | info | Manifest | `skill.json` has placeholder descriptions ("Sample Full Description") | open | Phase 1 or 7 | |
| KI-005 | high | Architecture | Alexa-hosted Lambda cannot reach localhost; gateway needs HTTPS tunnel | open | Phase 7 | Biggest MVP risk: latency through tunnel + Ollama |
| KI-006 | medium | Lambda | 8-second timeout on Alexa-hosted Lambda; round-trip must fit within ~6s | open | Phase 2 Builder | Use small/fast Ollama model |
| KI-007 | info | Skill | `AMAZON.SearchQuery` slot has limitations: one per intent, needs carrier phrases | open | Phase 1 Builder | Mitigate with diverse samples + FallbackIntent forwarding |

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
| 2026-04-30 | Use `home agent` as invocation name | Lowercase, two-word, Alexa-compatible, readable | User/Assistant |
| 2026-04-30 | MVP is read-only for Home Assistant | Safety before device control | User/Assistant |
| 2026-04-30 | Ollama is first model provider | Local-first MVP | User/Assistant |
| 2026-04-30 | Project uses Alexa-hosted deployment | Already provisioned; `@ask-cli/hosted-skill-deployer`; push master=dev, push prod=live | Phase 0 Architect |
| 2026-04-30 | `utils.py` marked for deletion in Phase 2 | Unused S3 presigned URL boilerplate from template | Phase 0 Architect |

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

### 2026-04-30 — Claude Opus 4.6 — Phase 0: Project Inspection

#### Task requested

Inspect the existing Alexa Skill project structure, identify all key files, produce findings and implementation plan, update shared memory.

#### Work completed

- Read all 5 control files (AGENTS.md, MEMORY.md, TASKS.md, ROUTINE.md, SKILLS.md)
- Inspected every file in the project (ask-resources.json, skill.json, en-US.json, lambda_function.py, utils.py, requirements.txt, .ask/ask-states.json, .gitignore)
- Documented actual file structure in MEMORY.md "Actual discovered structure" section
- Identified 7 known issues (KI-001 through KI-007)
- Updated Decisions Log with 2 new findings
- Produced architecture analysis and risk assessment

#### Files changed

- `dev/MEMORY.md` — actual file map, known issues, decisions log, phase status, task history, handoff block, next prompt

#### Findings

- **Skill package**: standard Alexa-hosted structure. `ask-resources.json` uses `@ask-cli/hosted-skill-deployer` with skillId `amzn1.ask.skill.f8416d23-701c-45f7-a858-c3a1da38b6b9`
- **Interaction model** (`skill-package/interactionModels/custom/en-US.json`): invocationName is `"change me"` (must be `"home agent"`); only has `HelloWorldIntent` + standard builtins
- **Lambda entry** (`lambda/lambda_function.py`): unmodified hello-world template; handlers: LaunchRequest, HelloWorldIntent, Help, Cancel/Stop, Fallback, SessionEnded, IntentReflector, CatchAll
- **Unused file** (`lambda/utils.py`): S3 presigned URL helper, not needed for this skill
- **Dependencies** (`lambda/requirements.txt`): `boto3==1.28.78`, `ask-sdk-core==1.19.0` — will need `requests` added in Phase 2
- **Manifest** (`skill-package/skill.json`): placeholder descriptions, example phrases reference "hello world"
- **Git branches**: master (dev deploy), prod (live deploy), remote dev — standard Alexa-hosted flow
- **Missing for MVP**: gateway/ directory, .env.example, tests/, scripts/, custom intents, agent client code

#### Risks identified

1. **Latency (high)**: Alexa-hosted Lambda has 8s timeout. Round-trip through HTTPS tunnel to local Ollama must complete in ~6s. Small/fast models recommended.
2. **Network (high)**: Lambda cannot reach localhost. Must expose gateway via Cloudflare Tunnel, Tailscale Funnel, or ngrok.
3. **Free-form speech (medium)**: `AMAZON.SearchQuery` requires carrier phrases, limited to one per intent, Alexa NLU may route some utterances to builtins. Mitigate with diverse samples + FallbackIntent forwarding.
4. **Response length (low)**: 8000 char SSML limit, but voice responses should stay under ~2-3 sentences for natural UX.

#### Issues fixed

- None (Phase 0 is inspection only)

#### Issues still open

- KI-001 through KI-007 (see Known Issues table)

#### Tests/checks run

```bash
git status --short
find . -maxdepth 3 -type f | sort | sed 's#^\./##'
```

#### Test/check results

```text
git status: M .gitignore (pre-existing modification)
file tree: confirmed structure matches documented map
```

#### Next recommended step

Proceed to Phase 1 — Alexa Interaction Model. Set invocation name to `"home agent"`, add all required custom intents with `AMAZON.SearchQuery` slots, validate JSON.

#### Notes for next agent

- The dev/ control files (AGENTS.md, TASKS.md, ROUTINE.md, SKILLS.md, MEMORY.md) are the source of truth.
- Phase 1 allowed paths: `skill-package/interactionModels/`, `dev/MEMORY.md`, `dev/TASKS.md`. Do not touch `lambda/` or `gateway/`.
- Use `AMAZON.SearchQuery` for `TalkToAgentIntent` slot `userMessage`. Include 20+ diverse carrier phrases.
- `skill.json` manifest descriptions should also be updated but may be deferred to Phase 7.
- The `.gitignore` has a pre-existing modification (unrelated to this work).

---

## Handoff

### Completed

- Phase 0 — Project Inspection

### Files changed

- `dev/MEMORY.md` — actual file map, known issues, decisions, phase status, task history, handoff

### Tests/checks run

- `git status --short`
- `find . -maxdepth 3 -type f | sort`

### Test/check results

- git status shows `M .gitignore` (pre-existing)
- File tree confirmed, matches documented structure

### Issues found

- KI-001: invocationName is "change me"
- KI-002: Missing custom intents
- KI-003: utils.py unused
- KI-004: Placeholder manifest descriptions
- KI-005: Lambda cannot reach localhost
- KI-006: 8s Lambda timeout constraint
- KI-007: AMAZON.SearchQuery limitations

### Issues fixed

- None (inspection only)

### Issues still open

- All 7 issues above (KI-001 through KI-007)

### Commit status

- Ready to commit: dev/MEMORY.md, dev/TASKS.md

### Next recommended prompt

```text
Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/SKILLS.md.

Follow them as the source of truth.

Work only on: Phase 1 — Alexa Interaction Model.

Role: Builder.

Allowed paths:
- skill-package/interactionModels/
- dev/MEMORY.md
- dev/TASKS.md

Blocked paths:
- lambda/
- gateway/

Set invocation name to "home agent". Add TalkToAgentIntent, HomeSummaryIntent, AgentStatusIntent, SetModelProfileIntent, RepeatLastResponseIntent with appropriate slots and samples. Validate JSON. Update dev/MEMORY.md and dev/TASKS.md.
```

---

### 2026-04-30 — Claude Opus 4.6 — Phase 1: Alexa Interaction Model

#### Task requested

Build the Alexa interaction model: set invocation name to `"home agent"`, add all required custom intents with slots and sample utterances, keep built-in intents.

#### Work completed

- Set `invocationName` to `"home agent"`
- Removed `HelloWorldIntent` (template placeholder)
- Added `TalkToAgentIntent` with `AMAZON.SearchQuery` slot `userMessage` and 26 carrier phrases
- Added `HomeSummaryIntent` with 19 sample utterances
- Added `AgentStatusIntent` with 12 sample utterances
- Added `SetModelProfileIntent` with `AMAZON.SearchQuery` slot `profileName` and 8 carrier phrases
- Added `RepeatLastResponseIntent` with 11 sample utterances
- Kept all built-in intents: `AMAZON.HelpIntent`, `AMAZON.CancelIntent`, `AMAZON.StopIntent`, `AMAZON.FallbackIntent`, `AMAZON.NavigateHomeIntent`
- Updated MEMORY.md interaction model section (checklist, build status, known issues)

#### Files changed

- `skill-package/interactionModels/custom/en-US.json` — full rewrite of interaction model
- `dev/MEMORY.md` — intent checklist, build status, known issues, phase status, task history, handoff

#### Findings

- `AMAZON.SearchQuery` can appear once per intent — `TalkToAgentIntent` and `SetModelProfileIntent` each have their own, which is valid
- Bare `{userMessage}` is included as a sample in `TalkToAgentIntent` to maximize free-form capture; Alexa may or may not accept this during build — fallback is covered
- Short utterances like "again" and "repeat" in `RepeatLastResponseIntent` may collide with built-in intents during testing — monitor and adjust
- JSON validates with `python -m json.tool`
- Alexa console model build has NOT been run — first real build will happen on deploy to dev stage

#### Issues fixed

- KI-001: invocationName changed from `"change me"` to `"home agent"`
- KI-002: All 5 required custom intents added

#### Issues still open

- KI-003: utils.py unused (Phase 2)
- KI-004: Placeholder manifest descriptions in skill.json (Phase 2 or 7)
- KI-005: Lambda cannot reach localhost (Phase 7)
- KI-006: 8s Lambda timeout (Phase 2)
- KI-007: AMAZON.SearchQuery limitations (monitor during testing)
- NEW: Alexa console model build not yet run — may surface errors on first deploy

#### Tests/checks run

```bash
python3 -m json.tool skill-package/interactionModels/custom/en-US.json > /dev/null
git diff --check
git status --short
git diff -- skill-package/ | grep -iE '(token|secret|password|key=|bearer|credential)'
```

#### Test/check results

```text
JSON: valid
Whitespace: clean
Secrets: none
Status: M .gitignore, M dev/MEMORY.md, M dev/TASKS.md, M skill-package/interactionModels/custom/en-US.json
```

#### Next recommended step

Proceed to Phase 2 — Alexa-hosted Python Lambda Backend. Implement all intent handlers, gateway HTTP client, voice response sanitizer, session attributes, timeout handling.

#### Notes for next agent

- Phase 2 allowed paths: `lambda/`, `tests/events/`, `scripts/`, `dev/MEMORY.md`, `dev/TASKS.md`
- The interaction model defines these intents that need Lambda handlers: `TalkToAgentIntent`, `HomeSummaryIntent`, `AgentStatusIntent`, `SetModelProfileIntent`, `RepeatLastResponseIntent`, plus builtins
- `TalkToAgentIntent` slot is `userMessage` (AMAZON.SearchQuery); `SetModelProfileIntent` slot is `profileName` (AMAZON.SearchQuery)
- Gateway request/response schemas are defined in MEMORY.md and SKILLS.md — match them exactly
- Prefer standard library HTTP client (`urllib.request`) unless `requests` is already available — check `requirements.txt`
- `lambda/utils.py` can be deleted (KI-003)
- Lambda has 8s timeout — keep gateway call timeout at ~6s with graceful fallback
- Do not touch `skill-package/` or `gateway/`

---

## Handoff

### Completed

- Phase 1 — Alexa Interaction Model

### Files changed

- `skill-package/interactionModels/custom/en-US.json` — full interaction model rewrite
- `dev/MEMORY.md` — updated intent checklist, build status, known issues, phase status, task history, handoff

### Tests/checks run

- `python3 -m json.tool en-US.json` — valid
- `git diff --check` — clean
- `git status --short` — scoped to allowed files + pre-existing .gitignore
- Secret scan — clean

### Test/check results

- All checks pass
- Alexa console build not run (requires deploy)

### Issues found

- Bare `{userMessage}` sample may be rejected by Alexa build
- Short samples ("again", "repeat") may collide with builtins

### Issues fixed

- KI-001: invocationName now `"home agent"`
- KI-002: All 5 custom intents added

### Issues still open

- KI-003 through KI-007 (later phases)
- Alexa console build not yet validated

### Commit status

- Ready to commit: `skill-package/interactionModels/custom/en-US.json`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text
Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/SKILLS.md.

Follow them as the source of truth.

Work only on: Phase 2 — Alexa-hosted Python Lambda Backend.

Role: Builder.

Allowed paths:
- lambda/
- tests/events/
- scripts/
- dev/MEMORY.md
- dev/TASKS.md

Blocked paths:
- skill-package/ (unless fixing a blocking mismatch)
- gateway/

Implement all intent handlers matching the interaction model in en-US.json. Add gateway HTTP client, voice response sanitizer, session attribute storage for repeat, timeout handling, safe error responses. Delete unused utils.py. Update requirements.txt if needed. Update dev/MEMORY.md and dev/TASKS.md.
```
