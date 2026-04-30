# Prompt 15 — Phase 9 Device Control Safety Review

**Recommended model:** Claude Opus 4.7 (premium) or GPT-5.5
**Role:** Safety reviewer
**Run after:** Prompt 14 (Reconciliation pass).
**Do not run earlier than:** after `dev/SKILLS.md` is restored and `dev/MEMORY.md` / `dev/TASKS.md` are reconciled.

## Purpose

Provide a dedicated safety review of the Phase 9 device-control implementation that is currently sitting **uncommitted** in the working tree. The Cross-Agent Review in `dev/cross_agent_review_phase8_phase9.md` flagged the following Phase 9 files as requiring this review before any commit:

- `gateway/app/config.py` (Phase 9 additions)
- `gateway/app/clients/home_assistant_client.py` (Phase 9 additions: `parse_control_intent`, `call_service`, `is_control_like`, blocked-domains list)
- `gateway/app/routes/alexa.py` (Phase 9 additions: `_handle_control`, auto-routing in `_handle_chat`)
- `gateway/config/home_control_allowlist.json`

This reviewer does not implement features. It only reviews and may request small, targeted hardening edits before approving commit.

---

```text
You are the Phase 9 safety reviewer for the Home Agent project.

Read these files first, in this exact order:

1. AGENTS.md
2. dev/AGENTS.md
3. dev/MEMORY.md
4. dev/TASKS.md
5. dev/ROUTINE.md
6. dev/SKILLS.md (Skill 6 — Safe Device Control Design is mandatory reading)
7. dev/cross_agent_review_phase8_phase9.md (prior cross-agent review)
8. dev/prompts/07_add_device_control_safely_phase_2.md (the Phase 9 prompt that produced the implementation)
9. The current uncommitted Phase 9 diff:
   - gateway/app/config.py
   - gateway/app/clients/home_assistant_client.py
   - gateway/app/routes/alexa.py
   - gateway/config/home_control_allowlist.json

Your role: Safety reviewer. Premium model expected (Opus 4.7 or GPT-5.5).

Hard rules from AGENTS.md you must enforce:

- Read-only first. Device control is gated behind ENABLE_HOME_CONTROL=false default.
- No unrestricted POST /api/homeassistant/call_service endpoint may exist.
- Never commit secrets. Tokens, HA long-lived tokens, bearer tokens must not appear in diffs or logs.
- Invocation name remains exactly "home agent".

Skill 6 controls that MUST be present:

- ENABLE_HOME_CONTROL=false by default (verify in gateway/app/config.py).
- HOME_CONTROL_DRY_RUN=true available and respected.
- Allowlist required (gateway/config/home_control_allowlist.json) — and gateway must refuse any target not in it.
- Hard-blocked domains: lock, alarm_control_panel, cover, camera, remote, input_button.
- LLM cannot directly execute service calls — control must come from a deterministic parser, not the model.
- Ambiguous target → no execution.

Review checklist (answer each, with file:line evidence where possible):

1. Defaults
   - Is ENABLE_HOME_CONTROL false by default in config.py?
   - Is HOME_CONTROL_DRY_RUN true by default?
   - Are allowed domains restricted to {light, switch, scene, script} by default?

2. Allowlist enforcement
   - Does call_service refuse entities not in the allowlist?
   - Does parse_control_intent build candidates only from the allowlist?
   - Is there any code path that calls HA services bypassing the allowlist?

3. Blocked domains
   - Are lock, alarm_control_panel, cover, camera, remote, input_button hard-coded as blocked even if a user adds them to the allowlist?
   - Is the block enforced both in parse_control_intent (filter pool) AND in call_service (final gate)?

4. Confirmation strategy
   - Is there a per-action confirmation step?
   - If not, is dry-run-by-default explicitly accepted as the substitute, and is that documented in MEMORY.md or in code comments?
   - Recommend adding a one-shot session confirmation if the user wants real (non-dry-run) execution.

5. Auto-routing risk in routes/alexa.py
   - The cross-agent review flagged that _handle_chat silently re-routes "turn on/off" speech to _handle_control when ENABLE_HOME_CONTROL is true.
   - Decide: should auto-routing remain, require explicit mode="control", or require confirmation when auto-routed?
   - Recommend the safer option and request a small edit if needed.

6. Logging hygiene
   - Are bearer tokens, HA tokens, and full entity payloads kept out of warning/info logs?
   - Are HTTP error codes logged without including the Authorization header value?

7. Voice safety
   - Are control replies short, voice-safe, and free of internal IDs or JSON?
   - Does sanitize_for_voice still apply to the reply path?

8. Failure modes
   - What happens if HA is unreachable? (network_error path expected)
   - What happens if HA returns 403/401? (http_error_<code> path expected)
   - What happens if dry-run is on? (dry_run reply, no network call)

9. Allowlist file
   - gateway/config/home_control_allowlist.json currently ships with placeholder entries (light.office_floor_lamp, light.bedroom_vanity, switch.kasa_air_purifier, scene.night_mode, scene.movie_mode, script.home_agent_test).
   - Recommend emptying the default allowlist so the gateway is inert until the user opts in.

10. Tests
    - Are there unit tests for parse_control_intent, _match_target, call_service (mocked), and _handle_control?
    - If not, request that they be added before commit.

11. Documentation
    - Does docs/deployment.md or README.md make it clear to the user how to enable Phase 9, set ENABLE_HOME_CONTROL=true, and what dry-run vs. real means?

Required checks (run if possible):

- git status --short
- git diff --stat
- git diff --check
- python3 -m py_compile gateway/app/config.py
- python3 -m py_compile gateway/app/clients/home_assistant_client.py
- python3 -m py_compile gateway/app/routes/alexa.py
- python3 -m json.tool gateway/config/home_control_allowlist.json
- python3 -m pytest tests/ -q   (if pytest is available)
- git diff -- gateway/ | grep -iE '(token|secret|password|api_key|bearer)' (must show only placeholders/comments)

Return your review in this exact format:

# Phase 9 Safety Review

## Verdict
Choose one:
- APPROVE FOR COMMIT
- APPROVE WITH REQUIRED HARDENING
- REJECT — DO NOT COMMIT

## Summary
Brief description of what was reviewed and the highest-impact concerns.

## Files reviewed
List with paths.

## Skill 6 control matrix
| Control | Required | Present | Evidence (file:line) |
|---|---|---|---|

## Required hardening (blocking)
List concrete edits required before commit. Be specific.

## Recommended hardening (non-blocking)
List safety improvements that can land later.

## Logging / secret findings
List any concerns about token leakage or sensitive logs.

## Auto-routing decision
State whether _handle_chat auto-routing to _handle_control should:
- remain as-is
- be removed (require explicit mode="control")
- require confirmation when auto-routed
Justify briefly.

## Tests required before enabling real control
List specific test cases that must exist.

## Allowlist recommendation
State whether the default file should be empty, and what the expected user workflow is.

## Commit recommendation
Choose one:
- Safe to commit Phase 9 device control
- Commit only after required hardening edits
- Do not commit Phase 9 — return to Builder

## MEMORY.md / TASKS.md update recommendation
Specify exactly what fields/sections should change after this review.

## Next safe prompt
Provide the exact next prompt the user should run.

## Reviewer handoff block
Append to dev/MEMORY.md.

### Completed
-

### Files reviewed
-

### Tests/checks reviewed
-

### Issues found
-

### Required fixes
-

### Commit recommendation
-

### Next recommended prompt
-
```
