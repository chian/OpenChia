import json

from function_library.model_asking.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check
from function_library.model_asking.windows import halves, window_at

from .credit import bearing, covered, credit
from .messages.final_to_parent import report_of

INSTRUCTIONS = (
    "You answer a research question with two Episodes, with a report every sentence of which that "
    "says something cites words quoted from a paper. think works out the points the answer should make, writes the "
    "report from the findings so far, and names goals: evidence still needed for a point; it can also ask again, in "
    "other words, a goal that came out nothing_there or could_not_look. find takes one goal, searches "
    "the literature, and comes back with findings (what a paper shows, the words of the paper that show it, and how "
    "much of what the goal needs those words show, from 0 to 1, as find's model judged), "
    "nothing_there, or could_not_look with what its failed searches said. Each go choose one: think; or find, with "
    "the goals to look for, which run at once. Whenever the report as written changes, the next go hands it in by "
    "code: it writes the report into the answer file and a stand-in judge reads it, as a judge of this task would, and "
    "its score, how certain it is and what it found missing are shown. What that file holds when the run ends is the "
    "answer, and only the best report handed in counts (a report that earns less credit than the best is judged, then "
    "the best is written back to the file). Shown are the points with whether each has a "
    "finding and is written, the goals with how finding them came out, and what was done. Choose what "
    'adds most to the answer. An answer is one JSON object: {"choice": "think"} or {"choice": "find", "goals": ["G1", '
    '"G3"]}. When what you are shown is one part of a longer view, read_on is a choice too: '
    'it has the next part shown, with "notes", what in this part your choice needs, carried to the parts after it.'
)

_STEPS = {"think": {}, "find": {"requires": {"goals": "list"}}}


def _admit_for(summary):
    known_goals = {g["id"] for g in summary["goals"]}

    def admit(answer):
        if answer["choice"] == "find":
            goals = answer["goals"]
            unknown = [str(g) for g in goals if not isinstance(g, str) or g not in known_goals]
            if unknown or not goals:
                raise Rejection("malformed_part", "goals", "goals are ids of goals shown; not shown: " + ", ".join(unknown or ["no goal was given"]) + "; the goals are: " + ", ".join(sorted(known_goals) or ["none; choose think"]))
            twice = sorted({g for g in goals if goals.count(g) > 1})
            if twice:
                raise Rejection("malformed_part", "goals", "name each goal once; named more than once: " + ", ".join(twice))
        return answer
    return admit


def _written(value):
    """A piece shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def _body(summary):
    """All the model reads to choose but what was said of its last go."""
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}",
            f"The task statement, whole:\n{summary['statement']}", f"The research question: {summary['question']}",
            f"The answer file: {summary['answer_file']}" if summary["answer_file"] else
            "The answer file: the statement names no file in the working folder to hand the answer in as, so no report can be written to one."]
    said += [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    marks = covered(summary, summary["sections"])
    if summary["points"]:
        said.append("The points the answer should make:")
    elif any(line.startswith("think:") for line in summary["history"]):
        said.append("No points yet: think has run and no run of it gave any; what came of each is under what was done.")
    else:
        said.append("No points yet: think has not run.")
    for p in summary["points"]:
        own = [f for f in summary["findings"] if f["point"] == p["id"]]
        most = max((bearing(f) for f in own), default=None)
        found = f"{len(own)} findings" + (f", the most one shows of it {most:g}" if own else "")
        said.append(f"- {p['id']}: {p['point']} ({found}; " + ("written citing one that shows some of it" if marks[p["id"]][1] else "not written") + ")")
    if summary["handed"] is None:
        said.append("The answer file holds no report: writing the report into it failed (what it said is under what was done); the next report written is handed in, by code." if summary["tried"] else
                    "The answer file holds no report yet: once think has written sections, the next go hands the report in, by code.")
    elif summary["holds"] is None:
        said.append("The answer file holds the best report handed in.")
    else:
        said.append("The answer file holds a report that earns less than the best handed in, "
                    "since writing the best back failed (what it said is under what was done).")
    used = {fid for s in summary["sections"] for fid in s["cites"]}
    unused = [f["id"] for f in summary["findings"] if f["id"] not in used]
    said.append(f"Findings the report does not use yet: {', '.join(unused) if unused else 'none'}")
    if summary["handed"] is not None:
        judged = summary["judged"] or {}
        if "value" in judged:
            ranged = f" (expected to lie between {judged['lower']} and {judged['upper']} at level {judged['level']})" if judged.get("lower") is not None else ""
            said.append(f"The stand-in judge's score of the best report handed in: {judged['value']}{ranged}")
            versions = len(judged.get("measured", {}).get("versions", [])) or None
            said += [f"- it found missing: {q['question']} (so said " + (f"{q['versions']} of {versions} versions" if versions else f"{q['versions']} versions") + ")" for q in judged.get("answered_no", [])]
            said += [f"- what its score lacks: {m}" for m in judged.get("missing", [])]
            said += [f"- what its score assumes: {a}" for a in judged.get("assumptions", [])]
        else:
            said.append(f"The best report handed in could not be judged: {judged.get('failed')}; the next report written is handed in and judged.")
    said.append("Goals:" if summary["goals"] else "No goals yet.")
    said += [f"- {g['id']} (for {g['point']}): {g['need']}: {g['outcome']}" for g in summary["goals"]]
    said.append("What was done:" if summary["history"] else "Nothing was done yet.")
    said += [f"- {line}" for line in summary["history"]]
    return "\n".join(said)


def view(summary):
    """The text the model is shown, and the window of the view it holds (the whole view until the model service
    refuses it whole)."""
    window = window_at(_body(summary), summary["depth"], summary["at"])
    said = []
    if window["of"] > 1:
        said.append(f"What you are shown is longer than the model service takes at once, so it is shown in {window['of']} "
                    f"parts, in turn; this is part {window['number']}.")
        said += ["What you noted from the parts before:"] + [f"- {n}" for n in summary["notes"]] if summary["notes"] else []
    said.append(window["text"])
    if summary["rejected"]:
        said.append(f"Your last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}")
    if summary["request_refused"]:
        said.append(f"Your last go was not made: {summary['request_refused']}")
    if summary["cut"]:
        said.append(f"The model service refused your last request whole: {summary['cut']}. What you are shown is now shown in parts, in turn.")
    return "\n".join(said), window


def shown(summary):
    return view(summary)[0]


async def _hand_in(summary, tools):
    """The report as it stands written into the answer file, and the stand-in judge's reading of it; or why not."""
    path, report = summary["answer_file"], report_of(summary, summary["sections"])
    text = json.dumps(report, ensure_ascii=False)
    if path is None:
        return {"path": path, "failed": True, "error": "the statement names no file in the working folder to hand the answer in as", "text": text}
    wrote = await tools["write_file"](path, text)
    if wrote["error"] is not None:
        return {"path": path, "failed": True, "error": wrote["error"], "text": text}
    hand = {"path": path, "sections": summary["sections"], "report": report, "text": text, "error": None}
    # Who judges is inferred from the whole statement, which the judge is given whole; no one sentence of it is
    # quoted as where the reading comes from.
    judge = {"who": "whoever scores the answer to this task statement, against what the statement asks of it",
             "file": path, "said": "inferred"}
    reading = await tools["judge_file"](summary["statement"], judge, text, summary["versions"], None, tools["ask_model"])
    # The judge's sheet is kept whole: its score with the range it is expected to lie in, what it lacks and
    # assumes, and every question answered no with how many versions asked it.
    judged = {**reading.get("sheet", {}), **({"failed": reading["failed"]} if "failed" in reading else {})}
    if "versions" in reading:
        hand["versions"] = reading["versions"]
    if summary["handed_text"] is not None and text != summary["handed_text"] and credit(dict(summary, handed_in=summary["sections"], judged=judged)) < credit(summary):
        # Progress is the best handed in: a report that earns less leaves the best as the answer, written back.
        back = await tools["write_file"](path, summary["handed_text"])
        return {**hand, "judged": judged, "set_back": back["error"] or ""}
    return {**hand, "judged": judged}


async def go(summary, tools, children):
    started = await tools["now"]()
    if summary["report_text"] is not None and summary["report_text"] not in summary["tried"]:
        # The report as it stands is one never handed in: this go hands it in and has it judged, by code, before
        # anything is chosen, so credit follows each report written and no gain waits on a choice of the model.
        return {"started": started, "ended": await tools["now"](), "handed_in": await _hand_in(summary, tools)}
    text, window = view(summary)
    steps = dict(_STEPS, **({"read_on": {"may": {"notes": "text"}}} if window["number"] < window["of"] else {}))
    form, admit = form_and_check({"choices": steps}, then=_admit_for(summary))
    try:
        answer = await tools["ask_model"]("chooses think or find", INSTRUCTIONS, text, admit, form)
    except RefusedByFirewall as refused:
        # Refused for what the text holds: the same text is refused however often it is sent, so it is not cut.
        return {"started": started, "ended": await tools["now"](), "request_refused": f"the model service refused the request: {refused}"}
    except RequestRefused as refused:
        if halves(window["text"]) is None:
            return {"started": started, "ended": await tools["now"](), "request_refused": f"the model service refused the request, though the view was shown in parts down to one character: {refused}"}
        # Too long to be shown at once: the part shown is cut in two, read in turn. Nothing was chosen on this go.
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "cut": str(refused)}
    except Rejection as rejection:
        # A refused answer is a go the run spent: it counts, so a run whose every answer is refused still ends by its
        # own stop rule.
        return {"started": started, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    if answer["choice"] == "read_on":
        return {"started": started, "ended": await tools["now"](), "nothing_done": True,
                "read_on": {"at": window["end"], "notes": answer.get("notes", "")}}
    if answer["choice"] == "think":
        commission = [{"child": "think", "request": {}}]
    else:
        commission = [{"child": "find", "request": {"goal": g}} for g in answer["goals"]]
    return {"started": started, "ended": await tools["now"](), "commission": commission}
