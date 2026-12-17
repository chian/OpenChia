from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE


def same(a, b):
    """Two findings are the same evidence when the quoted words of one hold those of the other."""
    quote_a, quote_b = " ".join(str(a.get("quote", "")).split()), " ".join(str(b.get("quote", "")).split())
    return bool(quote_a and quote_b) and (quote_a in quote_b or quote_b in quote_a)


def step_said(made):
    """A step as it is said wherever it is named: a search by its query, a read by its address and the character it
    starts at, each with the number it was asked with when one was given."""
    asked = made["asked"]
    if made["step"] == "search":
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


def not_read(page):
    """The stretches of a page not read yet, each (from, to), by the number of characters the page has."""
    gaps, at = [], 0
    for part in page["read"]:
        if part["first"] > at:
            gaps.append((at, part["first"]))
        at = max(at, part["end"])
    return gaps + ([(at, page["characters"])] if at < page["characters"] else [])


def internal_summary(given, outcomes):
    """Each step made (a search, or a read of one part of a page) with how it came out and, when it could not be
    made or read, what it said, and whether some of the text it brought was left unread; with each search the pages
    it found, and with each read how far into its page its part goes; each page read, with the stretches of its text
    read so far; the part brought last, whole, with the parts of it still to read in turn, and the read of the part
    after it when its page goes on; the findings kept, each once, with those that are new to the parent and those of
    them that are distinct evidence; every answer of the model that was refused, and every request the model service
    refused, with what it said; and how what is known so far is cut in parts and which part is shown next."""
    tried, findings, kept, pages, part, to_read, refused = [], [], set(), {}, None, [], []
    cuts, context_depth, context_at = [], 0, 0

    def hold(more):
        # A finding kept again is the same finding: it is held once.
        for f in more:
            if (f["url"], f["quote"]) not in kept:
                kept.add((f["url"], f["quote"]))
                findings.append(f)

    for outcome in outcomes:
        # What was kept with no part of a page shown, from what the searches said of the pages they found.
        hold(outcome.get("kept_of_found", []))
        if outcome.get("rejected"):
            refused.append(outcome["rejected"])
        if outcome.get("request_refused"):
            refused.append({"why": outcome["request_refused"]})
        if outcome.get("split"):
            # The part the model could not be shown at once, as two parts read in turn; what the refusal said is kept
            # with the read whose text it was.
            to_read[:1] = outcome["split"]
            if tried:
                tried[-1]["refused_whole"].append(outcome.get("refused", ""))
        if outcome.get("cut"):
            # What is known so far could not be shown at once with the rest: it is cut in two again, shown in turn.
            cuts.append(outcome["cut"])
            context_depth += 1
        if "read_on" in outcome:
            context_at = outcome["read_on"]
        if outcome.get("read"):
            read, entry = outcome["read"], tried[-1]
            entry["read_in_part"] = True
            hold(read["kept"])
            if read.get("failed"):
                # A part that is an error is said; the parts after it are still read in turn.
                entry["said"] = "; ".join(filter(None, [entry.get("said"), read["failed"]]))
            if read["kept"]:
                entry["outcome"] = FOUND
            to_read = to_read[1:]
            if not to_read and entry["outcome"] == NOT_LOOKED:
                entry["outcome"] = COULD_NOT_LOOK if entry.get("said") else NOTHING_THERE
        if outcome.get("made") and to_read and tried:
            # A next step chosen before the text brought last was read through: the rest of it is left unread.
            tried[-1]["unread"] = True
        if outcome.get("made"):
            context_at = 0
            made = outcome["made"]
            came, failed = made["returned"], made["returned"].get("error") is not None
            entry = {"step": step_said(made), "outcome": COULD_NOT_LOOK if failed else NOT_LOOKED, "said": came["error"] if failed else None,
                     "read_in_part": False, "unread": False, "refused_whole": []}
            part = None
            if made["step"] == "search":
                # A search brings no text to read: the pages it found are held as it gave them, and a search that
                # was made and found none is nothing there.
                entry["found"] = came.get("found", [])
                if not failed:
                    entry["outcome"] = FOUND if entry["found"] else NOTHING_THERE
            elif not failed:
                url = made["asked"]["url"]
                entry.update(url=url, title=came["title"], first=came["first_character"], end=came["end_character"],
                             of=came["characters_in_page"], goes_on=came["cut"], asked=made["asked"])
                page = pages.setdefault(url, {"title": came["title"], "read": []})
                page["characters"] = came["characters_in_page"]
                if came["text"]:
                    part = came["text"]
                    page["read"] = with_part(page["read"], came["first_character"], came["end_character"], part)
                else:
                    # The page has no text at those characters, so there is nothing to show: nothing is there.
                    entry["outcome"] = NOTHING_THERE
            tried.append(entry)
            to_read = [part] if part is not None else []
    # Findings the parent holds already are not new; of the new, one whose words another's hold is the same evidence.
    new = [f for f in findings if not any(same(f, h) for h in given["already"])]
    distinct = []
    for f in new:
        if not any(same(f, d) for d in distinct):
            distinct.append(f)
    # While a part is being read and its page goes on, the part after it starts where it ends, asked as it was.
    next_part = {**tried[-1]["asked"], "first_character": tried[-1]["end"]} if to_read and tried[-1]["goes_on"] else None
    return {**given, "tried": tried, "findings": findings, "new": new, "distinct": distinct, "pages": pages,
            "part": part, "to_read": to_read, "next_part": next_part, "refused": refused, "cuts": cuts,
            "context_depth": context_depth, "context_at": context_at,
            "rejected": outcomes[-1].get("rejected") if outcomes else None,
            "request_refused": outcomes[-1].get("request_refused") if outcomes else None,
            "cut": (outcomes[-1].get("cut") or outcomes[-1].get("refused")) if outcomes else None}
