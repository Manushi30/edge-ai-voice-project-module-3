from threading import Lock
from fastapi import FastAPI
from main import process_module2_response

app = FastAPI(title="EdgeAI - Module 3")

execution_lock = Lock()


@app.get("/health")
def health():
    return {"status": "online", "module": 3}


@app.post("/execute")
def execute(payload: dict, dry_run: bool = True):

    with execution_lock:
        return process_module2_response(payload, dry_run=dry_run)
