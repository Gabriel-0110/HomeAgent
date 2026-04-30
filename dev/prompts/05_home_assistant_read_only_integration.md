# Prompt 5 — Home Assistant Read-only Integration First

**Recommended model:** GPT-5.4  
**Purpose:** Safe Home Assistant status integration.

```text
Implement the Home Assistant integration for Home Agent Gateway.

Important:
Start read-only. Do not turn devices on/off yet. This MVP should prove Alexa → Agent → Home Assistant status flow safely.

Configuration:
HOME_ASSISTANT_URL
HOME_ASSISTANT_TOKEN
HOME_ASSISTANT_WEBHOOK_URL optional

Implement a HomeAssistantClient with:
1. health_check()
   - GET /api/
   - Return ok/error.

2. get_states()
   - GET /api/states
   - Return parsed entities.

3. summarize_home()
   - Generate a structured summary:
     - lights currently on
     - unavailable entities
     - open doors/windows/contact sensors
     - cameras unavailable
     - recent motion sensors if state available
     - climate entities and current temp if present
   - Keep raw summary machine-readable for model prompt.

4. format_voice_summary()
   - Converts summary into a short Alexa-friendly response.

Entity handling:
- Lights: domain light, state on.
- Switches/plugs: domain switch, state on.
- Binary sensors:
  - device_class door/window/opening/motion if available.
  - otherwise infer from entity_id/name cautiously.
- Cameras: domain camera.
- Climate: domain climate.

Return example:
{
  "reply": "The house looks normal. Three lights are on: bedroom vanity, office floor lamp, and hallway. The entrance door is closed. No cameras appear unavailable.",
  "card_text": "...",
  "should_end_session": false
}

Requirements:
- Robust error handling.
- Timeouts.
- No secrets in logs.
- If Home Assistant is not configured, say:
  “Home Assistant is not connected yet.”
- If Home Assistant is unreachable, say:
  “I could not reach Home Assistant right now.”

Add tests or simple test script if the project has no testing framework.
Update README with setup steps for Long-Lived Access Token in Home Assistant.
```
