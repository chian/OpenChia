ACCEPTS = {
    "question": "the research question",
    "points": 'the points the answer should make, as last given: {"id", "point"}',
    "findings": 'every finding so far: {"id", "point", "shows", "quote", "url", "title", "bears"}, "bears" how much of its point the quoted words show, from 0 to 1',
    "sections": "the report as last written",
    "goals": 'every goal asked so far, with how finding it came out: {"id", "point", "need", "outcome"}',
}
REQUIRED = ("question",)


def read_from_parent(message):
    # A piece ACCEPTS does not name is what the parent has learned, under a name of its own: kept as it came, under
    # "passed", and shown.
    given = message["given"]
    return {"settle": message["settle"], "for": message["for"], **{k: given.get(k, []) for k in ACCEPTS},
            "passed": {piece: value for piece, value in given.items() if piece not in ACCEPTS}}
