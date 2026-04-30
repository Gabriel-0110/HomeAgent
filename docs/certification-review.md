# Certification and Privacy Readiness Review

Reviewed: 2026-04-30
Reviewer: Claude Opus 4.6
Scope: Full project audit for Alexa certification, privacy, and security

## Overall Verdict

**Ready for personal/development use. Not yet ready for public Alexa certification.**

The core architecture is sound. There are a few required fixes for certification and some recommended improvements.

---

## 1. Invocation Name

| Check | Result |
|---|---|
| Lowercase | PASS — `"home agent"` |
| Two or more words | PASS — two words |
| No launch words (open, ask, start, launch, run, tell) | PASS |
| No "app" or "skill" | PASS |
| No trademarks | PASS |
| No "Alexa" or "Amazon" | PASS |

**Verdict: PASS**

---

## 2. Interaction Model

| Check | Result |
|---|---|
| Has custom intents with samples | PASS — 5 custom intents |
| TalkToAgentIntent has AMAZON.SearchQuery slot | PASS — `userMessage` slot |
| SetModelProfileIntent has AMAZON.SearchQuery slot | PASS — `profileName` slot |
| Built-in intents included | PASS — Help, Cancel, Stop, Fallback, NavigateHome |
| Each custom intent has sample utterances | PASS |
| Bare `{userMessage}` as a sample | RISK — may be rejected by Alexa model build |
| JSON validates | PASS |

**Required fix:**
- **RF-01**: Bare `{userMessage}` sample in TalkToAgentIntent (line 1 of samples) may be rejected by Alexa's NLU build. Alexa typically requires at least one carrier word alongside `AMAZON.SearchQuery`. If the build rejects it, remove that one sample and rely on the 25 carrier-phrase variants.

**Verdict: PASS with one build risk (RF-01)**

---

## 3. Skill Manifest (skill.json)

| Check | Result |
|---|---|
| Skill name | PASS — "Home Agent" |
| Description | FAIL — "Sample Full Description" |
| Summary | FAIL — "Sample Short Description" |
| Example phrases | FAIL — references "hello world" |
| Testing instructions | FAIL — "Sample Testing Instructions." |

**Required fixes:**
- **RF-02**: `skill.json` description must be updated from placeholder to real text
- **RF-03**: `skill.json` summary must be updated
- **RF-04**: `skill.json` examplePhrases must reference actual skill phrases (e.g., "Alexa open home agent", "ask home agent for a house summary", "ask home agent check status")
- **RF-05**: `skill.json` testingInstructions must explain how to test the skill

**Verdict: FAIL — 4 placeholder fields block certification**

---

## 4. Lambda Error Handling

| Check | Result |
|---|---|
| Handles LaunchRequest | PASS |
| Handles SessionEndedRequest | PASS |
| Handles missing slots gracefully | PASS — returns prompt to user |
| CatchAllExceptionHandler | PASS — never exposes tracebacks |
| Returns valid Alexa response JSON | PASS |
| shouldEndSession correct | PASS — only true for Cancel/Stop |
| Gateway timeout handling | PASS — URLError caught, voice-safe fallback |
| Gateway not configured handling | PASS — friendly message |

**Verdict: PASS**

---

## 5. Voice Output Safety

| Check | Result |
|---|---|
| No markdown in speech | PASS — sanitize_for_voice strips it |
| No raw JSON in speech | PASS |
| No secrets in speech | PASS |
| No URLs in speech | PASS — stripped by sanitizer |
| Response length limited | PASS — MAX_SPEECH_CHARS=1200, truncation with ellipsis |
| User-friendly error messages | PASS |
| No code fences | PASS — stripped |

**Verdict: PASS**

---

## 6. Security

| Check | Result |
|---|---|
| Gateway bearer token supported | PASS |
| Token redacted in Lambda logs | PASS — `_redact_token()` |
| HA token not logged | PASS — only used in request headers, never in logger calls |
| No unrestricted service-call endpoint | PASS — device control gated by `ENABLE_HOME_CONTROL` + allowlist |
| Device control disabled by default | PASS — `ENABLE_HOME_CONTROL=false` |
| Dry-run mode available | PASS — `HOME_CONTROL_DRY_RUN=true` |
| `.env` gitignored | PASS |
| No secrets in committed files | PASS |
| Auth skipped when token empty | RISK — acceptable for local dev, documented |

**Recommended fix:**
- **RC-01**: Consider logging a startup warning when `HOME_AGENT_GATEWAY_TOKEN` is empty and the gateway is starting, to remind operators to set it before exposing publicly.

**Verdict: PASS**

---

## 7. Privacy

| Check | Result |
|---|---|
| Spoken text sent to gateway | YES — user speech forwarded as `message` field |
| Local model processing | YES — Ollama runs locally, no cloud LLM calls in MVP |
| Home Assistant state accessed | YES — read-only summary fetched via REST API |
| User speech persisted | NO — not stored beyond the session |
| Third-party model calls | NO — MVP is Ollama-only (local) |
| Amazon ASR processes all audio | YES — inherent to Alexa platform |

**Privacy documentation status:**
- README.md Security Model section exists — PASS
- No formal privacy policy document — acceptable for personal/dev use
- For public certification, a privacy policy URL would be required

**Recommended fix:**
- **RC-02**: Add a `docs/privacy.md` explaining the data flow: Amazon ASR → Lambda → Gateway → Ollama (local) / HA (local). Note that Amazon processes the audio and that no user speech is stored by Home Agent beyond the active session.

**Verdict: PASS for personal use. Needs privacy policy for public certification.**

---

## 8. Testing Instructions

| Check | Result |
|---|---|
| Local test scripts exist | PASS — test_lambda_event.py, test_gateway.py, test_ha_client.py |
| Pytest suite exists | PASS — 31 tests |
| Event fixtures exist | PASS — 7 JSON fixtures |
| No real secrets needed for tests | PASS |
| README documents test commands | PASS |

**For certification submission:**
- `skill.json` testingInstructions must explain: "This is a personal smart-home voice gateway. It connects to a local Home Agent Gateway service running on the developer's machine via an HTTPS tunnel. Testing requires the gateway to be running and reachable."

**Verdict: PASS (local testing). RF-05 covers certification instructions.**

---

## 9. Logging

| Check | Result |
|---|---|
| Lambda logs intent/mode/message_len | PASS — no raw user speech logged |
| Lambda redacts auth headers | PASS |
| Gateway logs intent/mode/message_len | PASS |
| HA client logs exception type only | PASS — not the token or response body |
| Ollama client logs error codes only | PASS |
| No PII in default logging | PASS |

**Verdict: PASS**

---

## Summary of Required Fixes

| ID | Severity | Area | Fix |
|---|---|---|---|
| RF-01 | Medium | Interaction Model | Remove bare `{userMessage}` sample if Alexa build rejects it |
| RF-02 | High | Manifest | Update `skill.json` description from "Sample Full Description" |
| RF-03 | High | Manifest | Update `skill.json` summary from "Sample Short Description" |
| RF-04 | High | Manifest | Update `skill.json` examplePhrases to real skill phrases |
| RF-05 | High | Manifest | Update `skill.json` testingInstructions for certification |

## Summary of Recommended Fixes

| ID | Area | Fix |
|---|---|---|
| RC-01 | Security | Log a warning on startup when gateway token is empty |
| RC-02 | Privacy | Add `docs/privacy.md` documenting the data flow |

## Nice-to-Have

| Area | Suggestion |
|---|---|
| Manifest | Add keywords to `skill.json` for discoverability |
| Interaction Model | Add `AMAZON.YesIntent` and `AMAZON.NoIntent` for future confirmation flows |
| Lambda | Add Progressive Response API call for "thinking..." feedback on slow Ollama responses |
| Testing | Add an Alexa Simulator test script using ASK CLI |

---

## Release Blockers

For **personal/development use**: No blockers. The skill works end-to-end.

For **public Alexa certification**: RF-02 through RF-05 (manifest placeholders) must be fixed. RF-01 may or may not block depending on Alexa's NLU build behavior.
