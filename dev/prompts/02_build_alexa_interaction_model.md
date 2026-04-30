# Prompt 2 — Build the Alexa Interaction Model

**Recommended model:** GPT-5.4  
**Purpose:** Update Alexa model JSON. Small file changes only.

```text
You are working inside the Alexa Skill project for “Home Agent”.

Implement the interaction model for a Custom Alexa Skill that captures open-ended speech and routes it to a Python Lambda backend.

Invocation name:
home agent

Skill name:
Home Agent

MVP behavior:
User says:
- “Alexa, open home agent”
Alexa replies:
- “Home Agent is online. What should I check?”

Then the user can say:
- “what lights are on”
- “summarize the house”
- “ask my local model why the office lamp is offline”
- “check home assistant”
- “what is the status of the agent”
- “use llama three point one”
- “switch to the default profile”
- “repeat that”
- “stop”

Required intents:
1. LaunchRequest handling in backend.
2. TalkToAgentIntent
   - captures free-form speech.
   - slot name: userMessage
   - slot type: AMAZON.SearchQuery
3. HomeSummaryIntent
   - for direct home summary requests.
4. AgentStatusIntent
   - for checking if the agent/backend/model/Home Assistant are reachable.
5. SetModelProfileIntent
   - initial stub for selecting a local model/profile.
   - slot name: profileName
   - use AMAZON.SearchQuery or the closest available compatible slot type.
6. RepeatLastResponseIntent
   - repeats previous assistant answer from session attributes.
7. AMAZON.HelpIntent
8. AMAZON.CancelIntent
9. AMAZON.StopIntent
10. AMAZON.FallbackIntent if supported by the current locale/model.

Sample utterances:
TalkToAgentIntent:
- {userMessage}
- ask {userMessage}
- tell me {userMessage}
- check {userMessage}
- ask home agent {userMessage}
- tell home agent {userMessage}
- send {userMessage} to my agent

HomeSummaryIntent:
- summarize the house
- give me a home summary
- what is happening at home
- is everything okay at home
- check my home
- check home assistant

AgentStatusIntent:
- check agent status
- is home agent online
- is the local model running
- check the model
- check ollama
- check home assistant connection
- check system status

SetModelProfileIntent:
- use {profileName}
- switch to {profileName}
- use model {profileName}
- switch model to {profileName}
- set profile to {profileName}

RepeatLastResponseIntent:
- repeat that
- say that again
- repeat the last answer
- what did you say

Requirements:
- Update the interaction model JSON correctly for English US.
- Keep invocation name lowercase: “home agent”.
- Do not include “open”, “ask”, “launch”, “start”, “run”, “app”, or “skill” in the invocation name.
- Build-compatible JSON only.
- Preserve any existing required Alexa-hosted project structure.
- After changes, explain exactly which file was changed and what changed.
- Do not implement backend logic in this step unless the existing build requires a minimal placeholder.
```
