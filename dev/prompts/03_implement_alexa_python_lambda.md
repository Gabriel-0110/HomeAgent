# Prompt 3 — Implement Alexa-hosted Python Lambda Backend

**Recommended model:** GPT-5.5  
**Purpose:** Core Alexa runtime logic.

```text
You are working inside the Alexa-hosted Python backend for the “Home Agent” Alexa Skill.

Build a production-quality MVP Lambda handler.

Goal:
Alexa should accept a spoken message, extract the intent/slot text, call a configurable Home Agent gateway endpoint, and return a short voice-safe response.

Architecture:
Alexa Skill
→ Alexa-hosted Python Lambda
→ Home Agent Gateway endpoint
→ Ollama/local model and Home Assistant
→ response back to Alexa

Implement:
1. LaunchRequest:
   - Say: “Home Agent is online. What should I check?”
   - Keep session open.

2. TalkToAgentIntent:
   - Extract slot: userMessage.
   - If missing, ask: “What would you like me to check?”
   - Forward message to agent gateway.
   - Return the agent reply.
   - Store last reply in session attributes.
   - Keep session open.

3. HomeSummaryIntent:
   - Call gateway with mode: home_summary.
   - Return summarized reply.
   - Store last reply.
   - Keep session open.

4. AgentStatusIntent:
   - Call gateway with mode: status.
   - Return status summary.
   - Store last reply.
   - Keep session open.

5. SetModelProfileIntent:
   - Extract profileName.
   - Call gateway with mode: set_profile.
   - Return confirmation or error.
   - Store last reply.
   - Keep session open.

6. RepeatLastResponseIntent:
   - Repeat session attribute last_response if present.
   - Otherwise say: “I don’t have a previous response yet.”

7. HelpIntent:
   - Say: “You can ask me to summarize the house, check Home Assistant, check Ollama, or ask your local model a question.”

8. Stop/Cancel:
   - Say: “Home Agent stopped.”
   - End session.

9. Fallback:
   - Say: “I didn’t catch that. Try asking me to summarize the house or check Home Assistant.”

Gateway request format:
POST {HOME_AGENT_GATEWAY_URL}/api/alexa/message

JSON body:
{
  "source": "alexa",
  "skill": "home_agent",
  "intent": "<intent name>",
  "mode": "<chat|home_summary|status|set_profile>",
  "message": "<spoken user message>",
  "profile": "<optional profile>",
  "session_id": "<Alexa sessionId>",
  "user_id": "<Alexa userId if available>"
}

Expected gateway response:
{
  "reply": "Short voice-safe response.",
  "card_text": "Optional longer text.",
  "should_end_session": false
}

Environment/config:
- HOME_AGENT_GATEWAY_URL
- HOME_AGENT_GATEWAY_TOKEN optional
- REQUEST_TIMEOUT_SECONDS default 8
- MAX_SPEECH_CHARS default 1200

Security:
- If HOME_AGENT_GATEWAY_TOKEN exists, send it as:
  Authorization: Bearer <token>

Reliability:
- Use Python standard library if requests is not available.
- Prefer urllib.request unless this project already has requests configured.
- Handle network failures gracefully.
- Do not expose internal exception traces to Alexa speech.
- Log useful debug information with sensitive values redacted.
- Sanitize/shorten responses for voice.
- Strip markdown, code fences, URLs if needed.
- Keep spoken responses concise.

Files:
- Modify the Lambda Python entry point.
- Add helper functions if useful.
- Preserve Alexa-hosted compatibility.
- Do not break deployment with unsupported dependencies.

After implementation:
- Explain changed files.
- Provide sample test utterances.
- Provide expected JSON payloads sent to the gateway.
```
