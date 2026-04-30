# Prompt 12 — Final Integration Pass

**Recommended model:** GPT-5.5  
**Purpose:** End-to-end verification.

```text
Perform a final end-to-end integration pass on the Home Agent project.

Target final MVP:
Alexa says:
“Alexa, open home agent”

Skill replies:
“Home Agent is online. What should I check?”

User says:
“summarize the house”

Flow:
Alexa
→ Alexa-hosted Python Lambda
→ Home Agent Gateway
→ Home Assistant states
→ optional Ollama summarization
→ short voice response

User says:
“ask the local model what might be wrong if the office lamp is unavailable”

Flow:
Alexa
→ Lambda
→ Gateway
→ Ollama with Home Assistant context
→ short voice response

User says:
“check agent status”

Flow:
Alexa
→ Lambda
→ Gateway
→ checks Ollama, Home Assistant, profiles
→ voice response

Tasks:
1. Verify all file paths.
2. Verify interaction model builds.
3. Verify Lambda handler imports.
4. Verify no missing dependencies.
5. Verify gateway request/response schema matches Lambda.
6. Verify .env.example has all required variables.
7. Verify README commands are accurate.
8. Verify voice responses are short.
9. Verify errors are graceful.
10. Verify no secrets are committed.
11. Verify local tests run.
12. Verify curl examples work.

After reviewing, produce:
- Final architecture summary.
- Exact run commands.
- Exact deployment steps.
- Known limitations.
- Next recommended milestone.
```
