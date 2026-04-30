# Prompt 11 — Certification/Privacy Cleanup

**Recommended model:** GPT-5.5  
**Purpose:** Certification, security, and privacy readiness.

```text
Review the Home Agent Alexa Skill for Amazon certification readiness and privacy/security issues.

Check:
1. Invocation name:
   - lowercase
   - “home agent”
   - no launch words
   - no “app” or “skill”
   - no trademarks

2. Interaction model:
   - has at least one valid custom intent
   - each custom intent has sample utterances
   - AMAZON.SearchQuery is used correctly
   - built-in intents included
   - fallback behavior exists if supported

3. Lambda:
   - handles LaunchRequest
   - handles SessionEndedRequest
   - handles missing slots gracefully
   - never crashes on malformed requests
   - returns valid Alexa response JSON
   - shouldEndSession behavior is correct

4. Voice output:
   - no long markdown
   - no raw JSON
   - no secrets
   - no excessive response length
   - user-friendly failure messages

5. Security:
   - gateway token supported
   - Home Assistant token not logged
   - no unrestricted service call endpoint
   - local model/provider info not overexposed
   - public endpoint protected

6. Privacy:
   - document what spoken text is sent to the gateway
   - document that local model processing may occur
   - document that Home Assistant state may be accessed
   - no unnecessary persistence of user speech
   - no third-party model calls in MVP unless configured later

7. Testing instructions:
   - include how to test the skill
   - include credentials/proof if needed
   - explain that this is a personal/private smart-home agent gateway if publishing is not public yet

Produce:
- A certification readiness report.
- Required fixes.
- Recommended fixes.
- Nice-to-have fixes.
- Do not change code unless the issue is clearly safe and necessary.
```
