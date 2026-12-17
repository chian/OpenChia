def internal_summary(given, outcomes):
    """The number being taken and the narrowest interval known to hold its root."""
    number = given["number"]
    starting_width = max(1.0, float(number))
    interval = [0.0, starting_width]
    for outcome in outcomes:
        if "interval" in outcome:
            interval = outcome["interval"]
    return {"number": number, "takeable": number >= 0, "interval": interval, "starting_width": starting_width}
