import re

from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, FOUND, NOTHING_THERE


def _bare(pid):
    """A paper's id without the word before it: 12 of CorpusId:12, and of 12."""
    return re.sub(r"^\D*:", "", pid.strip()) or pid


def _names(value, pid):
    """Whether a value names the paper ``pid`` alone: its id, bare or after a word such as CorpusId:, whichever way
    ``pid`` itself is written."""
    return (isinstance(value, (str, int)) and not isinstance(value, bool)
            and re.fullmatch(r"\D*" + re.escape(_bare(pid)), str(value).strip()) is not None)


def paper_of(value, ids):
    """The id of the one given paper ``value`` names (Paper 12, CorpusId:12 and 12 alike); else ``value`` as given."""
    named = [pid for pid in ids if _names(value, pid)]
    return named[0] if len(named) == 1 else str(value).strip()


def step_said(step):
    """A step as it is said wherever it is named: a search by its query, a read by its address and the character it
    starts at, each with the number it was asked with when one was given."""
    asked = step["asked"]
    if step["step"] == "search":
        return f'search "{asked["query"]}"' + (f" ({asked['results']} results asked)" if "results" in asked else "")
    return (f"read {asked['url']} from character {asked.get('first_character', 0)}"
            + (f" ({asked['characters']} characters asked)" if "characters" in asked else ""))


def with_part(read, first, end, text):
    """The stretches of one page's text read so far, each {"first", "end", "text"}, in order, with one more part of
    the page: parts that touch or overlap are one stretch, so words that run past the end of one part into the next
    stand whole in it."""
    stretches = []
    for part in sorted([*read, {"first": first, "end": end, "text": text}], key=lambda p: p["first"]):
        last = stretches[-1] if stretches else None
        if last is not None and part["first"] <= last["end"]:
            last["text"] += part["text"][max(0, last["end"] - part["first"]):]
            last["end"] = max(last["end"], part["end"])
        else:
            stretches.append(dict(part))
    return stretches


# How many words of a paper's abstract must stand together in a page for the page to hold that abstract: enough that
# another paper that only cites this one does not hold them.
ABSTRACT_RUN = 8


def _bare_words(text):
    """The words of a text, case and every mark between them set aside, so a title reads the same however a page sets it."""
    return re.findall(r"\w+", text.casefold())


def papers_of_page(page, papers):
    """The given papers a page holds the text of, as far as it was read: those whose title stands in it and, when
    their abstract is given, so does a run of its words; a paper that only cites one holds its title and not its
    abstract. A page of one given paper is that paper's; one of none or of several cannot be told."""
    read = " ".join([page["title"], *(part["text"] for part in page["read"])])
    held = f" {' '.join(_bare_words(read))} "
    of = []
    for paper in papers:
        title, abstract = _bare_words(paper["title"]), _bare_words(paper["abstract"])
        runs = [abstract[at:at + ABSTRACT_RUN] for at in range(max(1, len(abstract) - ABSTRACT_RUN + 1))] if abstract else []
        if title and f" {' '.join(title)} " in held and (not runs or any(f" {' '.join(run)} " in held for run in runs)):
            of.append(paper["paper_id"])
    return of


def pages_read(steps, papers):
    """Every page read, by its address, with its title, how many characters it has, the stretches of its text read so
    far, and the given papers it holds the text of (``papers_of_page``)."""
    pages = {}
    for step in steps:
        came = step["returned"]
        if step["step"] == "read" and not came.get("error") and came["text"]:
            page = pages.setdefault(step["asked"]["url"], {"title": came["title"], "read": []})
            page["characters"] = came["characters_in_page"]
            page["read"] = with_part(page["read"], came["first_character"], came["end_character"], came["text"])
    return {url: {**page, "of_papers": papers_of_page(page, papers)} for url, page in pages.items()}


def text_of_papers(pages, papers):
    """What was read of each paper: the stretches of the pages that hold its text and no other given paper's."""
    texts = {paper["paper_id"]: [] for paper in papers}
    for page in pages.values():
        if len(page["of_papers"]) == 1:
            texts[page["of_papers"][0]] += [part["text"] for part in page["read"]]
    return texts


def norm(text):
    """Words as they are compared: their letters and digits, in order. Pages set one text in many ways (marks of
    emphasis, a line's hyphen, spacing, capitals), and none of that makes a paper's own words another text."""
    return "".join(c for c in text.casefold() if c.isalnum())


def came_out(step):
    """How a step came out, in one word: could_not_look when it failed; a search, by whether it found a page; a read,
    nothing_there when the page has no text at those characters, else as its readings said (found when one said
    found, could_not_look when one said so, else nothing_there), and None while no reading of it is in hand."""
    came = step["returned"]
    if came.get("error"):
        return COULD_NOT_LOOK
    if step["step"] == "search":
        return FOUND if came["found"] else NOTHING_THERE
    words = [reading["came_out"] for reading in step["readings"]]
    if not words:
        return None if came["text"] else NOTHING_THERE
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


def _stand(steps, texts, stand):
    """Adds to ``stand`` each paper's words, of the entries given so far, that stand in the pages read so far of that paper and of no other paper. Nothing is taken out of it: words once found for a paper stay found,
    whatever is read later."""
    for step in steps:
        for reading in step["readings"]:
            for entry in reading["aspects"]:
                pid, words = entry["paper_id"], norm(entry["quote"])
                if words and (pid, words) not in stand and words in texts.get(pid, "") and not any(words in text for other, text in texts.items() if other != pid):
                    stand.add((pid, words))


def _aspects(steps, stand, known):
    """Every aspect the readings gave, in the order first given, entries of the same aspect (by its name, case and
    spacing set aside) together and none twice; each entry with whether its words were found (``_stand``), whether it
    says its paper has nothing on the aspect, and whether the parent already holds found words of that paper on it;
    each aspect with the papers whose words were found and, of those, the papers that count: found now, on an entry
    that says the paper has something on the aspect, and not known already."""
    grouped, seen = {}, set()
    for step in steps:
        for reading in step["readings"]:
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
                                         "step": step["number"], "outcome": entry["outcome"],
                                         "known": pid in known.get(key, {"papers": []})["papers"]})
    return [{**aspect, "papers_with_words": sorted({e["paper_id"] for e in aspect["papers"] if e["words_found"]}),
             "papers_counted": sorted({e["paper_id"] for e in aspect["papers"] if e["words_found"] and e["outcome"] == FOUND and not e["known"]})}
            for aspect in grouped.values()]


def internal_summary(given, outcomes):
    """Every search and every read of a page made, numbered from 1, with all it brought, how it came out, every reading of the text it brought, every reading of it that could not be used or was
    refused, with what was said and the parts it did not go on to, and the one not in hand now; the aspects the
    readings gave, each paper's words checked, go by go, against the pages read of it by then, words
    once found staying found; the aspects the parent passed as known, by name, with the papers it holds found words
    from; every page read, with the stretches of its text read so far and the given papers it holds the text of; every answer of the model that was refused and every ask the model service refused, with what it said;
    and, when the view as it stands could not be shown at once, the size a part of it is brought under and how far it
    has been read in turn since the last choice, with the notes made on it."""
    ids = [p["paper_id"] for p in given["papers"]]
    steps, pages, refused, service_refused = [], {}, [], []
    limit, reading = None, {"at": 0, "notes": []}
    stand = set()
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
            steps.append({**made, "number": len(steps) + 1, "readings": list(made["readings"]), "readings_refused": [made["not_read"]] if made["not_read"] else []})
        for again in outcome.get("read") or []:
            step = steps[again["number"] - 1]
            step["readings"] = step["readings"] + again["readings"]
            # The reading made again is the one in hand now; one refused before it is kept, with what it gave and why.
            step["not_read"] = again["not_read"]
            if again["not_read"]:
                step["readings_refused"].append(again["not_read"])
        if outcome.get("made") or outcome.get("read"):
            pages = pages_read(steps, given["papers"])
            _stand(steps, {pid: norm(" ".join(texts)) for pid, texts in text_of_papers(pages, given["papers"]).items()}, stand)
    for step in steps:
        step["came_out"] = came_out(step)
    known = known_for(given["known"], ids)
    return {
        "settle": given["settle"], "for": given["for"], "task": given["task"], "caption": given["caption"],
        "papers": given["papers"], "purpose": given["purpose"], "explore": given["explore"], "known": given["known"],
        "known_for": known, "passed": given["passed"], "steps": steps, "pages": pages,
        "aspects": _aspects(steps, stand, known),
        "refused": refused, "service_refused": service_refused, "limit": limit, "reading": reading,
        "rejected": outcomes[-1].get("rejected") if outcomes else None,
        "last_service_refusal": outcomes[-1].get("service_refused") if outcomes else None,
    }
