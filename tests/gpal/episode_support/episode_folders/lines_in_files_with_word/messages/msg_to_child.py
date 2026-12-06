def msg_to_child(child, summary, request):
    return {
        "settle": "which of the given files contain the word",
        "for": "counting the lines of the files that contain it",
        "asked": ["containing"],
        "given": request,
    }
