# ROUTINE.md — Home Agent Multi-Agent Development Routine

## Purpose

This routine defines how Codex, Claude Code, Copilot, and any other coding agent should work on the Home Agent project.

The goal is to prevent:

- duplicated work
- conflicting edits
- lost context
- unsafe smart-home behavior
- unreviewed agent changes
- quota waste on expensive models
- undocumented handoffs

---

## Required Reading Order

Every agent must read these files before work:

1. `AGENTS.md`
2. `MEMORY.md`
3. `TASKS.md`
4. `ROUTINE.md`
5. `SKILLS.md`, if the task touches a listed skill area

If a file is missing, the agent must report it before making code changes.

---

## Routine Summary

```text
Read control files
→ confirm current phase
→ confirm role
→ confirm allowed paths
→ inspect current repo state
→ implement only one phase
→ run required checks
→ verify commit safety
→ update MEMORY.md
→ update TASKS.md if needed
→ output handoff block
→ commit safe changes
```

---

## 1. One Phase Per Agent Run

Each agent run must work on exactly one phase.

Allowed:

```text
Work only on Phase 2 — Alexa-hosted Python Lambda.
```

Not allowed:

```text
Build the interaction model, Lambda, gateway, Ollama, Home Assistant, tests, and docs all at once.
```

Why this matters:

- smaller diffs
- easier review
- lower rollback risk
- less agent confusion
- better quota control
- safer Home Assistant development

If the agent discovers another phase is required first, it must stop and report the blocker.

---

## 2. Use Roles, Not Just Models

Agents must identify their role before starting.

| Role | What it does | Should change code? |
|---|---|---|
| Architect | Plans, inspects, designs phases | Usually no |
| Builder | Implements one scoped phase | Yes |
| Reviewer | Reviews another agent's diff | Usually no |
| Safety reviewer | Reviews smart-home, privacy, release risk | Usually no |
| Documentation finisher | Updates docs and guides | Yes, docs only |

Recommended model routing:

| Role | Recommended model |
|---|---|
| Architect | GPT-5.5 or Claude Opus 4.6 |
| Builder | GPT-5.4, GPT-5.5, or Claude Sonnet 4.6 |
| Reviewer | GPT-5.5 or Claude Opus 4.6 |
| Safety reviewer | Claude Opus 4.7 or GPT-5.5 |
| Documentation finisher | Claude Sonnet 4.6 or GPT-5.4 |

The same agent should not be the only reviewer of high-risk work.

---

## 3. Confirm Scope Before Editing

Before changing files, the agent must state:

```text
Phase:
Role:
Allowed paths:
Blocked paths:
Expected files to change:
Checks I will run:
Commit plan:
```

Example:

```text
Phase: Phase 1 — Alexa Interaction Model
Role: Builder
Allowed paths: skill-package/interactionModels/, MEMORY.md, TASKS.md
Blocked paths: lambda/, gateway/
Expected files to change: skill-package/interactionModels/custom/en-US.json, MEMORY.md
Checks I will run: python -m json.tool, git diff --check
Commit plan: commit only if JSON validates and no secrets are present
```

---

## 4. Do-Not-Touch Boundaries

Every prompt or phase must define what paths are allowed and what paths are blocked.

If the phase says to edit only:

```text
skill-package/interactionModels/
MEMORY.md
TASKS.md
```

The agent must not edit:

```text
lambda/
gateway/
README.md
.env.example
```

unless the change is necessary to fix a blocking issue and the agent clearly explains why.

When in doubt:

```text
Stop. Report the issue. Do not make unrelated edits.
```

---

## 5. Required Checks Before Stopping

Agents must run the checks relevant to their changes.

### Always run

```bash
git status --short
git diff --stat
git diff --check
```

### Markdown changes

```bash
ls -la *.md docs/*.md 2>/dev/null || true
```

### JSON changes

```bash
python -m json.tool path/to/file.json >/dev/null
```

### Python changes

```bash
python -m py_compile path/to/file.py
```

or:

```bash
python -m compileall path/to/package
```

### Tests

If tests exist:

```bash
pytest
```

If dependencies are missing, record the exact reason in `MEMORY.md`.

### Alexa interaction model

If ASK CLI or VS Code Toolkit is available, run the appropriate build command.

If not available, at minimum validate JSON and document that Alexa build was not run.

---

## 6. Secret and Safety Check

Before committing, every agent must inspect the diff.

Run:

```bash
git diff
git diff --cached
```

Check for:

- `.env`
- Home Assistant token
- Alexa/Amazon credentials
- Cloudflare tunnel token
- API keys
- bearer token values
- private keys
- local private URLs if sensitive
- personal data not required for the project

If a secret is found:

1. Do not commit.
2. Remove the secret.
3. Rotate the secret if it may have been exposed.
4. Record the incident in `MEMORY.md`.

---

## 7. Commit at the End of Each Task, If Safe

At the end of each task, the agent should commit changes only if safe.

Safe commit requirements:

- [ ] Work matches the requested phase
- [ ] Do-not-touch boundaries were respected
- [ ] Required checks passed or failures are documented
- [ ] No secrets are present
- [ ] `MEMORY.md` was updated
- [ ] Handoff block was added
- [ ] Commit message is clear

Suggested commit format:

```bash
git add <safe-files>
git commit -m "<scope>: <short task summary>"
```

Examples:

```bash
git commit -m "phase0: inspect project and update memory"
git commit -m "phase1: add alexa interaction model"
git commit -m "phase2: implement alexa lambda gateway client"
git commit -m "phase3: add home agent gateway skeleton"
git commit -m "docs: add tunnel deployment guide"
git commit -m "review: add phase2 code review notes"
```

If not safe to commit:

```text
Commit skipped because: <reason>
```

The skipped commit reason must be added to the handoff block.

---

## 8. Required Handoff Block

Every agent must output this block at the end and append it to `MEMORY.md`.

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

The handoff must be specific enough that another agent can continue without reading the full chat transcript.

---

## 9. Update MEMORY.md

Every agent must update `MEMORY.md` after finishing.

Update the relevant sections:

- current phase
- actual file map
- task history
- known issues
- decisions log
- testing memory
- deployment memory
- Home Assistant memory
- Ollama memory
- Alexa model memory
- Lambda backend memory
- gateway memory

Do not dump irrelevant logs into `MEMORY.md`.

Keep it useful.

---

## 10. Update TASKS.md When State Changes

Agents may update `TASKS.md` when:

- a phase becomes complete
- a phase becomes blocked
- a blocker is discovered
- a new required task is discovered
- checks reveal missing work
- next recommended phase changes

Do not rewrite the entire file unless explicitly requested.

---

## 11. Review Routine

After any implementation phase, run a reviewer agent.

Reviewer must:

1. Read all control files.
2. Inspect git diff.
3. Verify the phase scope.
4. Check do-not-touch boundaries.
5. Check tests/checks.
6. Check security/secrets.
7. Check Alexa compatibility.
8. Check Home Assistant safety.
9. Check `MEMORY.md` accuracy.
10. Return pass/fail and required fixes.

Reviewer should not implement new features.

---

## 12. Safety Rules for Home Assistant

Until Phase 9:

Allowed:

- read states
- summarize states
- check connectivity
- profile selection
- Ollama local chat

Not allowed:

- turn devices on/off
- unlock doors
- open covers/garage doors
- disarm alarms
- expose camera streams
- arbitrary service calls
- shell command execution

Phase 9 device control requires:

- disabled by default
- allowlist
- dry-run mode
- deterministic matching
- blocked dangerous domains
- Opus 4.7 or equivalent safety review

---

## 13. Agent Startup Prompt Template

Use this at the start of an agent run:

```text
Read AGENTS.md, MEMORY.md, TASKS.md, ROUTINE.md, and SKILLS.md.

Follow them as the source of truth.

Work only on: <PHASE NAME>.

Role: <Architect | Builder | Reviewer | Safety reviewer | Documentation finisher>.

Allowed paths:
- <paths>

Blocked paths:
- <paths>

Before editing, state:
- current phase
- files you expect to change
- checks you will run
- commit plan

After work:
- run required checks
- inspect git diff for secrets
- update MEMORY.md
- update TASKS.md if phase state changed
- output a handoff block
- commit only if safe
```

---

## 14. Agent Review Prompt Template

```text
Read AGENTS.md, MEMORY.md, TASKS.md, ROUTINE.md, and SKILLS.md.

You are reviewing work completed by another coding agent.

Do not implement new features.
Do not rewrite the project.

Review only the current phase and current git diff.

Check:
1. Does the work match the requested phase?
2. Were do-not-touch boundaries respected?
3. Are there unsafe Home Assistant changes?
4. Are secrets exposed?
5. Are Alexa compatibility risks present?
6. Were required checks run?
7. Is MEMORY.md updated correctly?
8. Is TASKS.md state accurate?
9. Is the commit safe?
10. What should the next prompt be?

Return:
- pass/fail
- required fixes
- recommended fixes
- commit recommendation
- next safe prompt
```

---

## 15. End-of-Task Checklist

Before stopping, every agent must complete this checklist:

```text
[ ] Read required control files
[ ] Confirmed current phase
[ ] Confirmed role
[ ] Stayed within allowed paths
[ ] Ran required checks
[ ] Inspected git diff for secrets
[ ] Updated MEMORY.md
[ ] Updated TASKS.md if needed
[ ] Added handoff block
[ ] Committed safe changes or documented why not
[ ] Provided next recommended prompt
```
