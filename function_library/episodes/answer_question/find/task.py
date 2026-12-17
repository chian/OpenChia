import difflib
import json
import unicodedata

from function_library.model_asking.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check
from function_library.model_asking.windows import halves, window_at
from function_library.web_reading.web_reading import PAGE_AT_ONCE, RESULTS_AT_ONCE

# One entry of "keep": the form gives it to the model as the shape of each entry, and the check admits entries by it.
# "bears" is how much of what is needed the quoted words show, from 0 to 1, as the model judges it; credit reads it.
KEPT_FORM, admit_kept = form_and_check({"requires": {"shows": "text", "quote": "text", "url": "text", "bears": "number"},
                                        "may": {"title": "text"}})

# The two steps that reach the web, each with the pieces the model gives for it, which are the arguments of the
# library function the step calls: the form of an answer and its check are made from this one description.
STEPS = {"search": {"requires": {"query": "text"}, "may": {"results": "whole number"}},
         "read": {"requires": {"url": "text"}, "may": {"characters": "whole number", "first_character": "whole number"}}}
CALLS = {"search": "search_web", "read": "read_page"}

INSTRUCTIONS = (
    "You find evidence in the literature for one need of a report answering a research question. The literature is "
    "reached through the web, by two steps. search sends \"query\" to a web search service and brings back the pages "
    "it found, best first, each with its title, its address and a short description, and no page's text: "
    f"\"results\" of them, a whole number of at least 1 ({RESULTS_AT_ONCE} when you leave it out; the service gives "
    "at most 100). read brings the text of the page at \"url\", an http or https address on the public web, as "
    f"markdown: \"characters\" characters of it, a whole number of at least 1 ({PAGE_AT_ONCE} when you leave it "
    "out), from \"first_character\", counted from 0 (the start of the page when you leave it out), and says how "
    "many characters the whole page has, so a long page is read in parts, the next part starting where the last "
    "one ended. Each go you read the part of a page your last step brought, if any, and give the next step. Say in "
    "\"keep\" what, in the part or in what a search said of a page it found, shows what is "
    "needed: each {\"shows\": <what it shows, in a sentence>, \"quote\": <the words that show it, copied exactly "
    "and from one place: words of the page's part, or of the description a search gave of the page>, \"url\": <the "
    "address of the page those words are from, or are said of, as it is shown>, "
    "\"title\": <that page's title as it is shown>, \"bears\": <how much of what is needed those words show, "
    "a number from 0 to 1: 1 when they show all of it directly, near 0 when they are on its subject and show none of "
    "it, and between as the share of it they show>}; leave it out when nothing does. When the text is an error and not what the page "
    "holds, say what it says as \"failed\". A part too long to be shown at once is shown in parts, in turn, and a "
    "page longer than the part brought goes on after it; while more of a page is to come, choose read_on (with "
    "\"keep\" and \"failed\", if any) to have the next part shown, or give another step, leaving the rest of the "
    "page unread. What is known so far (the searches and reads made, the pages each search found, the findings "
    "kept), when too long to be shown with the rest, is shown in parts too: choose read_on to have its next part "
    "shown. Then give the next step as \"choice\": search with \"query\", or read with \"url\", each with its "
    "numbers when you give them; not a step already made. An answer is one JSON object that opens with its "
    "\"choice\", such as {\"choice\": \"search\", \"query\": \"...\"} when nothing is shown to read, or "
    '{"choice": "read", "url": "...", "keep": [...]}.'
)


def _norm(text):
    return " ".join(text.split())


def _letters(text):
    """The letters and digits of ``text``, in order, each with its place in ``text``: what a page's words are
    compared by, so that spacing, a line's hyphen, the marks of markdown, the form a letter is written in (a
    ligature, a full-width letter) and a capital where the quote starts inside a sentence do not make the page's own
    words another text."""
    letters, places = [], []
    for place, character in enumerate(text):
        for letter in unicodedata.normalize("NFKC", character).casefold():
            if letter.isalnum():
                letters.append(letter)
                places.append(place)
    return "".join(letters), places


def _quoted(quote, texts):
    """The words of one of ``texts`` that ``quote`` copies, as that text has them, spaces evened; None when its
    letters and digits, in order, stand in none of them."""
    wanted = _letters(quote)[0]
    if not wanted:
        return None
    for text in texts:
        letters, places = _letters(text)
        at = letters.find(wanted)
        if at >= 0:
            return _norm(text[places[at]:places[at + len(wanted) - 1] + 1])
    return None


def _where_it_parts(quote, texts):
    """Where ``quote`` parts from ``texts``: the longest run of its words that stands together in one of them, said
    by its first and last words, and whether what the quote has before and after that run is not there with it; so a
    quote that joins two places, or changes or leaves out a word, is seen at the word where it does."""
    wanted, places = _letters(quote)
    start, size = 0, 0
    for text in texts:
        run = difflib.SequenceMatcher(None, _letters(text)[0], wanted, autojunk=False).find_longest_match()
        if run.size > size:
            start, size = run.b, run.size
    # The run as whole words of the quote: a word it holds only part of is not one of them.
    first, last = (places[start], places[start + size - 1]) if size else (0, -1)
    while first <= last and first > 0 and quote[first - 1].isalnum():
        first += 1
    while last >= first and last + 1 < len(quote) and quote[last + 1].isalnum():
        last -= 1
    words = quote[first:last + 1].split()
    if not words:
        return "no words of it stand together there"
    run = " ".join(words) if len(words) <= 12 else f"{' '.join(words[:6])} ... {' '.join(words[-6:])}"
    before, after = any(c.isalnum() for c in quote[:first]), any(c.isalnum() for c in quote[last + 1:])
    rest = {(True, True): "before and after", (True, False): "before", (False, True): "after"}[before, after]
    return (f"the longest run of it that stands there is \"{run}\" ({len(words)} of its {len(quote.split())} words), and what "
            f"the quote has {rest} that run is not there with it (a quote is one run of the words, none changed, added "
            "or left out)")


def _quotable(summary):
    """What a quote may be copied from, by the address of its page: every part of the page's text brought so far,
    parts that touch joined, and what each search that found the page said of it."""
    texts = {url: [stretch["text"] for stretch in page["read"]] for url, page in summary["pages"].items()}
    for step in summary["tried"]:
        for page in step.get("found", []):
            texts.setdefault(page["url"], []).append(page["description"])
    return texts


def _admit_for(summary):
    texts = _quotable(summary)

    def check(answer):
        kept = []
        for n, k in enumerate(answer.get("keep", []), start=1):
            if not isinstance(k, dict):
                raise Rejection("malformed_part", "keep", f'entry {n} of "keep" is not {{"shows", "quote", "url", "title", "bears"}}')
            try:
                k = admit_kept(k)
            except Rejection as wrong:
                raise Rejection(wrong.code, "keep", f'entry {n} of "keep": {wrong.detail}') from None
            if not 0 <= k["bears"] <= 1:
                raise Rejection("malformed_part", "keep", f'the bears of entry {n} is how much of what is needed its words show, from 0 to 1; it was {k["bears"]}')
            url = k["url"].strip()
            if url not in texts:
                raise Rejection("malformed_part", "keep", f'the url of entry {n} is not the address of a page read or of a page a search found; those so far: {", ".join(texts) or "none"}')
            quote = _quoted(k["quote"], texts[url])
            if quote is None:
                raise Rejection("malformed_part", "keep", f'the quote of entry {n} is not words of the page at {url}, as read so far, nor of what a search said of it: {_where_it_parts(k["quote"], texts[url])}')
            kept.append({"shows": k["shows"].strip(), "quote": quote, "url": url, "title": str(k.get("title", "")).strip(), "bears": k["bears"]})
        return {**answer, **({"keep": kept} if "keep" in answer else {}), **({"url": answer["url"].strip()} if "url" in answer else {})}
    return check


def _written(value):
    """A piece the parent passed, as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def _context(summary):
    """What is known so far: what the parent passed, the findings it holds, the searches and reads made, with the
    pages each search found and how far each read went, and the findings kept."""
    said = [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    if summary["already"]:
        said.append("Findings your parent holds for this need already (finding them again adds nothing): " + _written(summary["already"]))
    said.append("Searches and reads made:" if summary["tried"] else "No search or read made yet.")
    for t in summary["tried"]:
        said.append(f"- {t['step']}: {t['outcome']}" + (f" ({t['said']})" if t.get("said") else "")
                    + (f" (it brought characters {t['first']} to {t['end']} of the page's {t['of']}" + ("; the page goes on)" if t["goes_on"] else ")") if "end" in t else "")
                    + (" (the rest of the text it brought was left unread)" if t.get("unread") else "")
                    + (", the pages it found, each as title | address | description:" if t.get("found") else ""))
        said += [f"  - {p['title']} | {p['url']} | {p['description']}" for p in t.get("found", [])]
    said.append("Findings kept so far:" if summary["findings"] else "No findings kept yet.")
    said += [f"- {f['shows']} — \"{f['quote']}\" ({f['title']}, {f['url']}; bears {f['bears']})" for f in summary["findings"]]
    return "\n".join(said)


def view(summary):
    """The text the model is shown, and the window of what is known so far that it holds (the whole of it until the
    model service refuses it whole)."""
    context = window_at(_context(summary), summary["context_depth"], summary["context_at"])
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}",
            f"The research question: {summary['question']}", f"What is needed: {summary['need']}"]
    if context["of"] > 1:
        said.append(f"What is known so far is longer than the model service takes at once with the rest, so it is shown in "
                    f"{context['of']} parts, in turn, the next each go you choose read_on and no part of a page is "
                    f"left to read; this is part {context['number']}:")
    said.append(context["text"])
    if summary["to_read"]:
        if len(summary["to_read"]) > 1:
            label = " (a part of it; more of it follows, shown next go when you choose read_on; another step leaves the rest unread):"
        elif summary["to_read"][0] != summary["part"]:
            label = " (the last part of it; the parts before it were shown on earlier goes):"
        else:
            label = ":"
        page = summary["tried"][-1]
        said.append(f"The text your last step brought, characters {page['first']} to {page['end']} of the {page['of']} characters of "
                    f"the page at {page['url']}, titled \"{page['title']}\", to read" + label)
        said.append(summary["to_read"][0])
        if summary["next_part"] and len(summary["to_read"]) == 1:
            said.append(f"The page goes on after character {page['end']}: read_on brings its next part; another step leaves the rest of the page unread.")
    if summary["rejected"]:
        said.append(f"Your last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}")
    if summary["request_refused"]:
        said.append(f"Your last go was not made: {summary['request_refused']}")
    if summary["cut"]:
        said.append(f"The model service refused your last request whole: {summary['cut']}. What was shown is now read in parts, in turn.")
    return "\n".join(said), context


def shown(summary):
    return view(summary)[0]


async def _made(tools, step, arguments):
    """One step made: one call of its web function with the pieces the model gave as its arguments, and all it
    returned. The function refuses a call it cannot make before anything leaves the run (a number below what it
    takes, an address that is not a plain http or https one, a query or an address that holds what looks like a key)
    by raising ValueError; what that says is kept as the step's error, so the step is said as one that could not be
    made, and the run goes on."""
    try:
        returned = await tools[CALLS[step]](**arguments)
    except ValueError as refused:
        returned = {"error": f"the call was refused before anything was sent: {refused}"}
    return {"step": step, "asked": arguments, "returned": returned}


async def go(summary, tools, children):
    started = await tools["now"]()
    window = summary["to_read"][0] if summary["to_read"] else None
    text, context = view(summary)
    # The read of the part that comes next, when the part shown is the last of the text brought and its page goes on.
    next_part = summary["next_part"] if len(summary["to_read"]) == 1 else None
    more = len(summary["to_read"]) > 1 or context["number"] < context["of"] or next_part is not None
    # While more is to be read, read_on is a choice beside the two steps; otherwise a step is the go's choice.
    steps = {**STEPS, **({"read_on": {}} if more else {})}
    # What is kept is read from a part shown or from what a search said of a page it found, and left out when nothing
    # there shows what is needed; only a part shown can be an error.
    read = {**({"keep": "list"} if _quotable(summary) else {}), **({"failed": "text"} if window is not None else {})}
    form, admit = form_and_check({"choices": steps, "may": read}, then=_admit_for(summary))
    if "keep" in read:
        form["properties"]["keep"]["items"] = KEPT_FORM
    try:
        answer = await tools["ask_model"]("reads the last part and chooses the next step", INSTRUCTIONS, text, admit, form)
    except RefusedByFirewall as refused:
        # Refused for what the text holds: the same text is refused however often it is sent, so it is not cut.
        if window is None:
            return {"started": started, "ended": await tools["now"](), "request_refused": f"the model service refused the request: {refused}"}
        return {"started": started, "ended": await tools["now"](), "read": {"kept": [], "failed": f"the request that showed this part of the page was refused: {refused}"}}
    except RequestRefused as refused:
        # Too long to be shown at once: the larger of the page's part and what is known so far is cut in two, and the
        # parts are read in turn. Nothing was read on this go.
        said = str(refused)
        if window is not None and len(window) >= len(context["text"]) and halves(window):
            return {"started": started, "ended": await tools["now"](), "nothing_done": True, "split": halves(window), "refused": said}
        if halves(context["text"]):
            return {"started": started, "ended": await tools["now"](), "nothing_done": True, "cut": said}
        if window is not None and halves(window):
            return {"started": started, "ended": await tools["now"](), "nothing_done": True, "split": halves(window), "refused": said}
        sizes = f"{len(text)} characters shown in all, {len(window) if window is not None else 0} of them the page's part"
        if window is None:
            return {"started": started, "ended": await tools["now"](), "request_refused": f"the model service refused the request ({sizes}): {said}"}
        return {"started": started, "ended": await tools["now"](), "read": {"kept": [], "failed": f"the model service refused the request that showed this part ({sizes}): {said}"}}
    except Rejection as rejection:
        # A refused answer is a go the run spent: it counts, so a run whose every answer is refused still ends by its
        # own stop rule.
        return {"started": started, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    if window is None and answer["choice"] == "read_on":
        # Nothing of a page to read and no step: the next part of what is known so far is shown. A go that kept
        # something did something.
        return {"started": started, "ended": await tools["now"](), "read_on": context["end"],
                **({"kept_of_found": answer["keep"]} if answer.get("keep") else {"nothing_done": True})}
    outcome = {"started": started}
    if window is not None:
        outcome["read"] = {"kept": answer.get("keep", []), **({"failed": f"{answer['failed']}: {window}"} if "failed" in answer else {})}
    elif answer.get("keep"):
        # Kept with no part of a page shown: from what the searches said of the pages they found.
        outcome["kept_of_found"] = answer["keep"]
    if answer["choice"] in STEPS:
        step = answer["choice"]
        outcome["made"] = await _made(tools, step, {piece: answer[piece] for pieces in STEPS[step].values() for piece in pieces if piece in answer})
    elif next_part is not None:
        # read_on at the end of the text brought, of a page that goes on: its next part is brought.
        outcome["made"] = await _made(tools, "read", next_part)
    outcome["ended"] = await tools["now"]()
    return outcome
