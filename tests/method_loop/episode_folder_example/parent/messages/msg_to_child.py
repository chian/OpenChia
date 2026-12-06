def msg_to_child(child, summary, request):
    return {
        "settle": "the square root of the number",
        "for": "the parent reports it as its own root",
        "asked": ["root"],
        "given": {"number": request["number"]},
    }
