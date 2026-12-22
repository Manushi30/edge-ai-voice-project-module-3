import json
import time
from main import process_module2_response

TESTS = {
    "1": ("app.open", {"application": "calculator"}),
    "2": ("app.open", {"application": "chrome"}),
    "3": ("app.open", {"application": "notepad"}),
    "4": ("system.volume", {"direction": "up", "amount": 20}),
    "5": ("system.volume", {"direction": "down", "amount": 20}),
    "6": ("system.brightness", {"direction": "up", "amount": 20}),
    "7": ("system.brightness", {"direction": "down", "amount": 20}),
    "8": ("keyboard.press", {"key": "space", "count": 3}),
    "9": ("keyboard.press", {"key": "backspace", "count": 2}),
    "10": ("keyboard.press", {"key": "enter", "count": 1}),
    "11": ("keyboard.type", {"text": "Hello from EdgeAI!"}),
    "12": ("keyboard.type", {"text": "नमस्ते भारत"}),
    "13": ("spreadsheet.enter", {"cell": "B5", "value": "EdgeAI"}),
    "14": ("spreadsheet.enter", {"cell": "C5", "value": 2026}),
    "15": ("app.open", {"application": "spreadsheet"}),
    "16": ("app.open", {"application": "settings"}),
    "17": ("app.open", {"application": "word"}),
}

while True:

    print("\n===== MODULE 3 TESTING =====\n")

    for key, (action, params) in TESTS.items():
        print(f"{key}. {action} - {params}")

    print("0. Exit")

    choice = input("\nSelect test: ").strip()

    if choice == "0":
        break

    if choice not in TESTS:
        print("Invalid choice.")
        continue

    action, params = TESTS[choice]

    response = {
        "status": "success",
        "commands": [{"action": action, "parameters": params}],
        "message": None,
    }

    print("\nModule 2 JSON:")
    print(json.dumps(response, indent=4, ensure_ascii=False))

    if action.startswith(("keyboard.", "spreadsheet.")):
        print("\nSwitch to target application within 5 seconds!")
        time.sleep(5)

    result = process_module2_response(response, dry_run=False)

    print("\nModule 3 Response:")
    print(json.dumps(result, indent=4, ensure_ascii=False))
