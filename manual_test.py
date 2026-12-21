
import json
from main import process_request

def test(action, parameters):
    raw = json.dumps({
        "action": action,
        "parameters": parameters
    })

    print("\nTesting:", action, parameters)
    result = process_request(raw)
    print("Result:", result)


# Application testing
test("open_app", {"app_name": "notepad"})
test("open_app", {"app_name": "chrome"})
test("open_app", {"app_name": "calculator"})

# Volume testing
test("volume", {"direction": "up", "steps": 2})
test("volume", {"direction": "down", "steps": 2})
test("volume", {"direction": "mute"})

# Brightness testing
test("brightness", {"direction": "up", "amount": 10})
test("brightness", {"direction": "down", "amount": 10})

# Keyboard testing
test("press_key", {"key": "enter"})
test("press_key", {"key": "space"})
test("press_key", {"key": "tab"})

# Invalid input testing
test("volume", {"direction": "sideways"})
test("brightness", {"direction": "up", "amount": 0})
test("press_key", {"key": "win"})
