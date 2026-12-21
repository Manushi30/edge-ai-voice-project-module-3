from pathlib import Path

HOME = Path.home()
SAFE_DIRS = [HOME / "Desktop", HOME / "Documents", HOME / "Downloads"]
SAFE_EXT = {".txt", ".pdf", ".docx", ".xlsx", ".pptx", ".csv", ".md",
            ".png", ".jpg", ".jpeg", ".mp3", ".mp4"}

APPS = {
    "chrome": {"title": "Google Chrome", "paths": [
        r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
        r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
        r"%LocalAppData%\Google\Chrome\Application\chrome.exe"]},
    "notepad": {"title": "Notepad", "paths": [r"%SystemRoot%\System32\notepad.exe"]},
    "calculator": {"title": "Calculator", "paths": [r"%SystemRoot%\System32\calc.exe"]},
    "word": {"title": "Word", "paths": [
        r"%ProgramFiles%\Microsoft Office\root\Office16\WINWORD.EXE",
        r"%ProgramFiles(x86)%\Microsoft Office\root\Office16\WINWORD.EXE"]},
    "spreadsheet": {"title": "Excel", "paths": [
        r"%ProgramFiles%\Microsoft Office\root\Office16\EXCEL.EXE",
        r"%ProgramFiles(x86)%\Microsoft Office\root\Office16\EXCEL.EXE"]},
    "settings": {"title": "Settings", "uri": "ms-settings:"},
}
ALIASES = {"browser": "chrome", "google chrome": "chrome", "calc": "calculator",
           "excel": "spreadsheet", "microsoft word": "word", "ms word": "word"}

# action: (required params, optional params)   -> value types
ACTIONS = {
    "open_app": ({"name": str}, {}),
    "close_app": ({"name": str}, {}),
    "switch_app": ({"name": str}, {}),
    "open_folder": ({"path": str}, {}),
    "open_file": ({"path": str}, {}),
    "search_file": ({"query": str}, {"directory": str, "max_results": int}),
    "delete_file": ({"name": str}, {"confirmed": bool}),
    "save_file": ({}, {}),
    "take_screenshot": ({}, {}),
    "type_text": ({"text": str}, {}),
    "press_key": ({"key": str}, {"count": int}),
    "adjust_volume": ({"direction": str, "amount": int}, {}),
    "brightness": ({"direction": str, "amount": int}, {}),
    "move_cell": ({"cell": str}, {}),
    "enter_value": ({"cell": str, "value": (str, int, float)}, {}),
}

ALLOWED_KEYS = {"up", "down", "left", "right", "enter", "esc", "escape", "tab",
                "space", "backspace", "pageup", "pagedown", "home", "end"}
CHOICES = {
    "press_key": {"key": ALLOWED_KEYS},
    "adjust_volume": {"direction": {"up", "down"}},
    "brightness": {"direction": {"up", "down"}},
}
RANGES = {"count": (1, 20), "amount": (1, 100), "max_results": (1, 50)}