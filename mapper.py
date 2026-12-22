import platform

from response import Rejected


def get_handler(action):

    if platform.system() == "Darwin":
        from executor import macos as executor

    elif platform.system() == "Windows":
        from executor import windows as executor

    else:
        raise Rejected("failed", "Unsupported operating system.")

    table = {
        "open_app": executor.open_app,
        "type_text": executor.type_text,
        "press_key": executor.press_key,
        "adjust_volume": executor.adjust_volume,
        "brightness": executor.brightness,
        "enter_value": executor.enter_value,
    }

    if action not in table:
        raise Rejected("denied", "Unsupported action.")

    return table[action]
