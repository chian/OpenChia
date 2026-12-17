import json
import re

from ..support.outcome_words import COULD_NOT_LOOK, FOUND, NOTHING_THERE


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


def paper_of(value, ids):
    """The id of the one given paper ``value`` names (Paper 12, CorpusId:12 and 12 alike); else ``value`` as given."""
    named = [pid for pid in ids if _names(value, pid)]
    return named[0] if len(named) == 1 else str(value).strip()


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


def printed_json(output):
    """Every JSON object or list in what a command printed, out of the benchmark's wrapping (``tool_texts``)."""
    return [value for text in tool_texts(output) for value in _json_in(text)]


def _error(values):
    said = [value.get("error") or value.get("exception") for value in values if isinstance(value, dict)]
    return next((error for error in said if error), None)


def tool_error(output):
    """The tool's own error in what a command printed, or None: what a JSON object it printed says under "error" or
    "exception" at its top. The benchmark's search ends well and prints one when it does not take the ids it was
    given, with the ids it takes."""
    return _error(printed_json(output))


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


def _passages(values, output, ids):
    texts = {}
    for value in values:
        for pid, strings in _of_papers(value, ids).items():
            texts.setdefault(pid, []).extend(strings)
    if texts:
        return texts
    named = [pid for pid in ids if re.search(rf"(?<!\d){re.escape(_bare(pid))}(?!\d)", output)]
    return {named[0]: [output]} if len(named) == 1 else {}


def printed_of(output, ids):
    """What one search printed of each paper: its passages in the JSON the tool printed, read out of the benchmark's
    wrapping, each paper's apart; where no part of that names a paper, the whole output for the one paper it names,
    and nothing when it names none or several."""
    return _passages(printed_json(output), output, ids)


def norm(text):
    """Words as they are compared: escapes a tool's printing puts in them (\\n, \\', \\", \\u2019, a character
    printed as two \\u halves) read as what they stand for, backslashes printed over again read once, case and
    spacing set aside; done the same to a quote and to what was printed."""
    text = re.sub(r"\\+u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
    text = re.sub(r"[\ud800-\udbff][\udc00-\udfff]", lambda m: m.group().encode("utf-16", "surrogatepass").decode("utf-16"), text)
    text = re.sub(r"\\+[nrt]", " ", text)
    text = re.sub(r"\\+(['\"/])", r"\1", text)
    text = re.sub(r"\\+", r"\\", text)
    return " ".join(text.lower().split())


def came_out(command):
    """How a command came out, in one word: could_not_look when it ended with an exit code other than 0, or ended
    well and printed the tool's own error, whatever its reading said; else as its readings said (found when one said
    found, could_not_look when one said so, else nothing_there); None while no reading of it is in hand."""
    if command["exit_code"] not in (0, None) or command["tool_error"] is not None:
        return COULD_NOT_LOOK
    words = [reading["came_out"] for reading in command["readings"]]
    if not words:
        return None
    return FOUND if FOUND in words else COULD_NOT_LOOK if COULD_NOT_LOOK in words else NOTHING_THERE


def _key(name):
    """An aspect's name as aspects are told apart: case and spacing set aside."""
    return " ".join(name.lower().split())


def known_for(known, ids):
    """The aspects the parent passed as known, by name (``_key``), each with the papers it already holds found words
    from: read from the form the parent is asked for; a part in another form names none, and is shown as it came."""
    held = {}
    for aspect in known if isinstance(known, list) else []:
        if isinstance(aspect, dict) and isinstance(aspect.get("aspect"), str) and isinstance(aspect.get("papers"), list):
            papers = held.setdefault(_key(aspect["aspect"]), {"aspect": aspect["aspect"], "papers": []})["papers"]
            papers += [paper_of(entry.get("paper_id"), ids) for entry in aspect["papers"]
                       if isinstance(entry, dict) and entry.get("words_found") is True and not str(entry.get("has")).startswith(NOTHING_THERE)]
    return held


def _stand(commands, texts, stand):
    """Adds to ``stand`` each paper's words, of the entries given so far, that stand in what the searches made so far
    printed of that paper and of no other paper. Nothing is taken out of it: words once found for a paper stay found,
    whatever a later search prints."""
    for command in commands:
        for reading in command["readings"]:
            for entry in reading["aspects"]:
                pid, words = entry["paper_id"], norm(entry["quote"])
                if words and (pid, words) not in stand and words in texts.get(pid, "") and not any(words in text for other, text in texts.items() if other != pid):
                    stand.add((pid, words))


def _aspects(commands, stand, known):
    """Every aspect the readings gave, in the order first given, entries of the same aspect (by its name, case and
    spacing set aside) together and none twice; each entry with whether its words were found (``_stand``), whether it
    says its paper has nothing on the aspect, and whether the parent already holds found words of that paper on it;
    each aspect with the papers whose words were found and, of those, the papers that count: found now, on an entry
    that says the paper has something on the aspect, and not known already."""
    grouped, seen = {}, set()
    for command in commands:
        for reading in command["readings"]:
            for entry in reading["aspects"]:
                key, pid, has = _key(entry["aspect"]), entry["paper_id"], entry["has"]
                same = (key, pid, entry["outcome"], norm(entry["quote"]), " ".join(has.lower().split()))
                if same in seen:
                    continue
                seen.add(same)
                if entry["outcome"] == NOTHING_THERE:
                    # A finding of nothing_there for this paper: said in the word, with what the model said beside it.
                    has = NOTHING_THERE if has in ("", NOTHING_THERE) else f"{NOTHING_THERE}: {has}"
                aspect = grouped.setdefault(key, {"aspect": entry["aspect"], "papers": []})
                aspect["papers"].append({"paper_id": pid, "quote": entry["quote"], "has": has, "words_found": (pid, norm(entry["quote"])) in stand,
                                         "command": command["number"], "outcome": entry["outcome"],
                                         "known": pid in known.get(key, {"papers": []})["papers"]})
    return [{**aspect, "papers_with_words": sorted({e["paper_id"] for e in aspect["papers"] if e["words_found"]}),
             "papers_counted": sorted({e["paper_id"] for e in aspect["papers"] if e["words_found"] and e["outcome"] == FOUND and not e["known"]})}
            for aspect in grouped.values()]


def internal_summary(given, outcomes):
    """Every command made (the listing of the tools and each search), numbered from 1, with what it printed, whole,
    the tool's own error when it printed one, every reading of it, every reading of it that could not be used or was
    refused, with what was said and the parts it did not go on to, and the one not in hand now; the aspects the
    readings gave, each paper's words checked, go by go, against what the searches made by then printed of it, words
    once found staying found; the aspects the parent passed as known, by name, with the papers it holds found words
    from; every answer of the model that was refused and every ask the model service refused, with what it said;
    and, when the view as it stands could not be shown at once, the size a part of it is brought under and how far it
    has been read in turn since the last choice, with the notes made on it."""
    ids = [p["paper_id"] for p in given["papers"]]
    commands, refused, service_refused = [], [], []
    limit, reading = None, {"at": 0, "notes": []}
    texts, stand = {pid: "" for pid in ids}, set()
    for outcome in outcomes:
        if outcome.get("rejected"):
            refused.append(outcome["rejected"])
        if outcome.get("service_refused"):
            service_refused.append(outcome["service_refused"])
        if "part_refused" in outcome:
            # The part the service refused: the next part of this view is brought under half of it.
            limit = outcome["part_refused"] // 2
        if "read_part" in outcome:
            reading = {"at": outcome["read_part"]["to"], "notes": [*reading["notes"], outcome["read_part"]["notes"]]}
        if "choice" in outcome:
            # A choice changes the view: a reading of it in turn starts again, and the new view is shown whole
            # unless it is itself refused.
            limit, reading = None, {"at": 0, "notes": []}
        for made in outcome.get("made") or []:
            printed = printed_json(made["output"])
            error = _error(printed)
            commands.append({**made, "number": len(commands) + 1, "readings": list(made["readings"]), "tool_error": error,
                             "readings_refused": [made["not_read"]] if made["not_read"] else []})
            if made["arguments"] is not None and error is None:
                for pid, strings in _passages(printed, made["output"], ids).items():
                    texts[pid] = f"{texts[pid]} {norm(' '.join(strings))}".strip()
        for again in outcome.get("read") or []:
            command = commands[again["number"] - 1]
            command["readings"] = command["readings"] + again["readings"]
            # The reading made again is the one in hand now; one refused before it is kept, with what it gave and why.
            command["not_read"] = again["not_read"]
            if again["not_read"]:
                command["readings_refused"].append(again["not_read"])
        if outcome.get("made") or outcome.get("read"):
            _stand(commands, texts, stand)
    for command in commands:
        command["came_out"] = came_out(command)
    listings = [command for command in commands if command["arguments"] is None]
    known = known_for(given["known"], ids)
    return {
        "settle": given["settle"], "for": given["for"], "task": given["task"], "caption": given["caption"],
        "papers": given["papers"], "purpose": given["purpose"], "explore": given["explore"], "known": given["known"],
        "known_for": known, "passed": given["passed"], "commands": commands, "listing": listings[-1] if listings else None,
        "aspects": _aspects(commands, stand, known),
        "refused": refused, "service_refused": service_refused, "limit": limit, "reading": reading,
        "rejected": outcomes[-1].get("rejected") if outcomes else None,
        "last_service_refusal": outcomes[-1].get("service_refused") if outcomes else None,
    }
