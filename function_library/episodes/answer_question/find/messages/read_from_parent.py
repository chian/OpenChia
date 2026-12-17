ACCEPTS = {"question": "the research question the report answers", "need": "what a paper would have to show",
           "findings_already_kept_for_this_need": 'the findings the parent holds for this need already: [{"shows", "quote", "url", "title", "bears"}]'}
REQUIRED = ("need",)


def read_from_parent(message):
    # A piece ACCEPTS does not name is what the parent has learned, under a name of its own: kept as it came, under
    # "passed", and shown.
    given = message["given"]
    return {"settle": message["settle"], "for": message["for"], "question": given.get("question", ""), "need": given["need"],
            "already": given.get("findings_already_kept_for_this_need", []),
            "passed": {piece: value for piece, value in given.items() if piece not in ACCEPTS}}
