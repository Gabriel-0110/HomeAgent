# Prompt 10 — Add Tests and Local Simulation

**Recommended model:** GPT-5.4  
**Purpose:** Testing harness and local simulation.

```text
Add a local testing/simulation setup for the Home Agent Alexa Skill and gateway.

Goal:
I need to test the Alexa request flow without constantly using the Alexa Developer Console.

Implement:
1. Sample Alexa request JSON files:
   - tests/events/launch_request.json
   - tests/events/talk_to_agent.json
   - tests/events/home_summary.json
   - tests/events/agent_status.json
   - tests/events/set_profile.json
   - tests/events/repeat_last_response.json
   - tests/events/stop_request.json

2. A local script:
   scripts/test_lambda_event.py
   It should:
   - load a JSON event file
   - call lambda_handler(event, fake_context)
   - print the Alexa response JSON

3. Gateway test script:
   scripts/test_gateway.py
   It should:
   - call /health
   - call /api/alexa/message with a sample message
   - print status and response

4. Optional pytest tests if project uses pytest:
   - test response builder
   - test slot extraction
   - test response truncation
   - test gateway auth
   - test profile loading
   - test Home Assistant summary parsing using mocked entity data

5. README test section:
   Include exact commands.

Requirements:
- Do not require real Alexa credentials for local simulation.
- Do not require real Home Assistant for mocked tests.
- Keep tests simple and maintainable.
```
