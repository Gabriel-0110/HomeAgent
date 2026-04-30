# Prompt 1 — Deep Project Analysis + Implementation Plan

**Recommended model:** GPT-5.5  
**Purpose:** Architect pass only. No code changes.

```text
You are working inside the Alexa Skill project for “Home Agent”.

Goal:
Build an Alexa Custom Skill that acts as a natural voice gateway between Alexa, a local AI agent, Ollama models, and Home Assistant. This is not a simple smart-home skill. It is an early MVP for a broader OpenClaw/Hermes-style voice agent platform.

Context:
Home Assistant’s native voice modality is currently limited and feels robotic. This skill should provide a better natural voice experience by letting the user talk to Alexa normally, have the spoken message forwarded to an agent backend, and return a concise spoken answer.

High-level product vision:
- User installs the Alexa Skill.
- User configures a local model provider, starting with Ollama.
- User chooses/downloads a local model.
- User saves model/profile preferences.
- User connects the skill/backend to Home Assistant.
- Alexa becomes the polished voice layer.
- The agent becomes the reasoning layer.
- Home Assistant becomes the device/action layer.
- Later this expands into a full platform with OpenClaw, Hermes, API providers, voice profiles, model profiles, tools, and smart-home access.

Current MVP:
- Alexa-hosted Python skill.
- Invocation name: “home agent”.
- Main intent: free-form user speech.
- Backend should forward text to an agent endpoint.
- Agent endpoint can initially be local/dev configurable.
- Start with Ollama as the only model provider.
- Home Assistant integration can start as REST API/webhook-based.
- Responses must be short and voice-safe.

Your task:
Deeply inspect the current Alexa Skill project structure in VS Code.

Identify:
1. Skill package structure.
2. Lambda/backend code entry point.
3. Interaction model JSON location.
4. Existing intents, slots, samples, and endpoint config.
5. Any ASK/Alexa-hosted deployment files.
6. Any missing files needed for a clean Python skill.
7. How to add environment/config values safely.
8. How to test locally or through ASK Toolkit.

Then produce:
1. A concise architecture summary.
2. A list of files that must be changed.
3. A build plan divided into safe phases.
4. Any risks or constraints specific to Alexa Skills:
   - invocation name limitations
   - free-form speech limitations
   - response length limits
   - session behavior
   - privacy/security
   - local network restrictions from Alexa-hosted Lambda
5. Recommended MVP scope.

Important implementation preference:
Use Python wherever possible.

Do not write code yet.
First analyze and produce the implementation plan.
```
