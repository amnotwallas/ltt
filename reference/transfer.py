def first_retry(events, window):
    last_seen = {}
    for index, (timestamp, source) in enumerate(events):
        if source in last_seen and timestamp - last_seen[source] <= window:
            return index
        last_seen[source] = timestamp
    return None
