# Alexa Conversations Content Generation

You must produce content for each of the 7 content types below. For each, follow the format, rules, and constraints specified.

## 1. Slot Types

Create custom slot types for the Home Agent skill. Include both properties and values types as needed. Use built-in Alexa types where appropriate (AMAZON.Room, AMAZON.Color, AMAZON.NUMBER, AMAZON.TIME, AMAZON.DATE).

Requirements:

- At least 3-5 custom slot types
- Mix of properties and values types
- Clear rationale for each type
- List built-in types used

Format:

```text
### SlotTypeName
Kind: properties|values

Properties: (if properties type)
  - propName: Type (list: yes|no)

Values: (if values type)
  - value | ID: id | Synonyms: syn1, syn2

Rationale: explanation
```

## 2. API Definitions

Define APIs that the skill will call to perform actions. Focus on smart home device control.

Requirements:

- At least 8-10 APIs
- Include arguments with types and optionality
- Return types matching slot types
- Cover turn on/off, brightness, color, temperature, scenes, status queries, locks

Format:

```text
### APIName
Description: brief description

Arguments:
  - argName: Type (optional: yes|no, list: yes|no)

Return Type: ReturnType
```

## 3. Utterance Sets

Create utterance sets that map user speech to API calls.

Requirements:

- At least 4-6 utterance sets
- 10-15 sample utterances per set with slot placeholders
- Include confirmation utterances (yes/no)
- Dialog acts: Invoke APIs, Confirm, Deny
- List slots used

Format:

```text
### UtteranceSetName
Dialog Act: Invoke APIs|Confirm|Deny
Associated API: APIName (if applicable)

Sample Utterances (minimum 10-15 variations):
  1. "utterance {slot}"
  ...

Slots:
  - slotName: Type (list: yes|no)
```

## 4. Responses

Define Alexa responses for different conversation states.

Requirements:

- At least 7-8 responses
- Response acts: Request, ConfirmAction, Notify, Offer, ReqMore, Bye
- APLA JSON documents for speech
- Arguments as inputs
- RandomSelector for variety

Format:

```text
### ResponseName
Response Act: Request|ConfirmAction|Notify|Offer|ReqMore|Bye
  - If Request: arguments = [arg1, arg2]
  - If ConfirmAction: actionName = APIName
  - If Notify: actionName = APIName, success = true|false

Arguments (inputs to this response):
  - argName: Type

APLA Document:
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
          "content": "Speech text"
        }
      ]
    }
  }
}

```text
```

## 5. Dialogs

Create sample conversation flows.

Requirements:

- At least 4-5 dialogs
- Multi-turn conversations
- Include error handling
- Annotations for each turn
- Use slot types from section 1

Format:

```text
### DialogName
Slot Types Used: Type1, Type2

Turns:
  USER: "utterance"
  ALEXA: "response"
  ...

Annotations:
  Turn 1 (USER): Utterance Set = SetName, Slots = {slot: value}
  Turn 2 (ALEXA): Response = ResponseName, Act = ActType, API = APIName
```

## 6. Multimodal Responses

Define visual responses for screen-enabled devices.

Requirements:

- At least 3 multimodal responses
- APL JSON documents
- Target devices: Echo Show, Fire TV
- Use data binding with payload

Format:

```text
### ResponseName
Type: Visual
Target Devices: Echo Show, Fire TV, etc.

APL Document:
```json

{
  "type": "APL",
  "version": "1.8",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "Container",
      ...
    }
  }
}

```text

Description: brief description
```

## 7. Custom Tasks

Define custom tasks for complex operations.

Requirements:

- At least 3 custom tasks
- OpenAPI JSON specs
- Input parameters where needed
- skill.json registration snippet

Format:

```text
### TaskName
Version: 1
Access: public

File: /tasks/TaskName.1.json

Input Parameters:
  - paramName: type (description)

Full OpenAPI JSON spec:
```json

{
  "openapi": "3.0.0",
  "info": {
    "title": "Task description",
    "version": "1"
  },
  "paths": {
    "/TaskName": {
      "summary": "Summary",
      "post": {
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "param": {
                    "type": "type",
                    "description": "desc"
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}

```text

skill.json registration snippet:
```json

{
  "apis": {
    "custom": {
      "tasks": [
        {
          "name": "TaskName",
          "version": "1"
        }
      ]
    }
  }
}

```text
```

Note: The current Home Agent project is set up as a standard Alexa Custom Skill with read-only MVP. Implementing Alexa Conversations would require converting the skill type and updating the interaction model structure. Device control APIs are included for completeness but should remain disabled in the MVP per AGENTS.md safety rules.
