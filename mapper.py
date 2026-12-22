import platform

if platform.system() == "Darwin":
    from executor import macos as a

elif platform.system() == "Windows":
    from executor import actions as a

else:
    raise RuntimeError("Unsupported operating system")


TABLE = {
    "open_app": a.open_app,
    "type_text": a.type_text,
    "press_key": a.press_key,
    "adjust_volume": a.adjust_volume,
    "brightness": a.brightness,
    "enter_value": a.enter_value,
}
