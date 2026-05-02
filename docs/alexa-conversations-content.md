# Alexa Conversations Content for "Home Agent" Skill

Below is the complete Alexa Conversations content for the Home Agent skill, generated as per the prompt. This includes slot types, API definitions, utterance sets, responses, dialogs, multimodal responses, and custom tasks.

Note: The current Home Agent project is set up as a standard Alexa Custom Skill with read-only MVP. Implementing Alexa Conversations would require converting the skill type and updating the interaction model structure. Device control APIs are included for completeness but should remain disabled in the MVP per AGENTS.md safety rules.

---

## 1. Slot Types

### DeviceStatus

Kind: properties

Properties:

- deviceName: AMAZON.Room (list: no)
- state: DeviceState (list: no)
- brightness: AMAZON.NUMBER (list: no)
- color: AMAZON.Color (list: no)
- temperature: AMAZON.NUMBER (list: no)

Rationale: Represents the status of a smart home device after an action or query.

### DeviceState

Kind: values

Values:

- on | ID: on | Synonyms: turned on, activated, enabled
- off | ID: off | Synonyms: turned off, deactivated, disabled
- dimmed | ID: dimmed | Synonyms: lowered, reduced
- locked | ID: locked | Synonyms: secured, closed
- unlocked | ID: unlocked | Synonyms: unsecured, opened

Rationale: Defines possible states for devices like lights, switches, locks.

### SceneName

Kind: values

Values:

- good night | ID: good_night | Synonyms: bedtime, sleep mode, night time
- good morning | ID: good_morning | Synonyms: wake up, morning routine
- away | ID: away | Synonyms: vacation, out of house
- home | ID: home | Synonyms: arrived, back home

Rationale: Common smart home scenes for routine automation.

### TemperatureSetting

Kind: properties

Properties:

- targetTemp: AMAZON.NUMBER (list: no)
- unit: TemperatureUnit (list: no)

Rationale: For thermostat temperature settings.

### TemperatureUnit

Kind: values

Values:

- fahrenheit | ID: f | Synonyms: f, degrees f
- celsius | ID: c | Synonyms: c, degrees c

Rationale: Temperature units for thermostat control.

Built-in types used: AMAZON.Room, AMAZON.Color, AMAZON.NUMBER, AMAZON.TIME, AMAZON.DATE

---

## 2. API Definitions

### TurnOnDevice

Description: Turns on a specified device or devices in a room.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)

Return Type: DeviceStatus

### TurnOffDevice

Description: Turns off a specified device or devices in a room.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)

Return Type: DeviceStatus

### SetBrightness

Description: Sets the brightness level for lights in a room.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)
- brightness: AMAZON.NUMBER (optional: no, list: no)

Return Type: DeviceStatus

### SetColor

Description: Changes the color of lights in a room.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)
- color: AMAZON.Color (optional: no, list: no)

Return Type: DeviceStatus

### SetTemperature

Description: Sets the target temperature for the thermostat.

Arguments:

- targetTemp: AMAZON.NUMBER (optional: no, list: no)
- unit: TemperatureUnit (optional: yes, list: no)

Return Type: TemperatureSetting

### ActivateScene

Description: Activates a predefined smart home scene.

Arguments:

- sceneName: SceneName (optional: no, list: no)

Return Type: DeviceStatus

### GetDeviceStatus

Description: Queries the current status of devices in a room.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)

Return Type: DeviceStatus

### LockDevice

Description: Locks a specified lock device.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)

Return Type: DeviceStatus

### UnlockDevice

Description: Unlocks a specified lock device.

Arguments:

- deviceName: AMAZON.Room (optional: yes, list: no)

Return Type: DeviceStatus

---

## 3. Utterance Sets

### TurnOnUtterances

Dialog Act: Invoke APIs
Associated API: TurnOnDevice

Sample Utterances (minimum 10-15 variations):

1. "turn on the {deviceName} lights"
2. "turn on lights in {deviceName}"
3. "switch on the {deviceName}"
4. "activate the {deviceName} devices"
5. "turn on everything in {deviceName}"
6. "lights on in {deviceName}"
7. "please turn on the {deviceName} lights"
8. "can you turn on lights in {deviceName}"
9. "switch on lights for {deviceName}"
10. "activate {deviceName} lighting"
11. "turn on the {deviceName} room lights"
12. "lights on for {deviceName}"
13. "power on {deviceName}"
14. "turn on devices in {deviceName}"
15. "enable {deviceName} lights"

Slots:

- deviceName: AMAZON.Room (list: no)

### TurnOffUtterances

Dialog Act: Invoke APIs
Associated API: TurnOffDevice

Sample Utterances (minimum 10-15 variations):

1. "turn off the {deviceName} lights"
2. "turn off lights in {deviceName}"
3. "switch off the {deviceName}"
4. "deactivate the {deviceName} devices"
5. "turn off everything in {deviceName}"
6. "lights off in {deviceName}"
7. "please turn off the {deviceName} lights"
8. "can you turn off lights in {deviceName}"
9. "switch off lights for {deviceName}"
10. "deactivate {deviceName} lighting"
11. "turn off the {deviceName} room lights"
12. "lights off for {deviceName}"
13. "power off {deviceName}"
14. "turn off devices in {deviceName}"
15. "disable {deviceName} lights"

Slots:

- deviceName: AMAZON.Room (list: no)

### SetBrightnessUtterances

Dialog Act: Invoke APIs
Associated API: SetBrightness

Sample Utterances (minimum 10-15 variations):

1. "set {deviceName} lights to {brightness} percent"
2. "dim the {deviceName} to {brightness}"
3. "change brightness in {deviceName} to {brightness}"
4. "set lights brightness to {brightness} in {deviceName}"
5. "make {deviceName} lights {brightness} percent bright"
6. "adjust {deviceName} lighting to {brightness}"
7. "set the brightness to {brightness} for {deviceName}"
8. "dim lights in {deviceName} to {brightness}"
9. "brightness {brightness} in {deviceName}"
10. "set {deviceName} to {brightness} brightness"
11. "change light level in {deviceName} to {brightness}"
12. "make it {brightness} percent in {deviceName}"
13. "adjust brightness to {brightness} for {deviceName} lights"
14. "set brightness level to {brightness} in {deviceName}"
15. "lights at {brightness} in {deviceName}"

Slots:

- deviceName: AMAZON.Room (list: no)
- brightness: AMAZON.NUMBER (list: no)

### ConfirmYes

Dialog Act: Confirm

Sample Utterances (minimum 10-15 variations):

1. "yes"
2. "yeah"
3. "sure"
4. "that's right"
5. "correct"
6. "yes please"
7. "yep"
8. "affirmative"
9. "that's correct"
10. "yes I do"
11. "sure thing"
12. "absolutely"
13. "yes that's fine"
14. "okay"
15. "alright"

Slots:

- (none)

### ConfirmNo

Dialog Act: Deny

Sample Utterances (minimum 10-15 variations):

1. "no"
2. "nope"
3. "that's wrong"
4. "incorrect"
5. "no thanks"
6. "nah"
7. "negative"
8. "that's not right"
9. "no I don't"
10. "not really"
11. "definitely not"
12. "no that's wrong"
13. "cancel"
14. "stop"
15. "never mind"

Slots:

- (none)

---

## 4. Responses

### RequestDeviceName

Response Act: Request

- If Request: arguments = [deviceName]

Arguments (inputs to this response):

- deviceName: AMAZON.Room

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
          "content": "Which room would you like me to control?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Which room should I adjust?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Can you tell me which room?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Which room are you referring to?"
        }
      ]
    }
  }
}
```

### ConfirmDeviceAction

Response Act: ConfirmAction

- If ConfirmAction: actionName = TurnOnDevice

Arguments (inputs to this response):

- deviceName: AMAZON.Room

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
          "content": "Do you want me to turn on the lights in ${payload.deviceName}?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Should I activate the ${payload.deviceName} lights?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Confirm turning on lights in ${payload.deviceName}?"
        }
      ]
    }
  }
}
```

### NotifySuccess

Response Act: Notify

- If Notify: actionName = TurnOnDevice, success = true

Arguments (inputs to this response):

- result: DeviceStatus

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
          "content": "Done! The ${payload.result.deviceName} lights are now ${payload.result.state}."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Okay, I've turned on the lights in ${payload.result.deviceName}."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "The ${payload.result.deviceName} is now on."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Lights in ${payload.result.deviceName} are activated."
        }
      ]
    }
  }
}
```

### NotifyFailure

Response Act: Notify

- If Notify: actionName = TurnOnDevice, success = false

Arguments (inputs to this response):

- result: DeviceStatus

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
          "content": "Sorry, I couldn't reach the ${payload.result.deviceName} device."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "There was an issue controlling ${payload.result.deviceName}."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I couldn't turn on the lights in ${payload.result.deviceName}."
        }
      ]
    }
  }
}
```

### OfferMoreHelp

Response Act: Offer

- If Offer: actionName = TurnOnDevice

Arguments (inputs to this response):

- result: DeviceStatus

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
          "content": "Would you like to adjust the brightness or change the color?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Can I help with anything else for your ${payload.result.deviceName}?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Need me to do anything else with the lights?"
        }
      ]
    }
  }
}
```

### RequestMore

Response Act: ReqMore

Arguments (inputs to this response):

- (none)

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
          "content": "Is there anything else I can help you with?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What else would you like me to do?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Can I assist with anything else?"
        }
      ]
    }
  }
}
```

### Goodbye

Response Act: Bye

Arguments (inputs to this response):

- (none)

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
          "content": "Goodbye!"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "See you later!"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Have a great day!"
        }
      ]
    }
  }
}
```

### ProvideHelp

Response Act: Notify

- If Notify: actionName = null, success = true

Arguments (inputs to this response):

- (none)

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
          "content": "I can help you control your smart home devices. Try saying 'turn on the living room lights' or 'set the thermostat to 72 degrees'."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "You can ask me to turn lights on or off, adjust brightness, change colors, set temperatures, or activate scenes."
        }
      ]
    }
  }
}
```

---

## 5. Dialogs

### TurnOnLightsDialog

Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER: "turn on the living room lights"
  ALEXA: "Do you want me to turn on the lights in living room?"
  USER: "yes"
  ALEXA: "Done! The living room lights are now on. Would you like to adjust the brightness or change the color?"
  USER: "set brightness to 50"
  ALEXA: "Okay, I've set the living room lights to 50 percent brightness."

Annotations:
  Turn 1 (USER): Utterance Set = TurnOnUtterances, Slots = {deviceName: "living room"}
  Turn 2 (ALEXA): Response = ConfirmDeviceAction, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER): Utterance Set = ConfirmYes, Slots = {}
  Turn 4 (ALEXA): Response = NotifySuccess, Act = Notify, API = TurnOnDevice
  Turn 5 (USER): Utterance Set = SetBrightnessUtterances, Slots = {deviceName: "living room", brightness: 50}
  Turn 6 (ALEXA): Response = NotifySuccess, Act = Notify, API = SetBrightness

### SetTemperatureDialog

Slot Types Used: AMAZON.NUMBER, TemperatureUnit, TemperatureSetting

Turns:
  USER: "set the temperature to 72"
  ALEXA: "Do you want me to set the thermostat to 72 degrees?"
  USER: "yes"
  ALEXA: "Okay, I've set the temperature to 72 degrees."

Annotations:
  Turn 1 (USER): Utterance Set = SetTemperatureUtterances, Slots = {targetTemp: 72}
  Turn 2 (ALEXA): Response = ConfirmAction, Act = ConfirmAction, API = SetTemperature
  Turn 3 (USER): Utterance Set = ConfirmYes, Slots = {}
  Turn 4 (ALEXA): Response = NotifySuccess, Act = Notify, API = SetTemperature

### ActivateSceneDialog

Slot Types Used: SceneName, DeviceStatus

Turns:
  USER: "activate good night scene"
  ALEXA: "Do you want me to activate the good night scene?"
  USER: "yes"
  ALEXA: "Done! The good night scene is now active."

Annotations:
  Turn 1 (USER): Utterance Set = ActivateSceneUtterances, Slots = {sceneName: "good night"}
  Turn 2 (ALEXA): Response = ConfirmAction, Act = ConfirmAction, API = ActivateScene
  Turn 3 (USER): Utterance Set = ConfirmYes, Slots = {}
  Turn 4 (ALEXA): Response = NotifySuccess, Act = Notify, API = ActivateScene

### ErrorHandlingDialog

Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER: "turn on the garage lights"
  ALEXA: "Do you want me to turn on the lights in garage?"
  USER: "yes"
  ALEXA: "Sorry, I couldn't reach the garage device. Want to try a different room?"
  USER: "try the kitchen"
  ALEXA: "Do you want me to turn on the lights in kitchen?"
  USER: "yes"
  ALEXA: "Done! The kitchen lights are now on."

Annotations:
  Turn 1 (USER): Utterance Set = TurnOnUtterances, Slots = {deviceName: "garage"}
  Turn 2 (ALEXA): Response = ConfirmDeviceAction, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER): Utterance Set = ConfirmYes, Slots = {}
  Turn 4 (ALEXA): Response = NotifyFailure, Act = Notify, API = TurnOnDevice
  Turn 5 (USER): Utterance Set = RequestAltUtterances, Slots = {deviceName: "kitchen"}
  Turn 6 (ALEXA): Response = ConfirmDeviceAction, Act = ConfirmAction, API = TurnOnDevice
  Turn 7 (USER): Utterance Set = ConfirmYes, Slots = {}
  Turn 8 (ALEXA): Response = NotifySuccess, Act = Notify, API = TurnOnDevice

### MultiDeviceDialog

Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER: "turn off all lights"
  ALEXA: "Do you want me to turn off all the lights?"
  USER: "yes"
  ALEXA: "Done! All lights are now off. Is there anything else?"

Annotations:
  Turn 1 (USER): Utterance Set = TurnOffAllUtterances, Slots = {}
  Turn 2 (ALEXA): Response = ConfirmAction, Act = ConfirmAction, API = TurnOffDevice
  Turn 3 (USER): Utterance Set = ConfirmYes, Slots = {}
  Turn 4 (ALEXA): Response = NotifySuccess+ReqMore, Act = Notify, API = TurnOffDevice

---

## 6. Multimodal Responses

### DeviceStatusCard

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
      "direction": "column",
      "items": [
        {
          "type": "Text",
          "text": "Device Status",
          "fontSize": "24dp"
        },
        {
          "type": "Text",
          "text": "${payload.result.deviceName}: ${payload.result.state}",
          "fontSize": "18dp"
        },
        {
          "type": "Text",
          "text": "Brightness: ${payload.result.brightness}%",
          "fontSize": "16dp",
          "when": "${payload.result.brightness != null}"
        },
        {
          "type": "Text",
          "text": "Color: ${payload.result.color}",
          "fontSize": "16dp",
          "when": "${payload.result.color != null}"
        }
      ]
    }
  }
}
```

Description: Displays the current status of a device including name, state, brightness, and color on screen-enabled devices.

### ThermostatDisplay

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
      "direction": "column",
      "alignItems": "center",
      "items": [
        {
          "type": "Text",
          "text": "Thermostat",
          "fontSize": "24dp"
        },
        {
          "type": "Text",
          "text": "${payload.result.targetTemp}°${payload.result.unit}",
          "fontSize": "48dp",
          "color": "blue"
        },
        {
          "type": "Text",
          "text": "Target Temperature",
          "fontSize": "16dp"
        }
      ]
    }
  }
}
```

Description: Shows the current thermostat setting with large, prominent temperature display.

### ScenePreview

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
      "direction": "column",
      "items": [
        {
          "type": "Text",
          "text": "Scene Activated",
          "fontSize": "24dp"
        },
        {
          "type": "Text",
          "text": "${payload.result.sceneName}",
          "fontSize": "32dp",
          "color": "green"
        },
        {
          "type": "Text",
          "text": "All devices adjusted accordingly",
          "fontSize": "16dp"
        }
      ]
    }
  }
}
```

Description: Confirms scene activation with visual feedback showing the scene name.

---

## 7. Custom Tasks

### TurnOffAllLights

Version: 1
Access: public

File: /tasks/TurnOffAllLights.1.json

Input Parameters:

- none (no parameters needed)

Full OpenAPI JSON spec:

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Turn off all lights in the home",
    "version": "1"
  },
  "paths": {
    "/TurnOffAllLights": {
      "summary": "Turns off all lights in the smart home",
      "post": {
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {}
              }
            }
          }
        }
      }
    }
  }
}
```

### SetGoodNightScene

Version: 1
Access: public

File: /tasks/SetGoodNightScene.1.json

Input Parameters:

- none

Full OpenAPI JSON spec:

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Activate the good night scene",
    "version": "1"
  },
  "paths": {
    "/SetGoodNightScene": {
      "summary": "Activates the predefined good night scene",
      "post": {
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {}
              }
            }
          }
        }
      }
    }
  }
}
```

### SetEcoTemperature

Version: 1
Access: public

File: /tasks/SetEcoTemperature.1.json

Input Parameters:

- targetTemp: number (target temperature, e.g., 68 for energy saving)

Full OpenAPI JSON spec:

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Set thermostat to eco mode temperature",
    "version": "1"
  },
  "paths": {
    "/SetEcoTemperature": {
      "summary": "Sets the thermostat to an energy-saving temperature",
      "post": {
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "targetTemp": {
                    "type": "number",
                    "description": "Target temperature for eco mode",
                    "example": 68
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
```

skill.json registration snippet:

```json
{
  "apis": {
    "custom": {
      "tasks": [
        {
          "name": "TurnOffAllLights",
          "version": "1"
        },
        {
          "name": "SetGoodNightScene",
          "version": "1"
        },
        {
          "name": "SetEcoTemperature",
          "version": "1"
        }
      ]
    }
  }
}
```