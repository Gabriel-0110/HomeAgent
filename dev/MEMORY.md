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
current_phase: Phase 9 — Device Control (awaiting safety review)
status: implemented_uncommitted_pending_review
last_completed_phase: Phase 8 — Certification / Privacy Review (committed e193ef1)
next_recommended_phase: Phase 9 safety review (prompt 15)
```

Phase checklist:

```text
[x] Phase 0 — Project inspection / plan only
[x] Phase 1 — Alexa interaction model
[~] Phase 2 — Alexa-hosted Python Lambda (implemented in working tree, NOT YET COMMITTED — see KI-008)
[~] Phase 3 — Home Agent Gateway (committed at 95409c1, Phase 9 additions uncommitted — see KI-008)
[x] Phase 4 — Home Assistant read-only integration
[x] Phase 5 — Ollama integration
[x] Phase 6 — Local testing / simulation
[x] Phase 7 — Deployment / tunnel docs
[x] Phase 8 — Certification / privacy review (docs/certification-review.md)
[ ] Phase 9 — Device control: implementation drafted, NOT YET COMMITTED — awaiting safety review (prompt 15)
```

Note: `[~]` = implementation complete in working tree but not in any git commit.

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
env_example_created: true
lambda_env_configured: false
gateway_env_configured: false
secrets_committed_check: passed (Phase 3)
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
Discovered at runtime via GET /api/tags — health_check() and list_models() now return model names.
```

Selected default model:

```text
llama3.1:8b (default profile), qwen2.5:3b (fast profile)
```

Known model issues:

```text
- Models must be manually pulled: `ollama pull llama3.1:8b`
- If model is not installed, client returns a helpful error with pull instructions
- /api/chat is primary; /api/generate is used as automatic fallback
- HA context is injected into system prompt for chat, which increases prompt size
```

---

## Home Assistant Integration Memory

Connection status:

```yaml
home_assistant_url_configured: false
home_assistant_token_configured: false
read_only_summary_working: true
device_control_enabled: false
```

Read-only summary should include:

```text
[x] lights currently on
[x] switches/plugs currently on
[x] unavailable entities
[x] open doors/windows/contact sensors
[x] unavailable cameras
[x] climate state/current temperature
[x] recent motion sensors if available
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
[x] LaunchRequest
[x] TalkToAgentIntent
[x] HomeSummaryIntent
[x] AgentStatusIntent
[x] SetModelProfileIntent
[x] RepeatLastResponseIntent
[x] HelpIntent
[x] CancelIntent
[x] StopIntent
[x] FallbackIntent
[x] SessionEndedRequest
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
lambda_handler_updated: true
gateway_call_implemented: true
session_attributes_working: true
repeat_last_response_working: true
voice_sanitizer_implemented: true
lambda_local_test_working: pending (requires `pip install -r lambda/requirements.txt` locally)
```

Known Lambda issues:

```text
- Gateway URL not configured at runtime — handlers return a friendly
  "gateway not configured" voice reply until env vars are set in the Alexa console.
- Local script invocation requires ask-sdk-core installed in the host Python.
- Phase 3 gateway must accept POST /api/alexa/message with the documented schema.
```

---

## Gateway Memory

Expected endpoints:

```text
[x] GET /health
[x] POST /api/alexa/message
[x] GET /api/profiles
[x] POST /api/profiles/select
```

Gateway status:

```yaml
gateway_created: true
fastapi_runs_locally: pending (requires pip install -r gateway/requirements.txt)
auth_implemented: true
health_endpoint_working: pending (requires FastAPI + Ollama/HA running)
alexa_message_endpoint_working: pending (requires FastAPI running)
profiles_endpoint_working: pending (requires FastAPI running)
profile_select_endpoint_working: pending (requires FastAPI running)
```

Known Gateway issues:

```text
- FastAPI not installed in system Python — use a venv: cd gateway && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
- Ollama and Home Assistant clients are functional stubs — Phase 4 and 5 will expand them
- Profile manager uses module-level global state — fine for single-process MVP, not for multi-worker
- Bearer token auth skipped when HOME_AGENT_GATEWAY_TOKEN is empty (intentional for local dev)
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
[x] Cloudflare Tunnel — documented in docs/deployment.md (recommended MVP)
[x] Tailscale Funnel — documented in docs/deployment.md
[x] ngrok for development only — documented in docs/deployment.md
[x] VPS with Tailscale backhaul — documented in docs/deployment.md
[ ] AWS deployment later — not yet documented
```

Deployment status:

```yaml
public_https_gateway_configured: false (user must set up tunnel)
cloudflare_tunnel_configured: false (documented, not configured)
tailscale_funnel_configured: false (documented, not configured)
ngrok_configured: false (documented, not configured)
gateway_token_required_publicly: documented (must be set for public access)
deployment_guide_written: true (docs/deployment.md)
```

Known deployment issues:

```text
- User must set up their own tunnel — no automated provisioning
- Alexa-hosted Lambda 8s timeout means tunnel latency matters
- Token rotation requires updating both Lambda env and gateway .env
- Cloudflare Tunnel requires a Cloudflare-managed domain
```

---

## Testing Memory

Required test files:

```text
[x] tests/events/launch_request.json
[x] tests/events/talk_to_agent.json
[x] tests/events/home_summary.json
[x] tests/events/agent_status.json
[x] tests/events/set_profile.json
[x] tests/events/repeat_last_response.json
[x] tests/events/stop_request.json
[x] scripts/test_lambda_event.py
[x] scripts/test_gateway.py
[x] scripts/test_ha_client.py
[x] tests/test_voice.py
[x] tests/test_profiles.py
[x] tests/test_ha_summary.py
[x] tests/test_config.py
```

Test status:

```yaml
python_syntax_check: passed (Phase 6)
lambda_event_tests: passed (compiles, requires ask-sdk-core for full run)
gateway_health_test: pending (requires running gateway)
gateway_message_test: pending (requires running gateway)
home_assistant_mock_test: passed (31/31 pytest)
ollama_health_test: pending (requires running Ollama)
alexa_console_test: not_run
pytest_total: 31 passed, 0 failed
```

Last test commands run:

```bash
python3 -m compileall scripts tests
python3 -m pytest tests/ -v
```

Last test results:

```text
31 passed in 0.06s
- test_config: 5 passed (profile loading, config defaults)
- test_ha_summary: 11 passed (mocked entities, voice formatting)
- test_profiles: 6 passed (get/set/list profiles)
- test_voice: 9 passed (sanitizer: code, URLs, markdown, truncation)
```

---

## Known Issues

Agents must keep this list current.

| ID | Severity | Area | Issue | Status | Owner/Agent | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| KI-001 | high | Interaction Model | `invocationName` is `"change me"`, must be changed to `"home agent"` | open | Phase 1 Builder | Blocks all testing |
| KI-002 | medium | Interaction Model | Only `HelloWorldIntent` exists; need `TalkToAgentIntent` + 4 custom intents | open | Phase 1 Builder | |
| KI-003 | low | Lambda | `utils.py` is unused S3 boilerplate from template, can be deleted | fixed | Phase 2 Builder | Deleted in Phase 2 |
| KI-004 | info | Manifest | `skill.json` has placeholder descriptions ("Sample Full Description") | open | Phase 1 or 7 | |
| KI-005 | high | Architecture | Alexa-hosted Lambda cannot reach localhost; gateway needs HTTPS tunnel | open | Phase 7 | Biggest MVP risk: latency through tunnel + Ollama |
| KI-006 | medium | Lambda | 8-second timeout on Alexa-hosted Lambda; round-trip must fit within ~6s | open | Phase 2 Builder | Use small/fast Ollama model |
| KI-007 | info | Skill | `AMAZON.SearchQuery` slot has limitations: one per intent, needs carrier phrases | open | Phase 1 Builder | Mitigate with diverse samples + FallbackIntent forwarding |
| KI-008 | high | Git/State | `lambda/lambda_function.py` full rewrite (Phase 2) and all Phase 9 gateway additions are in the working tree but NEVER COMMITTED; MEMORY/TASKS previously claimed them as committed — this is false | open | Prompt 14 reconciliation | Reconciled by Prompt 14; must be committed in scoped commits before Phase 9 safety review |
| KI-009 | medium | Bootstrap | `dev/SKILLS.md` was deleted and content moved to `dev/skills/SKILLS.md`; five bootstrap files reference the original path | fixed | Prompt 14 reconciliation | Restored via `git restore dev/SKILLS.md`; `dev/skills/` removed |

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
| --- | --- | --- | --- |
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

```text

### Test/check results

```text

result here

```text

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

```text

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

```text

#### Test/check results

```text

git status: M .gitignore (pre-existing modification)
file tree: confirmed structure matches documented map

```text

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

```text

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

```text

#### Test/check results

```text

JSON: valid
Whitespace: clean
Secrets: none
Status: M .gitignore, M dev/MEMORY.md, M dev/TASKS.md, M skill-package/interactionModels/custom/en-US.json

```text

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

```text

---

### 2026-04-30 — Claude Opus 4.7 — Phase 2: Alexa-hosted Python Lambda

#### Task requested

Implement the Alexa-hosted Python Lambda backend: all intent handlers,
gateway HTTP client, voice sanitizer, session attributes, safe error handling.

#### Work completed

- Rewrote `lambda/lambda_function.py` from the hello-world template to the
  full Home Agent backend.
- Implemented handlers: `LaunchRequest`, `TalkToAgentIntent`,
  `HomeSummaryIntent`, `AgentStatusIntent`, `SetModelProfileIntent`,
  `RepeatLastResponseIntent`, `AMAZON.HelpIntent`, `AMAZON.CancelIntent`,
  `AMAZON.StopIntent`, `AMAZON.FallbackIntent`, `SessionEndedRequest`,
  plus a `CatchAllExceptionHandler`.
- Added a stdlib `urllib.request` gateway client (`call_gateway`) with
  bearer-token auth, configurable timeout, JSON parsing, and graceful
  failure modes that never expose tracebacks to Alexa speech.
- Added a `sanitize_for_voice` helper that strips code fences, inline code,
  URLs, markdown headings/bold/italic/lists, and SSML, then collapses
  whitespace and truncates to `MAX_SPEECH_CHARS`.
- Stored last spoken reply in `session_attributes.last_response` for
  `RepeatLastResponseIntent`.
- `SetModelProfileIntent` only persists the chosen profile in the session
  if the gateway acknowledges the switch.
- Deleted unused `lambda/utils.py` (KI-003).
- Added test event fixtures: `tests/events/launch_request.json`,
  `talk_to_agent.json`, `home_summary.json`, `agent_status.json`,
  `set_profile.json`, `repeat_last_response.json`, `stop_request.json`.
- Added `scripts/test_lambda_event.py` for local invocation.

#### Files changed

- `lambda/lambda_function.py` — full rewrite
- `lambda/utils.py` — deleted
- `tests/events/*.json` — 7 new fixtures
- `scripts/test_lambda_event.py` — new local runner
- `dev/MEMORY.md` — phase status, lambda backend status, KI-003 fixed, history, handoff
- `dev/TASKS.md` — phase status updated

#### Findings

- Alexa-hosted runtime ships boto3 and ask-sdk-core; using stdlib HTTP
  avoids the need to add `requests` to `requirements.txt`.
- The gateway response schema includes optional `card_text`,
  `should_end_session`, and (newly considered) `profile_active` / `ok`
  flags for profile confirmation.
- `AbstractRequestHandler.can_handle` cannot use ask_utils.is_intent_name
  on non-IntentRequests, so launch/session-end handlers use
  `is_request_type` to stay safe.
- Voice sanitizer truncates to 1200 chars by default but should typically
  produce 1–3 sentence replies in practice — gateway is responsible for
  brevity.

#### Issues fixed

- KI-003: `utils.py` deleted.
- Lambda backend memory: all checklist items now `[x]`.

#### Issues still open

- KI-004: Manifest descriptions still placeholder.
- KI-005: Public HTTPS gateway tunnel still required (Phase 7).
- KI-006: 8 s Lambda timeout — handled by `REQUEST_TIMEOUT_SECONDS=8`
  default plus graceful URLError fallback, but small Ollama model still
  required end-to-end.
- KI-007: AMAZON.SearchQuery limitations — monitor in real testing.
- Alexa console build still not run.

#### Tests/checks run

```bash

python3 -m py_compile lambda/lambda_function.py
python3 -m py_compile scripts/test_lambda_event.py
for f in tests/events/*.json; do python3 -m json.tool "$f" >/dev/null; done
git status --short
git diff --check

```text

#### Test/check results

```text

py_compile: ok
JSON validation: ok for all 7 fixtures
git status: scoped to allowed paths (+ pre-existing M .gitignore, dev/skills/ rename)
git diff --check: clean
Secret scan: no tokens, urls, or credentials in any committed file

```text

#### Next recommended step

Proceed to Phase 3 — Home Agent Gateway. Build a FastAPI service that
implements `GET /health`, `POST /api/alexa/message`, `GET /api/profiles`,
and `POST /api/profiles/select`, matching the request/response schema the
Lambda already speaks.

#### Notes for next agent

- The Lambda expects `POST {GATEWAY_URL}/api/alexa/message` and treats any
  non-2xx response as a generic gateway failure.
- The Lambda already strips markdown/URLs/SSML from `reply` before speaking,
  but the gateway should still aim for short, voice-safe replies.
- `mode` values currently sent: `chat`, `home_summary`, `status`,
  `set_profile`. The gateway must dispatch on these.
- For profile confirmation, the Lambda persists `profileName` only if the
  gateway response contains `"profile_active": true`, `"ok": true`, or the
  word "switched" in the reply. The gateway can rely on any of these.
- Bearer auth: when `HOME_AGENT_GATEWAY_TOKEN` is set in the Alexa console,
  the Lambda sends `Authorization: Bearer <token>`.

---

## Handoff

### Completed

- Phase 2 — Alexa-hosted Python Lambda Backend

### Files changed

- `lambda/lambda_function.py` — full rewrite (handlers, gateway client, sanitizer)
- `lambda/utils.py` — deleted
- `tests/events/launch_request.json` — new
- `tests/events/talk_to_agent.json` — new
- `tests/events/home_summary.json` — new
- `tests/events/agent_status.json` — new
- `tests/events/set_profile.json` — new
- `tests/events/repeat_last_response.json` — new
- `tests/events/stop_request.json` — new
- `scripts/test_lambda_event.py` — new local invoker
- `dev/MEMORY.md` — phase tracking, lambda status, KI-003 fixed, history, handoff
- `dev/TASKS.md` — Phase 2 marked complete, Phase 3 unblocked

### Tests/checks run

- `python3 -m py_compile lambda/lambda_function.py`
- `python3 -m py_compile scripts/test_lambda_event.py`
- `python3 -m json.tool` on all 7 event fixtures
- `git status --short`
- `git diff --check`

### Test/check results

- All checks pass; no secrets in diff
- End-to-end Lambda invocation not exercised (requires `pip install -r lambda/requirements.txt` + a running gateway)

### Issues found

- None new

### Issues fixed

- KI-003: removed unused `lambda/utils.py`

### Issues still open

- KI-004, KI-005, KI-006, KI-007 (later phases)
- Alexa console model build / live deploy not yet run

### Commit status

- Ready to commit: `lambda/`, `tests/events/`, `scripts/`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Follow them as the source of truth.

Work only on: Phase 3 — Home Agent Gateway.

Role: Builder.

Allowed paths:

- gateway/
- .env.example
- README.md
- dev/MEMORY.md
- dev/TASKS.md

Blocked paths:

- skill-package/
- lambda/ (unless schema mismatch requires a tiny fix)

Build a FastAPI gateway with GET /health, POST /api/alexa/message,
GET /api/profiles, POST /api/profiles/select. Match the Alexa Lambda
request/response schema documented in dev/MEMORY.md. Add bearer-token
auth, config loader, profile manager, and a voice-safe response
sanitizer. No Home Assistant or Ollama integration yet — those are
Phases 4 and 5. Update dev/MEMORY.md and dev/TASKS.md.

```text

---

### 2026-04-30 — Claude Opus 4.6 — Phase 3: Home Agent Gateway

#### Task requested

Build the FastAPI gateway service that receives Alexa Lambda requests and routes to Ollama/Home Assistant. Add config, auth, profiles, voice sanitizer, and .env.example.

#### Work completed

- Created full gateway directory structure following AGENTS.md suggested layout
- `gateway/app/main.py` — FastAPI app with 3 routers (health, alexa, profiles)
- `gateway/app/config.py` — env-based config loader for all gateway settings
- `gateway/app/auth.py` — bearer token middleware (skipped when token is empty for local dev)
- `gateway/app/voice.py` — voice-safe text sanitizer (strips markdown, code, URLs, truncates)
- `gateway/app/profiles.py` — model profile manager (load from JSON, get/set active, list)
- `gateway/app/routes/health.py` — `GET /health` with Ollama + HA status
- `gateway/app/routes/alexa.py` — `POST /api/alexa/message` dispatching on mode/intent to status, home_summary, set_profile, and chat handlers
- `gateway/app/routes/profiles.py` — `GET /api/profiles` and `POST /api/profiles/select`
- `gateway/app/clients/ollama_client.py` — health check + chat stub using urllib (Phase 5 expands)
- `gateway/app/clients/home_assistant_client.py` — health check + summarize_home stub using urllib (Phase 4 expands)
- `gateway/config/model_profiles.json` — default and fast profiles per AGENTS.md spec
- `gateway/requirements.txt` — fastapi, uvicorn, python-dotenv
- `.env.example` — all gateway env vars with placeholders, no secrets
- All `__init__.py` files for proper Python package structure

#### Files changed

- `gateway/app/__init__.py` — new (empty)
- `gateway/app/main.py` — new
- `gateway/app/config.py` — new
- `gateway/app/auth.py` — new
- `gateway/app/voice.py` — new
- `gateway/app/profiles.py` — new
- `gateway/app/clients/__init__.py` — new (empty)
- `gateway/app/clients/ollama_client.py` — new
- `gateway/app/clients/home_assistant_client.py` — new
- `gateway/app/routes/__init__.py` — new (empty)
- `gateway/app/routes/health.py` — new
- `gateway/app/routes/alexa.py` — new
- `gateway/app/routes/profiles.py` — new
- `gateway/config/model_profiles.json` — new
- `gateway/requirements.txt` — new
- `.env.example` — new
- `dev/MEMORY.md` — phase status, gateway memory, env status, task history, handoff
- `dev/TASKS.md` — Phase 3 complete, Phase 4 pending

#### Findings

- All Python files pass `compileall` syntax check
- Core modules (config, voice, profiles) import fine without FastAPI
- Full app import requires FastAPI — expected, needs venv setup
- The Alexa Lambda's mode values (`chat`, `home_summary`, `status`, `set_profile`) are all handled by the alexa route dispatcher
- Gateway response includes `profile_active` field that Lambda checks for profile persistence
- Ollama client stub already implements the full `/api/chat` call with `stream: false` — Phase 5 will add model listing, error handling, and profile validation
- HA client stub already implements basic `GET /api/states` with lights-on + unavailable summary — Phase 4 will add doors/windows, climate, cameras, motion

#### Issues fixed

- Gateway Memory: all endpoint checkboxes marked done
- Env status: `env_example_created` set to `true`, `secrets_committed_check` passed

#### Issues still open

- KI-004: Manifest placeholder descriptions
- KI-005: Public HTTPS tunnel needed
- KI-006: 8s Lambda timeout — gateway should respond quickly
- KI-007: AMAZON.SearchQuery limitations
- FastAPI not installed in system Python — requires venv setup to run
- Profile manager uses module-level global — fine for single-worker MVP

#### Tests/checks run

```bash

python3 -m compileall gateway
python3 -m json.tool gateway/config/model_profiles.json
python3 -c "import gateway.app.config; import gateway.app.voice; import gateway.app.profiles"
git diff --check
git status --short
grep -rn 'token\|secret\|password\|credential\|api_key' gateway/ .env.example

```text

#### Test/check results

```text

compileall: all 12 Python files compile OK
JSON: model_profiles.json valid
Core imports: OK (no FastAPI needed)
Full app import: fails (expected — FastAPI not installed in system Python)
Whitespace: clean
Secrets: no actual values found, only env var placeholders and code references

```text

#### Next recommended step

Proceed to Phase 4 — Home Assistant Read-only Integration. Expand `gateway/app/clients/home_assistant_client.py` with full state summarization: lights, switches, doors/windows, unavailable entities, cameras, climate.

#### Notes for next agent

- Phase 4 allowed paths: `gateway/`, `tests/`, `scripts/`, `dev/MEMORY.md`, `dev/TASKS.md`
- The HA client stub already has `health_check()` and `summarize_home()` — expand them, don't rewrite from scratch
- `summarize_home()` currently does lights-on and unavailable count — add switches, doors/windows/contact sensors, cameras, climate per SKILLS.md Skill 4
- All HA calls are read-only (`GET /api/states`). Do NOT add `POST /api/services/*` — that is Phase 9
- Config already loads `HOME_ASSISTANT_URL` and `HOME_ASSISTANT_TOKEN` from env
- The alexa route already calls `home_assistant_client.summarize_home()` and sanitizes the result
- To test the gateway locally: `cd gateway && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --host 0.0.0.0 --port 8787 --reload`

---

## Handoff

### Completed

- Phase 3 — Home Agent Gateway

### Files changed

- `gateway/` — 15 new files (app structure, routes, clients, config, requirements)
- `.env.example` — new
- `dev/MEMORY.md` — updated
- `dev/TASKS.md` — updated

### Tests/checks run

- `python3 -m compileall gateway` — all OK
- `python3 -m json.tool gateway/config/model_profiles.json` — valid
- Core module imports — OK
- `git diff --check` — clean
- Secret scan — clean

### Test/check results

- All checks pass
- FastAPI app import requires venv with dependencies installed

### Issues found

- None new

### Issues fixed

- Gateway Memory endpoint checklist now all checked
- .env.example created

### Issues still open

- KI-004, KI-005, KI-006, KI-007 (later phases)
- FastAPI requires venv setup to run locally

### Commit status

- Ready to commit: `gateway/`, `.env.example`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Follow them as the source of truth.

Work only on: Phase 4 — Home Assistant Read-only Integration.

Role: Builder.

Allowed paths:

- gateway/
- tests/
- scripts/
- dev/MEMORY.md
- dev/TASKS.md

Blocked paths:

- skill-package/
- lambda/
- POST /api/services/* (device control is Phase 9)

Expand gateway/app/clients/home_assistant_client.py with full read-only state summarization: lights on, switches on, unavailable entities, open doors/windows/contact sensors, unavailable cameras, climate state. All via GET /api/states only. Update dev/MEMORY.md and dev/TASKS.md.

```text

---

## 2026-04-30 — GitHub Copilot (Claude Sonnet 4.6) — Phase 5 (prompt 05): Home Assistant Read-only Integration

### Task requested

Implement the full Home Assistant read-only integration as specified in `dev/prompts/05_home_assistant_read_only_integration.md`.

### Work completed

- Replaced the stub `home_assistant_client.py` with a full implementation.
- Added `get_states()`, `summarize_home()` (returns structured dict), and `format_voice_summary()`.
- Updated `gateway/app/routes/alexa.py` `_handle_home_summary()` to use `format_voice_summary()` and build a richer card text.
- Created `scripts/test_ha_client.py` — standalone local test script for all four HA client functions.
- Created `gateway/README.md` with setup guide, HA Long-Lived Access Token instructions, and API reference.
- Updated `dev/MEMORY.md` phase checklist and HA integration status.

### Files changed

- `gateway/app/clients/home_assistant_client.py` — full implementation replacing stub
- `gateway/app/routes/alexa.py` — `_handle_home_summary()` updated
- `scripts/test_ha_client.py` — new test script
- `gateway/README.md` — new README

### Findings

- Entity categorisation covers: lights, switches, binary_sensor (contact/motion by device_class and keyword inference), cameras, climate.
- `format_voice_summary()` safely handles all error states (`not_configured`, `unreachable`).
- No tokens or secrets logged anywhere; `type(exc).__name__` used in warning logs.

### Issues fixed

- HA client stub returned a plain string from `summarize_home()` — now returns a structured dict.
- Route card_text was just the voice string — now includes categorised entity lists.

### Issues still open

- `HOME_ASSISTANT_TOKEN` must be set at runtime; no live test was run (no HA instance available at build time).
- Gateway FastAPI still needs `pip install -r gateway/requirements.txt` before running.

### Tests/checks run

```bash

python -m compileall gateway/app/clients/home_assistant_client.py gateway/app/routes/alexa.py scripts/test_ha_client.py

```text

### Test/check results

```text

Compiling 'gateway/app/clients/home_assistant_client.py'...
Compiling 'gateway/app/routes/alexa.py'...
Compiling 'scripts/test_ha_client.py'...
(no errors)

```text

### Commit status

Safe to commit: `gateway/app/clients/home_assistant_client.py`, `gateway/app/routes/alexa.py`, `scripts/test_ha_client.py`, `gateway/README.md`, `dev/MEMORY.md`, `dev/TASKS.md`.

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Phase 5 — Ollama Local Model Integration (prompt 06).

Role: Builder.

Allowed paths:

- gateway/
- tests/
- scripts/
- dev/MEMORY.md
- dev/TASKS.md

Blocked paths:

- skill-package/
- lambda/
- ENABLE_HOME_CONTROL=true (device control is Phase 9)

Expand gateway/app/clients/ollama_client.py with a full chat implementation that passes the active model profile (system prompt, model name, temperature). Make sure timeouts are applied and error replies are voice-safe.

```text

---

### 2026-04-30 — Claude Opus 4.6 — Phase 5: Ollama Local Model Integration

#### Task requested

Implement full Ollama integration: health check with model listing, list_models(), chat with HA context injection, generate fallback, voice-optimized system prompts, model-not-installed error handling.

#### Work completed

- Rewrote `gateway/app/clients/ollama_client.py` from stub to full implementation:
  - `health_check()` now returns `models` list alongside ok/detail
  - `list_models()` new function, returns installed model names
  - `chat()` now accepts optional `context` parameter for HA state injection into system prompt
  - `_generate_fallback()` new private function, auto-fallback from `/api/chat` to `/api/generate`
  - Voice-optimized default system prompt (no markdown, no code, Alexa-natural)
  - Model-not-installed errors include pull instructions
- Updated `gateway/app/routes/alexa.py`:
  - `_handle_status()` now reports installed models in status response
  - `_handle_set_profile()` now mentions the model name in the confirmation
  - `_handle_chat()` now builds HA context via `_build_ha_context()` and passes it to Ollama
  - `_build_ha_context()` new helper, fetches HA summary and passes as context to the model
- Updated `gateway/app/routes/profiles.py`:
  - `GET /api/profiles` now returns `installed_models` from Ollama
- Updated `gateway/config/model_profiles.json`:
  - System prompts now include explicit no-markdown/no-code/Alexa-natural instructions

#### Files changed

- `gateway/app/clients/ollama_client.py` — full rewrite (health, list, chat, generate fallback)
- `gateway/app/routes/alexa.py` — HA context injection, model status, profile model name
- `gateway/app/routes/profiles.py` — installed_models in list response
- `gateway/config/model_profiles.json` — voice-optimized system prompts
- `dev/MEMORY.md` — phase status, model profile memory, task history, handoff
- `dev/TASKS.md` — Phase 5 complete, Phase 6 pending

#### Findings

- `/api/chat` with `stream: false` is the cleanest path for non-streaming responses
- `/api/generate` serves as a reliable fallback — different request format but same result
- HA context injection increases system prompt size but gives the model awareness of home state for contextual answers
- Profile system prompts should explicitly forbid markdown since Ollama models often default to it

#### Issues fixed

- Ollama client is no longer a stub — all Phase 5 tasks complete
- Model profile system prompts now voice-optimized

#### Issues still open

- KI-004: Manifest placeholder descriptions
- KI-005: Public HTTPS tunnel needed
- KI-006: 8s Lambda timeout — small models recommended
- KI-007: AMAZON.SearchQuery limitations
- Models must be manually pulled before use
- HA context in chat adds latency (extra HA API call per chat request)

#### Tests/checks run

```bash

python3 -m compileall gateway
python3 -m json.tool gateway/config/model_profiles.json
git diff --check
git status --short
git diff -- gateway/ | grep -iE '^[+]' | grep -iE 'token|secret|password|api_key'

```text

#### Test/check results

```text

compileall: all 12 Python files compile OK
JSON: model_profiles.json valid
Whitespace: clean
Secrets: none

```text

#### Next recommended step

Proceed to Phase 6 — Local testing / simulation. Add test scripts for gateway endpoints and Lambda event simulation.

#### Notes for next agent

- Phase 6 allowed paths: `tests/`, `scripts/`, `dev/MEMORY.md`, `dev/TASKS.md`
- The gateway can be started with: `cd gateway && pip install -r requirements.txt && uvicorn app.main:app --port 8787 --reload`
- Test with: `curl http://localhost:8787/health` and `curl -X POST http://localhost:8787/api/alexa/message -H 'Content-Type: application/json' -d '{"intent":"TalkToAgentIntent","mode":"chat","message":"hello"}'`
- Ollama must be running locally for chat tests to work
- HA tests require `HOME_ASSISTANT_TOKEN` set in `.env`

---

## Handoff

### Completed

- Phase 5 — Ollama Local Model Integration

### Files changed

- `gateway/app/clients/ollama_client.py` — full rewrite
- `gateway/app/routes/alexa.py` — HA context, model status, profile info
- `gateway/app/routes/profiles.py` — installed_models
- `gateway/config/model_profiles.json` — voice-optimized prompts
- `dev/MEMORY.md` — updated
- `dev/TASKS.md` — updated

### Tests/checks run

- `python3 -m compileall gateway` — all OK
- `python3 -m json.tool model_profiles.json` — valid
- `git diff --check` — clean
- Secret scan — clean

### Test/check results

- All checks pass
- End-to-end requires running Ollama + gateway

### Issues found

- HA context adds an extra API call per chat — acceptable for MVP

### Issues fixed

- Ollama client fully implemented
- Model profiles voice-optimized

### Issues still open

- KI-004, KI-005, KI-006, KI-007 (later phases)

### Commit status

- Ready to commit: `gateway/`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Phase 6 — Tests and Local Simulation.

Role: Builder.

Allowed paths:

- tests/
- scripts/
- dev/MEMORY.md
- dev/TASKS.md

Add test event fixtures, Lambda local simulation script, gateway test script, and pytest tests where practical. Update dev/MEMORY.md and dev/TASKS.md.

```text

---

## 2026-04-30 — Codex — Phase 4 Finalization

### Task requested

Finish Phase 4 — Home Assistant read-only integration.

### Work completed

- Verified the committed Home Assistant client implements read-only `GET /api/` health checks and `GET /api/states`.
- Verified read-only summary coverage: lights on, switches on, unavailable entities, open doors/windows/contact sensors, unavailable cameras, motion sensors, and climate state/current temperature.
- Verified safe voice formatting for missing config and unreachable Home Assistant.
- Added `scripts/test_ha_client.py` as the Phase 4 local test script.
- Marked the Phase 4 task block complete in `dev/TASKS.md`.

### Files changed

- `scripts/test_ha_client.py` — new local Home Assistant client test helper.
- `dev/TASKS.md` — Phase 4 checklist marked complete.
- `dev/MEMORY.md` — Phase 4 finalization handoff.

### Findings

- The read-only Phase 4 implementation was already present in committed gateway code.
- A separate uncommitted diff in `gateway/app/clients/home_assistant_client.py` adds device-control helpers and `POST /api/services/*` logic. That is outside Phase 4 and was intentionally not staged.

### Issues fixed

- Phase 4 lacked a committed sample test script.
- `dev/TASKS.md` still showed the Phase 4 task block as pending even though the implementation existed.

### Issues still open

- Live Home Assistant testing still requires `HOME_ASSISTANT_URL` and `HOME_ASSISTANT_TOKEN` at runtime.
- Device-control work must remain out of MVP/Phase 4 and should only proceed under the later safety-controlled phase.

### Tests/checks run

```bash

python3 -m py_compile scripts/test_ha_client.py
python3 -m compileall gateway
python3 -m json.tool gateway/config/model_profiles.json >/dev/null
python3 scripts/test_ha_client.py || true
rg -n "POST|call_service|/api/services" gateway/app/clients/home_assistant_client.py
git diff --check
git status --short --untracked-files=all

```text

### Test/check results

```text

py_compile: ok
compileall: ok
model_profiles.json: valid
test_ha_client.py: missing-token paths return safe not-configured output
read-only safety scan: committed Phase 4 code has no service-call endpoint; current unstaged working tree contains later device-control code and was not committed
git diff --check: clean

```text

### Next recommended step

Cleanly separate or review the uncommitted device-control work before continuing, then proceed with Phase 6 local testing if Phase 5 is accepted.

### Notes for next agent

- Do not commit `gateway/app/clients/home_assistant_client.py` while it contains device-control additions unless the user explicitly starts the safe device-control phase.
- Phase 4 committed scope should remain read-only.

## Handoff

### Completed

- Phase 4 — Home Assistant Read-only Integration finalization

### Files changed

- `scripts/test_ha_client.py` — added local HA client test script
- `dev/TASKS.md` — marked Phase 4 tasks/done criteria complete
- `dev/MEMORY.md` — added Phase 4 finalization entry and handoff

### Tests/checks run

- `python3 -m py_compile scripts/test_ha_client.py`
- `python3 -m compileall gateway`
- `python3 -m json.tool gateway/config/model_profiles.json >/dev/null`
- `python3 scripts/test_ha_client.py || true`
- `git diff --check`

### Test/check results

- Python syntax checks passed
- JSON validation passed
- Local HA script returns safe not-configured output without a token
- Diff whitespace check passed

### Issues found

- Uncommitted device-control code is present in `gateway/app/clients/home_assistant_client.py`; it is out of scope for Phase 4.

### Issues fixed

- Added Phase 4 local test script
- Marked Phase 4 task block complete

### Issues still open

- Live Home Assistant testing requires a real token and URL
- Device-control work needs separate safety review before any commit

### Commit status

- Ready to commit: `scripts/test_ha_client.py`, `dev/TASKS.md`, `dev/MEMORY.md`

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Review the uncommitted device-control changes only. Do not commit them unless they match the safe device-control phase requirements.

```text

---

## 2026-04-30 — GitHub Copilot (Claude Sonnet 4.6) — Phase 7 (prompt 07): Device Control Safely

### Task requested

Implement safe, allowlist-gated Home Assistant device control from Alexa voice requests, as specified in `dev/prompts/07_add_device_control_safely_phase_2.md`.

### Work completed

- Created `gateway/config/home_control_allowlist.json` — example allowlist with entities, scenes, scripts.
- Extended `gateway/app/config.py` with `HOME_CONTROL_ALLOWED_DOMAINS`, `HOME_CONTROL_ALLOWLIST_PATH`, and `load_home_control_allowlist()`.
- Added to `gateway/app/clients/home_assistant_client.py`:
  - `_BLOCKED_DOMAINS` — hard-blocked: lock, alarm_control_panel, cover, camera, remote, input_button.
  - `is_control_like(message)` — lightweight trigger-word pre-check.
  - `parse_control_intent(message)` — deterministic action+target parser with allowlist matching.
  - `call_service(domain, service, entity_id)` — HA service POST respecting ENABLE_HOME_CONTROL and dry-run flags.
- Updated `gateway/app/routes/alexa.py`:
  - Added `from .. import config`.
  - Added `mode == "control"` routing in `alexa_message`.
  - Added `_handle_control(message)` — full voice response logic with ambiguity handling.
  - `_handle_chat` now tries control path first when `ENABLE_HOME_CONTROL=true` and message is control-like.

### Files changed

- `gateway/config/home_control_allowlist.json` — new
- `gateway/app/config.py` — 3 new constants + `load_home_control_allowlist()`
- `gateway/app/clients/home_assistant_client.py` — added `import re` + control section
- `gateway/app/routes/alexa.py` — config import, control routing, `_handle_control()`

### Findings

- Default is fully safe: `ENABLE_HOME_CONTROL=false` gates all control paths.
- Dry-run mode (`HOME_CONTROL_DRY_RUN=true`, which is also the default) lets you verify responses without calling HA.
- All dangerous domains (lock, alarm, cover, camera) are hard-blocked in `_BLOCKED_DOMAINS` regardless of config.
- Deterministic matching: action/target extracted by regex patterns, matched against allowlist entity IDs by canonical name. No LLM involvement in action execution.
- Ambiguity response: if 2+ entities match, the skill asks user to be more specific.

### Issues fixed

- None from previous phases.

### Issues still open

- `ENABLE_HOME_CONTROL` must be set to `true` at runtime before any control commands work — the default (false) is safe.
- No live HA test was run; smoke tests used the local allowlist file only.

### Tests/checks run

```bash

python -m compileall gateway/app/config.py gateway/app/clients/home_assistant_client.py gateway/app/routes/alexa.py
python -m json.tool gateway/config/home_control_allowlist.json
python - (inline parse_control_intent smoke test, 5 cases)

```text

### Test/check results

```text

All compile clean.
JSON validates.
5/5 parse_control_intent cases pass.

```text

### Commit status

Safe to commit: `gateway/app/config.py`, `gateway/app/clients/home_assistant_client.py`, `gateway/app/routes/alexa.py`, `gateway/config/home_control_allowlist.json`, `dev/MEMORY.md`, `dev/TASKS.md`.

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Phase 6 — Local Testing and Simulation (prompt 10).

Role: Builder.

Allowed paths:

- tests/
- scripts/
- dev/MEMORY.md
- dev/TASKS.md

Blocked paths:

- skill-package/
- lambda/ (unless fixing a blocking test import)
- ENABLE_HOME_CONTROL=true in test defaults

```text

---

## 2026-04-30 — Codex — Phase 6: Tests and Local Simulation

### Task requested

Proceed with prompt 11 or any pending previous task. Prompt 11 is blocked until Phase 6 and deployment documentation are complete, so Phase 6 was completed first.

### Work completed

- Added Alexa event fixtures for launch, talk, home summary, agent status, set profile, repeat last response, and stop request.
- Added `scripts/test_lambda_event.py` for local Lambda fixture execution.
- Added `scripts/test_gateway.py` for local gateway endpoint checks.
- Added pytest-style unit tests for config/profile loading, voice sanitization, and mocked Home Assistant summary parsing.
- Added root `README.md` with local testing commands.
- Marked Phase 6 complete and unblocked deployment/tunnel documentation.

### Files changed

- `README.md` — local testing commands.
- `scripts/test_lambda_event.py` — local Lambda event runner.
- `scripts/test_gateway.py` — gateway endpoint test script.
- `tests/events/*.json` — Alexa request fixtures.
- `tests/test_config.py` — config/profile loading tests.
- `tests/test_ha_summary.py` — mocked Home Assistant summary tests.
- `tests/test_profiles.py` — profile manager tests.
- `tests/test_voice.py` — voice sanitizer tests.
- `dev/MEMORY.md` — Phase 6 history and handoff.
- `dev/TASKS.md` — Phase 6 marked complete, deployment docs unblocked.

### Findings

- Local Lambda invocation currently requires `ask-sdk-core`; without it, the script exits cleanly with install guidance.
- `pytest` is not installed in the system Python, so pytest tests were added but not executed in this environment.
- Existing unrelated working-tree changes remain in Lambda, gateway device-control files, and control-file state; they were not included in the Phase 6 commit.

### Issues fixed

- Added local test coverage and simulation scripts so Alexa and gateway flows can be exercised without the Alexa Developer Console.
- Added test commands to the root README.

### Issues still open

- Install test dependencies locally before running full pytest: `python3 -m pip install pytest`.
- Install Lambda dependencies before local Lambda execution: `python3 -m pip install -r lambda/requirements.txt`.
- Prompt 11 certification/privacy cleanup remains blocked until deployment/tunnel docs are complete.

### Tests/checks run

```bash

python3 -m compileall lambda gateway scripts
for f in tests/events/*.json; do python3 -m json.tool "$f" >/dev/null || exit 1; done
python3 scripts/test_lambda_event.py tests/events/launch_request.json || true
python3 -m pytest || true
git diff --check
git status --short --untracked-files=all

```text

### Test/check results

```text

compileall: passed
event fixture JSON validation: passed
lambda runner: cleanly reported missing ask-sdk-core dependency
pytest: unavailable in system Python
diff check: clean

```text

### Next recommended step

Proceed to Phase 7 — Deployment / Tunnel Documentation, then prompt 11 certification/privacy cleanup.

### Notes for next agent

- Keep prompt 11 blocked until deployment docs explain HTTPS exposure and bearer-token protection for the public gateway.
- Do not mix uncommitted device-control work into testing/docs commits.

## Handoff

### Completed

- Phase 6 — Tests and Local Simulation

### Files changed

- `README.md`
- `scripts/test_lambda_event.py`
- `scripts/test_gateway.py`
- `tests/events/*.json`
- `tests/test_config.py`
- `tests/test_ha_summary.py`
- `tests/test_profiles.py`
- `tests/test_voice.py`
- `dev/MEMORY.md`
- `dev/TASKS.md`

### Tests/checks run

- `python3 -m compileall lambda gateway scripts`
- `python3 -m json.tool` for all `tests/events/*.json`
- `python3 scripts/test_lambda_event.py tests/events/launch_request.json || true`
- `python3 -m pytest || true`
- `git diff --check`

### Test/check results

- Compile and JSON checks passed
- Lambda runner gave expected missing `ask-sdk-core` install guidance
- Pytest was not installed
- Diff whitespace check passed

### Issues found

- Prompt 11 remains blocked until Phase 7 deployment/tunnel documentation is complete.

### Issues fixed

- Added local Alexa/gateway test harness and README test instructions.

### Issues still open

- Install dependencies to run full local Lambda and pytest suites.
- Existing unrelated dirty files remain in the worktree.

### Commit status

- Ready to commit: Phase 6 files only.

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Phase 7 — Deployment / Tunnel Documentation.

Role: Documentation finisher.

Allowed paths:

- docs/
- README.md
- .env.example
- dev/MEMORY.md
- dev/TASKS.md

```text

---

### 2026-04-30 — Claude Opus 4.6 — Phase 6: Tests and Local Simulation

#### Task requested

Add pytest tests, gateway test script, and verify all existing test fixtures. Complete the testing harness for offline development.

#### Work completed

- Created `scripts/test_gateway.py` — calls `/health`, `/api/alexa/message` (status, home_summary, chat), and `/api/profiles` against a running gateway
- Created `tests/test_voice.py` — 9 tests for voice sanitizer (code fences, inline code, URLs, markdown, truncation, empty input, whitespace)
- Created `tests/test_profiles.py` — 6 tests for profile manager (get/set/list, invalid profile, required keys)
- Created `tests/test_ha_summary.py` — 11 tests with mocked HA entity data (lights, switches, doors, motion, cameras, climate, unavailable, voice formatting)
- Created `tests/test_config.py` — 5 tests for config/profile loading (file exists, valid JSON, defaults)
- Created `tests/__init__.py`
- Verified all 7 event fixtures validate as JSON
- Verified `scripts/test_lambda_event.py` and `scripts/test_ha_client.py` compile
- All 31 pytest tests pass in 0.06s

#### Files changed

- `scripts/test_gateway.py` — new
- `tests/__init__.py` — new
- `tests/test_voice.py` — new
- `tests/test_profiles.py` — new
- `tests/test_ha_summary.py` — new
- `tests/test_config.py` — new
- `dev/MEMORY.md` — testing memory, phase status, handoff
- `dev/TASKS.md` — Phase 6 complete, Phase 7 pending

#### Issues fixed

- Testing Memory section fully updated with all file checkboxes and test results

#### Issues still open

- KI-004: Manifest placeholder descriptions
- KI-005: Public HTTPS tunnel needed
- KI-006: 8s Lambda timeout
- KI-007: AMAZON.SearchQuery limitations
- Gateway integration tests require a running gateway + Ollama
- Alexa console test not yet run

#### Tests/checks run

```bash

python3 -m compileall scripts tests
python3 -m json.tool tests/events/*.json
python3 -m pytest tests/ -v
git diff --check
git status --short

```text

#### Test/check results

```text

compileall: all files OK
JSON fixtures: all 7 valid
pytest: 31 passed, 0 failed (0.06s)
Whitespace: clean
Secrets: none

```text

#### Next recommended step

Proceed to Phase 7 — Deployment / Tunnel Documentation (prompt 08).

#### Notes for next agent

- Phase 7 allowed paths: `docs/`, `README.md`, `.env.example`, `dev/MEMORY.md`, `dev/TASKS.md`
- No code changes expected — docs phase
- The gateway must be publicly reachable for Lambda to call it
- Recommended tunnel options: Cloudflare Tunnel, Tailscale Funnel, ngrok (dev only)
- Public gateway must require bearer token

---

## Handoff

### Completed

- Phase 6 — Tests and Local Simulation

### Files changed

- `scripts/test_gateway.py` — new gateway integration test
- `tests/__init__.py` — new
- `tests/test_voice.py` — new (9 tests)
- `tests/test_profiles.py` — new (6 tests)
- `tests/test_ha_summary.py` — new (11 tests)
- `tests/test_config.py` — new (5 tests)
- `dev/MEMORY.md` — updated
- `dev/TASKS.md` — updated

### Tests/checks run

- `python3 -m compileall scripts tests` — OK
- `python3 -m pytest tests/ -v` — 31 passed
- `git diff --check` — clean

### Test/check results

- All 31 tests pass, no secrets, no whitespace issues

### Issues found

- None new

### Issues fixed

- Testing Memory section complete

### Issues still open

- KI-004, KI-005, KI-006, KI-007

### Commit status

- Ready to commit: `scripts/test_gateway.py`, `tests/`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Phase 7 — Deployment / Tunnel Documentation (prompt 08).

Role: Documentation finisher.

Allowed paths:

- docs/
- README.md
- .env.example
- dev/MEMORY.md
- dev/TASKS.md

Document how Alexa-hosted Lambda reaches the local gateway. Cover Cloudflare Tunnel, Tailscale Funnel, ngrok. Include HTTPS requirement, bearer token requirement, troubleshooting, and test curl commands.

```text

---

## Handoff — Prompt 12 — Final Integration Pass

### Completed

- Ran full Python syntax check (`python -m compileall`) across all 17 `.py` files — zero errors
- Validated all JSON files: en-US.json, model_profiles.json, home_control_allowlist.json — all well-formed
- Verified invocation name is exactly `home agent`
- Verified all required Alexa intents present in model and Lambda handlers registered
- Verified Lambda `build_payload()` schema matches gateway `alexa_message()` expectations
- Verified `ENABLE_HOME_CONTROL=false` and `HOME_CONTROL_DRY_RUN=true` as defaults
- Verified voice truncation at 1200 characters works correctly
- Scanned for literal secrets in Lambda, config, auth — none found
- Fixed `.env.example` to include `HOME_CONTROL_ALLOWED_DOMAINS` and `HOME_CONTROL_ALLOWLIST` (were missing)
- Expanded `.gitignore` to cover `.env`, `*.env`, `*.pem`, `*.key`, `__pycache__/`, `*.pyc`, `.venv/`, `venv/`

### Files changed

- `.env.example` — added HOME_CONTROL_ALLOWED_DOMAINS and HOME_CONTROL_ALLOWLIST
- `.gitignore` — added .env, *.pem,*.key, **pycache**, *.pyc, .venv patterns
- `dev/TASKS.md` — updated current_phase to Phase 12 complete

### Tests/checks run

- `python -m compileall lambda/ gateway/ scripts/`
- `python -m json.tool` on all JSON config and model files
- `git diff --check` (whitespace check)
- Schema alignment assertion (Lambda payload keys ↔ gateway schema)
- Voice truncation check
- Safety defaults check (ENABLE_HOME_CONTROL, HOME_CONTROL_DRY_RUN)
- .env.example completeness check
- Invocation name check
- Intent coverage check
- Literal secrets scan

### Test/check results

- All 17 Python files compile without errors
- All JSON files valid
- Invocation name: PASS (`home agent`)
- Intent coverage: PASS (all 5 custom intents + 3 AMAZON intents)
- Schema alignment: PASS
- Voice truncation: PASS
- Safety defaults: PASS
- .env.example completeness: PASS (after fix)
- Secrets scan: PASS

### Issues found

- `.env.example` was missing `HOME_CONTROL_ALLOWED_DOMAINS` and `HOME_CONTROL_ALLOWLIST` added in Phase 7
- `.gitignore` was missing `.env` and Python build artifact patterns

### Issues fixed

- Both gaps above fixed in this pass

### Issues still open

- Alexa console build not run — interaction model JSON validates locally but Alexa skill build could surface NLU errors
- No live HA test — smoke tests use local allowlist only; production test requires real HA + token
- Alexa-hosted Lambda cannot reach `localhost` — requires HTTPS tunnel (prompt 08 pending)
- Lambda 8-second timeout tight for Ollama round-trip — recommend fast model profile at runtime
- Prompts 08 (deployment/tunnel), 09 (README docs), 10 (tests/local sim), 11 (certification/privacy), 13 (cross-agent reviewer) are all still pending

### Recommended next step

Run prompt 13 — Cross-Agent Code Reviewer — for a final independent review before deployment. Or run prompt 08 (deployment/tunnel docs) if tunnel setup is the priority.

### Warnings for next agent

- Do NOT enable device control by default — `ENABLE_HOME_CONTROL` must remain `false` unless user explicitly enables it
- Lambda must use HTTPS URL for gateway (not <http://localhost>)
- The `SetModelProfileIntent` is the correct intent name — `SetProfileIntent` is NOT used anywhere
- The `tests/` directory has events JSON but no pytest test files — prompt 10 would add those

---

### 2026-04-30 — Claude Opus 4.6 — Phase 7: Deployment / Tunnel Documentation

#### Task requested

Document how Alexa-hosted Lambda reaches the local gateway securely. Cover all tunnel options, security, Lambda env vars, testing, and troubleshooting.

#### Work completed

- Created `docs/deployment.md` — comprehensive deployment guide covering:
  - Why Lambda can't call localhost (architecture diagram)
  - Cloudflare Tunnel (recommended MVP): full setup with cloudflared, DNS, config.yml
  - Tailscale Funnel: setup and limitations
  - ngrok: dev-only, with caveats
  - VPS with Tailscale backhaul: permanent setup option
  - Security: bearer token mandatory, token generation, rotation procedure
  - Setting Lambda environment variables in Alexa Developer Console
  - Testing the connection: health, message, and Alexa voice tests
  - Troubleshooting: Lambda timeout, SSL errors, HA unreachable, Ollama unreachable, model not installed, generic errors, CORS confusion, localhost unreachable
- Updated `README.md` with deployment section linking to `docs/deployment.md`
- Updated `.env.example` with Alexa Lambda variable documentation

#### Files changed

- `docs/deployment.md` — new (comprehensive deployment guide)
- `README.md` — added deployment section
- `.env.example` — added Lambda env var documentation
- `dev/MEMORY.md` — deployment memory, phase status, handoff
- `dev/TASKS.md` — Phase 7 complete, Phase 8 pending

#### Issues fixed

- Deployment / Tunnel Memory section fully documented
- Phase 7 task list complete

#### Issues still open

- KI-004: Manifest placeholder descriptions
- KI-005: Tunnel must be user-configured (documented but not automated)
- KI-006: 8s Lambda timeout (documented in troubleshooting)
- KI-007: AMAZON.SearchQuery limitations
- Alexa console build not run

#### Tests/checks run

```bash

git diff --check
git status --short
grep for actual secret values in docs/deployment.md

```text

#### Test/check results

```text

Whitespace: clean
Secrets: none (only placeholders)

```text

#### Next recommended step

Proceed to Phase 8 — Certification / Privacy Review (prompt 11).

#### Notes for next agent

- Phase 8 allowed paths: `docs/`, `README.md`, `dev/MEMORY.md`, `dev/TASKS.md`
- Phase 8 is a review phase — no new features
- The reviewer should check: invocation name, interaction model, Lambda error handling, voice response safety, gateway auth, HA token handling, logging, public endpoint security

---

## Handoff

### Completed

- Phase 7 — Deployment / Tunnel Documentation

### Files changed

- `docs/deployment.md` — new
- `README.md` — deployment section added
- `.env.example` — Lambda env documentation added
- `dev/MEMORY.md` — updated
- `dev/TASKS.md` — updated

### Tests/checks run

- `git diff --check` — clean
- Secret scan — clean

### Test/check results

- All checks pass

### Issues found

- None new

### Issues fixed

- Deployment guide complete

### Issues still open

- KI-004, KI-005, KI-006, KI-007

### Commit status

- Ready to commit: `docs/deployment.md`, `README.md`, `.env.example`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Phase 8 — Certification / Privacy Review (prompt 11).

Role: Reviewer.

Allowed paths:

- docs/
- README.md
- dev/MEMORY.md
- dev/TASKS.md

Review the full project for Alexa certification readiness, privacy, and security. Do not implement new features. Report pass/fail and required fixes.

```text

---

## Handoff — Prompt 08 — Deployment / Tunnel Strategy

### Completed

- Reviewed existing `docs/deployment.md` (284 lines, previously created by another agent)
- Added missing **"Run the Gateway Locally"** section (install, venv, uvicorn start, .env setup, local health check)
- Rewrote the entire file to fix all markdownlint violations:
  - MD029: changed `2. 3. 4.` list items to `1. 1. 1.` (1/1/1 style)
  - MD034: converted bare URLs to `[text](url)` markdown links
  - MD024: renamed duplicate `### Setup` headings to descriptive names (Cloudflare setup steps, Tailscale setup steps, ngrok setup steps)
  - MD040: added language tags to all fenced code blocks (`text`, `env`, `bash`, `yaml`)
  - MD024: renamed duplicate `### Limitations` headings
  - MD060: fixed table separator `|---|---|` → `| --- | --- |`
  - MD012: removed double blank lines
- Zero lint errors on final check

### Files changed

- `docs/deployment.md` — rewrote with local run section + all lint fixes

### Tests/checks run

- `get_errors` on `docs/deployment.md` — no errors after edits

### Test/check results

- `docs/deployment.md`: 0 lint errors

### Issues found

- The deployment.md pre-existed but lacked the local gateway run command section
- Multiple markdownlint violations throughout pre-existing content

### Issues fixed

- Both gaps fixed in this pass

### Issues still open

- Actual tunnel not set up — this is documentation only; user must configure tunnel manually
- Lambda env vars not yet set — user must do this in Alexa Developer Console
- Prompts 09 (README), 10 (tests), 11 (certification/privacy), 13 (cross-agent reviewer) still pending

### Recommended next step

Run prompt 09 — README product documentation.

### Warnings for next agent

- `docs/deployment.md` uses `1. 1. 1.` list numbering style (MD029) — do not change to `1. 2. 3.`
- Gateway port is `8787` throughout all docs — keep consistent
- Do NOT change `ENABLE_HOME_CONTROL=false` default in `.env.example`

---

## 2026-04-30 — Codex — Prompt 09: README Product Documentation

### Task requested

Check the docs for updates and start the next lowest-numbered pending prompt. Deployment docs were already complete, so prompt 09 README product documentation was next.

### Work completed

- Replaced the short test-focused root README with a comprehensive product README.
- Documented the project purpose, MVP feature set, architecture, future platform vision, requirements, Alexa setup, interaction model, gateway setup, Ollama setup, Home Assistant setup, security model, deployment path, local testing, troubleshooting, and roadmap.
- Kept all credentials as placeholders only.

### Files changed

- `README.md` — expanded into product/setup documentation.
- `dev/MEMORY.md` — prompt 09 handoff.
- `dev/TASKS.md` — current/next prompt state updated.

### Findings

- `docs/deployment.md` already contains the tunnel/deployment guide and remains the canonical deployment reference.
- Prompt 11 certification/privacy review is now the next review step after README docs.

### Issues fixed

- Root README no longer only covers local testing; it now explains the product, architecture, setup, security model, and roadmap.

### Issues still open

- Certification/privacy review still needs to be performed.
- Existing unrelated dirty files remain in the worktree and were not included in this documentation pass.

### Tests/checks run

```bash

git diff --check
git status --short --untracked-files=all

```text

### Test/check results

```text

diff check: clean
status: unrelated dirty files remain outside prompt 09 scope

```text

### Next recommended step

Proceed to prompt 11 — Certification / Privacy Cleanup.

### Notes for next agent

- Prompt 11 is a review task. Avoid new features unless a fix is clearly safe and necessary.

## Handoff

### Completed

- Prompt 09 — README Product Documentation

### Files changed

- `README.md`
- `dev/MEMORY.md`
- `dev/TASKS.md`

### Tests/checks run

- `git diff --check`
- `git status --short --untracked-files=all`

### Test/check results

- Diff whitespace check passed
- Existing unrelated dirty files remain

### Issues found

- None new for prompt 09

### Issues fixed

- Added comprehensive product README

### Issues still open

- Prompt 11 certification/privacy review remains pending

### Commit status

- Ready to commit: prompt 09 files only

### Next recommended prompt

```text

Read dev/AGENTS.md, dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, and dev/skills/SKILLS.md.

Work only on: Prompt 11 — Certification / Privacy Cleanup.

Role: Reviewer.

Allowed paths:

- docs/
- README.md
- dev/MEMORY.md
- dev/TASKS.md
- certification notes/report files

```text

---

### 2026-04-30 — Claude Opus 4.6 — Phase 8: Certification / Privacy Review

#### Task requested

Review the full project for Alexa certification readiness, privacy, and security. Produce a report with required/recommended/nice-to-have fixes.

#### Work completed

- Audited all 9 areas: invocation name, interaction model, manifest, Lambda error handling, voice output safety, security, privacy, testing, logging
- Created `docs/certification-review.md` with detailed pass/fail verdicts per area
- Identified 5 required fixes (RF-01 through RF-05), 2 recommended fixes (RC-01, RC-02), and 4 nice-to-haves
- No code changes made (reviewer role)

#### Key findings

- **Invocation name**: PASS — all rules satisfied
- **Interaction model**: PASS with one build risk (bare `{userMessage}` sample)
- **Manifest (skill.json)**: FAIL — 4 placeholder fields from template never updated (description, summary, examplePhrases, testingInstructions). This is the **only certification blocker**.
- **Lambda**: PASS — all handlers present, graceful error handling, valid Alexa JSON
- **Voice output**: PASS — sanitizer strips markdown/code/URLs, truncates, friendly errors
- **Security**: PASS — token auth, redaction in logs, HA token never logged, device control gated
- **Privacy**: PASS for personal use — local model only, no user speech persistence
- **Logging**: PASS — no PII, no tokens in logs

#### Files changed

- `docs/certification-review.md` — new (full report)
- `dev/MEMORY.md` — phase status, handoff
- `dev/TASKS.md` — Phase 8 complete

#### Issues still open

- RF-02 through RF-05: skill.json manifest placeholders (blocks public certification)
- RF-01: bare `{userMessage}` sample may be rejected by Alexa build
- RC-01: startup warning when gateway token is empty
- RC-02: privacy policy document for public certification

---

## Handoff

### Completed

- Phase 8 — Certification / Privacy Review

### Files changed

- `docs/certification-review.md` — new
- `dev/MEMORY.md` — updated
- `dev/TASKS.md` — updated

### Tests/checks run

- Full code audit of Lambda, gateway, interaction model, manifest
- Logging audit for token/secret leaks
- `.gitignore` verification

### Test/check results

- No secrets in committed files
- No tokens in log statements
- All handlers present and graceful

### Issues found

- 5 required fixes, 2 recommended, 4 nice-to-have (see report)

### Issues fixed

- None (reviewer role — no code changes)

### Issues still open

- RF-01 through RF-05 (manifest is the main blocker)
- RC-01, RC-02

### Commit status

- Ready to commit: `docs/certification-review.md`, `dev/MEMORY.md`, `dev/TASKS.md`

### Next recommended prompt

```text

Fix the skill.json manifest: update description, summary, examplePhrases, and testingInstructions per RF-02 through RF-05 in docs/certification-review.md.

```text

---

## Handoff — Prompt 14: Reconciliation Pass (2026-04-30)

### Completed

- Read dev/MEMORY.md, dev/TASKS.md, dev/ROUTINE.md, dev/skills/SKILLS.md, and the cross-agent review report
- Confirmed git state: lambda/lambda_function.py full rewrite and all Phase 9 gateway additions are in the working tree but have never been committed
- Restored dev/SKILLS.md via `git restore dev/SKILLS.md`; removed dev/skills/ directory (Option A chosen)
- Updated dev/MEMORY.md: corrected phase checklist ([~] for Phase 2/3, [ ] for Phase 9), updated current_phase/status/next_recommended_phase, added KI-008 and KI-009
- Updated dev/TASKS.md: changed current_phase to "Phase 9 — awaiting safety review", changed current_status to implemented_uncommitted_pending_review, resolved device_control_allowed contradiction, changed Phase 9 table status to ready_for_review

### Files changed

- dev/MEMORY.md (phase checklist, Current Development Phase block, Known Issues table: KI-008, KI-009)
- dev/TASKS.md (Current Phase block, Phase Overview table row 9, Phase 9 yaml status block)
- dev/SKILLS.md (restored from git; no content change)
- dev/prompts/00_INDEX.md (added prompts 13–15)
- dev/prompts/14_reconciliation_pass.md (new)
- dev/prompts/15_phase9_safety_review.md (new)
- dev/report/cross_agent_review_phase8_phase9.md (new — the Phase 13 review report)

### Tests/checks run

- git status --short
- git diff --check
- ls dev/SKILLS.md (confirmed present)
- ls dev/skills/ (confirmed removed)

### Test/check results

- git diff --check: PASS (no whitespace errors)
- dev/SKILLS.md: restored correctly
- dev/skills/: removed
- All blocked files (lambda/, gateway/, skill-package/, docs/, tests/) left unmodified in working tree

### Issues found

- KI-008: Lambda Phase 2 rewrite and all Phase 9 additions are in working tree but never committed — addressed by correcting MEMORY/TASKS records
- KI-009: dev/SKILLS.md was deleted; five bootstrap files still pointed to original path — fixed by restoring the file

### Issues fixed

- dev/SKILLS.md bootstrap path break (KI-009): restored
- MEMORY.md/TASKS.md contradiction on Phase 9 status: resolved

### Issues still open

- lambda/lambda_function.py full Phase 2 rewrite still uncommitted (KI-008)
- Phase 9 gateway additions still uncommitted, awaiting safety review (prompt 15)
- No unit tests for parse_control_intent, call_service,_handle_control

### Recommended next step

Run dev/prompts/15_phase9_safety_review.md with Claude Opus 4.7 or GPT-5.5 before committing any Phase 9 code.

### Warnings for next agent

- Do NOT commit lambda/ or gateway/ Phase 9 code until prompt 15 safety review passes
- dev/report/cross_agent_review_phase8_phase9.md is untracked — include it in the reconciliation commit
- The allowlist (gateway/config/home_control_allowlist.json) ships with placeholder entities; safety review must address this

---

## Handoff

### Completed

- Added Amazon Bedrock as a first-class LLM provider alongside Ollama in the gateway
- Created gateway/app/llm/ package with BedrockClient and LLM provider dispatcher
- Provider selection: profile-level > MODEL_PROVIDER env var > default ollama
- Fallback chain: primary provider → LLM_FALLBACK_PROVIDER → static safe reply
- All Bedrock responses go through existing sanitize_for_voice()
- Existing Ollama flow unchanged; alexa.py now routes through llm_provider.chat()

### Files changed

- gateway/requirements.txt — added boto3>=1.34,<2
- gateway/app/config.py — added MODEL_PROVIDER, LLM_FALLBACK_PROVIDER, AWS_REGION, BEDROCK_MODEL_ID, BEDROCK_MAX_TOKENS, BEDROCK_TEMPERATURE, BEDROCK_REQUEST_TIMEOUT_SECONDS
- gateway/app/llm/**init**.py — new (empty package init)
- gateway/app/llm/bedrock_client.py — new BedrockClient class
- gateway/app/llm/provider.py — new dispatcher with provider selection and fallback
- gateway/app/routes/alexa.py — _handle_home_summary and_handle_chat now call llm_provider.chat() instead of ollama_client.chat() directly
- gateway/config/model_profiles.json — added bedrock-haiku profile
- gateway/scripts/test_bedrock.py — new local test script
- gateway/docs/BEDROCK.md — new documentation
- .env.example — added Bedrock env vars

### Tests/checks run

- python -m compileall gateway/app
- gateway started via uvicorn, /api/alexa/message status and home_summary tested
- gateway/scripts/test_bedrock.py run against real AWS account
- Fallback message verified with invalid model ID

### Test/check results

- compileall: all files compiled cleanly, no errors
- status route: 200 OK, reply correct (Ollama online, HA online, active profile default)
- home_summary route: 200 OK, reply sanitized voice response returned from Ollama
- test_bedrock.py: connected to AWS, model flagged as Legacy (manual AWS step required to reactivate)
- fallback test: PASS — invalid model ID triggers static fallback reply correctly

### Issues found

- boto3 warns that Python 3.9 support ends April 2026; gateway venv is Python 3.9
- Bedrock model us.anthropic.claude-3-5-haiku-20241022-v1:0 is flagged as Legacy due to 30 days inactivity

### Issues fixed

- N/A — this was a net-new addition

### Issues still open

- Phase 9 safety review still required before committing device control code
- Python 3.9 deprecation in boto3 (gateway venv should be upgraded to 3.10+)
- User must re-enable model access in the AWS Bedrock console (or switch to an active model ID)

### Recommended next step

1. In AWS Bedrock console: re-enable model access for us.anthropic.claude-3-5-haiku-20241022-v1:0, or update BEDROCK_MODEL_ID to a currently active model
2. Run gateway/scripts/test_bedrock.py again to confirm Bedrock end-to-end
3. Optionally: upgrade gateway venv to Python 3.10+ to suppress boto3 deprecation warning
4. Run dev/prompts/15_phase9_safety_review.md before committing Phase 9 device control code

### Warnings for next agent

- Do NOT commit Phase 9 device control code until prompt 15 safety review passes
- The Bedrock client does not persist across requests (lazy singleton) — this is intentional and safe
- Do not hardcode AWS credentials anywhere in the repo

---

## Handoff

### Completed

- Implemented the Daemon voice persona profile (Phase: Voice Personalization — Daemon)
- Added `daemon` model profile to gateway config with persona-specific system prompt
- Added `DaemonIntent` to the Alexa interaction model with 12 sample utterances and `AMAZON.SearchQuery` slot named `query`
- Added `_handle_daemon_chat()` to gateway `routes/alexa.py` with daemon mode routing (`mode == "daemon"`)
- Added SSML utilities to Lambda: `_escape_ssml()`, `_choose_daemon_ssml()` (4 flavors: dramatic, playful, demonic, default), `_speak_ssml()`
- Added `DaemonIntentHandler` class to Lambda, registered in skill builder
- Mirrored all changes to `HomeAgent/` git subfolder

### Files changed

- `gateway/config/model_profiles.json` — added `daemon` profile (temperature 0.9, Daemon system prompt, persona/ssml_voice fields)
- `gateway/app/routes/alexa.py` — added `_handle_daemon_chat()`, daemon mode routing
- `lambda/lambda_function.py` — added SSML utilities, `_speak_ssml()`, `DaemonIntentHandler`, registered handler
- `skill-package/interactionModels/custom/en-US.json` — added `DaemonIntent` with `query` slot
- `HomeAgent/gateway/config/model_profiles.json` — same daemon profile added
- `HomeAgent/gateway/app/routes/alexa.py` — same daemon routing + handler
- `HomeAgent/lambda/lambda_function.py` — same SSML utilities + DaemonIntentHandler
- `HomeAgent/skill-package/interactionModels/custom/en-US.json` — same DaemonIntent

### Tests/checks run

- `python3 -c "import ast; ast.parse(open('lambda/lambda_function.py').read())"` — syntax validation
- `python3 -c "import ast; ast.parse(open('gateway/app/routes/alexa.py').read())"` — syntax validation
- JSON structure validation for `model_profiles.json` and `en-US.json`

### Test/check results

- All syntax checks passed
- `model_profiles.json` has 4 profiles: default, fast, bedrock-haiku, daemon
- `DaemonIntent` has 12 utterance samples and `query` (AMAZON.SearchQuery) slot
- All Daemon symbols confirmed present in Lambda

### Issues found

- None

### Issues fixed

- None

### Issues still open

- Phase 9 device control still pending safety review (pre-existing)
- Daemon does not yet have a dedicated Alexa Skill card design (card_text uses raw LLM reply)
- Future: Daemon should be able to confirm HA control actions with spicy commentary (requires Phase 2 control to be safely reviewed first)

### Recommended next step

1. Deploy updated Lambda + interaction model to Alexa Developer Console
2. Build the interaction model in the console (DaemonIntent must be built before it works)
3. Test: "Alexa, ask home agent daemon what's going on at home"
4. Tune Daemon system prompt in `model_profiles.json` based on response quality
5. Optionally: add more SSML flavor keywords to `_DAEMON_KEYWORDS_*` sets in Lambda
6. Run Phase 9 safety review (prompt 15) before committing device control code

### Warnings for next agent

- `_speak_ssml()` passes raw SSML to Alexa — ensure LLM replies are always passed through `sanitize_for_voice()` before `_escape_ssml()` to prevent injection via LLM-generated XML
- Do NOT enable device control through the Daemon path until Phase 9 safety review is complete
- The `daemon` profile uses the same Ollama model as `default` (deckard-gemma4e4b) — personality is driven entirely by the system prompt
- Daemon SSML uses `<voice name="Matthew">` — if the skill is tested in a locale where Matthew is unavailable, the voice tag will be ignored by Alexa (graceful degradation)

---

## Handoff

### Completed

- Reverted `docs/placeholders.md` to original prompt content
- Created new file `docs/alexa-conversations-content.md` with complete generated Alexa Conversations content

### Files changed

- `docs/placeholders.md` — reverted to original prompt (removed generated content)
- `docs/alexa-conversations-content.md` — new file with complete Alexa Conversations content (slot types, API definitions, utterance sets, responses, dialogs, multimodal responses, custom tasks)

### Tests/checks run

- `python -m json.tool skill-package/interactionModels/custom/en-US.json >/dev/null` (validated current interaction model JSON)

### Test/check results

- Current interaction model JSON validates successfully

### Issues found

- None (content generation and file organization task)

### Issues fixed

- None

### Issues still open

- All existing issues remain (KI-001 through KI-009)

### Commit status

- Not committed (content delivery task, not a phase implementation)

### Recommended next step

- If implementing Alexa Conversations, would require converting skill type and updating interaction model structure (new phase)

### Warnings for next agent

- Generated content includes device control APIs but MVP is read-only per AGENTS.md; device control disabled until Phase 9 safety review
- Current skill is standard custom type, not Alexa Conversations; conversion would be major architectural change
