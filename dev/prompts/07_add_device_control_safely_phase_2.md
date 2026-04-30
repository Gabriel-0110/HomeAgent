# Prompt 7 — Add Device Control, Safely

**Recommended model:** GPT-5.5  
**Purpose:** Phase 2 only. Safety-critical.

```text
Extend Home Agent Gateway to support safe Home Assistant device control from Alexa voice requests.

Important safety requirements:
- Default mode must remain read-only.
- Device control requires ENABLE_HOME_CONTROL=true.
- High-risk actions require confirmation or should be blocked.
- Do not unlock doors, open garage doors, disable alarms, or expose cameras without explicit future safety design.
- For MVP, allow only low-risk actions:
  - turn light on/off
  - turn switch on/off
  - activate scene
  - run script if allowlisted

Configuration:
ENABLE_HOME_CONTROL=false
HOME_CONTROL_ALLOWED_DOMAINS=light,switch,scene,script
HOME_CONTROL_ALLOWLIST=config/home_control_allowlist.json

Allowlist example:
{
  "entities": [
    "light.office_floor_lamp",
    "light.bedroom_vanity",
    "switch.kasa_air_purifier"
  ],
  "scenes": [
    "scene.night_mode",
    "scene.movie_mode"
  ],
  "scripts": [
    "script.home_agent_test"
  ]
}

Implement:
1. parse_control_intent(message)
   - Identify action: turn_on, turn_off, activate.
   - Identify target phrase.
   - Match target phrase to allowed entities/scenes/scripts.
   - Use simple deterministic matching first.
   - Do not rely only on LLM for executing actions.

2. call_service(domain, service, entity_id)
   - POST /api/services/{domain}/{service}
   - Include entity_id.

3. confirmation response:
   - “I turned off the office floor lamp.”
   - “I found two matching devices. Please be more specific.”
   - “Device control is not enabled yet.”
   - “That action is not allowed for safety.”

4. Add route mode=control if needed.

Alexa behavior:
TalkToAgentIntent can route control-like messages to control handler:
- “turn off the office lamp”
- “turn on the bedroom vanity”
- “start night mode”

Testing:
- Provide curl examples.
- Provide dry-run mode:
  HOME_CONTROL_DRY_RUN=true
  It should say what it would do without calling HA.

Do not implement dangerous domains.
Do not create broad unrestricted service-call capability.
```
