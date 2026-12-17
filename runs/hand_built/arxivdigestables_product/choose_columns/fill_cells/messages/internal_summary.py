import json
import re

from ..credit import counts


class _CutOff(str):
    """The words of a string the output ends inside: read as far as they go, and never taken for a paper's id."""


def _bare(pid):
    """A paper's id without the word before it: 12 of CorpusId:12, and of 12."""
    return re.sub(r"^\D*:", "", pid.strip()) or pid


def _names(value, pid):
    """Whether a value names the paper ``pid`` alone: its id, bare or after a word such as CorpusId:, whichever way
    ``pid`` itself is written."""
    return (isinstance(value, (str, int)) and not isinstance(value, (bool, _CutOff))
            and re.fullmatch(r"\D*" + re.escape(_bare(pid)), str(value).strip()) is not None)


# The benchmark's note around an output too long for it ("... Here is a truncated version:") puts what the tool
# printed after the first mark; the second is taken off when it stands after it.
_NOTE = ("<START_TOOL_OUTPUT>", "<END_TOOL_OUTPUT>")
# One item of what the benchmark's tool service prints, [ContentText(internal=None, type='text', text='...')]: its
# text, printed as Python prints a string, up to the quote that closes it or to the end of an output cut off.
_ITEM = re.compile(r"ContentText\(.*?\btext=(['\"])", re.DOTALL)
_BODY = {quote: re.compile(rf"(?:\\.|[^\\{quote}])*", re.DOTALL) for quote in "'\""}
_ESCAPE = re.compile(r"\\(x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8}|.)", re.DOTALL)
_STANDS_FOR = {"n": "\n", "r": "\r", "t": "\t"}


def _escaped(escape):
    said = escape.group(1)
    return chr(int(said[1:], 16)) if len(said) > 1 else _STANDS_FOR.get(said, said)


def tool_texts(output):
    """What the tool itself printed, out of what the benchmark's service wraps it in: after its note that the output
    was too long, what stands between the note's marks; of ContentText items, the text of each, the escapes of its
    printing read as what they stand for; else the output as it is."""
    output = output.split(_NOTE[0], 1)[-1].rsplit(_NOTE[1], 1)[0]
    texts, at = [], 0
    while item := _ITEM.search(output, at):
        body = _BODY[item.group(1)].match(output, item.end())
        texts.append(_ESCAPE.sub(_escaped, body.group()))
        at = body.end()
    return texts or [output]


_SPACE = re.compile(r"\s*")
_OPENS = re.compile(r"[{\[]")
_CLOSES = {"{": "}", "[": "]"}
_STRING = re.compile(r'"(?:\\.|[^"\\])*', re.DOTALL)
_NUMBER = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
_NUMBER_TO_END = re.compile(r"-?\d*(?:\.\d*)?(?:[eE][-+]?\d*)?\Z")
_WORDS = {"true": True, "false": False, "null": None}


def _value(text, at):
    """The JSON value that starts at ``at`` and where it ends. A value the text ends inside, as in an output cut off
    as too long, is read as far as it goes: an object or a list with what it held by then, a string as its words up to
    the end. Text that is no JSON there raises ValueError."""
    at = _SPACE.match(text, at).end()
    opening = text[at:at + 1]
    if opening in _CLOSES:
        return _held(text, at + 1, opening)
    if opening == '"':
        string = _STRING.match(text, at)
        closed = text[string.end():string.end() + 1] == '"'
        try:
            words = json.loads(string.group() + '"', strict=False)
        except ValueError:
            if closed:
                raise
            words = string.group()[1:]  # cut off inside an escape: its words as printed
        return (words, string.end() + 1) if closed else (_CutOff(words), len(text))
    if (opening == "-" or opening.isdigit()) and _NUMBER_TO_END.match(text, at):
        # A number the text ends in may have lost digits: it is no value to go by.
        return None, len(text)
    number = _NUMBER.match(text, at)
    if number:
        return json.loads(number.group()), number.end()
    for word, value in _WORDS.items():
        if text.startswith(word, at):
            return value, at + len(word)
    if any(word.startswith(text[at:]) for word in _WORDS):
        # The text ends here, or inside true, false or null: nothing was read.
        return None, len(text)
    raise ValueError(f"no JSON value at character {at}")


def _held(text, at, opening):
    """The object or list opened just before ``at``, and where it ends: whole, or what it held when the text ends."""
    held, first = ({} if opening == "{" else []), True
    while True:
        at = _SPACE.match(text, at).end()
        if at == len(text):
            return held, at
        if text[at] == _CLOSES[opening]:
            return held, at + 1
        if not first:
            if text[at] != ",":
                raise ValueError(f"no comma at character {at}")
            at = _SPACE.match(text, at + 1).end()
            if at == len(text):
                return held, at
        first = False
        if opening == "[":
            item, at = _value(text, at)
            held.append(item)
            continue
        if text[at] != '"':
            raise ValueError(f"no key at character {at}")
        key, at = _value(text, at)
        at = _SPACE.match(text, at).end()
        if at == len(text):
            return held, at
        if text[at] != ":":
            raise ValueError(f"no colon at character {at}")
        held[key], at = _value(text, at + 1)


def _json_in(text):
    """Every JSON object or list in ``text``, in order, the largest that can be read at each place: several run
    together are each read, and one the text ends inside is read as far as it goes."""
    values, at = [], 0
    while opening := _OPENS.search(text, at):
        try:
            value, at = _value(text, opening.start())
        except ValueError:
            at = opening.start() + 1
        else:
            values.append(value)
    return values


def _of_papers(node, ids):
    """Each paper's passages in what a search printed, as JSON. An object that says which paper it is of under
    "paper", as each passage the benchmark's search prints does, is that paper's with all its strings, whatever other
    paper its text mentions; elsewhere, the strings of the largest part that names one paper and no other. A part
    that names none is no paper's."""
    of = {pid for pid in ids if _named_in(node["paper"], pid)} if isinstance(node, dict) and "paper" in node else set()
    named = of if len(of) == 1 else {pid for pid in ids if _named_in(node, pid)}
    if len(named) == 1:
        return {named.pop(): _strings(node)}
    texts = {}
    for child in node.values() if isinstance(node, dict) else node if isinstance(node, list) else []:
        for pid, strings in _of_papers(child, ids).items():
            texts.setdefault(pid, []).extend(strings)
    return texts


def _named_in(node, pid):
    if isinstance(node, dict):
        return any(_named_in(child, pid) for child in node.values())
    if isinstance(node, list):
        return any(_named_in(child, pid) for child in node)
    return _names(node, pid)


def _strings(node):
    if isinstance(node, dict):
        return [s for child in node.values() for s in _strings(child)]
    if isinstance(node, list):
        return [s for child in node for s in _strings(child)]
    return [node] if isinstance(node, str) else []


def printed_of(output, ids):
    """What one search printed of each paper: its passages in the JSON the tool printed, read out of the benchmark's
    wrapping (``tool_texts``), each paper's apart; where no part of that names a paper, the whole output for the one
    paper it names, and nothing when it names none or several."""
    texts = {}
    for text in tool_texts(output):
        for value in _json_in(text):
            for pid, strings in _of_papers(value, ids).items():
                texts.setdefault(pid, []).extend(strings)
    if texts:
        return texts
    named = [pid for pid in ids if re.search(rf"(?<!\d){re.escape(_bare(pid))}(?!\d)", output)]
    return {named[0]: [output]} if len(named) == 1 else {}


# The pairs of marks words are given wrapped in: words given as "..." or '...' are the words inside.
_WRAPS = (('"', '"'), ("'", "'"), ("“", "”"), ("‘", "’"))


def norm(text):
    """Words as they are compared: escapes a tool's printing puts in them (\\n, \\', \\", \\u2019, a character
    printed as two \\u halves) read as what they stand for, backslashes printed over again read once, case and
    spacing set aside; done the same to the words a cell or a yes rests on and to what was printed, so words copied
    from the output as it was printed and words copied as they read both stand."""
    text = re.sub(r"\\+u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
    text = re.sub(r"[\ud800-\udbff][\udc00-\udfff]", lambda m: m.group().encode("utf-16", "surrogatepass").decode("utf-16"), text)
    text = re.sub(r"\\+[nrt]", " ", text)
    text = re.sub(r"\\+(['\"/])", r"\1", text)
    text = re.sub(r"\\+", r"\\", text)
    text = " ".join(text.lower().split())
    # Words given wrapped in quote marks are the words inside them.
    return text[1:-1].strip() if len(text) > 1 and (text[0], text[-1]) in _WRAPS else text


def category_key(text):
    """A cell's category as categories are compared: case and runs of spacing set aside."""
    return " ".join(text.casefold().split())


def _printed(found, papers):
    """What the searches of this run printed of each paper, each search's passages in the order made. A search that
    failed printed nothing of any paper."""
    ids = [paper["paper_id"] for paper in papers]
    texts = {pid: [] for pid in ids}
    for search in found or []:
        if not search["failed"]:
            for pid, strings in printed_of(search["output"], ids).items():
                texts[pid] += strings
    return texts


def failed(ran):
    """Whether a command failed: it ended with an exit code other than 0, or all it printed is one JSON object that
    holds "error" or "exception", which is how the benchmark's tool prints an error while still ending with exit
    code 0. Such a command looked at nothing: it is could_not_look, never nothing_there."""
    if ran["exit_code"] != 0:
        return True
    try:
        printed = json.loads(ran["output"])
    except (TypeError, ValueError):
        return False
    return isinstance(printed, dict) and ("error" in printed or "exception" in printed)


def _entries(cells, name, papers):
    """One column as a column check reads it, beside its name and what it asks: every paper's entry with the words
    of its facts that were found, in the papers' order. Two columns of these equal are the same column to a check."""
    return tuple((paper["paper_id"], cells[(paper["paper_id"], name)]["value"], tuple(fact["words"] for fact in cells[(paper["paper_id"], name)]["facts"] if fact["found"]))
                 for paper in papers if (paper["paper_id"], name) in cells)


def _stands(given, cells, answers):
    """Where the run stands: of the cells that were to fill when it began, the share filled now; and, when a scoring
    was given, the share of the columns whose checks are answered of the column as it stands (None when none was)."""
    papers, columns = given["papers"], given["columns"]
    began = {(cell["paper_id"], cell["column"]) for cell in given["held"] if cell["source_found"]}
    wanted = [(paper["paper_id"], column["name"]) for paper in papers for column in columns if (paper["paper_id"], column["name"]) not in began]
    filled = sum(1 for pair in wanted if cells.get(pair, {}).get("source_found")) / len(wanted) if wanted else 0.0
    if given["scoring"] is None or not given["scoring"]["column_checks"]:
        return filled, None
    answered = sum(1 for column in columns if (column["name"], _entries(cells, column["name"], papers)) in answers)
    return filled, answered / len(columns) if columns else 0.0


def internal_summary(given, outcomes):
    """Every search made and what it printed, every listing of the tools, each with whether it failed, and what the
    searches printed of each paper; the cells as
    they stand, by paper and column, each with its entry and the facts the entry states, every fact with the words
    given for it and whether code found them: a cell the parent held filled, or that a fill of this run filled (a
    fact of it rests on words found), is kept as it is from then on, and any other holds the entry last given for it;
    the pairs of paper and column still to fill;
    each column with how many of its cells are filled and, when its column checks are answered of it as it stands,
    the answers, check by check and paper by paper (the first answers given of a column as it stood stand; a column
    whose entries changed is not answered); the entries the last fill gave for cells filled already, set aside; every ask
    of the checks that came to nothing, with what was said; where the run stands and the most it has stood at,
    which the credit reads; every answer of the model that was refused and every ask the model service refused, with
    what it said; and, when a view could not be shown at once, the size a part of that view is brought under and how
    far it has been read in turn, with the notes made on it."""
    found, listing, set_aside = None, None, []
    listings, refused, service_refused, failures = [], [], [], []
    papers, columns, scoring = given["papers"], given["columns"], given["scoring"]
    cells = {(cell["paper_id"], cell["column"]): cell for cell in given["held"]}
    answers = {}  # the answers to the column checks, by the column they were given of (its name and entries)
    established = 0.0
    limit, reading = None, {"at": 0, "notes": []}
    for outcome in outcomes:
        if outcome.get("rejected"):
            refused.append(outcome["rejected"])
        if outcome.get("service_refused"):
            service_refused.append(outcome["service_refused"])
        if "part_refused" in outcome:
            # The part the service refused: the next part of this view is brought under half of it.
            limit = outcome["part_refused"] // 2
        if "read" in outcome:
            reading = {"at": outcome["read"]["to"], "notes": [*reading["notes"], outcome["read"]["notes"]]}
        if "choice" in outcome:
            # A choice changes the view: the new view is read from its start, and whole again unless it is itself
            # refused.
            limit, reading = None, {"at": 0, "notes": []}
            set_aside = outcome.get("set_aside") or []
        if outcome.get("found") is not None:
            # Each search with whether it failed and, when it did not, the papers code can tell what it printed is of:
            # a cell rests only on what a search printed of its one paper.
            found = (found or []) + [{**search, "failed": failed(search),
                                      "of_papers": [] if failed(search) else sorted(printed_of(search["output"], [paper["paper_id"] for paper in papers]))}
                                     for search in outcome["found"]]
        if outcome.get("listing"):
            listing = {**outcome["listing"], "failed": failed(outcome["listing"])}
            listings.append(listing)
        for cell in outcome.get("table") or []:
            # A filled cell is kept as it is: nothing filled is ever lost. Any other takes the entry last given.
            if not cells.get((cell["paper_id"], cell["column"]), {}).get("source_found"):
                cells[(cell["paper_id"], cell["column"])] = cell
        # What a check step brought is of each column as it stood then; the first answers of a column so stand.
        for name, given_answers in (outcome.get("column_answers") or {}).items():
            answers.setdefault((name, _entries(cells, name, papers)), given_answers)
        failures += [{**failure, "read": (failure["column"], _entries(cells, failure["column"], papers))} for failure in outcome.get("check_failed") or []]
        established = max(established, counts(*_stands(given, cells, answers)))
    by_column = []
    for column in columns:
        own = [cells[(paper["paper_id"], column["name"])] for paper in papers if (paper["paper_id"], column["name"]) in cells]
        by_column.append({"column": column["name"], "filled": sum(1 for cell in own if cell["source_found"]), "of": len(papers), "complete": len(own) == len(papers),
                          # The answers to the column checks of the column as it stands, check by check and paper by
                          # paper, each yes with the words given for it and whether code found them; None when not answered.
                          "by_check": answers.get((column["name"], _entries(cells, column["name"], papers)))})
    filled_share, answered_share = _stands(given, cells, answers)
    return {
        "settle": given["settle"], "for": given["for"], "task": given["task"], "caption": given["caption"], "columns": columns,
        "papers": papers, "parents": given["parents"], "purpose": given["purpose"], "scoring": scoring, "scoring_not_read": given["scoring_not_read"],
        "passed": given["passed"], "found": found, "listing": listing, "listings": listings, "printed": _printed(found, papers),
        "cells": [cells[(paper["paper_id"], column["name"])] for paper in papers for column in columns if (paper["paper_id"], column["name"]) in cells],
        "to_fill": [[paper["paper_id"], column["name"]] for paper in papers for column in columns
                    if not cells.get((paper["paper_id"], column["name"]), {}).get("source_found")],
        "by_column": by_column, "set_aside": set_aside,
        "check_failed": [{key: value for key, value in failure.items() if key != "read"}
                         | {"still_not_answered": failure["read"] not in answers,
                            "of_the_column_as_it_stands": failure["read"] == (failure["column"], _entries(cells, failure["column"], papers))}
                         for failure in failures],
        "filled_share": filled_share, "answered_share": answered_share, "established": established,
        "refused": refused, "service_refused": service_refused, "limit": limit, "reading": reading,
        "rejected": outcomes[-1].get("rejected") if outcomes else None,
        "last_service_refusal": outcomes[-1].get("service_refused") if outcomes else None,
    }
