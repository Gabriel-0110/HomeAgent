# Phase 9 Safety Review

## Verdict

**APPROVE WITH REQUIRED HARDENING**

The implementation is architecturally sound — defense-in-depth with disabled-by-default, dry-run-by-default, allowlist-only, blocked-domains, and deterministic parsing. Three targeted fixes are required before commit.

## Summary

Reviewed all Phase 9 device-control code across 4 files. The core safety controls from Skill 6 and AGENTS.md are present and correctly implemented. Three issues need fixing: the default allowlist ships with placeholder entities (should be empty), `is_control_like` has dead-code substring checks, and auto-routing in `_handle_chat` silently bypasses the explicit `mode="control"` boundary.

## Files reviewed

- `gateway/app/config.py` — Phase 9 additions (control config, allowlist loader)
- `gateway/app/clients/home_assistant_client.py` — Phase 9 additions (parse_control_intent, call_service, is_control_like, _match_target, blocked domains)
- `gateway/app/routes/alexa.py` — Phase 9 additions (_handle_control, auto-routing in _handle_chat)
- `gateway/config/home_control_allowlist.json` — allowlist file

## Skill 6 control matrix

| Control | Required | Present | Evidence |
|---|---|---|---|
| ENABLE_HOME_CONTROL=false default | Yes | Yes | config.py:32 `os.environ.get("ENABLE_HOME_CONTROL", "false")` |
| HOME_CONTROL_DRY_RUN=true available | Yes | Yes | config.py:33 `os.environ.get("HOME_CONTROL_DRY_RUN", "true")` |
| Allowlist required | Yes | Yes | parse_control_intent builds pool only from allowlist; call_service checks ENABLE flag |
| Dangerous domains blocked | Yes | Yes | `_BLOCKED_DOMAINS` = lock, alarm_control_panel, cover, camera, remote, input_button |
| Block enforced in parse (filter pool) | Yes | Yes | `if domain in config.HOME_CONTROL_ALLOWED_DOMAINS and domain not in _BLOCKED_DOMAINS` |
| Block enforced in call_service (final gate) | Yes | Yes | `if domain in _BLOCKED_DOMAINS: return {"ok": False, "detail": "domain_blocked"}` |
| Ambiguous target = no execution | Yes | Yes | `if len(candidates) > 1: return "Please be more specific"` |
| LLM cannot directly execute service calls | Yes | Yes | parse_control_intent is regex-based, deterministic; Ollama never calls HA services |
| Confirmation strategy | Yes | Partial | Dry-run-by-default serves as confirmation substitute; no per-action "are you sure?" prompt |

## Required hardening (blocking)

### RH-01: Empty the default allowlist

**File:** `gateway/config/home_control_allowlist.json`

The allowlist ships with 6 placeholder entity IDs. If a user sets `ENABLE_HOME_CONTROL=true` and `HOME_CONTROL_DRY_RUN=false` without editing the allowlist, calls to those entities would be attempted against their HA instance (and fail with 404 for most users, but could succeed if they happen to have those entity names).

**Fix:** Replace entities/scenes/scripts lists with empty arrays. Keep the `_comment` field.

### RH-02: Remove dead `is_control_like` substring checks

**File:** `gateway/app/clients/home_assistant_client.py`

`is_control_like` checks for `" on\n"` and `" off\n"`. Alexa speech transcripts never contain newlines — these are dead code that could mislead future reviewers into thinking they catch end-of-string cases. The regex `r"\bturn\s+\S.*\s+(on|off)$"` already handles end-of-string correctly.

**Fix:** Remove `" on\n"` and `" off\n"` from the triggers tuple.

### RH-03: Remove auto-routing from `_handle_chat` to `_handle_control`

**File:** `gateway/app/routes/alexa.py`, `_handle_chat` function

When `ENABLE_HOME_CONTROL` is true, `_handle_chat` silently re-routes "control-like" utterances to `_handle_control`. This bypasses the explicit `mode="control"` boundary that the Lambda would set. It means a chat message like "can you turn on some music" might accidentally trigger device control if it matches `is_control_like`.

The `mode == "control"` path in `alexa_message` already exists and is the correct entry point. The Lambda should be responsible for routing control intents via mode, not the gateway guessing from chat text.

**Fix:** Remove the `if config.ENABLE_HOME_CONTROL and home_assistant_client.is_control_like(message)` block from `_handle_chat`. Control should only come through `mode == "control"`.

## Recommended hardening (non-blocking)

- Add a startup log warning when `ENABLE_HOME_CONTROL=true` and `HOME_CONTROL_DRY_RUN=false` to make it obvious that real device control is active.
- Consider adding unit tests for `parse_control_intent`, `_match_target`, `call_service` (mocked), and `_handle_control` before enabling real calls in production.
- Document in README.md the user workflow: edit allowlist, set `ENABLE_HOME_CONTROL=true`, test with dry-run first, then optionally set `HOME_CONTROL_DRY_RUN=false`.

## Logging / secret findings

- `call_service` logs only domain and service at warning level, not the token or entity payload. PASS.
- `_ha_request` puts the HA token in the request header only, never logs it. PASS.
- `parse_control_intent` and `_handle_control` do not log tokens. PASS.
- Dry-run log at info level includes domain, service, entity_id — acceptable for audit trail. PASS.
- No secrets in the diff. PASS.

## Auto-routing decision

**Remove auto-routing.** The `mode == "control"` explicit path should be the only way to invoke device control. Reasons:
1. It's a boundary violation — the gateway shouldn't guess intent from chat text.
2. `is_control_like` has false-positive risk ("can you turn on some music").
3. The Lambda already has the ability to set `mode="control"` — this is the correct design point.
4. If auto-routing is desired later, it should require a confirmation step.

## Tests required before enabling real control

- `parse_control_intent`: test with on/off/activate patterns, unknown phrases, ambiguous targets
- `_match_target`: test exact, contains, subset matching
- `call_service`: mocked HA, test disabled/blocked/dry-run/success/error paths
- `_handle_control`: test full flow including ambiguous, not-found, blocked-domain, dry-run, success
- `is_control_like`: test true/false cases (can be removed if auto-routing is removed per RH-03)

## Allowlist recommendation

The default file should ship with **empty arrays** and a comment explaining the format. User workflow:
1. Edit `gateway/config/home_control_allowlist.json` — add their entity IDs
2. Set `ENABLE_HOME_CONTROL=true` in `.env`
3. Test with `HOME_CONTROL_DRY_RUN=true` (default) first
4. Once satisfied, set `HOME_CONTROL_DRY_RUN=false`

## Commit recommendation

**Commit only after required hardening edits RH-01, RH-02, RH-03 are applied.**

## MEMORY.md / TASKS.md update recommendation

After applying fixes and committing:
- MEMORY.md: Phase 9 checklist → `[x]`, status → `complete`, add note: "Safety review passed with hardening (RH-01, RH-02, RH-03 applied)"
- TASKS.md: Phase 9 status → `complete`, `device_control_allowed: true (safety-reviewed, disabled by default)`
- Add a Known Issue for "no unit tests for Phase 9 control logic" — non-blocking but should be addressed

## Next safe prompt

Apply the three required hardening edits (RH-01, RH-02, RH-03), then commit the Phase 9 code along with the uncommitted Phase 2 Lambda rewrite and cosmetic changes as scoped commits.
