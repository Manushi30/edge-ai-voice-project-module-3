import os, subprocess, time
from datetime import datetime
from pathlib import Path
import pyautogui, pyperclip, pygetwindow as gw
from config import APPS, SAFE_DIRS
from response import Rejected

KEYMAP = {"escape": "esc"}
TERMINALS = ("command prompt", "powershell", "terminal", "cmd.exe")

def _find(title):
    return [w for w in gw.getAllWindows()
            if w.title and (w.title == title or w.title.endswith(" - " + title))]

def _active():
    w = gw.getActiveWindow()
    return (w.title if w else "") or ""

def _no_terminal():
    if any(t in _active().lower() for t in TERMINALS):
        raise Rejected("failed", "Active window is a terminal; refusing to type there.")

def _need_sheet():
    if not any(s in _active() for s in ("Excel", "Google Sheets", "LibreOffice Calc")):
        raise Rejected("failed", "Spreadsheet window is not active.")

def _paste(text):
    pyperclip.copy(str(text).replace("\r", " ").replace("\n", " "))
    pyautogui.hotkey("ctrl", "v")

def open_app(name):
    app = APPS[name]
    if "uri" in app:
        os.startfile(app["uri"])
    else:
        exe = next((e for e in map(os.path.expandvars, app["paths"]) if os.path.isfile(e)), None)
        if not exe:
            raise Rejected("failed", f"{name} is not installed.")
        subprocess.Popen([exe], shell=False)
    for _ in range(20):
        time.sleep(0.5)
        if _find(app["title"]):
            return f"{name} opened successfully.", {}
    raise Rejected("failed", f"Could not confirm that {name} opened.")

def switch_app(name):
    wins = _find(APPS[name]["title"])
    if not wins:
        raise Rejected("failed", f"{name} is not running.")
    w = wins[0]
    try:
        if w.isMinimized:
            w.restore()
        w.activate()
    except Exception:
        w.minimize(); w.restore()
    time.sleep(0.5)
    return f"Switched to {name}.", {}

def close_app(name):
    title = APPS[name]["title"]
    wins = _find(title)
    if not wins:
        raise Rejected("failed", f"{name} is not running.")
    for w in wins:
        w.close()
    time.sleep(1)
    if _find(title):
        raise Rejected("failed", f"{name} did not close (it may be asking to save).")
    return f"{name} closed.", {}

def press_key(key, count=1):
    pyautogui.press(KEYMAP.get(key, key), presses=count, interval=0.05)
    return f"Key '{key}' pressed {count} time(s).", {}

def type_text(text):
    _no_terminal()
    _paste(text)
    return f"Typed {len(text)} characters.", {}

def adjust_volume(direction, amount):
    presses = max(1, round(amount / 2))          # Windows: 1 key press = 2%
    pyautogui.press("volumeup" if direction == "up" else "volumedown", presses=presses)
    return f"Volume {direction} by about {amount}%.", {}

def brightness(direction, amount):
    import screen_brightness_control as sbc
    try:
        cur = sbc.get_brightness()[0]
    except Exception:
        raise Rejected("failed", "Brightness control is not supported on this display.")
    target = max(0, min(100, cur + (amount if direction == "up" else -amount)))
    sbc.set_brightness(target)
    return f"Brightness changed from {cur}% to {sbc.get_brightness()[0]}%.", {}

def _goto(cell):
    _need_sheet()
    pyautogui.hotkey("ctrl", "g"); time.sleep(0.4)
    pyautogui.write(cell, interval=0.02)
    pyautogui.press("enter"); time.sleep(0.3)

def move_cell(cell):
    _goto(cell)
    return f"Moved to cell {cell}.", {}

def enter_value(cell, value):
    _goto(cell)
    _paste(value)
    pyautogui.press("enter")
    return f"Entered {value!r} in cell {cell}.", {}

def save_file():
    pyautogui.hotkey("ctrl", "s")
    return "Save shortcut (Ctrl+S) sent to the active window.", {}

def take_screenshot():
    d = Path.home() / "Pictures" / "Screenshots"
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"screenshot_{datetime.now():%Y%m%d_%H%M%S}.png"
    pyautogui.screenshot(str(p))
    if not p.is_file():
        raise Rejected("failed", "Screenshot file was not created.")
    return "Screenshot saved.", {"path": str(p)}

def delete_file(name, confirmed=False):          # sirf confirmed=True par yahan aata hai
    from send2trash import send2trash
    n, found = name.lower(), []
    for d in SAFE_DIRS:
        for root, _, files in os.walk(d):
            found += [os.path.join(root, f) for f in files
                      if f.lower() == n or Path(f).stem.lower() == n]
    if not found:
        raise Rejected("failed", f"No file named '{name}' found.")
    if len(found) > 1:
        raise Rejected("clarification_required", "Multiple matches: " + ", ".join(found[:5]))
    send2trash(found[0])
    return "File moved to Recycle Bin.", {"path": found[0]}