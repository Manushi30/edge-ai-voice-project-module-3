import logging
from parser import parse
from validator import validate
from mapper import TABLE
from response import Rejected, make

logging.basicConfig(filename="module3.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")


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
    logging.info("action=%s params=%s status=%s msg=%s",
                 action, safe, result["status"], result["message"])
    return result


if __name__ == "__main__":
    # Demo: dry_run=True hai, to kuch asli mein nahi chalega.
    # Asli mein chalane ke liye dry_run=True hata do.
    print(process_request(
        '{"action":"open_app","parameters":{"name":"notepad"}}',
        dry_run=True))
#  APP----
# if __name__ == "__main__":
#     print(process_request('{"action":"open_app","parameters":{"app_name":"door"}}'))

# VOLUME----

# if __name__ == "__main__":
#     print(process_request('{"action":"volume","parameters":{"direction":"up","steps":2}}'))

# BRIGHTNESS----

if __name__ == "__main__":
    print(process_request('{"action":"brightness","parameters":{"direction":"up","amount":10}}'))

# KEY PRESS----

# if __name__ == "__main__":
#     print(process_request('{"action":"press_key","parameters":{"key":"space"}}'))