import os
import subprocess
import time

import pyautogui
import pyperclip
import pygetwindow as gw

from config import APPS
from response import Rejected

KEYMAP = {"escape": "esc"}

TERMINALS = (
    "command prompt",
    "powershell",
    "terminal",
    "cmd.exe",
)


def _find(title):

    return [
        w
        for w in gw.getAllWindows()
        if w.title and (w.title == title or w.title.endswith(" - " + title))
    ]


def _active():

    window = gw.getActiveWindow()

    return (window.title if window else "") or ""


def _no_terminal():

    active = _active().lower()

    if not active or any(t in active for t in TERMINALS):
        raise Rejected("failed", "Active window is a terminal or unknown.")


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

        exe = next(
            (e for e in map(os.path.expandvars, app["paths"]) if os.path.isfile(e)),
            None,
        )

        if not exe:
            raise Rejected("failed", f"{name} is not installed.")

        subprocess.Popen([exe], shell=False)

    for _ in range(20):

        time.sleep(0.5)

        if _find(app["title"]):
            return f"{name} opened successfully.", {}

    raise Rejected("failed", f"Could not confirm that {name} opened.")


def press_key(key, count=1):

    _no_terminal()

    pyautogui.press(KEYMAP.get(key, key), presses=count, interval=0.05)

    return f"Key '{key}' pressed {count} time(s).", {}


def type_text(text):

    _no_terminal()
    _paste(text)

    return f"Typed {len(text)} characters.", {}


def adjust_volume(direction, amount):

    presses = max(1, round(amount / 2))

    pyautogui.press("volumeup" if direction == "up" else "volumedown", presses=presses)

    return f"Volume {direction} by about {amount}%.", {}


def brightness(direction, amount):

    import screen_brightness_control as sbc

    try:
        current = sbc.get_brightness()[0]

    except Exception:
        raise Rejected("failed", "Brightness control is not supported.")

    change = amount if direction == "up" else -amount

    target = max(0, min(100, current + change))

    sbc.set_brightness(target)

    actual = sbc.get_brightness()[0]

    return f"Brightness changed from {current}% to {actual}%.", {}


def enter_value(cell, value):

    _need_sheet()

    pyautogui.hotkey("ctrl", "g")
    time.sleep(0.4)

    pyautogui.write(cell, interval=0.02)
    pyautogui.press("enter")

    time.sleep(0.3)

    _paste(value)
    pyautogui.press("enter")

    return f"Entered value in cell {cell}.", {}
