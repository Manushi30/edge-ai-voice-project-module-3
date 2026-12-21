from executor import actions as a, files as f

TABLE = {
    "open_app": a.open_app, "close_app": a.close_app, "switch_app": a.switch_app,
    "open_folder": f.open_folder, "open_file": f.open_file, "search_file": f.search_file,
    "delete_file": a.delete_file, "save_file": a.save_file,
    "take_screenshot": a.take_screenshot, "type_text": a.type_text,
    "press_key": a.press_key, "adjust_volume": a.adjust_volume,
    "brightness": a.brightness, "move_cell": a.move_cell, "enter_value": a.enter_value,
}