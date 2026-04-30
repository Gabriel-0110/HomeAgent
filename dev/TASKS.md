# TASKS.md — Home Agent Active Task Queue

## Purpose

`TASKS.md` is the project manager file for all coding agents.

Every agent must read these files before doing any work:

1. `AGENTS.md`
2. `MEMORY.md`
3. `TASKS.md`
4. `ROUTINE.md`
5. `SKILLS.md`, when the task touches a listed skill area

This file answers:

- What phase are we in?
- What is allowed right now?
- What is blocked?
- What checks must run?
- What should the agent commit?
- What should the next agent do?

---

## Current Phase

```yaml
current_phase: Phase 9 — Device Control (awaiting safety review)
current_status: implemented_uncommitted_pending_review
last_completed_phase: Phase 8 — Certification / Privacy Review (committed e193ef1)
next_allowed_phase: Phase 9 safety review (prompt 15)
device_control_allowed: implemented_disabled_by_default_pending_review  # ENABLE_HOME_CONTROL=false; code in working tree NOT YET COMMITTED; safety review required before commit
```

---

## Global Rules

### One phase per agent run

Agents must work on exactly one phase per run.

Do not implement multiple phases unless the user explicitly says so.

Bad:

```text
Implement the whole Alexa skill, gateway, Home Assistant integration, Ollama integration, tests, and docs.
```

Good:

```text
Work only on Phase 2 — Alexa-hosted Python Lambda.
```

---

### Role-based workflow

Use roles, not just models.

| Role | Responsibility | Recommended models |
|---|---|---|
| Architect | Planning, phase design, risk identification | GPT-5.5, Claude Opus 4.6 |
| Builder | Implementation for a single phase | GPT-5.4, GPT-5.5, Claude Sonnet 4.6 |
| Reviewer | Review another agent's work | GPT-5.5, Claude Opus 4.6 |
| Safety reviewer | Smart-home control, privacy, release review | Claude Opus 4.7, GPT-5.5 |
| Documentation finisher | README, setup guides, docs cleanup | Claude Sonnet 4.6, GPT-5.4 |

The same agent should not be the only reviewer of its own high-risk work.

---

### Required handoff block

At the end of every task, every agent must output and append a handoff block to `MEMORY.md`.

Required format:

```md
## Handoff

### Completed
-

### Files changed
-

### Tests/checks run
-

### Test/check results
-

### Issues found
-

### Issues fixed
-

### Issues still open
-

### Commit status
-

### Next recommended prompt
-
```

---

### Do-not-touch boundaries

Every phase has allowed paths and blocked paths.

Agents must not edit files outside the allowed paths unless:

1. The task explicitly requires it, or
2. The agent explains why it is required, and
3. The change is small and directly related.

If unsure, stop and report the issue.

---

### Required checks before stopping

Agents must run the checks relevant to the files they changed.

Recommended checks:

#### Markdown

```bash
# Basic existence/readability check
ls -la *.md docs/*.md 2>/dev/null || true
```

#### JSON

```bash
python -m json.tool path/to/file.json >/dev/null
```

#### Python syntax

```bash
python -m py_compile path/to/file.py
```

or:

```bash
python -m compileall path/to/package
```

#### Tests

```bash
pytest
```

if tests exist and dependencies are installed.

#### Git safety

```bash
git status --short
git diff --stat
git diff --check
```

#### Secret safety

Before committing, inspect the diff for secrets:

```bash
git diff
git diff --cached
```

Never commit `.env`, tokens, credentials, private keys, tunnel tokens, or Home Assistant long-lived access tokens.

---

### Commit rule

At the end of each task, the agent should commit changes only if safe.

Safe means:

- The change is scoped to the requested phase.
- No secrets are present.
- Checks were run or the reason they could not run is documented.
- `MEMORY.md` was updated.
- The commit message clearly names the phase/task.

If safe, commit with a message like:

```bash
git add <safe-files>
git commit -m "phase0: inspect project and update memory"
```

If not safe, do not commit. Instead, report:

```text
Commit skipped because: <reason>
```

---

## Status Legend

Use these values:

```text
pending
in_progress
blocked
ready_for_review
complete
deferred
```

---

## Phase Overview

| Phase | Status | Primary model | Role | Commit expected? |
|---:|---|---|---|---|
| 0 | complete | GPT-5.5 | Architect | Yes, MEMORY/TASKS only if changed |
| 1 | complete | GPT-5.4 | Builder | Yes |
| 2 | complete | GPT-5.5 | Builder | Yes |
| 3 | complete | GPT-5.5 | Builder | Yes |
| 4 | complete | GPT-5.4 | Builder | Yes |
| 5 | complete | GPT-5.4 | Builder | Yes |
| 6 | complete | GPT-5.4 | Builder | Yes |
| 7 | complete | Sonnet 4.6 or GPT-5.4 | Documentation finisher | Yes |
| 8 | complete | GPT-5.5 | Reviewer | Yes, if docs/memory updated |
| 9 | ready_for_review | GPT-5.5 + Opus 4.7 review | Safety reviewer | Yes, only after review |

---

# Active Tasks

## Phase 0 — Project Inspection / Plan Only

```yaml
status: complete
role: Architect
recommended_model: GPT-5.5
allowed_paths:
  - MEMORY.md
  - TASKS.md
blocked_paths:
  - lambda/
  - skill-package/
  - gateway/
  - production code files
```

### Objective

Inspect the existing Alexa Skill project and produce an implementation plan.

### Tasks

- [ ] Read `AGENTS.md`
- [ ] Read `MEMORY.md`
- [ ] Read `TASKS.md`
- [ ] Read `ROUTINE.md`
- [ ] Inspect repo structure
- [ ] Identify skill package structure
- [ ] Identify interaction model file
- [ ] Identify Lambda/backend entry point
- [ ] Identify ASK/Alexa-hosted deployment files
- [ ] Identify missing files needed for MVP
- [ ] Identify test/deployment commands available
- [ ] Update `MEMORY.md` with actual file map
- [ ] Update known issues in `MEMORY.md`
- [ ] Produce implementation plan

### Required checks

```bash
git status --short
find . -maxdepth 3 -type f | sort | sed 's#^\./##'
git diff --check
```

### Done when

- [ ] Actual repo structure is documented in `MEMORY.md`
- [ ] Implementation plan exists in `MEMORY.md`
- [ ] No production code was changed
- [ ] Handoff block added to `MEMORY.md`
- [ ] Safe commit created or commit skipped with reason

### Suggested commit

```bash
git add MEMORY.md TASKS.md
git commit -m "phase0: inspect project and update shared memory"
```

---

## Phase 1 — Alexa Interaction Model

```yaml
status: complete
blocked_until: Phase 0 complete (done)
role: Builder
recommended_model: GPT-5.4
allowed_paths:
  - skill-package/interactionModels/
  - MEMORY.md
  - TASKS.md
blocked_paths:
  - lambda/
  - gateway/
```

### Objective

Configure the Alexa interaction model for the Home Agent Custom Skill.

### Tasks

- [ ] Confirm invocation name is exactly `home agent`
- [ ] Add or validate `TalkToAgentIntent`
- [ ] Add or validate `HomeSummaryIntent`
- [ ] Add or validate `AgentStatusIntent`
- [ ] Add or validate `SetModelProfileIntent`
- [ ] Add or validate `RepeatLastResponseIntent`
- [ ] Include `AMAZON.HelpIntent`
- [ ] Include `AMAZON.CancelIntent`
- [ ] Include `AMAZON.StopIntent`
- [ ] Include `AMAZON.FallbackIntent` if supported
- [ ] Use `AMAZON.SearchQuery` for free-form speech where appropriate
- [ ] Validate JSON
- [ ] Update `MEMORY.md`

### Required checks

```bash
python -m json.tool skill-package/interactionModels/custom/en-US.json >/dev/null
git diff --check
git status --short
```

### Done when

- [ ] JSON validates
- [ ] Invocation name is correct
- [ ] Interaction model has required intents
- [ ] `MEMORY.md` updated
- [ ] Handoff block added
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add skill-package/interactionModels/custom/en-US.json MEMORY.md TASKS.md
git commit -m "phase1: add home agent interaction model"
```

---

## Phase 2 — Alexa-hosted Python Lambda Backend

```yaml
status: complete
blocked_until: Phase 1 complete (done)
role: Builder
recommended_model: GPT-5.5
allowed_paths:
  - lambda/
  - tests/events/
  - scripts/
  - MEMORY.md
  - TASKS.md
blocked_paths:
  - gateway/
  - skill-package/interactionModels/ unless fixing a blocking mismatch
```

### Objective

Implement the Alexa-hosted Python Lambda handler that forwards requests to the Home Agent Gateway.

### Tasks

- [ ] Implement `LaunchRequest`
- [ ] Implement `TalkToAgentIntent`
- [ ] Implement `HomeSummaryIntent`
- [ ] Implement `AgentStatusIntent`
- [ ] Implement `SetModelProfileIntent`
- [ ] Implement `RepeatLastResponseIntent`
- [ ] Implement `HelpIntent`
- [ ] Implement `CancelIntent`
- [ ] Implement `StopIntent`
- [ ] Implement `FallbackIntent`
- [ ] Implement `SessionEndedRequest`
- [ ] Add gateway HTTP client using standard library unless dependencies are already available
- [ ] Add voice response sanitizer
- [ ] Add timeout handling
- [ ] Add safe error responses
- [ ] Store last response in session attributes
- [ ] Update `MEMORY.md`

### Required checks

```bash
python -m compileall lambda
python -m py_compile lambda/lambda_function.py
git diff --check
git status --short
```

### Done when

- [ ] Lambda imports successfully
- [ ] Handlers return valid Alexa response JSON
- [ ] Gateway call schema matches `MEMORY.md`
- [ ] Voice output is short and safe
- [ ] `MEMORY.md` updated
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add lambda MEMORY.md TASKS.md
git commit -m "phase2: implement alexa lambda gateway client"
```

---

## Phase 3 — Home Agent Gateway Service

```yaml
status: complete
blocked_until: Phase 2 complete (done)
role: Builder
recommended_model: GPT-5.5
allowed_paths:
  - gateway/
  - .env.example
  - README.md
  - MEMORY.md
  - TASKS.md
blocked_paths:
  - skill-package/
  - lambda/ unless schema mismatch requires tiny fix
```

### Objective

Create the local FastAPI gateway that receives Alexa requests and routes to Ollama/Home Assistant.

### Tasks

- [ ] Create gateway app structure
- [ ] Add `GET /health`
- [ ] Add `POST /api/alexa/message`
- [ ] Add `GET /api/profiles`
- [ ] Add `POST /api/profiles/select`
- [ ] Add config loader
- [ ] Add bearer token auth
- [ ] Add profile manager
- [ ] Add response sanitizer
- [ ] Add `.env.example`
- [ ] Add gateway README or update root README
- [ ] Update `MEMORY.md`

### Required checks

```bash
python -m compileall gateway
git diff --check
git status --short
```

### Done when

- [ ] Gateway app imports
- [ ] `/health` route exists
- [ ] Alexa message route exists
- [ ] Auth does not log secrets
- [ ] `MEMORY.md` updated
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add gateway .env.example README.md MEMORY.md TASKS.md
git commit -m "phase3: add home agent gateway skeleton"
```

---

## Phase 4 — Home Assistant Read-only Integration

```yaml
status: complete
blocked_until: Phase 3 complete (done)
role: Builder
recommended_model: GPT-5.4
allowed_paths:
  - gateway/
  - tests/
  - scripts/
  - README.md
  - MEMORY.md
  - TASKS.md
blocked_paths:
  - Home Assistant service-call control code
```

### Objective

Implement safe read-only Home Assistant state reading and summarization.

### Tasks

- [x] Add Home Assistant client
- [x] Implement health check
- [x] Implement `GET /api/states`
- [x] Summarize lights currently on
- [x] Summarize switches/plugs currently on
- [x] Summarize unavailable entities
- [x] Summarize open doors/windows/contact sensors
- [x] Summarize unavailable cameras
- [x] Summarize climate states
- [x] Keep device control disabled
- [x] Add tests or sample script
- [x] Update `MEMORY.md`

### Required checks

```bash
python -m compileall gateway
pytest || true
git diff --check
git status --short
```

### Done when

- [x] Home Assistant can be configured by env
- [x] Missing config returns a safe message
- [x] Unreachable Home Assistant returns a safe message
- [x] No service calls are made
- [x] `MEMORY.md` updated
- [x] Safe commit created or skipped with reason

### Suggested commit

```bash
git add gateway tests scripts README.md MEMORY.md TASKS.md
git commit -m "phase4: add home assistant read only summary"
```

---

## Phase 5 — Ollama Local Model Integration

```yaml
status: complete
blocked_until: Phase 4 complete (done)
role: Builder
recommended_model: GPT-5.4
allowed_paths:
  - gateway/
  - gateway/config/
  - tests/
  - scripts/
  - README.md
  - MEMORY.md
  - TASKS.md
```

### Objective

Add local Ollama model support through profiles.

### Tasks

- [ ] Add Ollama client
- [ ] Implement health check through `/api/tags`
- [ ] Implement model listing
- [ ] Implement chat/generate non-streaming request
- [ ] Add profile manager support
- [ ] Add default profile config
- [ ] Handle model-not-installed errors
- [ ] Add tests or sample script
- [ ] Update README
- [ ] Update `MEMORY.md`

### Required checks

```bash
python -m compileall gateway
python -m json.tool gateway/config/model_profiles.json >/dev/null
pytest || true
git diff --check
git status --short
```

### Done when

- [ ] Ollama health check works or fails gracefully
- [ ] Profiles load
- [ ] Missing model produces useful response
- [ ] Alexa route can call local model through gateway
- [ ] `MEMORY.md` updated
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add gateway tests scripts README.md MEMORY.md TASKS.md
git commit -m "phase5: add ollama model profile integration"
```

---

## Phase 6 — Tests and Local Simulation

```yaml
status: complete
blocked_until: Phase 5 complete (done)
role: Builder
recommended_model: GPT-5.4
allowed_paths:
  - tests/
  - scripts/
  - README.md
  - MEMORY.md
  - TASKS.md
```

### Objective

Add local testing/simulation so the Alexa flow can be tested without constantly using the Alexa Developer Console.

### Tasks

- [x] Add `tests/events/launch_request.json`
- [x] Add `tests/events/talk_to_agent.json`
- [x] Add `tests/events/home_summary.json`
- [x] Add `tests/events/agent_status.json`
- [x] Add `tests/events/set_profile.json`
- [x] Add `tests/events/repeat_last_response.json`
- [x] Add `tests/events/stop_request.json`
- [x] Add `scripts/test_lambda_event.py`
- [x] Add `scripts/test_gateway.py`
- [x] Add pytest tests if practical
- [x] Update README test instructions
- [x] Update `MEMORY.md`

### Required checks

```bash
python -m compileall lambda gateway scripts
python scripts/test_lambda_event.py tests/events/launch_request.json || true
pytest || true
git diff --check
git status --short
```

### Done when

- [x] Sample events exist
- [x] Lambda local simulation exists
- [x] Gateway test script exists
- [x] Tests do not require real secrets
- [x] `MEMORY.md` updated
- [x] Safe commit created or skipped with reason

### Suggested commit

```bash
git add tests scripts README.md MEMORY.md TASKS.md
git commit -m "phase6: add local alexa and gateway tests"
```

---

## Phase 7 — Deployment / Tunnel Documentation

```yaml
status: complete
blocked_until: Phase 6 complete (done)
role: Documentation finisher
recommended_model: Claude Sonnet 4.6 or GPT-5.4
allowed_paths:
  - docs/
  - README.md
  - .env.example
  - MEMORY.md
  - TASKS.md
```

### Objective

Document how Alexa-hosted Lambda reaches the local gateway securely.

### Tasks

- [ ] Explain why Lambda cannot call localhost
- [ ] Document Cloudflare Tunnel recommended MVP
- [ ] Document Tailscale Funnel option
- [ ] Document ngrok as development-only option
- [ ] Document VPS + Tailscale backhaul option
- [ ] Document HTTPS requirement
- [ ] Document bearer token requirement
- [ ] Add troubleshooting
- [ ] Update `.env.example`
- [ ] Update `MEMORY.md`

### Required checks

```bash
git diff --check
git status --short
```

### Done when

- [ ] Public endpoint security is documented
- [ ] Token rotation is documented
- [ ] Test curl commands are documented
- [ ] `MEMORY.md` updated
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add docs README.md .env.example MEMORY.md TASKS.md
git commit -m "docs: add gateway deployment and tunnel guide"
```

---

## Phase 8 — Certification / Privacy Review

```yaml
status: complete
blocked_until: Phase 6 and Phase 7 complete (both done)
role: Reviewer
recommended_model: GPT-5.5
premium_review_model: Claude Opus 4.7
allowed_paths:
  - docs/
  - README.md
  - MEMORY.md
  - TASKS.md
  - certification notes/report files
```

### Objective

Review readiness for Alexa testing, privacy, and safe external use.

### Tasks

- [ ] Review invocation name rules
- [ ] Review interaction model build risks
- [ ] Review Lambda error handling
- [ ] Review voice response safety
- [ ] Review gateway auth
- [ ] Review Home Assistant token handling
- [ ] Review local model privacy behavior
- [ ] Review logging
- [ ] Review public endpoint security
- [ ] Write certification/privacy report
- [ ] Update `MEMORY.md`

### Required checks

```bash
git diff --check
git status --short
```

### Done when

- [ ] Required fixes are documented
- [ ] Recommended fixes are documented
- [ ] Release blockers are documented
- [ ] `MEMORY.md` updated
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add docs README.md MEMORY.md TASKS.md
git commit -m "review: add certification and privacy readiness report"
```

---

## Phase 9 — Device Control, Later / Phase 2 Feature

```yaml
status: ready_for_review
role: Safety reviewer + Builder
recommended_model: GPT-5.5
required_review_model: Claude Opus 4.7
notes: Implementation drafted in working tree (NOT YET COMMITTED). Run prompt 15 for safety review before committing.
allowed_paths:
  - gateway/
  - gateway/config/
  - tests/
  - docs/
  - MEMORY.md
  - TASKS.md
```

### Objective

Add safe Home Assistant device control only after read-only MVP works.

### Hard safety requirements

- [ ] Disabled by default
- [ ] Requires `ENABLE_HOME_CONTROL=true`
- [ ] Dry-run available
- [ ] Entity allowlist required
- [ ] Dangerous domains blocked
- [ ] Ambiguous matches do not execute
- [ ] LLM cannot directly execute service calls
- [ ] Opus 4.7 safety review completed before enabling

### Allowed low-risk domains

```text
light
switch
scene
script
```

### Blocked high-risk actions

```text
lock.unlock
cover.open_cover for garage-like targets
alarm_control_panel.alarm_disarm
camera stream exposure
arbitrary shell commands
arbitrary service calls
```

### Required checks

```bash
python -m compileall gateway
pytest || true
git diff --check
git status --short
```

### Done when

- [ ] Device control is still disabled by default
- [ ] Allowlist is enforced
- [ ] Dry-run works
- [ ] Tests cover blocked actions
- [ ] Opus 4.7 review completed
- [ ] `MEMORY.md` updated
- [ ] Safe commit created or skipped with reason

### Suggested commit

```bash
git add gateway tests docs MEMORY.md TASKS.md
git commit -m "phase9: add safe allowlisted home control"
```

---

# Review Task

## Phase 13 — Cross-Agent Code Review

```yaml
status: available_after_any_phase
role: Reviewer
recommended_model: GPT-5.5
premium_model: Claude Opus 4.7 for safety/release
allowed_paths:
  - MEMORY.md
  - TASKS.md
  - docs/
blocked_behavior:
  - implementing new features
  - broad rewrites
```

### Objective

Review the work completed by another agent for the current phase.

### Tasks

- [ ] Read `AGENTS.md`
- [ ] Read `MEMORY.md`
- [ ] Read `TASKS.md`
- [ ] Read `ROUTINE.md`
- [ ] Read `SKILLS.md`
- [ ] Inspect git diff
- [ ] Verify phase scope
- [ ] Verify do-not-touch boundaries
- [ ] Verify checks were run
- [ ] Verify commit safety
- [ ] Verify `MEMORY.md` was updated
- [ ] Document pass/fail
- [ ] Document required fixes
- [ ] Document next safe prompt

### Required checks

```bash
git status --short
git diff --stat
git diff --check
```

### Done when

- [ ] Review report exists
- [ ] `MEMORY.md` updated
- [ ] Required fixes are clear
- [ ] Next prompt is clear
