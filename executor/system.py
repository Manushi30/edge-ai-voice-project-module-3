import pyautogui
import screen_brightness_control as sbc
from response import Rejected

def volume(direction, steps=5):
    key = {"up": "volumeup", "down": "volumedown", "mute": "volumemute"}[direction]
    n = 1 if direction == "mute" else steps
    pyautogui.press(key, presses=n)
    return f"Volume {direction} sent ({n} step(s)).", {}

def brightness(direction, amount=10):
    try:
        cur = sbc.get_brightness()[0]
    except Exception:
        raise Rejected("failed", "Brightness control is not supported on this display.")
    target = max(0, min(100, cur + (amount if direction == "up" else -amount)))
    sbc.set_brightness(target)
    now = sbc.get_brightness()[0]
    if abs(now - target) > 5:
        raise Rejected("failed", f"Brightness did not change (now {now}%).")
    return f"Brightness changed from {cur}% to {now}%.", {"brightness": now}

def press_key(key, times=1):
    pyautogui.press(key, presses=times, interval=0.05)
    return f"Key '{key}' pressed {times} time(s).", {}