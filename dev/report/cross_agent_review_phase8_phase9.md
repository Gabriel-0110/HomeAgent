# Cross-Agent Review — Phase 8 (Certification / Privacy) + Uncommitted Phase 9 Device Control

**Reviewer:** GitHub Copilot (Claude Opus 4.7)
**Date:** 2026-04-30
**Prompt:** `dev/prompts/13_cross_agent_code_reviewer.md`

## Verdict

**FAIL** — Do not commit the working-tree changes as a continuation of Phase 8. Critical state inconsistencies, an unreviewed Phase 9 (device control) implementation sitting uncommitted, and broken bootstrap links (`dev/SKILLS.md` → `dev/skills/SKILLS.md`) must be resolved before any further commit.

## Summary

- Last commit on `master` is `e193ef1 review: add certification and privacy readiness report` (Phase 8 review docs).
- That commit only updates `dev/MEMORY.md`, `dev/TASKS.md`, and `docs/certification-review.md`. It is in scope for Phase 8 and is a documentation-only addition.
- However, the working tree contains **massive uncommitted code** spanning multiple prior phases plus an unreviewed Phase 9 device-control implementation. Per `git log --all -- lambda/lambda_function.py`, the Lambda has **never been committed beyond the initial template** — meaning the Phase 2 handoff blocks in MEMORY claiming "Ready to commit / committed" do not match git history.
- This puts the project in a state where memory/tasks claim Phases 2–9 are committed but git disagrees. The next agent will be confused and certification claims in `docs/certification-review.md` reference code not in any commit.

## Files reviewed

### Committed in `e193ef1` (Phase 8 in scope)

- `docs/certification-review.md` — new privacy/cert report. **In scope.**
- `dev/MEMORY.md` — phase tracking updates. **In scope.**
- `dev/TASKS.md` — phase status updates. **In scope.**

### Uncommitted in working tree (out of scope for Phase 8 review)

- `.gitignore` — adds `.env`, `*.pem`, `*.key`, `__pycache__/`, venvs. **Useful, low risk.**
- `docs/deployment.md` — markdown re-formatting + section numbering only. **Cosmetic.**
- `lambda/lambda_function.py` — full Phase 2 rewrite (handlers, gateway client, sanitizer). **Never committed before.** Out of scope for Phase 8.
- `lambda/utils.py` — deleted. Out of scope for Phase 8.
- `gateway/app/config.py` — adds `HOME_CONTROL_ALLOWED_DOMAINS`, `HOME_CONTROL_ALLOWLIST_PATH`, `load_home_control_allowlist()`. **Phase 9 work.**
- `gateway/app/clients/home_assistant_client.py` — adds `parse_control_intent`, `call_service`, `is_control_like`, blocked-domains list. **Phase 9 work.**
- `gateway/app/routes/alexa.py` — adds `_handle_control`, auto-routes control-like chat speech when enabled. **Phase 9 work.**
- `gateway/config/home_control_allowlist.json` — untracked allowlist with placeholder entities. **Phase 9 work.**
- `dev/SKILLS.md` deleted, `dev/skills/SKILLS.md` untracked (identical content). **Move breaks bootstrap docs** that reference `dev/SKILLS.md` (`AGENTS.md`, `CLAUDE.md`, `dev/AGENTS.md`, `dev/ROUTINE.md`, `.github/instructions/home-agent-session-routine.instructions.md`).

## Phase alignment

- The committed `e193ef1` change is properly scoped to Phase 8 (docs only). ✅
- The working tree mixes Phase 2, Phase 3, and Phase 9 work into one uncommitted diff — violates the **one phase per run** rule and the **do-not-touch boundaries** for Phase 8. ❌
- Memory says "Phase 9 — Device control … complete" while `dev/TASKS.md` says `phase 9 status: deferred`. **Direct contradiction.** ❌
- Phase 9 is the highest-risk phase; per `dev/skills/SKILLS.md` Skill 6 it requires Claude Opus 4.7 / GPT-5.5 safety review **before** enabling real control. No such review is recorded.

## Required fixes (blocking before any commit)

1. **Reconcile git state vs. memory/tasks.** Either (a) commit each prior phase as a separate, scoped commit on its own branch with the proper message, or (b) correct MEMORY/TASKS to reflect that those phases are *implemented but not committed*. Do not pile everything into one commit.
2. **Do not commit Phase 9 device control without a dedicated safety review.** Per Skill 6 + AGENTS.md non-negotiable rule §2, this code path is gated and must be reviewed by a Safety Reviewer (Opus 4.7 / GPT-5.5).
3. **Restore `dev/SKILLS.md` or update every reference**: `AGENTS.md`, `CLAUDE.md`, `dev/AGENTS.md`, `dev/ROUTINE.md`, `.github/instructions/home-agent-session-routine.instructions.md` all read `dev/SKILLS.md`. The file is deleted. Either keep the path (recommended — minimal change) or update all five referrers.
4. **Resolve the contradiction in `dev/TASKS.md`:** `device_control_allowed: true` and `phase 9: deferred` cannot both be true. If Phase 9 is implemented, it must be marked `ready_for_review`, not `deferred`.
5. **Add a confirmation strategy for device control.** AGENTS.md §2 lists confirmation as a required mitigation. Current implementation has allowlist + dry-run + disabled-default + domain restrictions, but no per-action confirmation. Either implement a one-shot confirmation prompt or document explicitly why dry-run-by-default is the chosen substitute.
6. **Add tests for Phase 9 control logic.** `parse_control_intent`, `_match_target`, `call_service` (with mocked HA), and the `_handle_control` route all lack unit tests. Pytest could not be run in this environment (`No module named pytest`), so the claim in MEMORY of "31 passed" is also unverifiable here.

## Recommended fixes (non-blocking)

- In `gateway/app/routes/alexa.py` `_handle_chat`: auto-routing chat speech to `_handle_control` when it merely "looks like" control is a soft attack surface. The `mode == "control"` path already exists — prefer requiring an explicit mode, or at minimum add a confirmation step on the auto-routed path.
- `is_control_like` checks `" on\n"` / `" off\n"` substrings; Alexa speech rarely contains newlines. Likely dead code — consider removing or rewriting as anchored regex.
- Phase 9 allowlist file `gateway/config/home_control_allowlist.json` ships with three named placeholder entities (`light.office_floor_lamp`, etc.). These should be empty by default so the gateway is inert until a user opts in.
- `lambda/lambda_function.py` `_handle_gateway_call` always sets `end_session=False` unless gateway returns true; consider explicit timeout error wording for the 8 s Lambda budget vs. generic gateway error.

## Security/privacy findings

- **No secrets in the diff** — verified via grep over committed and uncommitted changes. Only placeholder strings (`<your-token>`, `<TUNNEL_ID>`).
- `.gitignore` now ignores `.env`, `*.pem`, `*.key`, `*.env`, `__pycache__/`, venvs. ✅
- Lambda redacts `Authorization` header in logs (`_redact_token`). ✅
- `home_assistant_client.call_service` warning logs avoid token/entity details. ✅
- Public gateway requires bearer token via `verify_token` dependency. ✅
- **Risk:** `docs/certification-review.md` (committed) describes behaviors of code paths that are **not in any commit**. If the skill is submitted for certification on the basis of this doc, the certification scope and the code shipped to AWS could diverge. This is a process risk, not a runtime risk.

## Alexa compatibility findings

- Invocation name `home agent` confirmed in `skill-package/interactionModels/custom/en-US.json` (committed at `a6094e9`). ✅
- Lambda handlers cover `LaunchRequest`, `TalkToAgentIntent`, `HomeSummaryIntent`, `AgentStatusIntent`, `SetModelProfileIntent`, `RepeatLastResponseIntent`, `Help/Cancel/Stop/Fallback`, `SessionEndedRequest`, `CatchAllExceptionHandler`. ✅ (uncommitted)
- `sanitize_for_voice` strips fences, inline code, URLs, markdown, SSML, then truncates to `MAX_SPEECH_CHARS`. ✅
- `CatchAllExceptionHandler` does not leak tracebacks. ✅
- `set_should_end_session(False)` on errors keeps the session open — appropriate for a conversational skill.

## Home Assistant safety findings

- MVP read-only paths are intact. ✅
- Phase 9 control code:
  - Defaults: `ENABLE_HOME_CONTROL=false`, `HOME_CONTROL_DRY_RUN=true`. ✅
  - Hard-blocked domains: `lock`, `alarm_control_panel`, `cover`, `camera`, `remote`, `input_button`. ✅
  - Allowed domains default: `light, switch, scene, script`. ✅
  - Allowlist required for any target match. ✅
  - **Missing:** confirmation step (see Required fix #5).
  - **Concern:** `_handle_chat` silently re-routes "turn on/off" chat utterances to `_handle_control` when enabled — bypassing the explicit `mode == "control"` boundary the Lambda would set.

## Tests/checks reviewed

```bash
git status --short                         # 6 modifications + 2 deletions + 2 untracked
git diff --stat                            # 877 ins / 757 del across 8 files
git diff --check                           # clean
python3 -m py_compile lambda/lambda_function.py            # OK
python3 -m compileall -q gateway                           # OK
python3 -m json.tool gateway/config/home_control_allowlist.json   # OK
python3 -m json.tool skill-package/interactionModels/custom/en-US.json  # OK
python3 -m pytest tests/                   # FAILED — pytest not installed in system Python
git diff | grep -iE '(token|secret|password|api_key|bearer)'  # no real secrets
```

## Commit recommendation

**Do not commit** the current working tree as-is.

Reasons:

1. Mixes work from Phases 2, 3, 7 (cosmetic), and 9 into one diff.
2. Phase 9 device control has not received the required safety review.
3. `dev/SKILLS.md` deletion breaks five bootstrap references.
4. MEMORY/TASKS contradict each other and contradict git log.
5. Pytest could not be run; Phase 9 has no tests.

## MEMORY.md / TASKS.md update recommendation

In `dev/MEMORY.md`:

- Correct the phase checklist: Phase 9 should be `[ ] in_progress, awaiting safety review`, not `[x]`.
- Remove the false "Ready to commit" / committed claims for prior phases that are still uncommitted, or commit them properly first.
- Add a Known Issue for the `dev/SKILLS.md` rename.

In `dev/TASKS.md`:

- Set `current_phase` back to `Phase 9 — Device Control (awaiting safety review)`.
- Set `next_allowed_phase: Phase 13 — Cross-Agent Code Reviewer` (this review).
- Resolve the `device_control_allowed: true` vs. `phase 9 status: deferred` contradiction.

## Next safe prompts

The follow-up prompts have been written as separate files:

1. `dev/prompts/14_reconciliation_pass.md` — reconcile shared memory / git state mismatch and restore broken bootstrap references. Run this first.
2. `dev/prompts/15_phase9_safety_review.md` — dedicated Phase 9 device-control safety review (Opus 4.7 or GPT-5.5). Run after reconciliation, before any Phase 9 commit.

## Reviewer handoff block

```md
## Handoff — Cross-Agent Review (Phase 8 + uncommitted Phase 9)

### Completed
- Reviewed commit e193ef1 (Phase 8 certification/privacy report)
- Reviewed full uncommitted working-tree diff (8 files, 877+/757-)
- Verified syntax for all changed Python and JSON files
- Verified no secrets are present in the diff
- Identified state mismatch between MEMORY.md / TASKS.md / git log

### Files reviewed
- docs/certification-review.md (committed, in scope)
- dev/MEMORY.md, dev/TASKS.md (committed, in scope)
- lambda/lambda_function.py (uncommitted, full Phase 2 rewrite)
- gateway/app/config.py, gateway/app/clients/home_assistant_client.py, gateway/app/routes/alexa.py (uncommitted, Phase 9)
- gateway/config/home_control_allowlist.json (untracked, Phase 9)
- dev/SKILLS.md (deleted) → dev/skills/SKILLS.md (untracked, identical)
- .gitignore, docs/deployment.md (uncommitted, cosmetic / hygiene)

### Tests/checks reviewed
- python3 -m py_compile lambda/lambda_function.py — OK
- python3 -m compileall -q gateway — OK
- python3 -m json.tool on allowlist + interaction model — OK
- git diff --check — clean
- git diff secret scan — clean
- pytest — could not run (pytest not installed in system Python; Phase 9 has no tests anyway)

### Issues found
- MEMORY/TASKS claim Phases 2–9 are committed; git log shows lambda has never been committed past the initial template
- Phase 9 device control is implemented but not safety-reviewed
- TASKS.md contradicts itself: device_control_allowed=true while Phase 9 status=deferred
- dev/SKILLS.md deleted; five bootstrap files still point to that path
- _handle_chat auto-routes control-like utterances to _handle_control when enabled — bypasses explicit mode boundary
- No confirmation strategy in device control (AGENTS.md §2 lists it as a required mitigation)
- Allowlist ships with three placeholder entity names instead of being empty
- No unit tests for parse_control_intent, _match_target, call_service, _handle_control

### Required fixes
- Reconcile MEMORY/TASKS with actual git state OR commit each prior phase as a separate scoped commit
- Restore dev/SKILLS.md (or update all five referrers)
- Run a dedicated Opus 4.7 / GPT-5.5 safety review before any Phase 9 commit
- Add confirmation step (or explicitly document dry-run-default as the chosen substitute)
- Add tests for Phase 9 control logic before enabling real calls
- Empty the default allowlist

### Commit recommendation
- Do not commit. Reconcile state first; then split prior-phase work into scoped commits; then run a Phase 9 safety review.

### Next recommended prompt
- dev/prompts/14_reconciliation_pass.md, then dev/prompts/15_phase9_safety_review.md.
```
