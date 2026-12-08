def msg_to_child(child, summary, request):
    """What the child's question needs and no more: one folder, and what counts. Never the list of folders."""
    return {
        "settle": f"which line of the logs in {request['folder']} says why a job failed",
        "for": (
            "choosing where to look next: a line found ends the search; nothing_there sends it to another folder; "
            "could_not_look sets this folder aside"
        ),
        "asked": ["cause"],
        "given": request,
    }
