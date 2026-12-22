import json

from validator import validate
from response import Rejected

ACTION_MAP = {
    "app.open": "open_app",
    "system.volume": "adjust_volume",
    "system.brightness": "brightness",
    "keyboard.press": "press_key",
    "keyboard.type": "type_text",
    "spreadsheet.enter": "enter_value",
}


def adapt_response(raw):

    data = json.loads(raw) if isinstance(raw, str) else raw

    if not isinstance(data, dict):
        raise ValueError("Invalid response")

    if data.get("status") != "success":
        raise ValueError(data.get("message") or "Command is not executable")

    commands = data.get("commands")

    if not isinstance(commands, list) or not commands:
        raise ValueError("No commands received")

    converted = []

    for command in commands:

        action = command["action"]
        params = command["parameters"].copy()

        if action not in ACTION_MAP:
            raise ValueError(f"Unsupported action: {action}")

        if action == "app.open":
            params["name"] = params.pop("application")

        mapped_action = ACTION_MAP[action]

        # Validate before executing anything
        validate(mapped_action, params)

        converted.append({"action": mapped_action, "parameters": params})

    return converted
