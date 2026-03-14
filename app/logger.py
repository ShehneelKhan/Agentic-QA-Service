import json
import time


def log_event(event, data):

    log = {
        "timestamp": time.time(),
        "event": event,
        "data": data
    }

    print(json.dumps(log))