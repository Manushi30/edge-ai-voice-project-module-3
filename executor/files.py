# executor/files.py
import os, time
from config import SAFE_DIRS

def open_folder(path):
    os.startfile(path)
    return "Folder opened.", {}

def open_file(path):
    os.startfile(path)
    return "File opened.", {}

def search_file(query, directory=None, max_results=20):
    limit = max(1, min(max_results, 50))
    found, end = [], time.monotonic() + 10
    for root_dir in ([directory] if directory else SAFE_DIRS):
        for root, _, files in os.walk(root_dir):
            for f in files:
                if query.lower() in f.lower():
                    found.append(os.path.join(root, f))
                    if len(found) >= limit:
                        return f"{len(found)} file(s) found.", {"results": found}
            if time.monotonic() > end:
                return f"Search timed out; {len(found)} found.", {"results": found}
    return f"{len(found)} file(s) found.", {"results": found}