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

    try:
        data = json.loads(raw) if isinstance(raw, (str, bytes)) else raw

    except ValueError:
        raise Rejected("denied", "Invalid JSON.")

    if not isinstance(data, dict) or set(data) != {"status", "commands", "message"}:
        raise Rejected("denied", "Invalid Module 2 response.")

    status = data["status"]
    commands = data["commands"]
    message = data["message"]

    if not isinstance(commands, list):
        raise Rejected("denied", "Expected a list of commands.")

    if status in ("denied", "needs_clarification", "needs_confirmation"):

        if (
            not isinstance(message, str)
            or not message.strip()
            or bool(commands) != (status == "needs_confirmation")
        ):
            raise Rejected("denied", "Invalid non-executable response.")

        raise Rejected(status, message)

    if status != "success" or not commands or message is not None:
        raise Rejected("denied", "Invalid success response.")

    converted = []

    for command in commands:

        if not isinstance(command, dict) or set(command) != {"action", "parameters"}:
            raise Rejected("denied", "Invalid command.")

        action = command["action"]
        params = command["parameters"]

        if not isinstance(action, str) or action not in ACTION_MAP:
            raise Rejected("denied", "Unsupported action.")

        if not isinstance(params, dict):
            raise Rejected("denied", "Parameters must be an object.")

        params = dict(params)

        if action == "app.open":

            if "application" not in params or "name" in params:
                raise Rejected("denied", "Expected application parameter.")

            params["name"] = params.pop("application")

        native_action = ACTION_MAP[action]

        converted.append(
            {"action": native_action, "parameters": validate(native_action, params)}
        )

    return converted
