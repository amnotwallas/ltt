def nearby_echo(values, limit):
    latest = {}
    for index, value in enumerate(values):
        if value in latest and index - latest[value] <= limit:
            return True
        latest[value] = index
    return False
