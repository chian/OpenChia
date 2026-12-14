ACCEPTS = {
    "task": "the task statement the papers are compared for, as the parent holds it",
    "papers": 'the papers, each {"paper_id", "title", "abstract"}',
    "caption": "optional: the caption of the table the papers are compared in",
    "purpose": "optional: what the parent says a table with this caption is for, in its model's words",
    "explore": "optional: what the parent wants explored, in its model's words",
    "known": 'optional: the aspects the parent holds already, each {"aspect", "papers": [{"paper_id", "quote", "has", "words_found"}]}',
}
REQUIRED = ("task", "papers")


def read_from_parent(message):
    # A piece ACCEPTS does not name is what the parent has learned, under a name of its own: kept as it came, under
    # "passed", and shown.
    given = message["given"]
    return {"settle": message["settle"], "for": message["for"], "task": given["task"], "papers": given["papers"],
            **{piece: given.get(piece) for piece in ("caption", "purpose", "explore", "known")},
            "passed": {piece: value for piece, value in given.items() if piece not in ACCEPTS}}
