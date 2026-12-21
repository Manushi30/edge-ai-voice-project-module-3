import re
from pathlib import Path
from config import *
from response import Rejected

BAD = re.compile(r"[;|`]|&&")
CELL = re.compile(r"^[A-Za-z]{1,3}[1-9][0-9]{0,6}$")

def safe_path(raw):
    if raw.startswith(("\\\\", "//")):
        raise Rejected("denied", "Network paths are not allowed.")
    p = Path(raw).expanduser()
    p = (p if p.is_absolute() else HOME / p).resolve()
    if not any(p.is_relative_to(d.resolve()) for d in SAFE_DIRS):
        raise Rejected("denied", "Path is outside the safe folders.")
    return p

def validate(action, params):
    params = dict(params)
    if "app_name" in params and "name" not in params:   # purana schema bhi chalega
        params["name"] = params.pop("app_name")
    if action not in ACTIONS:
        raise Rejected("denied", "This action is not supported.")

    required, optional = ACTIONS[action]
    missing = [k for k in required if params.get(k) in (None, "")]
    if missing:
        raise Rejected("clarification_required", f"Missing: {', '.join(missing)}")

    schema = {**required, **optional}
    for k, v in params.items():
        types = schema[k] if isinstance(schema.get(k), tuple) else (schema.get(k),)
        if k not in schema or type(v) not in types:
            raise Rejected("denied", f"Invalid parameter: {k}")
        if isinstance(v, str) and (not v.strip() or (k not in ("text", "value") and BAD.search(v))):
            raise Rejected("denied", f"Unsafe or empty value: {k}")
    for k, (lo, hi) in RANGES.items():
        if k in params and not lo <= params[k] <= hi:
            raise Rejected("denied", f"{k} must be between {lo} and {hi}.")

    clean = dict(params)
    for k, allowed in CHOICES.get(action, {}).items():
        if k in clean:
            clean[k] = clean[k].strip().lower()
            if clean[k] not in allowed:
                raise Rejected("denied", f"'{params[k]}' is not allowed for {k}.")

    if "cell" in clean:
        if not CELL.match(clean["cell"]):
            raise Rejected("denied", "Invalid cell reference.")
        clean["cell"] = clean["cell"].upper()

    if action in ("open_app", "close_app", "switch_app"):
        n = clean["name"].strip().lower()
        n = ALIASES.get(n, n)
        if n not in APPS:
            raise Rejected("denied", "Application is not supported.")
        clean["name"] = n

    if "path" in clean:
        p = safe_path(clean["path"])
        if not (p.is_dir() if action == "open_folder" else p.is_file()):
            raise Rejected("failed", "File or folder not found.")
        if action == "open_file" and p.suffix.lower() not in SAFE_EXT:
            raise Rejected("denied", "This file type is not allowed.")
        clean["path"] = p
    if "directory" in clean:
        clean["directory"] = safe_path(clean["directory"])
        if not clean["directory"].is_dir():
            raise Rejected("failed", "Directory not found.")

    if action == "delete_file":
        if re.search(r'[\\/:*?"<>|]', clean["name"]):
            raise Rejected("denied", "Give only a file name, not a path.")
        if clean.get("confirmed") is not True:
            raise Rejected("confirmation_required",
                           f"Please confirm: delete '{clean['name']}'? Nothing was deleted.")
    return clean