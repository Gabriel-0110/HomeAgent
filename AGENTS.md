# Home Agent — Codex Agent Bootstrap

Before doing any work, read these files in order:

1. `dev/AGENTS.md` — project identity, MVP scope, non-negotiable safety rules
2. `dev/MEMORY.md` — shared agent memory, current state, known issues, previous handoffs
3. `dev/TASKS.md` — current phase, what is allowed, what is blocked, required checks
4. `dev/ROUTINE.md` — one-phase-per-run rule, roles, handoff block format
5. `dev/SKILLS.md` — only if the task touches: interaction model, Lambda, gateway, Home Assistant, Ollama, testing, deployment, or safety

After reading:

- Confirm the current phase from `dev/TASKS.md`
- Confirm your role (Architect / Builder / Reviewer / Safety Reviewer / Documentation Finisher)
- Confirm the paths you are allowed to change for this phase
- Wait for the user's prompt before making any changes

## Hard Rules

- One phase per run — do not implement multiple phases unless explicitly told to
- Device control is Phase 2 only — never enable in MVP
- Do not create unrestricted `POST /api/homeassistant/call_service` endpoints
- Do not write secrets, tokens, or credentials into any file
- Invocation name must be exactly `home agent`
- If a required control file is missing, stop and report before touching code

## After Every Task

Append a handoff block to `dev/MEMORY.md` using the format in `dev/ROUTINE.md`, then update `dev/TASKS.md` if the phase status changed.
