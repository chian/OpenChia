import asyncio
import json
import shlex

from .support.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check
from .support.outcome_words import COULD_NOT_LOOK, FOUND, NOTHING_THERE

from .credit import established
from .messages.internal_summary import paper_of

INSTRUCTIONS = (
    "You find the aspects on which some papers can be set side by side, from the papers' own full text. What to look "
    "for follows from what the table is for, as your parent says it (or, where it does not say, as the caption and "
    "the task statement show it), and from what your parent wants explored, when it says: what the papers themselves "
    "say on what a reader of that table would compare. An aspect is "
    "named by a short phrase; for each paper it comes up in, it holds that paper's own words on it and what that "
    "paper has on it, in a few words. Each go you choose one step. list: `asta-tool list` prints the tool "
    "snippet_search and its arguments. search: searches of the papers' full text, each one call of the tool "
    "snippet_search, made as `asta-tool snippet_search '<its arguments as one JSON object>'`; give every search to "
    "make now, each by its arguments. read: what commands printed is read again: those you name by their numbers "
    "under \"commands\", or, when you name none, those whose reading is not in hand, or, when every reading is in "
    "hand, all of them. What each command prints is read at once, whole, by an ask of its own, which says how it "
    "came out, what it shows, and the aspects it shows with each paper's words copied from what it printed of that "
    "paper; every command made is shown with how it came out and what its reading said, and the aspects so far with "
    "each paper's words. A paper's words count where code finds them in the passages a search printed of that paper "
    "(the part of its output that says it is of that paper), while no search made by then has printed them of "
    "another paper; where code cannot tell the papers' passages apart in a search's output, that output counts for a "
    "paper only when it names that paper alone. Words once found for a paper stay found, whatever a later search "
    "prints. What counts is how far the aspects are established: an aspect counts by the "
    "papers it holds counted words from, its first paper the most and each further paper less, and each further "
    "aspect adds less than the one before. A paper your parent already holds found words from, on an aspect it "
    "passed as held already, adds nothing when found again; a paper new to that aspect still counts. An entry that "
    "says its paper has nothing on an aspect is a finding of nothing_there for that paper: it is kept and reported as "
    "that, and adds nothing. A search that comes to nothing, or fails, adds nothing; one that ends well and prints "
    "the tool's own error (a JSON object that says \"error\" or \"exception\") is read by code as could_not_look "
    "whatever its reading says, and all it printed is shown, since what it says steers the next search. Nothing is "
    'ever taken back. An answer is one JSON object: {"choice": "list"}, or {"choice": "search", "searches": [{<the '
    'arguments of one call>}, ...]}, or {"choice": "read"}, or {"choice": "read", "commands": [<the number of a '
    "command>, ...]}."
)

READ_INSTRUCTIONS = (
    "You read what one command printed, whole or one part of it: a listing of the tools that search some papers' "
    "full text, or one search of that text. Say how it came out, in one word under \"came_out\": found when it "
    "printed what it was run for (passages of a paper, or the tools and their arguments), nothing_there when it "
    "printed nothing for what was searched for, could_not_look when the command failed, an error it printed while "
    "ending well included. Say under \"said\" what it shows: of a search, what the papers themselves say, in what it "
    "printed, on what a reader of the table would compare, which follows from what the table is for and from what "
    "the parent wants explored, as far as each is shown; of a listing, how a search "
    "is made and how papers are named in it; of a failure, what the failure says and what to do differently. Under "
    '"aspects", give the aspects it shows, each once for each paper it shows it in: "aspect", a short phrase naming '
    "what the papers can be set side by side on, the name of an aspect already held, by this run or by the parent, "
    'when it is the same; "paper_id", the paper; and "outcome", how looking for the aspect in what was printed of '
    f'that paper came out. "outcome" is {FOUND} when that paper has something on the aspect: such an entry also gives '
    '"quote", that paper\'s words on it, copied exactly from what this command printed of that paper, and "has", what '
    f'that paper has on it, in a few words, and cannot be used without both. "outcome" is {NOTHING_THERE} when what '
    'was printed of that paper shows it has nothing on the aspect: that is a finding of its own, and "quote" and '
    '"has" may then be left out.'
)

# One entry of "aspects" is one plain object, its outcome a piece like the others, one of the two words: asked live,
# the model service took the form that made found and nothing_there the branches of a choice inside each entry, and
# the model wrote the key of that choice wrong ("outcomedesh"), so the reading could not be used. What only a found
# entry needs is held by the entry's own further check (``_found_whole``) and said in the ask's words.
ENTRY = {"requires": {"aspect": "text", "paper_id": "text", "outcome": [FOUND, NOTHING_THERE]}, "may": {"quote": "text", "has": "text"}}
READING = {"requires": {"came_out": [FOUND, NOTHING_THERE, COULD_NOT_LOOK], "said": "text"}, "may": {"aspects": "list"}}

IN_TURN = (
    "The model service refused the view shown at once, so it is shown in parts, in turn, one part each go, none left out. "
    'While more of it follows, read the part shown and give only {"notes": "<what in this part bears on your next '
    'choice, in your words>"}; your notes on the parts before are shown with each part. With its last part you '
    "choose, as above."
)

READS = "reads what a command printed"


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
                lines.append(f"    words, from command {e['command']}: {json.dumps(e['quote'], ensure_ascii=False)}\n"
                             f"    found in what a search printed of this paper and of no other: {'yes' if e['words_found'] else 'no'}")
            if e["outcome"] == NOTHING_THERE:
                lines.append(f"    a finding of {NOTHING_THERE} for this paper, from command {e['command']}: kept and reported, and it adds nothing")
            elif e["known"]:
                lines.append("    your parent holds found words of this paper on this aspect already: found again, it adds nothing")
    return lines


def _command_lines(command):
    """One command as the choosing view shows it: how it came out and what its reading said; what it printed, whole,
    when it is the listing, failed, or is not read; and every reading of it that could not be had, with the parts
    the reading not in hand now did not go on to."""
    word = command["came_out"]
    ended_well = command["exit_code"] in (0, None)
    lines = [f"- Command {command['number']}: {command['command']} (exit code {command['exit_code']}): " + (word or "its reading is not in hand")
             + (", read by code from the tool's own error, which it printed while ending well" if ended_well and command["tool_error"] is not None else "")]
    if command["arguments"] is None or word in (None, COULD_NOT_LOOK) or not ended_well:
        lines.append(f"  It printed:\n{command['output']}")
    lines += [f"  Its reading" + (f" of characters {r['part'][0]} to {r['part'][1]}" if r["part"] else "") + f" said ({r['came_out']}): {r['said']}"
              for r in command["readings"]]
    not_read = command["not_read"]
    lines += [f"  An earlier reading of it could not be had: {_refusal(refusal)}"
              for refusal in (command["readings_refused"][:-1] if not_read else command["readings_refused"])]
    if not_read:
        lines.append(f"  A reading of it could not be had: {_refusal(not_read)}")
        lines += [f"  Not read, since that reading stopped there: characters {at} to {end} of what it printed" for at, end in not_read["after"]]
    return lines


def _refusal(not_read):
    if not_read["service"]:
        said = ("refused by a firewall in front of the model service: " if not_read.get("firewall") else "the model service refused the ask: ") + not_read["why"]
    else:
        said = f"the answer could not be used: {not_read['why']}. It was: {not_read['gave']}"
    return f"{said} (characters {not_read['part'][0]} to {not_read['part'][1]} of what it printed)"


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
    if summary["listing"] is None:
        said.append("The tools have not been listed yet.")
    said.append("The commands made, each with how it came out and what its reading said:" if summary["commands"] else "No command was made yet.")
    for command in summary["commands"]:
        said += _command_lines(command)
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


def _reading_text(summary, command, at, end, earlier):
    """What the ask that reads one command's output, or one part of it, is shown."""
    output = command["output"]
    whole = at == 0 and end == len(output)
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
    said += [f"The command: {command['command']}", f"Its exit code: {command['exit_code']}"]
    if earlier:
        said.append(f"An earlier reading of what it printed could not be had: {_refusal(earlier)}")
    said.append("What it printed" + ("" if whole else f", characters {at} to {end} of the {len(output)}") + ":")
    said.append(output[at:end] if end > at else "(it printed nothing)")
    paper = summary["papers"][0]["paper_id"] if summary["papers"] else "<the paper>"
    example = {"came_out": FOUND, "said": "<what it shows, in your words>", "aspects": [
        {"aspect": "<a short phrase>", "paper_id": paper, "outcome": FOUND,
         "quote": "<that paper's words, copied exactly from what was printed of it>", "has": "<what that paper has on it, in a few words>"},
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


def _cut(output, at, end):
    """Where a part too long for one ask is cut in two: the last line end before its middle, or its middle."""
    middle = at + (end - at) // 2
    line_end = output.rfind("\n", at + 1, middle + 1)
    return line_end + 1 if line_end > at else middle


async def _read(summary, command, tools, earlier):
    """What ``command`` printed read by the model, whole, or, when the service refuses it at once, in parts, each
    halved until it is taken: the readings had, and the reading not in hand (the part it stopped at, what was said,
    and, under "after", every part it did not go on to), or None when every part was read."""
    form, admit = _reading_form(summary)
    output, parts, readings = command["output"], [(0, len(command["output"]))], []
    while parts:
        at, end = parts.pop(0)
        try:
            answer = await tools["ask_model"](READS, READ_INSTRUCTIONS, _reading_text(summary, command, at, end, earlier), admit, form)
        except RequestRefused as refused:
            if end - at < 2:
                return readings, {"service": True, "why": str(refused), "firewall": isinstance(refused, RefusedByFirewall), "part": [at, end],
                                  "after": [list(part) for part in parts]}
            cut = _cut(output, at, end)
            parts[:0] = [(at, cut), (cut, end)]
            continue
        except Rejection as rejection:
            # Not asked again here: the reading is shown not in hand, with what was given and why and the parts it
            # did not go on to, and a read step can read it again.
            return readings, {"service": False, "why": rejection.detail, "gave": rejection.rejected, "part": [at, end],
                              "after": [list(part) for part in parts]}
        readings.append({"came_out": answer["came_out"], "said": answer["said"], "aspects": answer.get("aspects", []),
                         "part": None if (at, end) == (0, len(output)) else [at, end]})
    return readings, None


async def _made(summary, command, arguments, tools):
    """One command run as the benchmark gives it, what it printed kept whole, and read at once."""
    ran = await tools["run_command"](command)
    made = {"command": command, "arguments": arguments, "exit_code": ran["exit_code"], "output": ran["output"]}
    made["readings"], made["not_read"] = await _read(summary, made, tools, None)
    return made


async def _again(summary, command, tools):
    readings, not_read = await _read(summary, command, tools, command["not_read"])
    return {"number": command["number"], "readings": readings, "not_read": not_read}


def _step_right(summary):
    def check(answer):
        if answer["choice"] == "search":
            if not answer["searches"] or not all(isinstance(arguments, dict) and arguments for arguments in answer["searches"]):
                raise Rejection("malformed_part", "searches", '"searches" is a list of the arguments of each call, at least one, each one JSON object')
        if answer["choice"] == "read":
            commands = summary["commands"]
            if not commands:
                raise Rejection("malformed_part", "choice", "read is a step once a command was made; none was made yet")
            if "commands" in answer:
                named = answer["commands"]
                if not named or not all(isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= len(commands) for n in named):
                    raise Rejection("malformed_part", "commands", f'"commands" is a list of the numbers of commands made, from 1 to {len(commands)}')
                answer["commands"] = list(dict.fromkeys(named))
            else:
                answer["commands"] = [c["number"] for c in commands if c["not_read"]] or [c["number"] for c in commands]
        return answer
    return check


def _search_command(arguments):
    return "asta-tool snippet_search " + shlex.quote(json.dumps(arguments, ensure_ascii=False))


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
        form, admit = form_and_check({"choices": {"list": {}, "search": {"requires": {"searches": "list"}}, "read": {"may": {"commands": "list"}}}}, then=_step_right(summary))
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
    if answer["choice"] == "list":
        made["made"] = [await _made(summary, "asta-tool list", None, tools)]
    elif answer["choice"] == "search":
        made["made"] = list(await asyncio.gather(*[_made(summary, _search_command(arguments), arguments, tools) for arguments in answer["searches"]]))
    else:
        made["read"] = list(await asyncio.gather(*[_again(summary, summary["commands"][number - 1], tools) for number in answer["commands"]]))
    return {"started": started, **made, "ended": await tools["now"]()}
