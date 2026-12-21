import json, pytest
from main import process_request

@pytest.mark.parametrize("action,params,status", [
    ("open_door", {}, "denied"),
    ("delete_file", {}, "clarification_required"),
    ("open_app", {"app_name": "xyz"}, "denied"),
    ("open_folder", {"path": "../../Windows/System32"}, "denied"),
    ("open_folder", {"path": "Documents/nope_123"}, "failed"),
    ("open_app", {"app_name": "chrome; del x"}, "denied"),
    ("volume", {"direction": "sideways"}, "denied"),
    ("volume", {"direction": "up", "steps": 100}, "denied"),
    ("brightness", {"direction": "up", "amount": 0}, "denied"),
    ("press_key", {"key": "win"}, "denied"),
    ("press_key", {}, "clarification_required"),
])
def test_cases(action, params, status):
    raw = json.dumps({"action": action, "parameters": params})
    assert process_request(raw)["status"] == status