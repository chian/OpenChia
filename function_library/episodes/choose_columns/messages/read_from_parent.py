ACCEPTS = {
    "task": "what table is asked for, in the words it was asked in",
    "caption": "the caption the table is to have",
    "papers": 'the papers to compare, each {"paper_id", "title", "abstract"}',
    "how_many_columns": "optional: how many columns the table handed in must have; any number when it is not given",
    "answer_file": "optional: the file in the working folder the best table is written to; when it is not given the report alone carries it",
}
REQUIRED = ("task", "caption", "papers")


def read_from_parent(message):
    """What is asked, with the caption; and the same with the papers, as one text: what the asks that say what the
    table is for and write its scoring are shown, and what a starting check's words must stand in."""
    given = message["given"]
    papers = [{"paper_id": str(paper["paper_id"]), "title": paper.get("title") or "", "abstract": paper.get("abstract") or ""} for paper in given["papers"]]
    request = f"{given['task'].strip()}\n\nThe caption of the table: {given['caption']}"
    return {
        "settle": message["settle"],
        "for": message["for"],
        "request": request,
        "statement": "\n".join([request, "", "The papers:", *(f"Paper {paper['paper_id']}: {paper['title']}\n{paper['abstract']}\n" for paper in papers)]),
        "caption": given["caption"],
        "how_many_columns": given.get("how_many_columns"),
        "papers": papers,
        "answer_file": given.get("answer_file"),
        # A piece ACCEPTS does not name is what the parent has learned, under a name of its own: kept as it came, and shown.
        "passed": {piece: value for piece, value in given.items() if piece not in ACCEPTS},
    }
