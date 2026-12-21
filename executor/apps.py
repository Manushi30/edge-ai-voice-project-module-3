# executor/apps.py
import subprocess, time
import psutil, pygetwindow as gw
from response import Rejected

def open_app(app_name, exe, process, title):
    subprocess.Popen([exe], shell=False)
    for _ in range(20):
        time.sleep(0.5)
        running = any((p.info["name"] or "").lower() == process.lower()
                      for p in psutil.process_iter(["name"]))
        if running and gw.getWindowsWithTitle(title):
            return f"{app_name} opened successfully.", {}
    raise Rejected("failed", f"Could not confirm that {app_name} opened.")