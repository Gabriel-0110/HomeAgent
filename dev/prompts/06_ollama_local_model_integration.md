# Prompt 6 — Ollama Local Model Integration

**Recommended model:** GPT-5.4  
**Purpose:** Local model provider integration.

```text
Implement the Ollama integration for Home Agent Gateway.

Goal:
Allow the Alexa Skill to send natural speech to a local Ollama model through the Home Agent Gateway.

Configuration:
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_DEFAULT_MODEL=llama3.1:8b
REQUEST_TIMEOUT_SECONDS=12

Implement OllamaClient:
1. health_check()
   - GET /api/tags
   - Return available models.

2. list_models()
   - Return installed model names.

3. chat(message, profile, context=None)
   - POST /api/chat preferred.
   - Use stream=false.
   - Use selected profile model.
   - Include system prompt.
   - Include optional Home Assistant context.
   - Return clean response text.

4. generate_fallback(message, profile, context=None)
   - Use /api/generate if /api/chat fails or project prefers it.

Voice system prompt:
“You are Home Agent, a concise voice assistant connected to Home Assistant. Answer in a way that sounds natural when spoken by Alexa. Keep responses short, direct, and helpful. Do not use markdown, code fences, URLs, tables, or long lists. If the user asks to control devices and device control is not enabled, explain that control is not enabled yet.”

Routing behavior:
- For general chat, call Ollama.
- For home summary, use Home Assistant summary directly or ask Ollama to compress it.
- For status, do not call the model unless needed.
- For unsupported requests, answer gracefully.

Model profile support:
Read config/model_profiles.json.
If requested profile does not exist:
- Return available profiles.
If model is not installed:
- Say the selected model is not installed and include the model name.

Deliverables:
- Ollama client module.
- Profile manager module.
- Updated gateway routes.
- .env.example.
- README section:
  - install Ollama
  - pull a model
  - run gateway
  - test with curl
```
