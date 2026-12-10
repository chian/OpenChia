ACCEPTS = {
    "folders": "the folders whose logs to look in, each a path from the run's working folder",
    "needs": "optional: what the parent needs back, as its code hands it, each {name, what, for}",
    "subject": "optional: what the failure must be about to count, as the parent holds it, each a text",
    "conditions": "optional: the conditions on what counts, as the parent holds them, each with its quoted_from_task",
    "situation": "optional: what the Episode is built around, as the parent hands it, each {name, kind, what, how, mark}",
}
REQUIRED = ("folders",)


def read_from_parent(message):
    # What the parent needs settled and what it will do with it are kept: the task shows both to its model. A piece
    # ACCEPTS does not name is what the parent has learned, under a name of its own: it is kept as it came, under
    # "passed", and shown too.
    given = message["given"]
    named = {piece: value for piece, value in given.items() if piece in ACCEPTS}
    passed = {piece: value for piece, value in given.items() if piece not in ACCEPTS}
    return {"settle": message["settle"], "for": message["for"], **named, "passed": passed}
