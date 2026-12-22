import math
import re

from config import ACTIONS, ALIASES, APPS, CHOICES, RANGES
from response import Rejected

CELL = re.compile(r"[A-Za-z]{1,3}[1-9][0-9]{0,6}")


def validate(action, params):

    if action not in ACTIONS:
        raise Rejected("denied", "Unsupported action.")

    schema = ACTIONS[action]

    if not isinstance(params, dict) or set(params) - set(schema):
        raise Rejected("denied", "Invalid or unexpected parameters.")

    missing = [
        key for key in schema if params.get(key) is None or params.get(key) == ""
    ]

    if missing:
        raise Rejected("clarification_required", f"Missing: {', '.join(missing)}")

    clean = dict(params)

    # Validate parameter types
    for key, value in clean.items():

        expected = schema[key]
        types = expected if isinstance(expected, tuple) else (expected,)

        if type(value) not in types:
            raise Rejected("denied", f"Invalid parameter: {key}")

        if isinstance(value, str) and not value.strip():
            raise Rejected("clarification_required", f"Empty parameter: {key}")

        if type(value) is float and not math.isfinite(value):
            raise Rejected("denied", f"Invalid parameter: {key}")

    # Validate numeric ranges
    for key, (low, high) in RANGES.items():

        if key in clean and not low <= clean[key] <= high:
            raise Rejected("denied", f"{key} must be between {low} and {high}.")

    # Validate allowed choices
    for key, allowed in CHOICES.get(action, {}).items():

        clean[key] = clean[key].strip().lower()

        if clean[key] not in allowed:
            raise Rejected("denied", f"Unsupported {key}.")

    # Normalize application names
    if action == "open_app":

        name = clean["name"].strip().lower()
        name = ALIASES.get(name, name)

        if name not in APPS:
            raise Rejected("denied", "Application is not supported.")

        clean["name"] = name

    # Validate spreadsheet cells
    if "cell" in clean:

        if not CELL.fullmatch(clean["cell"]):
            raise Rejected("denied", "Invalid cell reference.")

        clean["cell"] = clean["cell"].upper()

        if isinstance(clean.get("value"), str):
            if any(c in clean["value"] for c in "\t\r\n"):
                raise Rejected("denied", "Provide one value for the specified cell.")

    return clean
