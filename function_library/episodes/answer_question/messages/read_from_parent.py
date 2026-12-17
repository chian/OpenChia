import re

ACCEPTS = {"task": "the task statement, with the research question after 'Question:' and the file in the working folder the answer is handed in as"}
REQUIRED = ("task",)


def read_from_parent(message):
    # The statement is kept whole and shown: what it asks of the answer steers every choice. A piece ACCEPTS does not
    # name is what the parent has learned, under a name of its own: kept as it came, under "passed", and shown too.
    given = message["given"]
    statement = given["task"]
    asked = re.findall(r"Question:\s*(.+?)(?:\n\s*\n|\Z)", statement, re.S)
    files = re.findall(r"the file `?([^\s`]+?)`? in the working folder", statement)
    sentence = re.findall(r"[^.\n]*the file `?[^\s`]+?`? in the working folder[^.\n]*\.", statement)
    return {"settle": message["settle"], "for": message["for"], "statement": statement,
            "question": " ".join(asked[-1].split()) if asked else statement,
            "answer_file": files[-1] if files else None, "file_said": sentence[-1].strip() if sentence else "",
            "passed": {piece: value for piece, value in given.items() if piece not in ACCEPTS}}
