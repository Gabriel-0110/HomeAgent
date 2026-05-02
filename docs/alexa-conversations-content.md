# Alexa Conversations Content for "Home Agent" Skill

Complete Alexa Conversations content covering all 7 content types. Generated from the prompt in `docs/placeholders.md`.

> **Note:** The current Home Agent project is a standard Alexa Custom Skill with read-only MVP. Implementing Alexa Conversations would require converting the skill type. Device control APIs are included for completeness but must remain disabled per AGENTS.md safety rules until Phase 9 safety review passes.

---

## 1. Slot Types

### Built-in Types Used

- `AMAZON.Room` — room names (living room, bedroom, kitchen, etc.)
- `AMAZON.Color` — color names (red, blue, warm white, etc.)
- `AMAZON.NUMBER` — numeric values (brightness %, temperature degrees)
- `AMAZON.DATE` — dates for scheduling
- `AMAZON.TIME` — times for scheduling

### DeviceState

```text
Name: DeviceState
Kind: values

Values:
  - on | ID: on | Synonyms: turned on, activated, enabled, powered on
  - off | ID: off | Synonyms: turned off, deactivated, disabled, powered off
  - dimmed | ID: dimmed | Synonyms: lowered, reduced, dim
  - locked | ID: locked | Synonyms: secured, bolted
  - unlocked | ID: unlocked | Synonyms: unsecured, unbolted, open
  - unavailable | ID: unavailable | Synonyms: unreachable, offline, not responding
```

Rationale: Defines all possible device states returned by APIs and used in responses.

### DeviceType

```text
Name: DeviceType
Kind: values

Values:
  - light | ID: light | Synonyms: lights, lamp, lamps, bulb, bulbs, lighting
  - switch | ID: switch | Synonyms: switches, plug, plugs, outlet, outlets
  - thermostat | ID: thermostat | Synonyms: temperature, heat, heating, cooling, ac, air conditioning, hvac
  - lock | ID: lock | Synonyms: locks, door lock, deadbolt
  - camera | ID: camera | Synonyms: cameras, security camera
  - sensor | ID: sensor | Synonyms: sensors, motion sensor, contact sensor, door sensor
```

Rationale: Lets users refer to device categories by common names and synonyms.

### SceneName

```text
Name: SceneName
Kind: values

Values:
  - good night | ID: good_night | Synonyms: bedtime, sleep mode, night time, nighttime
  - good morning | ID: good_morning | Synonyms: wake up, morning routine, sunrise
  - away | ID: away | Synonyms: vacation, leaving, out of house, goodbye
  - home | ID: home | Synonyms: arrived, back home, welcome home, i'm home
  - movie | ID: movie | Synonyms: movie time, movie night, theater mode, cinema
  - relax | ID: relax | Synonyms: chill, wind down, evening, relaxation
```

Rationale: Common smart home scenes for routine automation.

### TemperatureUnit

```text
Name: TemperatureUnit
Kind: values

Values:
  - fahrenheit | ID: f | Synonyms: f, degrees fahrenheit, degrees f
  - celsius | ID: c | Synonyms: c, degrees celsius, degrees c, centigrade
```

Rationale: Disambiguates temperature units for thermostat control.

### DeviceStatus

```text
Name: DeviceStatus
Kind: properties

Properties:
  - deviceName: AMAZON.Room (list: no)
  - deviceType: DeviceType (list: no)
  - state: DeviceState (list: no)
  - brightness: AMAZON.NUMBER (list: no)
  - color: AMAZON.Color (list: no)
  - temperature: AMAZON.NUMBER (list: no)
```

Rationale: Structured return type for API results — carries device name, type, state, and relevant attributes.

### TemperatureResult

```text
Name: TemperatureResult
Kind: properties

Properties:
  - currentTemp: AMAZON.NUMBER (list: no)
  - targetTemp: AMAZON.NUMBER (list: no)
  - unit: TemperatureUnit (list: no)
  - mode: DeviceState (list: no)
```

Rationale: Return type for thermostat operations — includes both current and target temperature.

### HomeStatusResult

```text
Name: HomeStatusResult
Kind: properties

Properties:
  - lightsOn: AMAZON.NUMBER (list: no)
  - lightsOff: AMAZON.NUMBER (list: no)
  - switchesOn: AMAZON.NUMBER (list: no)
  - unavailableCount: AMAZON.NUMBER (list: no)
  - summary: AMAZON.SearchQuery (list: no)
```

Rationale: Return type for whole-home status queries.

### SceneResult

```text
Name: SceneResult
Kind: properties

Properties:
  - sceneName: SceneName (list: no)
  - state: DeviceState (list: no)
```

Rationale: Return type for scene activation results.

### LockResult

```text
Name: LockResult
Kind: properties

Properties:
  - deviceName: AMAZON.Room (list: no)
  - state: DeviceState (list: no)
  - confirmed: AMAZON.NUMBER (list: no)
```

Rationale: Return type for lock/unlock operations, includes confirmation flag.

---

## 2. API Definitions

### TurnOnDevice

Description: Turns on a light, switch, or other device in a specified room.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |
| deviceType | DeviceType | yes | no |

Return Type: DeviceStatus

### TurnOffDevice

Description: Turns off a light, switch, or other device in a specified room.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |
| deviceType | DeviceType | yes | no |

Return Type: DeviceStatus

### SetBrightness

Description: Sets the brightness level for lights in a room.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |
| brightness | AMAZON.NUMBER | no | no |

Return Type: DeviceStatus

### SetColor

Description: Changes the color of lights in a room.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |
| color | AMAZON.Color | no | no |

Return Type: DeviceStatus

### SetTemperature

Description: Sets the target temperature for the thermostat.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| targetTemp | AMAZON.NUMBER | no | no |
| unit | TemperatureUnit | yes | no |

Return Type: TemperatureResult

### GetTemperature

Description: Queries the current thermostat temperature and mode.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |

Return Type: TemperatureResult

### ActivateScene

Description: Activates a predefined smart home scene.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| sceneName | SceneName | no | no |

Return Type: SceneResult

### GetDeviceStatus

Description: Queries the current status of devices, optionally filtered by room or type.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |
| deviceType | DeviceType | yes | no |

Return Type: HomeStatusResult

### LockDevice

Description: Locks a specified lock (e.g., front door).

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |

Return Type: LockResult

### UnlockDevice

Description: Unlocks a specified lock. Requires explicit confirmation.

| Argument | Type | Optional | List |
| --- | --- | --- | --- |
| deviceName | AMAZON.Room | yes | no |

Return Type: LockResult

---

## 3. Utterance Sets

### invoke_turn_on

```text
Utterance Set Name: invoke_turn_on
Dialog Act: Invoke APIs
Associated API: TurnOnDevice

Sample Utterances:
  1. "turn on the {deviceName} lights"
  2. "turn on lights in the {deviceName}"
  3. "switch on the {deviceName}"
  4. "lights on in the {deviceName}"
  5. "please turn on the {deviceName} lights"
  6. "can you turn on the lights in {deviceName}"
  7. "turn on {deviceType} in the {deviceName}"
  8. "power on the {deviceName} {deviceType}"
  9. "activate the {deviceName} lights"
  10. "turn on everything in {deviceName}"
  11. "switch on all {deviceType} in the {deviceName}"
  12. "enable the {deviceName} {deviceType}"
  13. "I need the {deviceName} lights on"
  14. "light up the {deviceName}"
  15. "could you turn on the {deviceName} for me"

Slots:
  - deviceName: AMAZON.Room (list: no)
  - deviceType: DeviceType (list: no)
```

### invoke_turn_off

```text
Utterance Set Name: invoke_turn_off
Dialog Act: Invoke APIs
Associated API: TurnOffDevice

Sample Utterances:
  1. "turn off the {deviceName} lights"
  2. "turn off lights in the {deviceName}"
  3. "switch off the {deviceName}"
  4. "lights off in the {deviceName}"
  5. "please turn off the {deviceName} lights"
  6. "can you turn off the lights in {deviceName}"
  7. "turn off {deviceType} in the {deviceName}"
  8. "power off the {deviceName} {deviceType}"
  9. "deactivate the {deviceName} lights"
  10. "turn off everything in {deviceName}"
  11. "switch off all {deviceType} in the {deviceName}"
  12. "disable the {deviceName} {deviceType}"
  13. "kill the {deviceName} lights"
  14. "shut off the {deviceName}"
  15. "I want the {deviceName} lights off"

Slots:
  - deviceName: AMAZON.Room (list: no)
  - deviceType: DeviceType (list: no)
```

### invoke_set_brightness

```text
Utterance Set Name: invoke_set_brightness
Dialog Act: Invoke APIs
Associated API: SetBrightness

Sample Utterances:
  1. "set {deviceName} lights to {brightness} percent"
  2. "dim the {deviceName} to {brightness}"
  3. "change brightness in {deviceName} to {brightness}"
  4. "set the brightness to {brightness} in the {deviceName}"
  5. "make the {deviceName} lights {brightness} percent"
  6. "adjust {deviceName} brightness to {brightness}"
  7. "dim the lights in {deviceName} to {brightness} percent"
  8. "{deviceName} lights at {brightness}"
  9. "set {deviceName} to {brightness} percent brightness"
  10. "brighten the {deviceName} to {brightness}"
  11. "lower the {deviceName} lights to {brightness} percent"
  12. "change the light level in {deviceName} to {brightness}"
  13. "I want {brightness} percent in the {deviceName}"
  14. "put the {deviceName} lights at {brightness}"
  15. "can you set {deviceName} brightness to {brightness}"

Slots:
  - deviceName: AMAZON.Room (list: no)
  - brightness: AMAZON.NUMBER (list: no)
```

### invoke_set_color

```text
Utterance Set Name: invoke_set_color
Dialog Act: Invoke APIs
Associated API: SetColor

Sample Utterances:
  1. "set the {deviceName} lights to {color}"
  2. "change the {deviceName} lights to {color}"
  3. "make the {deviceName} {color}"
  4. "turn the {deviceName} lights {color}"
  5. "set {deviceName} color to {color}"
  6. "change the color in {deviceName} to {color}"
  7. "I want {color} lights in the {deviceName}"
  8. "switch the {deviceName} to {color}"
  9. "{color} lights in the {deviceName} please"
  10. "can you make the {deviceName} lights {color}"
  11. "put {color} on the {deviceName} lights"
  12. "set {deviceName} lighting to {color}"
  13. "{deviceName} in {color} please"
  14. "change {deviceName} to {color} light"
  15. "I'd like {color} in the {deviceName}"

Slots:
  - deviceName: AMAZON.Room (list: no)
  - color: AMAZON.Color (list: no)
```

### invoke_set_temperature

```text
Utterance Set Name: invoke_set_temperature
Dialog Act: Invoke APIs
Associated API: SetTemperature

Sample Utterances:
  1. "set the temperature to {targetTemp} degrees"
  2. "set the thermostat to {targetTemp}"
  3. "change the temperature to {targetTemp}"
  4. "make it {targetTemp} degrees"
  5. "I want {targetTemp} degrees"
  6. "set temperature to {targetTemp} {unit}"
  7. "turn the heat to {targetTemp}"
  8. "set the ac to {targetTemp}"
  9. "adjust thermostat to {targetTemp} degrees"
  10. "change thermostat to {targetTemp}"
  11. "bump the temperature to {targetTemp}"
  12. "set it to {targetTemp} degrees {unit}"
  13. "can you set the temperature to {targetTemp}"
  14. "put the thermostat at {targetTemp}"
  15. "I'd like it {targetTemp} degrees in here"

Slots:
  - targetTemp: AMAZON.NUMBER (list: no)
  - unit: TemperatureUnit (list: no)
```

### invoke_get_temperature

```text
Utterance Set Name: invoke_get_temperature
Dialog Act: Invoke APIs
Associated API: GetTemperature

Sample Utterances:
  1. "what's the temperature"
  2. "what is the current temperature"
  3. "how warm is it"
  4. "how cold is it"
  5. "what's the thermostat set to"
  6. "check the temperature"
  7. "what is the thermostat at"
  8. "tell me the temperature"
  9. "what's the temperature inside"
  10. "how hot is it in here"
  11. "what's the current thermostat reading"
  12. "check the thermostat"

Slots:
  - (none)
```

### invoke_activate_scene

```text
Utterance Set Name: invoke_activate_scene
Dialog Act: Invoke APIs
Associated API: ActivateScene

Sample Utterances:
  1. "activate {sceneName} scene"
  2. "set {sceneName} scene"
  3. "turn on {sceneName}"
  4. "activate {sceneName}"
  5. "run the {sceneName} scene"
  6. "start {sceneName} mode"
  7. "I want {sceneName}"
  8. "switch to {sceneName}"
  9. "enable {sceneName} scene"
  10. "set the house to {sceneName}"
  11. "trigger {sceneName}"
  12. "can you activate {sceneName}"
  13. "put the house in {sceneName} mode"
  14. "time for {sceneName}"
  15. "it's {sceneName}"

Slots:
  - sceneName: SceneName (list: no)
```

### invoke_get_device_status

```text
Utterance Set Name: invoke_get_device_status
Dialog Act: Invoke APIs
Associated API: GetDeviceStatus

Sample Utterances:
  1. "what's going on at home"
  2. "give me a house summary"
  3. "what devices are on"
  4. "what lights are on"
  5. "what's turned on right now"
  6. "summarize the house"
  7. "home status"
  8. "check the {deviceName}"
  9. "what's happening in the {deviceName}"
  10. "are the {deviceName} lights on"
  11. "what's the status of the {deviceName}"
  12. "is anything on"
  13. "which devices are unavailable"
  14. "are any devices offline"
  15. "tell me about the house"

Slots:
  - deviceName: AMAZON.Room (list: no)
  - deviceType: DeviceType (list: no)
```

### invoke_lock

```text
Utterance Set Name: invoke_lock
Dialog Act: Invoke APIs
Associated API: LockDevice

Sample Utterances:
  1. "lock the {deviceName} door"
  2. "lock the {deviceName}"
  3. "secure the {deviceName}"
  4. "lock up the {deviceName}"
  5. "bolt the {deviceName} door"
  6. "can you lock the {deviceName}"
  7. "please lock the {deviceName} door"
  8. "make sure the {deviceName} is locked"
  9. "lock the {deviceName} for me"
  10. "secure the {deviceName} door"
  11. "I want the {deviceName} locked"
  12. "lock everything"

Slots:
  - deviceName: AMAZON.Room (list: no)
```

### invoke_unlock

```text
Utterance Set Name: invoke_unlock
Dialog Act: Invoke APIs
Associated API: UnlockDevice

Sample Utterances:
  1. "unlock the {deviceName} door"
  2. "unlock the {deviceName}"
  3. "open the {deviceName} lock"
  4. "can you unlock the {deviceName}"
  5. "please unlock the {deviceName} door"
  6. "unbolt the {deviceName} door"
  7. "let me in through the {deviceName}"
  8. "unlock the {deviceName} for me"
  9. "open the {deviceName}"
  10. "unsecure the {deviceName}"
  11. "I need the {deviceName} unlocked"
  12. "unlock the {deviceName} please"

Slots:
  - deviceName: AMAZON.Room (list: no)
```

### confirm_yes

```text
Utterance Set Name: confirm_yes
Dialog Act: Confirm

Sample Utterances:
  1. "yes"
  2. "yeah"
  3. "sure"
  4. "that's right"
  5. "correct"
  6. "yes please"
  7. "yep"
  8. "affirmative"
  9. "that's correct"
  10. "absolutely"
  11. "go ahead"
  12. "do it"
  13. "okay"
  14. "sure thing"
  15. "yes that's fine"

Slots:
  - (none)
```

### confirm_no

```text
Utterance Set Name: confirm_no
Dialog Act: Deny

Sample Utterances:
  1. "no"
  2. "nope"
  3. "that's wrong"
  4. "incorrect"
  5. "no thanks"
  6. "nah"
  7. "negative"
  8. "that's not right"
  9. "cancel"
  10. "stop"
  11. "never mind"
  12. "don't do that"
  13. "forget it"
  14. "no that's wrong"
  15. "definitely not"

Slots:
  - (none)
```

### inform_room

```text
Utterance Set Name: inform_room
Dialog Act: Inform

Sample Utterances:
  1. "the {deviceName}"
  2. "{deviceName}"
  3. "in the {deviceName}"
  4. "the {deviceName} room"
  5. "it's the {deviceName}"
  6. "I meant the {deviceName}"
  7. "{deviceName} please"
  8. "the one in the {deviceName}"
  9. "for the {deviceName}"
  10. "in {deviceName}"

Slots:
  - deviceName: AMAZON.Room (list: no)
```

### inform_brightness

```text
Utterance Set Name: inform_brightness
Dialog Act: Inform

Sample Utterances:
  1. "{brightness} percent"
  2. "{brightness}"
  3. "set it to {brightness}"
  4. "make it {brightness} percent"
  5. "{brightness} percent please"
  6. "about {brightness}"
  7. "I want {brightness} percent"
  8. "{brightness} percent brightness"
  9. "to {brightness}"
  10. "{brightness} would be good"

Slots:
  - brightness: AMAZON.NUMBER (list: no)
```

### inform_color

```text
Utterance Set Name: inform_color
Dialog Act: Inform

Sample Utterances:
  1. "{color}"
  2. "{color} please"
  3. "make it {color}"
  4. "I want {color}"
  5. "set it to {color}"
  6. "{color} would be nice"
  7. "change it to {color}"
  8. "how about {color}"
  9. "let's go with {color}"
  10. "{color} light"

Slots:
  - color: AMAZON.Color (list: no)
```

### inform_temperature

```text
Utterance Set Name: inform_temperature
Dialog Act: Inform

Sample Utterances:
  1. "{targetTemp} degrees"
  2. "{targetTemp}"
  3. "set it to {targetTemp}"
  4. "make it {targetTemp}"
  5. "{targetTemp} degrees {unit}"
  6. "{targetTemp} {unit}"
  7. "I want {targetTemp}"
  8. "about {targetTemp} degrees"
  9. "{targetTemp} please"
  10. "{targetTemp} would be good"

Slots:
  - targetTemp: AMAZON.NUMBER (list: no)
  - unit: TemperatureUnit (list: no)
```

---

## 4. Responses

### welcome

Response Act: Notify (success)

Arguments: (none)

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
          "content": "Welcome to Home Agent. What would you like to do?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Home Agent here. How can I help with your home?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Hey there! I'm ready to help with your smart home. What do you need?"
        }
      ]
    }
  }
}
```

### provide_help

Response Act: Notify (success)

Arguments: (none)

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
          "content": "I can control your smart home devices. Try saying turn on the living room lights, set the thermostat to 72, or activate the good night scene."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "You can ask me to turn lights on or off, adjust brightness and color, set temperatures, activate scenes, check device status, or lock your doors."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Here's what I can do: control lights and switches, change brightness and colors, set the thermostat, activate scenes, and check your home status."
        }
      ]
    }
  }
}
```

### bye

Response Act: Bye

Arguments: (none)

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
          "content": "Take care!"
        }
      ]
    }
  }
}
```

### reqmore

Response Act: ReqMore

Arguments: (none)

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
          "content": "Is there anything else I can help with?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What else would you like me to do?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Anything else?"
        }
      ]
    }
  }
}
```

### out_of_domain

Response Act: Notify (failure)

Arguments: (none)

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
          "content": "I'm not sure how to help with that. I can control your smart home devices — try asking about lights, temperature, or scenes."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "That's outside what I can do right now. I'm best with lights, thermostat, scenes, and device status."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I didn't understand that. Try asking me to turn on lights, check the temperature, or activate a scene."
        }
      ]
    }
  }
}
```

### request_room

Response Act: Request
Arguments requested: [deviceName]

Arguments: (none — this elicits deviceName)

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
          "content": "Which room?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Which room would you like?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What room should I use?"
        }
      ]
    }
  }
}
```

### request_brightness

Response Act: Request
Arguments requested: [brightness]

Arguments:

- deviceName: AMAZON.Room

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
          "content": "What brightness level? Give me a number from 0 to 100."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What percentage brightness would you like for the ${payload.deviceName}?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "How bright? Tell me a percentage."
        }
      ]
    }
  }
}
```

### request_color

Response Act: Request
Arguments requested: [color]

Arguments:

- deviceName: AMAZON.Room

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
          "content": "What color would you like?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Which color should I set the ${payload.deviceName} lights to?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What color?"
        }
      ]
    }
  }
}
```

### request_temperature

Response Act: Request
Arguments requested: [targetTemp]

Arguments: (none)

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
          "content": "What temperature would you like?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What should I set the thermostat to?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What temperature?"
        }
      ]
    }
  }
}
```

### request_scene

Response Act: Request
Arguments requested: [sceneName]

Arguments: (none)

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
          "content": "Which scene would you like? I have good night, good morning, away, home, movie, and relax."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "What scene should I activate?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Which scene?"
        }
      ]
    }
  }
}
```

### confirm_turn_on

Response Act: ConfirmAction
actionName: TurnOnDevice

Arguments:

- deviceName: AMAZON.Room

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
          "content": "Turn on the ${payload.deviceName} lights?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Should I turn on the lights in the ${payload.deviceName}?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "You want the ${payload.deviceName} lights on, right?"
        }
      ]
    }
  }
}
```

### confirm_turn_off

Response Act: ConfirmAction
actionName: TurnOffDevice

Arguments:

- deviceName: AMAZON.Room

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
          "content": "Turn off the ${payload.deviceName} lights?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Should I turn off the lights in the ${payload.deviceName}?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "You want the ${payload.deviceName} lights off?"
        }
      ]
    }
  }
}
```

### confirm_unlock

Response Act: ConfirmAction
actionName: UnlockDevice

Arguments:

- deviceName: AMAZON.Room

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
          "content": "Are you sure you want to unlock the ${payload.deviceName}? Please confirm."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I need to confirm — unlock the ${payload.deviceName} door?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "For safety, please confirm: unlock the ${payload.deviceName}?"
        }
      ]
    }
  }
}
```

### confirm_scene

Response Act: ConfirmAction
actionName: ActivateScene

Arguments:

- sceneName: SceneName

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
          "content": "Activate the ${payload.sceneName} scene?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Should I set the house to ${payload.sceneName} mode?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "You want the ${payload.sceneName} scene, right?"
        }
      ]
    }
  }
}
```

### notify_turn_on_success

Response Act: Notify (success)
actionName: TurnOnDevice

Arguments:

- result: DeviceStatus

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
          "content": "Done. The ${payload.result.deviceName} lights are on.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Got it. I turned on the ${payload.result.deviceName} lights.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "The ${payload.result.deviceName} is now on.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_turn_off_success

Response Act: Notify (success)
actionName: TurnOffDevice

Arguments:

- result: DeviceStatus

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
          "content": "Done. The ${payload.result.deviceName} lights are off.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Got it. I turned off the ${payload.result.deviceName} lights.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "The ${payload.result.deviceName} is now off.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_brightness_success

Response Act: Notify (success)
actionName: SetBrightness

Arguments:

- result: DeviceStatus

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
          "content": "Done. The ${payload.result.deviceName} lights are at ${payload.result.brightness} percent.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Set the ${payload.result.deviceName} brightness to ${payload.result.brightness} percent.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "${payload.result.deviceName} lights adjusted to ${payload.result.brightness} percent.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_color_success

Response Act: Notify (success)
actionName: SetColor

Arguments:

- result: DeviceStatus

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
          "content": "Done. The ${payload.result.deviceName} lights are now ${payload.result.color}.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Changed the ${payload.result.deviceName} to ${payload.result.color}.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "${payload.result.deviceName} is set to ${payload.result.color}.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_temperature_success

Response Act: Notify (success)
actionName: SetTemperature

Arguments:

- result: TemperatureResult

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
          "content": "Done. Thermostat set to ${payload.result.targetTemp} degrees.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I've set the temperature to ${payload.result.targetTemp} degrees.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Thermostat adjusted to ${payload.result.targetTemp}.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_get_temperature_success

Response Act: Notify (success)
actionName: GetTemperature

Arguments:

- result: TemperatureResult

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
          "content": "It's currently ${payload.result.currentTemp} degrees. The thermostat is set to ${payload.result.targetTemp}.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "The temperature is ${payload.result.currentTemp} degrees right now, with the target at ${payload.result.targetTemp}.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Current temperature is ${payload.result.currentTemp}. Target is ${payload.result.targetTemp} degrees.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_scene_success

Response Act: Notify (success)
actionName: ActivateScene

Arguments:

- result: SceneResult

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
          "content": "Done. The ${payload.result.sceneName} scene is active.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I've activated ${payload.result.sceneName}.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "${payload.result.sceneName} is now on.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_status_success

Response Act: Notify (success)
actionName: GetDeviceStatus

Arguments:

- result: HomeStatusResult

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
          "content": "${payload.result.summary}",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_lock_success

Response Act: Notify (success)
actionName: LockDevice

Arguments:

- result: LockResult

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
          "content": "Done. The ${payload.result.deviceName} is locked.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I've locked the ${payload.result.deviceName}.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "${payload.result.deviceName} is now secure.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_unlock_success

Response Act: Notify (success)
actionName: UnlockDevice

Arguments:

- result: LockResult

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
          "content": "Done. The ${payload.result.deviceName} is unlocked.",
          "when": "${payload.result != null}"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I've unlocked the ${payload.result.deviceName}.",
          "when": "${payload.result != null}"
        }
      ]
    }
  }
}
```

### notify_failure

Response Act: Notify (failure)

Arguments:

- result: DeviceStatus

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
          "content": "Sorry, I couldn't reach that device. It might be offline."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Something went wrong. The device isn't responding."
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I wasn't able to do that. The device may be unavailable."
        }
      ]
    }
  }
}
```

### offer_brightness

Response Act: Offer
actionName: SetBrightness

Arguments:

- result: DeviceStatus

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
          "content": "Would you also like to adjust the brightness?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Want me to change the brightness too?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Should I set the brightness level as well?"
        }
      ]
    }
  }
}
```

### offer_color

Response Act: Offer
actionName: SetColor

Arguments:

- result: DeviceStatus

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
          "content": "Would you like to change the color too?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "Want me to set a color for those lights?"
        }
      ]
    }
  }
}
```

### reqalt_device

Response Act: ReqAlt

Arguments: (none)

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
          "content": "That device isn't responding. Want to try a different room?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "I couldn't reach that one. Would you like to try another?"
        },
        {
          "type": "Speech",
          "contentType": "text",
          "content": "That's not available right now. Is there a different room you'd like?"
        }
      ]
    }
  }
}
```

---

## 5. Dialogs

### dialog_turn_on_with_room_elicitation

Description: User wants to turn on lights but doesn't specify a room. Alexa asks, user provides, Alexa confirms and executes.

```text
Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER:  "Turn on the lights."
  ALEXA: "Which room?"
  USER:  "The living room."
  ALEXA: "Turn on the living room lights?"
  USER:  "Yes."
  ALEXA: "Done. The living room lights are on."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_on, Slots = {}
  Turn 2 (ALEXA): Response = request_room, Act = Request [deviceName]
  Turn 3 (USER):  Utterance Set = inform_room, Slots = {deviceName: "living room"}
  Turn 4 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 5 (USER):  Utterance Set = confirm_yes
  Turn 6 (ALEXA): Response = notify_turn_on_success, Act = Notify (success), API = TurnOnDevice
```

### dialog_turn_on_with_room

Description: User provides the room upfront. Alexa confirms and executes.

```text
Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER:  "Turn on the bedroom lights."
  ALEXA: "Turn on the bedroom lights?"
  USER:  "Yeah."
  ALEXA: "Done. The bedroom lights are on. Would you also like to adjust the brightness?"
  USER:  "No thanks."
  ALEXA: "Okay. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_on, Slots = {deviceName: "bedroom"}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_turn_on_success + offer_brightness, Act = Notify+Offer
  Turn 5 (USER):  Utterance Set = confirm_no
  Turn 6 (ALEXA): Response = reqmore, Act = ReqMore
```

### dialog_turn_on_denied

Description: User denies the confirmation after Alexa asks.

```text
Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER:  "Turn on the kitchen lights."
  ALEXA: "Turn on the kitchen lights?"
  USER:  "No, the dining room."
  ALEXA: "Turn on the dining room lights?"
  USER:  "Yes."
  ALEXA: "Done. The dining room lights are on."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_on, Slots = {deviceName: "kitchen"}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER):  Utterance Set = inform_room, Slots = {deviceName: "dining room"}
  Turn 4 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 5 (USER):  Utterance Set = confirm_yes
  Turn 6 (ALEXA): Response = notify_turn_on_success, Act = Notify (success), API = TurnOnDevice
```

### dialog_turn_off_all

Description: User turns off all lights. Alexa confirms the broad action.

```text
Slot Types Used: DeviceStatus

Turns:
  USER:  "Turn off all the lights."
  ALEXA: "Turn off all the lights?"
  USER:  "Yes."
  ALEXA: "Done. All lights are off. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_off, Slots = {}
  Turn 2 (ALEXA): Response = confirm_turn_off, Act = ConfirmAction, API = TurnOffDevice
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_turn_off_success + reqmore, Act = Notify+ReqMore, API = TurnOffDevice
```

### dialog_set_brightness

Description: User sets brightness, Alexa elicits the room.

```text
Slot Types Used: AMAZON.Room, AMAZON.NUMBER, DeviceStatus

Turns:
  USER:  "Set the brightness to 50 percent."
  ALEXA: "Which room?"
  USER:  "The office."
  ALEXA: "Done. The office lights are at 50 percent."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_set_brightness, Slots = {brightness: 50}
  Turn 2 (ALEXA): Response = request_room, Act = Request [deviceName]
  Turn 3 (USER):  Utterance Set = inform_room, Slots = {deviceName: "office"}
  Turn 4 (ALEXA): Response = notify_brightness_success, Act = Notify (success), API = SetBrightness
```

### dialog_set_brightness_full

Description: User provides room and brightness in one utterance.

```text
Slot Types Used: AMAZON.Room, AMAZON.NUMBER, DeviceStatus

Turns:
  USER:  "Dim the living room to 30 percent."
  ALEXA: "Set the living room brightness to 30 percent?"
  USER:  "Sure."
  ALEXA: "Done. The living room lights are at 30 percent."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_set_brightness, Slots = {deviceName: "living room", brightness: 30}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmArgs [deviceName, brightness]
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_brightness_success, Act = Notify (success), API = SetBrightness
```

### dialog_set_color

Description: User changes light color with room elicitation.

```text
Slot Types Used: AMAZON.Room, AMAZON.Color, DeviceStatus

Turns:
  USER:  "Change the lights to blue."
  ALEXA: "Which room?"
  USER:  "The bedroom."
  ALEXA: "Done. The bedroom lights are now blue."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_set_color, Slots = {color: "blue"}
  Turn 2 (ALEXA): Response = request_room, Act = Request [deviceName]
  Turn 3 (USER):  Utterance Set = inform_room, Slots = {deviceName: "bedroom"}
  Turn 4 (ALEXA): Response = notify_color_success, Act = Notify (success), API = SetColor
```

### dialog_set_color_full

Description: User provides room and color together.

```text
Slot Types Used: AMAZON.Room, AMAZON.Color, DeviceStatus

Turns:
  USER:  "Make the living room lights warm white."
  ALEXA: "Set the living room to warm white?"
  USER:  "Yes."
  ALEXA: "Done. The living room lights are now warm white. Would you like to change the color too?"
  USER:  "No."
  ALEXA: "Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_set_color, Slots = {deviceName: "living room", color: "warm white"}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmArgs
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_color_success + offer_brightness, Act = Notify+Offer, API = SetColor
  Turn 5 (USER):  Utterance Set = confirm_no
  Turn 6 (ALEXA): Response = reqmore, Act = ReqMore
```

### dialog_set_temperature

Description: User sets thermostat temperature. Alexa elicits temp if missing.

```text
Slot Types Used: AMAZON.NUMBER, TemperatureUnit, TemperatureResult

Turns:
  USER:  "Set the thermostat."
  ALEXA: "What temperature would you like?"
  USER:  "72 degrees."
  ALEXA: "Done. Thermostat set to 72 degrees."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_set_temperature, Slots = {}
  Turn 2 (ALEXA): Response = request_temperature, Act = Request [targetTemp]
  Turn 3 (USER):  Utterance Set = inform_temperature, Slots = {targetTemp: 72}
  Turn 4 (ALEXA): Response = notify_temperature_success, Act = Notify (success), API = SetTemperature
```

### dialog_set_temperature_full

Description: User provides temperature in the initial utterance.

```text
Slot Types Used: AMAZON.NUMBER, TemperatureResult

Turns:
  USER:  "Set the temperature to 68 degrees."
  ALEXA: "Set the thermostat to 68?"
  USER:  "Yes."
  ALEXA: "Done. Thermostat set to 68 degrees. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_set_temperature, Slots = {targetTemp: 68}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = SetTemperature
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_temperature_success + reqmore, Act = Notify+ReqMore, API = SetTemperature
```

### dialog_get_temperature

Description: User queries the current temperature.

```text
Slot Types Used: TemperatureResult

Turns:
  USER:  "What's the temperature?"
  ALEXA: "It's currently 71 degrees. The thermostat is set to 72. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_get_temperature, Slots = {}
  Turn 2 (ALEXA): Response = notify_get_temperature_success + reqmore, Act = Notify+ReqMore, API = GetTemperature
```

### dialog_activate_scene

Description: User activates a scene. Alexa confirms first.

```text
Slot Types Used: SceneName, SceneResult

Turns:
  USER:  "Activate good night scene."
  ALEXA: "Activate the good night scene?"
  USER:  "Yes."
  ALEXA: "Done. The good night scene is active."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_activate_scene, Slots = {sceneName: "good night"}
  Turn 2 (ALEXA): Response = confirm_scene, Act = ConfirmAction, API = ActivateScene
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_scene_success, Act = Notify (success), API = ActivateScene
```

### dialog_activate_scene_elicited

Description: User wants a scene but doesn't name it. Alexa asks.

```text
Slot Types Used: SceneName, SceneResult

Turns:
  USER:  "Set a scene."
  ALEXA: "Which scene would you like? I have good night, good morning, away, home, movie, and relax."
  USER:  "Movie."
  ALEXA: "Activate the movie scene?"
  USER:  "Sure."
  ALEXA: "Done. The movie scene is active."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_activate_scene, Slots = {}
  Turn 2 (ALEXA): Response = request_scene, Act = Request [sceneName]
  Turn 3 (USER):  Utterance Set = inform_room, Slots = {sceneName: "movie"}
  Turn 4 (ALEXA): Response = confirm_scene, Act = ConfirmAction, API = ActivateScene
  Turn 5 (USER):  Utterance Set = confirm_yes
  Turn 6 (ALEXA): Response = notify_scene_success, Act = Notify (success), API = ActivateScene
```

### dialog_get_device_status

Description: User asks for home status.

```text
Slot Types Used: HomeStatusResult

Turns:
  USER:  "What's going on at home?"
  ALEXA: "Three lights are on: living room, bedroom, and hallway. The thermostat is set to 72. Everything else looks normal. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_get_device_status, Slots = {}
  Turn 2 (ALEXA): Response = notify_status_success + reqmore, Act = Notify+ReqMore, API = GetDeviceStatus
```

### dialog_get_room_status

Description: User asks about a specific room.

```text
Slot Types Used: AMAZON.Room, HomeStatusResult

Turns:
  USER:  "What's happening in the kitchen?"
  ALEXA: "The kitchen lights are off and the switch is on. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_get_device_status, Slots = {deviceName: "kitchen"}
  Turn 2 (ALEXA): Response = notify_status_success + reqmore, Act = Notify+ReqMore, API = GetDeviceStatus
```

### dialog_lock_door

Description: User locks a door.

```text
Slot Types Used: AMAZON.Room, LockResult

Turns:
  USER:  "Lock the front door."
  ALEXA: "Done. The front door is locked. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_lock, Slots = {deviceName: "front door"}
  Turn 2 (ALEXA): Response = notify_lock_success + reqmore, Act = Notify+ReqMore, API = LockDevice
```

### dialog_unlock_door_with_confirmation

Description: User unlocks a door. Alexa requires explicit confirmation for safety.

```text
Slot Types Used: AMAZON.Room, LockResult

Turns:
  USER:  "Unlock the front door."
  ALEXA: "Are you sure you want to unlock the front door? Please confirm."
  USER:  "Yes."
  ALEXA: "Done. The front door is unlocked."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_unlock, Slots = {deviceName: "front door"}
  Turn 2 (ALEXA): Response = confirm_unlock, Act = ConfirmAction, API = UnlockDevice
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_unlock_success, Act = Notify (success), API = UnlockDevice
```

### dialog_unlock_denied

Description: User requests unlock but denies confirmation.

```text
Slot Types Used: AMAZON.Room, LockResult

Turns:
  USER:  "Unlock the back door."
  ALEXA: "Are you sure you want to unlock the back door? Please confirm."
  USER:  "No, never mind."
  ALEXA: "Okay, the back door stays locked. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_unlock, Slots = {deviceName: "back door"}
  Turn 2 (ALEXA): Response = confirm_unlock, Act = ConfirmAction, API = UnlockDevice
  Turn 3 (USER):  Utterance Set = confirm_no
  Turn 4 (ALEXA): Response = reqmore, Act = ReqMore
```

### dialog_error_device_unreachable

Description: Device is unreachable. Alexa offers alternative.

```text
Slot Types Used: AMAZON.Room, DeviceStatus

Turns:
  USER:  "Turn on the garage lights."
  ALEXA: "Turn on the garage lights?"
  USER:  "Yes."
  ALEXA: "Sorry, I couldn't reach that device. It might be offline. Want to try a different room?"
  USER:  "Try the hallway."
  ALEXA: "Turn on the hallway lights?"
  USER:  "Yes."
  ALEXA: "Done. The hallway lights are on."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_on, Slots = {deviceName: "garage"}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_failure + reqalt_device, Act = Notify(failure)+ReqAlt, API = TurnOnDevice
  Turn 5 (USER):  Utterance Set = inform_room, Slots = {deviceName: "hallway"}
  Turn 6 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 7 (USER):  Utterance Set = confirm_yes
  Turn 8 (ALEXA): Response = notify_turn_on_success, Act = Notify (success), API = TurnOnDevice
```

### dialog_multi_step_lights_then_scene

Description: Multi-step conversation — user turns on lights, then activates a scene.

```text
Slot Types Used: AMAZON.Room, DeviceStatus, SceneName, SceneResult

Turns:
  USER:  "Turn on the living room lights."
  ALEXA: "Turn on the living room lights?"
  USER:  "Yes."
  ALEXA: "Done. The living room lights are on. Anything else?"
  USER:  "Activate the movie scene."
  ALEXA: "Activate the movie scene?"
  USER:  "Yes."
  ALEXA: "Done. The movie scene is active."

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_on, Slots = {deviceName: "living room"}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_turn_on_success + reqmore, Act = Notify+ReqMore, API = TurnOnDevice
  Turn 5 (USER):  Utterance Set = invoke_activate_scene, Slots = {sceneName: "movie"}
  Turn 6 (ALEXA): Response = confirm_scene, Act = ConfirmAction, API = ActivateScene
  Turn 7 (USER):  Utterance Set = confirm_yes
  Turn 8 (ALEXA): Response = notify_scene_success, Act = Notify (success), API = ActivateScene
```

### dialog_switch_on_off

Description: User controls a switch/plug.

```text
Slot Types Used: AMAZON.Room, DeviceType, DeviceStatus

Turns:
  USER:  "Turn on the plug in the office."
  ALEXA: "Turn on the office plug?"
  USER:  "Yes."
  ALEXA: "Done. The office plug is on. Anything else?"

Annotations:
  Turn 1 (USER):  Utterance Set = invoke_turn_on, Slots = {deviceName: "office", deviceType: "plug"}
  Turn 2 (ALEXA): Response = confirm_turn_on, Act = ConfirmAction, API = TurnOnDevice
  Turn 3 (USER):  Utterance Set = confirm_yes
  Turn 4 (ALEXA): Response = notify_turn_on_success + reqmore, Act = Notify+ReqMore, API = TurnOnDevice
```

---

## 6. Multimodal Responses (Visual + Audio)

### DeviceStatusCard

Type: Visual
Target Devices: Echo Show, Fire TV

Description: Shows device name, state, brightness, and color after a control action.

```json
{
  "type": "APL",
  "version": "2024.3",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "Container",
      "width": "100vw",
      "height": "100vh",
      "paddingLeft": "40dp",
      "paddingTop": "40dp",
      "items": [
        {
          "type": "Text",
          "text": "Home Agent",
          "fontSize": "28dp",
          "fontWeight": "bold",
          "color": "#FFFFFF"
        },
        {
          "type": "Text",
          "text": "${payload.result.deviceName}",
          "fontSize": "42dp",
          "fontWeight": "bold",
          "color": "#00BFFF",
          "paddingTop": "20dp"
        },
        {
          "type": "Text",
          "text": "Status: ${payload.result.state}",
          "fontSize": "24dp",
          "color": "#CCCCCC",
          "paddingTop": "10dp"
        },
        {
          "type": "Text",
          "text": "Brightness: ${payload.result.brightness}%",
          "fontSize": "20dp",
          "color": "#AAAAAA",
          "paddingTop": "8dp",
          "when": "${payload.result.brightness != null}"
        },
        {
          "type": "Text",
          "text": "Color: ${payload.result.color}",
          "fontSize": "20dp",
          "color": "#AAAAAA",
          "paddingTop": "8dp",
          "when": "${payload.result.color != null}"
        }
      ]
    }
  }
}
```

### ThermostatDisplay

Type: Visual
Target Devices: Echo Show, Fire TV

Description: Prominent thermostat display showing current and target temperatures.

```json
{
  "type": "APL",
  "version": "2024.3",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "Container",
      "width": "100vw",
      "height": "100vh",
      "alignItems": "center",
      "justifyContent": "center",
      "items": [
        {
          "type": "Text",
          "text": "Thermostat",
          "fontSize": "28dp",
          "fontWeight": "bold",
          "color": "#FFFFFF"
        },
        {
          "type": "Text",
          "text": "${payload.result.currentTemp}°",
          "fontSize": "96dp",
          "fontWeight": "bold",
          "color": "#FF6B35",
          "paddingTop": "20dp"
        },
        {
          "type": "Text",
          "text": "Current Temperature",
          "fontSize": "18dp",
          "color": "#AAAAAA"
        },
        {
          "type": "Text",
          "text": "Target: ${payload.result.targetTemp}°",
          "fontSize": "32dp",
          "color": "#00BFFF",
          "paddingTop": "20dp",
          "when": "${payload.result.targetTemp != null}"
        }
      ]
    }
  }
}
```

### SceneActivatedCard

Type: Visual
Target Devices: Echo Show, Fire TV

Description: Confirms scene activation with scene name and status.

```json
{
  "type": "APL",
  "version": "2024.3",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "Container",
      "width": "100vw",
      "height": "100vh",
      "alignItems": "center",
      "justifyContent": "center",
      "items": [
        {
          "type": "Text",
          "text": "Scene Activated",
          "fontSize": "28dp",
          "fontWeight": "bold",
          "color": "#FFFFFF"
        },
        {
          "type": "Text",
          "text": "${payload.result.sceneName}",
          "fontSize": "48dp",
          "fontWeight": "bold",
          "color": "#4CAF50",
          "paddingTop": "20dp"
        },
        {
          "type": "Text",
          "text": "All devices adjusted",
          "fontSize": "20dp",
          "color": "#AAAAAA",
          "paddingTop": "10dp"
        }
      ]
    }
  }
}
```

### HomeStatusCard

Type: Visual
Target Devices: Echo Show, Fire TV

Description: Summary card showing lights on, switches on, and unavailable device count.

```json
{
  "type": "APL",
  "version": "2024.3",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "Container",
      "width": "100vw",
      "height": "100vh",
      "paddingLeft": "40dp",
      "paddingTop": "40dp",
      "items": [
        {
          "type": "Text",
          "text": "Home Status",
          "fontSize": "28dp",
          "fontWeight": "bold",
          "color": "#FFFFFF"
        },
        {
          "type": "Text",
          "text": "Lights on: ${payload.result.lightsOn}",
          "fontSize": "24dp",
          "color": "#FFD700",
          "paddingTop": "20dp"
        },
        {
          "type": "Text",
          "text": "Switches on: ${payload.result.switchesOn}",
          "fontSize": "24dp",
          "color": "#00BFFF",
          "paddingTop": "10dp"
        },
        {
          "type": "Text",
          "text": "Unavailable: ${payload.result.unavailableCount}",
          "fontSize": "24dp",
          "color": "#FF4444",
          "paddingTop": "10dp",
          "when": "${payload.result.unavailableCount > 0}"
        }
      ]
    }
  }
}
```

### LockStatusCard

Type: Visual
Target Devices: Echo Show, Fire TV

Description: Shows lock status with prominent lock/unlock indicator.

```json
{
  "type": "APL",
  "version": "2024.3",
  "mainTemplate": {
    "parameters": ["payload"],
    "item": {
      "type": "Container",
      "width": "100vw",
      "height": "100vh",
      "alignItems": "center",
      "justifyContent": "center",
      "items": [
        {
          "type": "Text",
          "text": "${payload.result.deviceName}",
          "fontSize": "36dp",
          "fontWeight": "bold",
          "color": "#FFFFFF"
        },
        {
          "type": "Text",
          "text": "${payload.result.state}",
          "fontSize": "64dp",
          "fontWeight": "bold",
          "color": "${payload.result.state == 'locked' ? '#4CAF50' : '#FF4444'}",
          "paddingTop": "20dp"
        }
      ]
    }
  }
}
```

---

## 7. Custom Tasks

### TurnOffAllLights

```text
Task Name: TurnOffAllLights
Version: 1
Access: public
File: /tasks/TurnOffAllLights.1.json

Input Parameters: (none)
```

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Turn off all lights in the home",
    "version": "1"
  },
  "paths": {
    "/TurnOffAllLights": {
      "summary": "Turns off every light in the smart home",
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

Test examples:

1. `{}` — turns off all lights
2. `{}` — no parameters needed

### SetGoodNightScene

```text
Task Name: SetGoodNightScene
Version: 1
Access: public
File: /tasks/SetGoodNightScene.1.json

Input Parameters: (none)
```

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Activate the good night scene",
    "version": "1"
  },
  "paths": {
    "/SetGoodNightScene": {
      "summary": "Activates the predefined good night scene — dims lights, locks doors, adjusts thermostat",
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

Test examples:

1. `{}` — activates good night scene

### SetGoodMorningScene

```text
Task Name: SetGoodMorningScene
Version: 1
Access: public
File: /tasks/SetGoodMorningScene.1.json

Input Parameters: (none)
```

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Activate the good morning scene",
    "version": "1"
  },
  "paths": {
    "/SetGoodMorningScene": {
      "summary": "Activates the predefined good morning scene — turns on lights, adjusts thermostat",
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

Test examples:

1. `{}` — activates good morning scene

### SetEcoTemperature

```text
Task Name: SetEcoTemperature
Version: 1
Access: public
File: /tasks/SetEcoTemperature.1.json

Input Parameters:

- targetTemp: number (target temperature in degrees, default 68)
```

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
                    "minimum": 50,
                    "maximum": 90,
                    "default": 68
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

Test examples:

1. `{"targetTemp": 68}` — sets eco temp to 68
2. `{"targetTemp": 65}` — sets eco temp to 65
3. `{}` — uses default 68

### LockAllDoors

```text
Task Name: LockAllDoors
Version: 1
Access: public
File: /tasks/LockAllDoors.1.json

Input Parameters: (none)
```

```json
{
  "openapi": "3.0.0",
  "info": {
    "title": "Lock all doors in the home",
    "version": "1"
  },
  "paths": {
    "/LockAllDoors": {
      "summary": "Locks every lock device in the smart home",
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

Test examples:

1. `{}` — locks all doors

### skill.json registration snippet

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
          "name": "SetGoodMorningScene",
          "version": "1"
        },
        {
          "name": "SetEcoTemperature",
          "version": "1"
        },
        {
          "name": "LockAllDoors",
          "version": "1"
        }
      ]
    }
  }
}
```
