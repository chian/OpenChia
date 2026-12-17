import asyncio
import json

from function_library.model_asking.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check
from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, FOUND, NOTHING_THERE
from function_library.web_reading.web_reading import PAGE_AT_ONCE, RESULTS_AT_ONCE

from .credit import established
from .messages.internal_summary import paper_of, step_said

INSTRUCTIONS = (
    "You find the aspects on which some papers can be set side by side, from the papers' own full text. What to look "
    "for follows from what the table is for, as your parent says it (or, where it does not say, as the caption and "
    "the task statement show it), and from what your parent wants explored, when it says: what the papers themselves "
    "say on what a reader of that table would compare. An aspect is "
    "named by a short phrase; for each paper it comes up in, it holds that paper's own words on it and what that "
    "paper has on it, in a few words. Each go you choose one step; the papers' text is reached through the web. "
    "search: \"searches\", every search to make now, each {\"query\"}, sent to a web search service, which brings back "
    "the pages it found, best first, each with its title, its address and a short description, and no page's text: "
    f"\"results\" of them when you give it ({RESULTS_AT_ONCE} when you leave it out). read: \"pages\", every page to read "
    "now, each {\"url\"}, the address of a page on the public web, which brings its text: \"characters\" characters of it "
    f"when you give it ({PAGE_AT_ONCE} when you leave it out), from \"first_character\", counted from 0 (the start when you "
    "leave it out); a long page is read in parts, the next starting where the last ended. The text a read brings is "
    "read at once, whole, by an ask of its own, which says how it came out, what it shows, and the aspects it shows "
    "with each paper's words copied from it. read_again: the text of earlier steps is read again by such an ask: of "
    "those you name by their numbers under \"steps\", or, when you name none, those whose reading is not in hand, or, "
    "when every reading is in hand, all of them. Every step made is shown with how it came out and what its reading "
    "said, and the aspects so far with each paper's words. A paper's words count where code finds them in the pages "
    "read of that paper, while no page read by then holds them for another paper. Code takes a page to be of a paper "
    "when the paper's title and words of its abstract stand in what was read of it, so read a page from its start "
    "first; a page that holds the text of none of the papers, or of more than one, counts for none. Words once found "
    "for a paper stay found, whatever is read later. What counts is how far the aspects are established: an aspect "
    "counts by the papers it holds counted words from, its first paper the most and each further paper less, and each "
    "further aspect adds less than the one before. A paper your parent already holds found words from, on an aspect it "
    "passed as held already, adds nothing when found again; a paper new to that aspect still counts. An entry that "
    "says its paper has nothing on an aspect is a finding of nothing_there for that paper: it is kept and reported as "
    "that, and adds nothing. A step that comes to nothing, or fails, adds nothing; what a failure said is shown, "
    "since it steers the next step. Nothing is ever taken back. An answer is one JSON object: "
    '{"choice": "search", "searches": [{"query": "<words>"}, ...]}, or {"choice": "read", "pages": [{"url": "<address>"}, '
    '...]}, or {"choice": "read_again"}, or {"choice": "read_again", "steps": [<the number of a step>, ...]}.'
)

READ_INSTRUCTIONS = (
    "You read the text one read of a web page brought, whole or one part of it. Say how it came out, in one word "
    "under \"came_out\": found when it holds what was looked for (text of one of the papers), nothing_there when it "
    "holds none of it, could_not_look when it is an error and not what the page holds. Say under \"said\" what it "
    "shows: what the papers themselves say, in this text, on what a reader of the table would compare, which follows "
    "from what the table is for and from what the parent wants explored, as far as each is shown; of an error, what "
    "it says and what to do differently. Under "
    '"aspects", give the aspects it shows, each once for each paper it shows it in: "aspect", a short phrase naming '
    "what the papers can be set side by side on, the name of an aspect already held, by this run or by the parent, "
    'when it is the same; "paper_id", the paper; and "outcome", how looking for the aspect in this text of that paper came out. "outcome" is {FOUND} when that paper has something on the aspect: such an entry also gives '
    '"quote", that paper\'s words on it, copied exactly from this text, and "has", what '
    f'that paper has on it, in a few words, and cannot be used without both. "outcome" is {NOTHING_THERE} when this text of that paper shows it has nothing on the aspect: that is a finding of its own, and "quote" and '
    '"has" may then be left out.'
)

# One entry of "aspects" is one plain object, its outcome a piece like the others, one of the two words: asked live,
# the model service took the form that made found and nothing_there the branches of a choice inside each entry, and
# the model wrote the key of that choice wrong ("outcomedesh"), so the reading could not be used. What only a found
# entry needs is held by the entry's own further check (``_found_whole``) and said in the ask's words.
ENTRY = {"requires": {"aspect": "text", "paper_id": "text", "outcome": [FOUND, NOTHING_THERE]}, "may": {"quote": "text", "has": "text"}}
# One search and one page to read, each with the pieces the model gives for it, which are the arguments of the
# library function the step calls.
QUERY = {"requires": {"query": "text"}, "may": {"results": "whole number"}}
PAGE = {"requires": {"url": "text"}, "may": {"characters": "whole number", "first_character": "whole number"}}
CALLS = {"search": "search_web", "read": "read_page"}
READING = {"requires": {"came_out": [FOUND, NOTHING_THERE, COULD_NOT_LOOK], "said": "text"}, "may": {"aspects": "list"}}

IN_TURN = (
    "The model service refused the view shown at once, so it is shown in parts, in turn, one part each go, none left out. "
    'While more of it follows, read the part shown and give only {"notes": "<what in this part bears on your next '
    'choice, in your words>"}; your notes on the parts before are shown with each part. With its last part you '
    "choose, as above."
)

READS = "reads the text a page brought"


def _written(value):
    """A piece the parent passed, as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def _aspect_lines(aspects, papers):
    ids = {p["paper_id"] for p in papers}
    lines = []
    for aspect in aspects:
        held, counted = aspect["papers_with_words"], aspect["papers_counted"]
        lines.append(f"- {aspect['aspect']}: " + (f"words found for Papers {', '.join(held)}" if held else "no paper's words found yet")
                     + ("" if counted == held else f"; of them it counts for Papers {', '.join(counted)}" if counted else "; of them it counts for none"))
        for e in aspect["papers"]:
            lines.append(f"  Paper {e['paper_id']}" + ("" if e["paper_id"] in ids else " (no given paper has this id)") + f": {e['has']}")
            if e["quote"]:
                lines.append(f"    words, from step {e['step']}: {json.dumps(e['quote'], ensure_ascii=False)}\n"
                             f"    found in the pages read of this paper and of no other: {'yes' if e['words_found'] else 'no'}")
            if e["outcome"] == NOTHING_THERE:
                lines.append(f"    a finding of {NOTHING_THERE} for this paper, from step {e['step']}: kept and reported, and it adds nothing")
            elif e["known"]:
                lines.append("    your parent holds found words of this paper on this aspect already: found again, it adds nothing")
    return lines


def _step_lines(step, pages):
    """One step as the choosing view shows it: how it came out; a search, with the pages it found; a read, with how
    far it went, the paper its page is taken as, what its reading said, and its text whole while no reading of it is
    in hand or its reading called it an error; and every reading of it that could not be had, with the parts the
    reading not in hand now did not go on to."""
    came, word = step["returned"], step["came_out"]
    head = f"- Step {step['number']}: {step_said(step)}: {word or 'its reading is not in hand'}"
    if came.get("error"):
        return [f"{head}; it said: {came['error']}"]
    if step["step"] == "search":
        return [head + (", the pages it found, each as title | address | description:" if came["found"] else ""),
                *(f"  - {page['title']} | {page['url']} | {page['description']}" for page in came["found"])]
    of = pages[step["asked"]["url"]]["of_papers"] if step["asked"]["url"] in pages else []
    lines = [f"{head}; it brought characters {came['first_character']} to {came['end_character']} of the page's {came['characters_in_page']}, titled \"{came['title']}\", "
             + (f"taken as Paper {of[0]}'s" if len(of) == 1 else f"which holds the text of Papers {', '.join(of)}, so it counts for none" if of else
                "which holds, as far as it was read, the title and abstract of none of the papers given, so it counts for none")]
    if came["text"] and word in (None, COULD_NOT_LOOK):
        lines.append(f"  Its text:\n{came['text']}")
    lines += ["  Its reading" + (f" of characters {r['part'][0]} to {r['part'][1]} of that text" if r["part"] else "") + f" said ({r['came_out']}): {r['said']}"
              for r in step["readings"]]
    not_read = step["not_read"]
    lines += [f"  An earlier reading of it could not be had: {_refusal(refusal)}"
              for refusal in (step["readings_refused"][:-1] if not_read else step["readings_refused"])]
    if not_read:
        lines.append(f"  A reading of it could not be had: {_refusal(not_read)}")
        lines += [f"  Not read, since that reading stopped there: characters {at} to {end} of its text" for at, end in not_read["after"]]
    return lines


def _refusal(not_read):
    if not_read["service"]:
        said = ("refused by a firewall in front of the model service: " if not_read.get("firewall") else "the model service refused the ask: ") + not_read["why"]
    else:
        said = f"the answer could not be used: {not_read['why']}. It was: {not_read['gave']}"
    return f"{said} (characters {not_read['part'][0]} to {not_read['part'][1]} of its text)"


def shown(summary):
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}",
            "The task statement the papers are compared for:", summary["task"]]
    if summary["caption"]:
        said.append(f"The caption of the table: {summary['caption']}")
    if summary["purpose"]:
        said.append(f"What your parent says a table with this caption is for: {_written(summary['purpose'])}")
    if summary["explore"]:
        said.append(f"What your parent wants explored: {_written(summary['explore'])}")
    if summary["known"]:
        said.append(f"The aspects your parent holds already: {_written(summary['known'])}")
    said += [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    said += ["The papers:", *(f"- Paper {p['paper_id']}: {p['title']}\n  {p['abstract']}" for p in summary["papers"])]
    said.append("The searches and reads made, each with how it came out and what its reading said:" if summary["steps"] else "No search or read was made yet.")
    for step in summary["steps"]:
        said += _step_lines(step, summary["pages"])
    said.append("The aspects so far, each paper's words with whether code found them:" if summary["aspects"] else "No aspect is held yet.")
    said += _aspect_lines(summary["aspects"], summary["papers"])
    said.append(f"What counts so far: {established(summary['aspects']):.3f}.")
    return "\n".join(said)


def _end_of_part(view, at, limit):
    """Where the part of ``view`` from ``at`` shown this go ends: at its end when the rest is within ``limit`` (or no
    view was refused as too long); else after the last line end within ``limit``, or at ``limit`` when there is none."""
    if limit is None or len(view) - at <= limit:
        return len(view)
    line_end = view.rfind("\n", at + 1, at + limit)
    return line_end + 1 if line_end > at else at + max(limit, 1)


def in_turn(summary, view):
    """The part of ``view`` shown this go, whether more of it follows, and what the model is shown: the view whole,
    or, when it is too long to be shown at once, one part of it with the notes made on the parts before it."""
    at = summary["reading"]["at"]
    end = _end_of_part(view, at, summary["limit"])
    part, more = view[at:end], end < len(view)
    if at == 0 and not more:
        return part, False, part
    said = [IN_TURN]
    said += ["Your notes on the parts before:", *summary["reading"]["notes"]] if summary["reading"]["notes"] else []
    said += [f"Characters {at} to {end} of the {len(view)} of the view" + (", more of it follows:" if more else ", its last part:"), part]
    return part, more, "\n".join(said)


def _reading_text(summary, step, at, end, earlier):
    """What the ask that reads the text one read brought, or one part of it, is shown."""
    text = step["returned"]["text"]
    whole = at == 0 and end == len(text)
    said = ["The papers:", *(f"- Paper {p['paper_id']}: {p['title']}" for p in summary["papers"])]
    if summary["caption"]:
        said.append(f"The caption of the table they are compared in: {summary['caption']}")
    if summary["purpose"]:
        said.append(f"What a table with this caption is for, as the parent of this search says: {_written(summary['purpose'])}")
    if summary["explore"]:
        said.append(f"What the parent wants explored: {_written(summary['explore'])}")
    names = [a["aspect"] for a in summary["aspects"]]
    said.append("The aspects held so far: " + ("; ".join(names) if names else "none yet"))
    if summary["known_for"]:
        said.append("The aspects the parent holds already: " + "; ".join(known["aspect"] for known in summary["known_for"].values()))
    said.append(f"The page: {step['asked']['url']}, titled \"{step['returned']['title']}\"")
    if earlier:
        said.append(f"An earlier reading of this text could not be had: {_refusal(earlier)}")
    said.append("The text it brought" + ("" if whole else f", characters {at} to {end} of the {len(text)}") + ":")
    said.append(text[at:end])
    paper = summary["papers"][0]["paper_id"] if summary["papers"] else "<the paper>"
    example = {"came_out": FOUND, "said": "<what it shows, in your words>", "aspects": [
        {"aspect": "<a short phrase>", "paper_id": paper, "outcome": FOUND,
         "quote": "<that paper's words, copied exactly from the text>", "has": "<what that paper has on it, in a few words>"},
        {"aspect": "<a short phrase>", "paper_id": paper, "outcome": NOTHING_THERE}]}
    said.append("An answer is one JSON object, for example " + json.dumps(example, ensure_ascii=False)
                + f', or {json.dumps({"came_out": COULD_NOT_LOOK, "said": "<what the failure says>"})}.')
    return "\n".join(said)


def _aspects_right(summary, entry_right):
    """The check of a reading's "aspects": each entry held to the description its form is made from (``ENTRY``), a
    number given for a piece read as its text; the entries as they are kept, each paper by its given id."""
    ids = [p["paper_id"] for p in summary["papers"]]

    def check(answer):
        kept = []
        for given in answer.get("aspects") or []:
            try:
                entry = entry_right({k: str(v) if isinstance(v, int) and not isinstance(v, bool) else v for k, v in given.items()} if isinstance(given, dict) else given)
            except Rejection as refused:
                raise Rejection("malformed_part", "aspects", (
                    f'each entry of "aspects" is {{"aspect": <a short phrase>, "paper_id": <the paper>, "outcome": "{FOUND}", "quote": <its words, copied>, '
                    f'"has": <what it has on it>}}, or, when the paper has nothing on it, {{"aspect": <a short phrase>, "paper_id": <the paper>, '
                    f'"outcome": "{NOTHING_THERE}"}}; this one is not ({refused.detail}): ') + json.dumps(given, ensure_ascii=False))
            kept.append({"aspect": entry["aspect"].strip(), "paper_id": paper_of(entry["paper_id"], ids), "outcome": entry["outcome"],
                         "quote": entry.get("quote", "").strip(), "has": entry.get("has", "").strip()})
        answer["aspects"] = kept
        return answer
    return check


def _found_whole(entry):
    """The rule of an entry that no kind of piece says: one whose outcome is found gives the paper's words and what
    the paper has on the aspect."""
    for piece in ("quote", "has") if entry["outcome"] == FOUND else ():
        if piece not in entry:
            raise Rejection("missing_part", piece, f'"{piece}" is text, and an entry whose "outcome" is "{FOUND}" gives it')
    return entry


def _reading_form(summary):
    """The form of a reading and its check, made together from one description (``READING``); each entry of
    "aspects" from one description of its own (``ENTRY``), which the form gives as that list's items and the check
    holds every entry to, with the one rule that description cannot say (``_found_whole``)."""
    entry_form, entry_right = form_and_check(ENTRY, then=_found_whole)
    form, admit = form_and_check(READING, then=_aspects_right(summary, entry_right))
    form["properties"]["aspects"]["items"] = entry_form
    return form, admit


def _cut(text, at, end):
    """Where a part too long for one ask is cut in two: the last line end before its middle, or its middle."""
    middle = at + (end - at) // 2
    line_end = text.rfind("\n", at + 1, middle + 1)
    return line_end + 1 if line_end > at else middle


async def _read(summary, step, tools, earlier):
    """The text one read brought, read by the model, whole, or, when the service refuses it at once, in parts, each
    halved until it is taken: the readings had, and the reading not in hand (the part it stopped at, what was said,
    and, under "after", every part it did not go on to), or None when every part was read."""
    form, admit = _reading_form(summary)
    brought = step["returned"]["text"]
    parts, readings = [(0, len(brought))], []
    while parts:
        at, end = parts.pop(0)
        try:
            answer = await tools["ask_model"](READS, READ_INSTRUCTIONS, _reading_text(summary, step, at, end, earlier), admit, form)
        except RequestRefused as refused:
            if end - at < 2:
                return readings, {"service": True, "why": str(refused), "firewall": isinstance(refused, RefusedByFirewall), "part": [at, end],
                                  "after": [list(part) for part in parts]}
            cut = _cut(brought, at, end)
            parts[:0] = [(at, cut), (cut, end)]
            continue
        except Rejection as rejection:
            # Not asked again here: the reading is shown not in hand, with what was given and why and the parts it
            # did not go on to, and a read step can read it again.
            return readings, {"service": False, "why": rejection.detail, "gave": rejection.rejected, "part": [at, end],
                              "after": [list(part) for part in parts]}
        readings.append({"came_out": answer["came_out"], "said": answer["said"], "aspects": answer.get("aspects", []),
                         "part": None if (at, end) == (0, len(brought)) else [at, end]})
    return readings, None


async def _made(summary, step, arguments, tools):
    """One step made: one call of its web function with the pieces the model gave as its arguments, all it returned
    kept, and the text of a page read at once. A call the function refuses before anything leaves the run (an address
    that is not a plain http or https one, a number below what it takes) raises ValueError; what that says is kept as
    the step's error."""
    try:
        returned = await tools[CALLS[step]](**arguments)
    except ValueError as refused:
        returned = {"error": f"the call was refused before anything was sent: {refused}"}
    made = {"step": step, "asked": arguments, "returned": returned, "readings": [], "not_read": None}
    if returned.get("text"):
        made["readings"], made["not_read"] = await _read(summary, made, tools, None)
    return made


async def _again(summary, step, tools):
    readings, not_read = await _read(summary, step, tools, step["not_read"])
    return {"number": step["number"], "readings": readings, "not_read": not_read}


def _choice_form(summary):
    """The form of a choice of step and its check, made together from one description; a search and a page each from
    a description of its own (``QUERY``, ``PAGE``), which the form gives as the items of their lists and the check
    holds every one to."""
    query_form, query_right = form_and_check(QUERY)
    page_form, page_right = form_and_check(PAGE)

    def check(answer):
        for piece, right in (("searches", query_right), ("pages", page_right)):
            if piece in answer:
                if not answer[piece]:
                    raise Rejection("malformed_part", piece, f'"{piece}" holds at least one')
                taken = []
                for given in answer[piece]:
                    try:
                        taken.append(right(given))
                    except Rejection as refused:
                        raise Rejection("malformed_part", piece, f'this one of "{piece}" cannot be made ({refused.detail}): {json.dumps(given, ensure_ascii=False)}')
                answer[piece] = taken
        if answer["choice"] == "read_again":
            texts = [step for step in summary["steps"] if step["returned"].get("text")]
            if not texts:
                raise Rejection("malformed_part", "choice", "read_again is a step once a read brought text; none has yet")
            numbers = [step["number"] for step in texts]
            if "steps" in answer:
                named = answer["steps"]
                if not named or not all(isinstance(n, int) and not isinstance(n, bool) and n in numbers for n in named):
                    raise Rejection("malformed_part", "steps", f'"steps" is a list of the numbers of reads that brought text: {", ".join(map(str, numbers))}')
                answer["steps"] = list(dict.fromkeys(named))
            else:
                answer["steps"] = [step["number"] for step in texts if step["not_read"]] or numbers
        return answer

    form, admit = form_and_check({"choices": {"search": {"requires": {"searches": "list"}}, "read": {"requires": {"pages": "list"}},
                                              "read_again": {"may": {"steps": "list"}}}}, then=check)
    for branch in form["anyOf"]:
        for piece, item in (("searches", query_form), ("pages", page_form), ("steps", {"type": "integer"})):
            if piece in branch["properties"]:
                branch["properties"][piece]["items"] = item
    return form, admit


async def go(summary, tools, children):
    started = await tools["now"]()
    part, more, text = in_turn(summary, shown(summary))
    if summary["rejected"]:
        text += f"\nYour last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}"
    if summary["last_service_refusal"]:
        text += f"\nThe model service refused the last ask ({summary['last_service_refusal']['what']}, {summary['last_service_refusal']['part']} characters of the view): {summary['last_service_refusal']['why']}"
    if more:
        role = "reads a part of its view"
        form, admit = form_and_check({"requires": {"notes": "text"}})
    else:
        role = "chooses the next step"
        form, admit = _choice_form(summary)
    try:
        answer = await tools["ask_model"](role, INSTRUCTIONS, text, admit, form)
    except RequestRefused as refused:
        # Refused by the service, or by a firewall in front of it for what the text holds: what it said goes up whole.
        said = {"what": role, "part": len(part), "why": str(refused), "firewall": isinstance(refused, RefusedByFirewall)}
        if len(part) < 2:
            # No smaller part can be shown: a go the run spent, so a run whose every ask is refused ends by its own
            # stop rule, its report saying what the service said.
            return {"started": started, "ended": await tools["now"](), "service_refused": said}
        # From here this view is shown in parts under half of this one, read in turn: a part too long, or one holding
        # what a firewall refuses, is split until it is taken. The view after the next choice is shown whole again.
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "part_refused": len(part), "service_refused": said}
    except Rejection as rejection:
        # A refused answer is a go the run spent: it counts, so a run whose every answer is refused still ends by its
        # own stop rule.
        return {"started": started, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    if more:
        # A part read on the way to a choice: no choice is made, so it is no observation of what choices bring.
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "read_part": {"to": summary["reading"]["at"] + len(part), "notes": answer["notes"]}}
    made = {"choice": answer["choice"]}
    if answer["choice"] in CALLS:
        made["made"] = list(await asyncio.gather(*[_made(summary, answer["choice"], arguments, tools) for arguments in answer["searches" if answer["choice"] == "search" else "pages"]]))
    else:
        made["read"] = list(await asyncio.gather(*[_again(summary, summary["steps"][number - 1], tools) for number in answer["steps"]]))
    return {"started": started, **made, "ended": await tools["now"]()}
