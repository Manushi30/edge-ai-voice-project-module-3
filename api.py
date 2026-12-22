import os
import secrets

from threading import Lock
from fastapi import FastAPI, Header, HTTPException
from main import process_module2_response

app = FastAPI(title="EdgeAI - Module 3")

execution_lock = Lock()

API_TOKEN = os.getenv("MODULE3_TOKEN")


@app.get("/health")
def health():

    return {"status": "online", "module": 3}


@app.post("/execute")
def execute(
    payload: dict, dry_run: bool = True, x_module3_token: str = Header(default="")
):

    if not dry_run:

        if not API_TOKEN or not secrets.compare_digest(x_module3_token, API_TOKEN):
            raise HTTPException(status_code=401, detail="Unauthorized execution")

    with execution_lock:

        return process_module2_response(payload, dry_run=dry_run)
