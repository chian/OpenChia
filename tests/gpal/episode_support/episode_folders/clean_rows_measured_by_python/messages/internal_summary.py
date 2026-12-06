def _count(printed):
    """The count the measuring command printed after undamaged_rows, or None when it printed none."""
    for line in printed.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] == "undamaged_rows" and parts[1].isdigit():
            return int(parts[1])
    return None


def internal_summary(given, outcomes):
    counted = [(go, _count(outcome["printed"])) for go, outcome in enumerate(outcomes, start=1)]
    measured = [(go, count) for go, count in counted if count is not None]
    go, rows = measured[-1] if measured else (None, None)
    last = outcomes[-1] if outcomes else {}
    return {
        "file": given["file"],
        "undamaged_rows": rows,
        "measured_in_go": go,
        "last_account": last.get("account", ""),
        "last_failure": last.get("failure"),
    }
