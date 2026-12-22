import json
import logging

from adapter import adapt_response
from mapper import get_handler
from response import Rejected, make

logger = logging.getLogger(__name__)


def _execute(command, dry_run):

    action = command["action"]
    params = command["parameters"]

    try:

        if dry_run:
            return make("success", action, "DRY RUN: command validated.", plan=params)

        handler = get_handler(action)

        message, extra = handler(**params)

        return make("success", action, message, executed=True, **extra)

    except Rejected as e:
        return make(e.status, action, str(e))

    except PermissionError:
        return make("failed", action, "Permission denied.")

    except Exception:
        logger.error("Executor failed for action=%s", action)
        return make("failed", action, "Unexpected execution error.")


def process_module2_response(raw, dry_run=True):

    # Adapt and validate the entire batch
    try:
        commands = adapt_response(raw)

    except Rejected as e:
        return {"status": e.status, "message": str(e), "results": []}

    results = []

    # Execute commands sequentially
    for command in commands:

        result = _execute(command, dry_run)

        results.append(result)

        logger.info("action=%s status=%s", result["action"], result["status"])

        if result["status"] != "success":
            return {
                "status": result["status"],
                "message": result["message"],
                "results": results,
            }

    return {"status": "success", "results": results}


if __name__ == "__main__":

    response = {
        "status": "success",
        "commands": [
            {"action": "app.open", "parameters": {"application": "calculator"}}
        ],
        "message": None,
    }

    result = process_module2_response(response)

    print(json.dumps(result, indent=4))
