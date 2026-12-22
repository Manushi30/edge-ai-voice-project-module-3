import logging
from parser import parse
from validator import validate
from mapper import TABLE
from response import Rejected, make
import json
from adapter import adapt_response

logging.basicConfig(
    filename="module3.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def process_request(raw, dry_run=False):
    action, params = None, {}
    try:
        action, params = parse(raw)
        clean = validate(action, params)
        if dry_run:
            plan = {k: str(v) for k, v in clean.items()}
            message = f"DRY RUN: would execute {action} with {plan}"
            extra = {"plan": plan}
        else:
            message, extra = TABLE[action](**clean)
        result = make("success", action, message, **extra)
    except Rejected as e:
        result = make(e.status, action, str(e))
    except PermissionError:
        result = make("failed", action, "Permission denied.")
    except Exception:
        logging.exception("Unexpected error")
        result = make("failed", action, "Something went wrong.")

    safe = {k: ("***" if k in ("text", "value") else v) for k, v in params.items()}
    logging.info(
        "action=%s params=%s status=%s msg=%s",
        action,
        safe,
        result["status"],
        result["message"],
    )
    return result


def process_module2_response(raw, dry_run=False):

    try:
        commands = adapt_response(raw)

    except Rejected as e:
        return {"status": e.status, "message": str(e), "results": []}

    except (ValueError, KeyError, TypeError, AttributeError) as e:
        return {"status": "denied", "message": str(e), "results": []}

    results = []

    for command in commands:

        result = process_request(json.dumps(command), dry_run=dry_run)

        results.append(result)

        if result["status"] != "success":
            return {
                "status": result["status"],
                "message": result["message"],
                "results": results,
            }

    return {"status": "success", "results": results}

    # Demo: dry_run=True hai, to kuch asli mein nahi chalega.
    # Asli mein chalane ke liye dry_run=True hata do.
    print(
        process_request(
            '{"action":"open_app","parameters":{"name":"notepad"}}', dry_run=True
        )
    )
    #  APP----
    # if __name__ == "__main__":
    #     print(process_request('{"action":"open_app","parameters":{"app_name":"door"}}'))

    # VOLUME----

    # if __name__ == "__main__":
    #     print(process_request('{"action":"volume","parameters":{"direction":"up","steps":2}}'))

    # BRIGHTNESS----

    print(
        process_request(
            '{"action":"brightness","parameters":{"direction":"up","amount":10}}'
        )
    )


# KEY PRESS----

# if __name__ == "__main__":
#     print(process_request('{"action":"press_key","parameters":{"key":"space"}}'))
if __name__ == "__main__":
    response = {
        "status": "success",
        "commands": [
            {
                "action": "system.brightness",
                "parameters": {"direction": "down", "amount": 20},
            }
        ],
        "message": None,
    }

    print(json.dumps(process_module2_response(response, dry_run=False), indent=4))
