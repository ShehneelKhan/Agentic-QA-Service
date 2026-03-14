import time

CACHE = {}
TTL = 60


def get_cached(query):

    if query in CACHE:

        value, timestamp = CACHE[query]

        if time.time() - timestamp < TTL:
            return value

    return None


def set_cache(query, value):

    CACHE[query] = (value, time.time())