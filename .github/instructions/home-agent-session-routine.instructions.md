---
description: "Use when starting any Home Agent development session, implementing a prompt, building a phase, or working on any part of the Home Agent Alexa skill, gateway, Lambda, Home Assistant, or Ollama integration. Enforces the 5-file required reading routine before any code changes."
applyTo: "**"
---
# Home Agent Session Routine

Before doing **any** work on this project, you must read the following five files in order. If any file is missing, stop and report it before touching code.

## Required Reading Order

1. Read `dev/AGENTS.md` — project identity, MVP scope, non-negotiable safety rules
2. Read `dev/MEMORY.md` — shared agent memory, current state, known issues, previous handoffs
3. Read `dev/TASKS.md` — current phase, what is allowed, what is blocked, required checks
4. Read `dev/ROUTINE.md` — one-phase-per-run rule, roles, handoff block format
5. Read `dev/SKILLS.md` — **only if** the task touches a listed skill area (interaction model, Lambda, gateway, Home Assistant, Ollama, testing, deployment, safety)

## Session Execution Pattern

After reading the control files:

1. Confirm the current phase from `TASKS.md`.
2. Confirm your role (Architect / Builder / Reviewer / Safety Reviewer / Documentation Finisher).
3. Confirm the paths you are allowed to change for this phase.
4. Inspect the current repo state (git status, relevant files).
5. Execute **only** the prompt the user sends — one phase per run.
6. Run the required checks specified in `TASKS.md` and the relevant `SKILLS.md` skill.
7. Append a handoff block to `dev/MEMORY.md` using the format in `ROUTINE.md`.
8. Update `dev/TASKS.md` if the phase status changed.

## Hard Rules (from AGENTS.md)

- Device control is **Phase 2 only** — never enable in MVP unless explicitly implementing Phase 2.
- Do not create unrestricted `POST /api/homeassistant/call_service` endpoints.
- Do not write secrets, tokens, or credentials into any project file.
- The invocation name must be exactly `home agent` — no variants.
- One phase per agent run. If another phase is required first, stop and report the blocker.

## Handoff Block (append to dev/MEMORY.md after every task)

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

### Recommended next step
-

### Warnings for next agent
-
```
