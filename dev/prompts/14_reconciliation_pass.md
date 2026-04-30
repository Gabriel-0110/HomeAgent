# Prompt 14 — Reconciliation Pass (Memory / Git / Bootstrap Paths)

**Recommended model:** Claude Sonnet 4.6 or GPT-5.4
**Role:** Documentation finisher
**Run before:** Prompt 15 (Phase 9 safety review).

## Purpose

Resolve the state mismatch flagged by the Cross-Agent Review in `dev/cross_agent_review_phase8_phase9.md`:

- `dev/MEMORY.md` and `dev/TASKS.md` claim Phases 2–9 are committed, but `git log` shows lambda/gateway code has never been committed.
- `dev/SKILLS.md` was deleted and content moved to `dev/skills/SKILLS.md`, breaking five bootstrap references.
- `dev/TASKS.md` contradicts itself: `device_control_allowed: true` while Phase 9 status is `deferred`.

This pass does **not** commit Phase 9 code. It only fixes documentation, paths, and shared memory.

---

```text
You are the reconciliation agent for the Home Agent project.

Read these files first, in this exact order:

1. AGENTS.md
2. dev/AGENTS.md
3. dev/MEMORY.md
4. dev/TASKS.md
5. dev/ROUTINE.md
6. dev/skills/SKILLS.md (current location)
7. dev/cross_agent_review_phase8_phase9.md (the most recent cross-agent review)

Your job:

Restore the project to an honest, self-consistent state. Do NOT implement features. Do NOT commit Phase 9 device-control code. Do NOT touch lambda/, gateway/, or skill-package/ source code.

Role: Documentation finisher.

Allowed paths:
- dev/SKILLS.md (recreate)
- dev/skills/ (delete this directory)
- dev/MEMORY.md
- dev/TASKS.md

Optional alternative if you choose to keep the new dev/skills/ path:
- AGENTS.md
- CLAUDE.md
- dev/AGENTS.md
- dev/ROUTINE.md
- .github/instructions/home-agent-session-routine.instructions.md

Blocked paths:
- lambda/
- gateway/
- skill-package/
- docs/
- tests/
- scripts/

Tasks:

1. Inspect git state vs. memory:
   - Run: git status --short
   - Run: git log --oneline
   - Run: git log --oneline -- lambda/ gateway/
   - Compare against MEMORY.md "Task History Entries" and "Handoff" blocks.

2. Restore the SKILLS.md bootstrap path:
   - Recommended: `git mv dev/skills/SKILLS.md dev/SKILLS.md` then remove the empty `dev/skills/` folder.
   - Alternative (only if user prefers): keep dev/skills/SKILLS.md and update every reference in:
     - AGENTS.md
     - CLAUDE.md
     - dev/AGENTS.md
     - dev/ROUTINE.md
     - .github/instructions/home-agent-session-routine.instructions.md
   - Pick ONE approach. Do not do both.

3. Update dev/MEMORY.md:
   - In "Current Development Phase", set:
     current_phase: Phase 9 — Device Control (awaiting safety review)
     status: implemented_uncommitted_pending_review
     last_completed_phase: Phase 8 — Certification / Privacy Review (committed in e193ef1)
     next_recommended_phase: Phase 9 safety review (prompt 15)
   - In the phase checklist, change `[x] Phase 9` to `[ ] Phase 9 — implementation drafted, awaiting safety review and commit`.
   - For Phases 2 through 7: if the implementation is not yet committed in git, change "Ready to commit" / "committed" claims in their handoff blocks to "Implemented in working tree, NOT YET COMMITTED — see Prompt 14 reconciliation".
   - Add an entry to "Known Issues" for the SKILLS.md path break (mark fixed by this prompt).

4. Update dev/TASKS.md:
   - Set: current_phase: Phase 9 — Device Control (awaiting safety review)
   - Set: current_status: implemented_uncommitted_pending_review
   - Set: next_allowed_phase: Phase 9 safety review (prompt 15)
   - Resolve the contradiction. Either:
     - device_control_allowed: false (until safety review passes), OR
     - device_control_allowed: implemented_disabled_by_default_pending_review
   - Update the Phase Overview table so Phase 9 status is `ready_for_review`, not `deferred`.

5. Append a handoff block to dev/MEMORY.md using the format in dev/ROUTINE.md.

6. Required checks:
   - git status --short
   - git diff --check
   - python3 -m json.tool on any JSON file you touched (none expected)
   - ls dev/SKILLS.md (must exist after this task if you chose option A)
   - ls dev/skills/ (must NOT exist after this task if you chose option A)

7. Commit only the docs/memory/path changes:
   - Suggested commit message:
     reconcile: restore dev/SKILLS.md path and align memory/tasks with git
   - Do NOT add lambda/, gateway/, .gitignore, docs/deployment.md, or gateway/config/home_control_allowlist.json to this commit. Leave them in the working tree for the Phase 9 safety review.

Constraints:

- One phase per run. Do not start Phase 9 review here.
- Do not modify lambda/, gateway/, skill-package/.
- Do not invent commits — only describe state truthfully.
- Do not commit secrets.
- The invocation name remains exactly "home agent".

Stop conditions:

- If git history shows a path you do not recognize, stop and report.
- If a referenced file is missing, stop and report.
- If MEMORY.md and TASKS.md cannot be reconciled without changing source code, stop and report.

Output:

- A short status report listing files changed, the SKILLS.md path strategy chosen (A or B), the commit hash created, and the next prompt to run (Prompt 15).
```
