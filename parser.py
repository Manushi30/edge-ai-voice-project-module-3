# parser.py
import json
from response import Rejected

def parse(raw):
    try:
        data = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        raise Rejected("failed", "Invalid JSON.")
    if (not isinstance(data, dict) or not isinstance(data.get("action"), str)
            or not isinstance(data.get("parameters"), dict)):
        raise Rejected("failed", "Expected 'action' (string) and 'parameters' (object).")
    return data["action"], data["parameters"]