class Rejected(Exception):

    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def make(status, action, message, executed=False, **extra):

    return {
        "status": status,
        "action": action,
        "message": message,
        "executed": executed,
        **extra,
    }
