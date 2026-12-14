import re

ACCEPTS = {"task": "the task statement: what table is asked for, its caption, and the papers' titles and abstracts"}
REQUIRED = ("task",)

# A paper's line, and its abstract with every line after it up to a blank line or the next paper's line.
_TITLE = re.compile(r"^Paper (\S+) title: (.*)$", re.M)
_ABSTRACT = re.compile(r"^Paper (\S+) abstract: (.*(?:\n(?![ \t]*$|Paper \S+ (?:title|abstract): ).*)*)", re.M)


def _papers(statement):
    """Each paper once, in the order the statement first gives it: its id, title and abstract; what code could not
    read of one is said in words, never left out."""
    papers, not_read = {}, []
    for match in sorted([*_TITLE.finditer(statement), *_ABSTRACT.finditer(statement)], key=lambda m: m.start()):
        part = "title" if match.re is _TITLE else "abstract"
        paper = papers.setdefault(match.group(1), {"paper_id": match.group(1), "title": None, "abstract": None})
        if paper[part] is None:
            paper[part] = match.group(2).strip()
    for paper in papers.values():
        for part in ("title", "abstract"):
            if paper[part] is None:
                not_read.append(f"Paper {paper['paper_id']} has no {part} line that code could read; read it in the task statement")
                paper[part] = ""
    return list(papers.values()), not_read


def read_from_parent(message):
    """The statement as it came, whole and with the papers' lines taken out, and what code can read from it: the
    caption, how many columns, the papers, the file that is the answer; and, in words, what it could not read."""
    statement = message["given"]["task"]
    request = re.sub(r"\n{3,}", "\n\n", _ABSTRACT.sub("", _TITLE.sub("", statement))).strip()
    caption = re.search(r"following caption: (.+)", statement)
    columns = re.search(r"has (\d+) dimensions", statement)
    answer_file = re.search(r"content of the file (\S+) in the working folder", statement)
    papers, not_read = _papers(statement)
    if not papers:
        not_read.append("code found no paper (no line 'Paper <id> title:' or 'Paper <id> abstract:') in the task statement, so no paper is listed and none is given to a filling; the papers are in the task statement")
    if not answer_file:
        not_read.append("code found no line saying which file is the answer (no 'content of the file <name> in the working folder') in the task statement, so each file a set is handed in as is taken as the answer by the last set written to it")
    if not caption:
        not_read.append("code found no caption (no line with 'following caption:') in the task statement")
    if not columns:
        not_read.append("code found no number of columns (no 'has N dimensions') in the task statement, so a set's count is not checked")
    return {
        "settle": message["settle"],
        "for": message["for"],
        "request": request,
        # The statement whole, as it came: what the asks that say what the table is for and write its scoring are shown.
        "statement": statement,
        "caption": caption.group(1).strip().rstrip(".") if caption else None,
        "how_many_columns": int(columns.group(1)) if columns else None,
        "papers": papers,
        "answer_file": answer_file.group(1) if answer_file else None,
        "not_read": not_read,
        # A piece ACCEPTS does not name is what the parent has learned, under a name of its own: kept as it came, and shown.
        "passed": {piece: value for piece, value in message["given"].items() if piece not in ACCEPTS},
    }
