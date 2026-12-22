import subprocess
import time
import re
import shutil

import pyautogui
import pyperclip

from AppKit import NSWorkspace
from response import Rejected

APPS = {
    "chrome": "Google Chrome",
    "notepad": "TextEdit",
    "calculator": "Calculator",
    "word": "Microsoft Word",
    "spreadsheet": "Microsoft Excel",
    "settings": "System Settings",
}

KEYMAP = {"escape": "esc"}

TERMINALS = (
    "terminal",
    "iterm",
    "warp",
    "kitty",
    "alacritty",
)


def _run(args):
    result = subprocess.run(args, capture_output=True, text=True, timeout=15)

    if result.returncode != 0:
        raise Rejected("failed", result.stderr.strip() or "Command failed.")

    return result.stdout.strip()


def _active():
    app = NSWorkspace.sharedWorkspace().frontmostApplication()
    return str(app.localizedName()) if app else ""


def _no_terminal():
    active = _active().lower()

    if not active or any(t in active for t in TERMINALS):
        raise Rejected("failed", "Unsafe or unknown active application.")


def _paste(text):
    _no_terminal()

    pyperclip.copy(str(text))
    pyautogui.hotkey("command", "v")
    time.sleep(0.3)


def open_app(name):
    app = APPS.get(name)

    if not app:
        raise Rejected("denied", "Unsupported application.")

    _run(["open", "-a", app])

    for _ in range(20):
        time.sleep(0.5)

        if _active() == app:
            return f"{app} opened successfully.", {}

    raise Rejected("failed", f"Could not confirm that {app} opened.")


def press_key(key, count=1):
    _no_terminal()

    pyautogui.press(KEYMAP.get(key, key), presses=count, interval=0.05)

    return f"Pressed {key} {count} time(s).", {}


def type_text(text):
    _paste(text)

    return f"Typed {len(text)} characters.", {}


def adjust_volume(direction, amount):
    current = int(_run(["osascript", "-e", "output volume of (get volume settings)"]))

    change = amount if direction == "up" else -amount

    target = max(0, min(100, current + change))

    _run(["osascript", "-e", f"set volume output volume {target}"])

    actual = int(_run(["osascript", "-e", "output volume of (get volume settings)"]))

    return (f"Volume changed from {current}% to {actual}%.", {"volume": actual})


def brightness(direction, amount):
    from Quartz import CGEventPost, kCGHIDEventTap
    from AppKit import NSEvent, NSSystemDefined

    key = 2 if direction == "up" else 3
    steps = max(1, round(amount / 6.25))

    for _ in range(steps):
        for state in (0xA, 0xB):
            event = NSEvent.otherEventWithType_location_modifierFlags_timestamp_windowNumber_context_subtype_data1_data2_(
                NSSystemDefined,
                (0, 0),
                state << 8,
                0,
                0,
                None,
                8,
                (key << 16) | (state << 8),
                -1,
            )

            CGEventPost(kCGHIDEventTap, event.CGEvent())

        time.sleep(0.1)

    return f"Brightness {direction} requested by approximately {amount}%.", {}


def enter_value(cell, value):
    if _active() != "Microsoft Excel":
        raise Rejected("failed", "Microsoft Excel must be active.")

    pyautogui.hotkey("ctrl", "g")
    time.sleep(0.5)

    pyautogui.write(cell, interval=0.05)
    pyautogui.press("enter")

    time.sleep(0.5)

    _paste(value)
    pyautogui.press("enter")

    return f"Entered value in cell {cell}.", {}
