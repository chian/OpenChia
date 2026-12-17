async def go(summary, tools, children):
    """Commission the child on the number, commission it again on what its report said it needed, or do nothing.

    A commission is returned, not run here: the system runs the child to its own
    end as part of this same go and records what read_from_child took from its
    report. That run is over once it has reported; a need is met by a new
    commission, which starts the child afresh.
    """
    if summary["taken"] is None and not summary["sent"]:
        number = summary["number"]
    elif summary["root"] is None and summary["needs"] and abs(summary["number"]) not in summary["sent"]:
        number = abs(summary["number"])
    else:
        return {"nothing_done": True}
    return {"commission": [{"child": "child", "request": {"number": number}}]}
