# LLM Prompt: Draft Alexa Conversations Content for "Home Agent" Skill

You are an Alexa skill content designer. Your task is to produce all the content needed for an Alexa Conversations skill called "Home Agent" — a smart home controller that lets users manage their home devices through natural conversation with Alexa.

The skill currently has this minimal content:

- 1 Utterance Set ("welcome" — single utterance "let's get started")
- 5 Responses (`provide_help`, `bye`, `reqmore`, `out_of_domain`, `welcome` — all with 0 arguments)
- 1 Slot Type (`AMAZON.SearchQuery`)
- 0 Dialogs, 0 API Definitions, 0 Custom Tasks

You must produce content for each of the 7 content types below. For each, follow the format, rules, and constraints specified.

---

## 1. Slot Types (Custom with Properties)

**Docs:**

- <https://developer.amazon.com/en-US/docs/alexa/conversations/use-slot-types.html>
- <https://developer.amazon.com/en-US/docs/alexa/custom-skills/create-and-edit-custom-slot-types.html>

**What:** Slot types define how phrases in utterances are recognized and how data is passed between components. In Alexa Conversations, all slots, arguments, response types, and variables must have a slot type.

**Two kinds:**

- **Custom with properties** — hierarchical types used to pass structured data between APIs and Responses (e.g., a `DeviceStatus` type with properties `deviceName`, `state`, `brightness`)
- **Custom with values** — a representative list of possible values, IDs, and synonyms (e.g., a `RoomName` type with values "living room", "bedroom", "kitchen")

### Slot type format

```text
Name: {{SlotTypeName}}
Kind: properties | values

# If "properties":
Properties:
  - {{propertyName}}: {{slotType}} (list: yes|no)
  - ...

# If "values":
Values:
  - {{value}} | ID: {{id}} | Synonyms: {{syn1, syn2, ...}}
  - ...
```

### Slot type rules

- Names: alphabetic + underscores only. Dots reserved for built-in types.
- Max 5 items per list property.
- Lists only work with built-in slot types, not custom.
- Also indicate which built-in types (`AMAZON.Room`, `AMAZON.Color`, `AMAZON.NUMBER`, `AMAZON.DATE`, `AMAZON.TIME`, etc.) the skill should use.

### Slot type goal

Define all entity types needed for smart-home control (devices, rooms, states, scenes, colors, temperatures, etc.)

### Slot type output

- Name
- Kind (properties or values)
- Properties or Values list
- Rationale (why this type is needed)

---

## 2. API Definitions

**Docs:** <https://developer.amazon.com/en-US/docs/alexa/conversations/define-apis.html>

**What:** API Definitions define the interfaces to your Lambda backend. They specify what arguments the backend accepts (slot types) and what return type it produces. They are invoked during Alexa Response turns in a Dialog.

### API format

```text
API Name: {{APIName}} (PascalCase)

Arguments:
  - {{argName}} (camelCase): {{SlotType}} (optional: yes|no, list: yes|no)
  - ...

Return Type: {{SlotTypeName}} (custom type with properties)
```

### API rules

- Max 1 list argument per API.
- Best practice: 5 or fewer arguments.
- Use distinct slot types for arguments (avoid two args of the same type).
- At least one dialog must use the "Request Args" dialog act for each API.
- API name should be PascalCase (e.g., `TurnOnDevice`, `SetBrightness`).

### API goal

Define every backend action the skill can perform — turning devices on/off, setting brightness/color/temperature, querying status, setting scenes, timers, routines, etc.

### API output

- API Name
- Description (what it does)
- Arguments table (name, type, optional, list)
- Return Type (reference to a custom slot type with properties)

---

## 3. Utterance Sets

**Docs:** <https://developer.amazon.com/en-US/docs/alexa/conversations/add-utterance-sets.html>

**What:** Groups of sample utterances that users might say to Alexa. They are used when annotating User Input turns in a Dialog. Each set has a Dialog Act (typically "Invoke APIs") and optional slots.

### Utterance set format

```text
Utterance Set Name: {{name}}
Dialog Act: Invoke APIs | Confirm | Deny | Inform
Associated API (if Invoke APIs): {{APIName}}

Sample Utterances (minimum 10-15 variations):
  1. "{{utterance with optional {slotName} placeholders}}"
  2. ...

Slots:
  - {{slotName}}: {{SlotType}} (list: yes|no)
  - ...
```

### Utterance set rules

- Provide as many natural variations as possible (10-15 minimum per set).
- Slots are marked with `{curly braces}` in utterances.
- Include variations in formality, phrasing, word order.
- Include short and long forms ("turn on the lights" vs "can you please turn on the living room lights").
- Utterances for confirm/deny acts: "yes", "yeah", "sure", "that's right" / "no", "nope", "that's wrong".

### Utterance set goal

Cover all the ways users might phrase smart-home commands, queries, and confirmations.

### Utterance set output

- Name
- Dialog act + associated API
- 10-15 sample utterances with slot placeholders
- Slots table (name, type)

---

## 4. Responses

**Docs:** <https://developer.amazon.com/en-US/docs/alexa/conversations/create-responses.html>

**What:** Responses define what Alexa says back to the user. They consist of an Audio Response (APLA document — required) and optionally a Visual Response (APL). Each response has arguments (inputs from APIs or slots) and a Response Act.

### Response format

```text
Response Name: {{name}}

Response Act: Request | Notify | ConfirmArgs | ConfirmAction | Offer | ReqAlt | ReqMore | Bye
  - If Request: arguments = [{{api.arguments.argName}}, ...]
  - If Notify: actionName = {{APIName}}, success = true|false
  - If ConfirmAction: actionName = {{APIName}}
  - If Offer: actionName = {{APIName}}

Arguments (inputs to this response):
  - {{argName}}: {{SlotType}}
  - ...
```

### APLA document template

```json
{
  "type": "APL-A",
  "version": "0.9",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "RandomSelector",
      "items": [
        {
          "type": "Speech",
          "contentType": "text",
          "content": "{{Speech text with ${payload.argName} interpolation}}"
        }
      ]
    }
  }
}
```

### Response Act reference

| Act | Purpose | Example |
| --- | --- | --- |
| Request | Ask for a missing required argument | "Which room?" |
| ConfirmArgs | Confirm specific slot values before acting | "You said the living room, is that right?" |
| ConfirmAction | Confirm intent to invoke an API | "Do you want me to turn off all the lights?" |
| Notify (success) | Report API result | "Done, the living room lights are now on." |
| Notify (failure) | Report API failure | "Sorry, I couldn't reach that device." |
| Offer | Suggest a follow-up action | "Would you also like to adjust the thermostat?" |
| ReqAlt | Request alternative values (chained with Notify) | "That device isn't responding. Want to try a different one?" |
| ReqMore | Ask if user needs anything else | "Is there anything else?" |
| Bye | End conversation | "Goodbye!" |

**Valid chaining** (act + nextAct): Notify+Offer, Notify+ReqAlt, Notify+ReqMore, Notify+Bye

### Response rules

- Variable interpolation: `${payload.propertyName}`
- Always null-check: `"when": "${payload.result != null}"`
- Provide 2-4 speech variations per response (`RandomSelector` picks one)
- Keep responses conversational and concise

### Response goal

Draft responses for every interaction point: requesting args, confirming actions, reporting results, handling errors, offering follow-ups, and ending sessions.

### Response output

- Name
- Response Act (with params)
- Arguments table
- APLA JSON document with 2-4 speech variations
- (Existing responses to update: `provide_help`, `bye`, `reqmore`, `out_of_domain`, `welcome`)

---

## 5. Dialogs

**Docs:** <https://developer.amazon.com/en-US/docs/alexa/conversations/write-dialogs.html>

**What:** Dialogs are sample multi-turn conversations between User and Alexa that serve as training data. They must start with a USER turn and strictly alternate turns. Each dialog must invoke at least one API.

### Dialog format

```text
Dialog Name: {{name}}
Slot Types Used: {{list of slot types referenced}}

Turns:
  USER:  "{{what the user says}}"
  ALEXA: "{{what Alexa responds}}"
  USER:  "{{next user turn}}"
  ALEXA: "{{next Alexa turn}}"
  ...

Annotations:
  Turn 1 (USER):  Utterance Set = {{name}}, Slots = {slotName: value}
  Turn 2 (ALEXA): Response = {{name}}, Act = {{act}}, API = {{APIName}}
  ...
```

### Dialog rules

- Must start with USER turn.
- Turns must strictly alternate USER/ALEXA (exception: two consecutive ALEXA turns allowed if the first doesn't ask a question).
- All Alexa turns must ask a question UNLESS it's the final turn or the next Alexa turn has a question.
- Must include at least one API invocation.
- Punctuation matters — use grammatically correct English.
- You cannot have a dialog where the user provides ALL API arguments in a single utterance (at least one must be elicited by Alexa).
- Write 3-5 dialogs per major use case to provide training variety.

### Dialog goal

Create dialogs covering all smart-home scenarios: turning on/off devices, setting brightness, changing colors, adjusting thermostat, querying device status, setting scenes, multi-device control, error handling, etc.

### Dialog output

- Name
- Description of the scenario
- Full USER/ALEXA turn sequence
- Annotation notes (which utterance set, response, and API each turn maps to)

---

## 6. Multimodal Responses (Visual + Audio)

**Docs:** <https://developer.amazon.com/en-US/docs/alexa/alexa-presentation-language/understand-apl.html>

**What:** Multimodal Responses add visual elements (for Echo Show and other screen devices) to the voice experience. They come in three types: Visual (APL — graphics, images, slideshows), Audio (APL-A — speech and sound), and Widget.

### Multimodal response format

```text
Response Name: {{name}}
Type: Visual | Audio | Widget
Target Devices: Echo Show, Fire TV, etc.

APL Document:
{
  ... APL JSON ...
}
```

### Multimodal response goal

Design visual companions for key interactions — showing device status on screen, confirmation cards, scene previews, thermostat displays, etc.

### Multimodal response output

- Name
- Type
- Description of what's displayed
- APL document skeleton

---

## 7. Custom Tasks

**Docs:** <https://developer.amazon.com/en-US/docs/alexa/custom-skills/implement-custom-tasks-in-your-skill.html>

**What:** Tasks expose discrete skill actions that can be invoked by Alexa Routines, Quick Links, or other skills via Skill Connections. Defined as OpenAPI V3 JSON files.

### Task format

```text
Task Name: {{TaskName}}
Version: {{integer}}
Access: public | vendor-private

File: /tasks/{{TaskName}}.{{Version}}.json

Input Parameters:
  - {{paramName}}: {{type}} (description, constraints)
  - ...
```

### OpenAPI spec template

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "{{description}}",
    "version": "{{version}}"
  },
  "paths": {
    "/{{TaskName}}": {
      "summary": "{{summary}}",
      "post": {
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {}
            }
          }
        }
      }
    }
  }
}
```

### Task rules

- File naming: `{TaskName}.{Version}.json`
- POST method only, `application/json` only.
- No `$ref` to external files — all inline.
- 1-5 test examples per task.
- No PII/PHI in definitions.
- Must register in `skill.json` under `apis.custom.tasks`.

### Task goal

Define tasks for Alexa Routines integration — e.g., "turn off all lights", "set good night scene", "set thermostat to eco mode" — so users can trigger them from the Alexa app.

### Task output

- Name and version
- Description
- Input parameters
- Full OpenAPI JSON spec
- `skill.json` registration snippet

---

## Instructions

1. First, design the **slot types** — these are the foundation everything else references.
2. Then define the **API definitions** that use those slot types.
3. Next, create **utterance sets** for every user-facing interaction.
4. Write **responses** for every Alexa turn (with APLA JSON).
5. Compose **dialogs** that wire everything together as training conversations.
6. Add **multimodal responses** for screen-enabled devices.
7. Define **custom tasks** for Alexa Routines integration.

For the Home Agent skill, cover at minimum these smart-home capabilities:

- Lights: on/off, brightness, color
- Thermostat: set temperature, query current temp
- Scenes: activate predefined scenes (good night, good morning, away, home)
- Device status: query what's on, what's off, what's unavailable
- Locks: lock/unlock (with confirmation)
- Switches/plugs: on/off

Produce complete, ready-to-paste content for each section. Use the exact field formats and JSON structures shown above.
