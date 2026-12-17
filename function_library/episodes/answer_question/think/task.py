import json

from function_library.model_asking.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check
from function_library.model_asking.windows import halves, window_at

from .credit import bearing, cited, unaccounted

OUTLINE_INSTRUCTIONS = (
    "You outline what an expert answer to a research question covers, from the question and what you are told of the "
    "task, without the evidence found for it. Give three different outlines, as three "
    "different experts in the field would each write it from what they know: each a list of the points it makes, "
    'each point one sentence. An answer is one JSON object: {"outlines": [["...", "..."], ["..."], ["..."]]}.'
)

INSTRUCTIONS = (
    "You think through a research question for a report every sentence of which that says something cites words "
    "quoted from a paper. You are given the question, three outlines of what an expert answer covers, made without "
    "the evidence, the points as last given, the findings so far (each what a paper shows, the words of the paper "
    "that show it, the paper, and how much of its point those words show, from 0 to 1, as the model that found it "
    "judged), the report as last written, and the goals already asked with how finding them came out. Give four "
    'things. "points": every distinct point across the three outlines, the same point said differently given once, '
    "keeping the ids of points already given where they still stand and giving each other point a new id. "
    '"dropped": each point already given that the answer no longer makes, as {"id", "why"}. '
    '"sections": the report as the findings support it, one section for each point that has findings that show '
    "some of it: a title and text. Every sentence that says something ends with the citation of the finding it "
    "rests on, as [F#], and says no more than that finding's quoted words show; a sentence that joins two findings "
    "cites both; nothing is generalized beyond what a finding shows; sentences that only lead from one point to the "
    "next say nothing of their own. Cite only findings given. "
    '"goals": the evidence still needed, each for one point, said as what a paper would have to show; not a goal '
    "already asked unless it came out nothing_there or could_not_look and you now ask it differently. "
    'An answer is one JSON object: {"points": [{"id": "P1", "point": "..."}], "dropped": [{"id": '
    '"P4", "why": "..."}], "sections": [{"point": "P1", "title": "...", "text": "... [F2]."}], "goals": [{"point": '
    '"P1", "need": "..."}]}. When what you are shown is one part of a longer view, the answer also gives "choice": '
    '"answer" for such an answer, or "read_on" with "notes", what in this part your answer needs, to have the next '
    "part shown with those notes."
)

OUTLINE_FORM, _admit_outline = form_and_check({"requires": {"outlines": "list"}})
_ANSWER = {"requires": {"points": "list", "sections": "list", "goals": "list"}, "may": {"dropped": "list"}}


def _admit_outlines(value):
    outlines = _admit_outline(value)["outlines"]
    if not (len(outlines) == 3 and all(isinstance(o, list) and o and all(isinstance(p, str) and p.strip() for p in o) for o in outlines)):
        raise Rejection("malformed_part", "outlines", '"outlines" is three lists of points, each point a sentence, three different experts\' outlines')
    return {"outlines": outlines}


def _is_id(value):
    """An id an answer can give a point by: text or a whole number, not empty; it is kept as text, as the parent
    keeps it."""
    return isinstance(value, (str, int)) and not isinstance(value, bool) and bool(str(value).strip())


def _id(value):
    return str(value).strip()


def _admit_for(summary):
    known = {f["id"] for f in summary["findings"]}
    standing = set(summary["standing"])

    def check(answer):
        if answer.get("choice") == "read_on":
            return answer
        points = answer["points"]
        if not points:
            raise Rejection("missing_part", "points", 'give at least one point, {"id": "P1", "point": "..."}')
        if not all(isinstance(p, dict) and _is_id(p.get("id")) and str(p.get("point", "")).strip() for p in points):
            raise Rejection("malformed_part", "points", 'each point is {"id": "P1", "point": "..."}')
        ids = [_id(p["id"]) for p in points]
        twice = sorted({i for i in ids if ids.count(i) > 1})
        if twice:
            raise Rejection("malformed_part", "points", f"give each point its own id; given more than once: {', '.join(twice)}")
        said = [" ".join(str(p["point"]).lower().split()) for p in points]
        same = sorted({i for i, s in zip(ids, said) if said.count(s) > 1})
        if same:
            raise Rejection("malformed_part", "points", f"give each point once; the same point is given as: {', '.join(same)}")
        dropped = answer.get("dropped", [])
        if not all(isinstance(d, dict) and _is_id(d.get("id")) and isinstance(d.get("why"), str) and d["why"].strip() for d in dropped):
            raise Rejection("malformed_part", "dropped", 'each point dropped is {"id": the id of a point already given, "why": "..."}')
        wrong = sorted({_id(d["id"]) for d in dropped} - (standing - set(ids)))
        if wrong:
            raise Rejection("malformed_part", "dropped", f"drop only points already given that the answer does not make; not such a point: {', '.join(wrong)}")
        sections = answer["sections"]
        if not all(isinstance(s, dict) and _is_id(s.get("point")) and _id(s["point"]) in ids and str(s.get("title", "")).strip() and isinstance(s.get("text"), str) and s["text"].strip() for s in sections):
            raise Rejection("malformed_part", "sections", 'each section is {"point": the id of a point given, "title": "...", "text": "..."}, with a title and a text')
        bad = sorted({c for s in sections for c in cited(s["text"])} - known)
        if bad:
            raise Rejection("malformed_part", "sections", f"cite only findings given; not given: {', '.join(bad)}")
        goals = answer["goals"]
        if not all(isinstance(g, dict) and _is_id(g.get("point")) and _id(g["point"]) in ids and isinstance(g.get("need"), str) and g["need"].strip() for g in goals):
            raise Rejection("malformed_part", "goals", 'each goal is {"point": the id of a point given, "need": "..."}')
        return {"points":[{"id": _id(p["id"]), "point": p["point"]} for p in points],
                "dropped": [{"id": _id(d["id"]), "why": d["why"].strip()} for d in dropped],
                "sections": [{"point": _id(s["point"]), "title": str(s["title"]).strip(), "text": s["text"]} for s in sections],
                "goals": [{"point": _id(g["point"]), "need": g["need"]} for g in goals]}
    return check


def _written(value):
    """A piece the parent passed, as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def _body(summary):
    """All the model reads to answer but the question and what was said of its last go."""
    said = [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    said.append("Three outlines of what an expert answer covers, made without the evidence:")
    said += [f"{n}: " + " | ".join(outline) for n, outline in enumerate(summary["outlines"] or [], start=1)]
    said.append("The points as last given (keep their ids where they still stand):" if summary["points"] else "No points given yet.")
    said += [f"- {p['id']}: {p['point']}" for p in summary["points"]]
    said.append("Findings so far:" if summary["findings"] else "No findings yet.")
    said += [f"- [{f['id']}] for {f['point']}, showing {bearing(f):g} of it: {f['shows']} — \"{f['quote']}\" ({f.get('title', '')}, {f['url']})" for f in summary["findings"]]
    said.append("The report as last written:" if summary["sections"] else "No report written yet.")
    said += [f"- {s['point']} {s['title']}: {s['text']}" for s in summary["sections"]]
    said.append("Goals asked so far:" if summary["goals"] else "No goals asked yet.")
    said += [f"- {g['id']} (for {g['point']}): {g['need']}: {g['outcome']}" for g in summary["goals"]]
    if summary["answer"]:
        left = unaccounted(summary)
        if summary["last_worse"]:
            said.append("Your last answer left more points unaccounted for than the one below, which is kept in its place.")
        said.append("Your best answer so far: " + _written(summary["answer"]))
        said.append("Its points not accounted for (one with findings that show some of it not written citing one; one "
                    "with none with no goal for it that is new or not looked for yet; one given before that it neither "
                    "keeps nor drops saying why): " + (", ".join(left) if left else "none"))
    return "\n".join(said)


def view(summary):
    """The text the model is shown, and the window of the view it holds (the whole view until the model service
    refuses it whole)."""
    window = window_at(_body(summary), summary["depth"], summary["at"])
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}",
            f"The research question: {summary['question']}"]
    if window["of"] > 1:
        said.append(f"What you are given is longer than the model service takes at once, so it is shown in {window['of']} "
                    f"parts, in turn; this is part {window['number']}.")
        said += ["What you noted from the parts before:"] + [f"- {n}" for n in summary["notes"]] if summary["notes"] else []
    said.append(window["text"])
    if summary["rejected"]:
        said.append(f"Your last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}")
    if summary["request_refused"]:
        said.append(f"Your last go was not made: {summary['request_refused']}")
    if summary["cut"]:
        said.append(f"The model service refused your last request whole: {summary['cut']}. What you are given is now shown in parts, in turn.")
    return "\n".join(said), window


def shown(summary):
    return view(summary)[0]


async def go(summary, tools, children):
    started = await tools["now"]()
    outcome = {"started": started}
    if summary["outlines"] is None:
        # Three outlines, made blind to the evidence: shown only the question.
        # What the parent passed beside the evidence (the task statement, what the stand-in judge found missing) steers
        # what an expert answer covers, and is shown.
        asked = "\n".join([f"What it is for: {summary['for']}", f"The research question: {summary['question']}",
                           *(f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items())])
        try:
            outcome.update(await tools["ask_model"]("outlines the answer without the evidence", OUTLINE_INSTRUCTIONS,
                                                    asked, _admit_outlines, OUTLINE_FORM))
        except RequestRefused as refused:
            return {**outcome, "ended": await tools["now"](), "request_refused": f"the model service refused the request for outlines: {refused}"}
        except Rejection as rejection:
            return {**outcome, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
        summary = {**summary, "outlines": outcome["outlines"]}
    text, window = view(summary)
    more = window["number"] < window["of"]
    description = {"choices": {"answer": _ANSWER, "read_on": {"may": {"notes": "text"}}}} if more else _ANSWER
    form, admit = form_and_check(description, then=_admit_for(summary))
    try:
        answer = await tools["ask_model"]("thinks through the question", INSTRUCTIONS, text, admit, form)
    except RefusedByFirewall as refused:
        # Refused for what the text holds: the same text is refused however often it is sent, so it is not cut.
        return {**outcome, "ended": await tools["now"](), "request_refused": f"the model service refused the request: {refused}"}
    except RequestRefused as refused:
        if halves(window["text"]) is None:
            return {**outcome, "ended": await tools["now"](), "request_refused": f"the model service refused the request, though what it was given was shown in parts down to one character: {refused}"}
        # Too long to be shown at once: the part shown is cut in two, read in turn. Nothing was answered on this go.
        return {**outcome, "ended": await tools["now"](), **({} if "outlines" in outcome else {"nothing_done": True}), "cut": str(refused)}
    except Rejection as rejection:
        # A refused answer is a go the run spent: it counts, so a run whose every answer is refused still ends by its
        # own stop rule.
        return {**outcome, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    if answer.get("choice") == "read_on":
        return {**outcome, "ended": await tools["now"](), **({} if "outlines" in outcome else {"nothing_done": True}),
                "read_on": {"at": window["end"], "notes": answer.get("notes", "")}}
    answer.pop("choice", None)
    return {**outcome, "ended": await tools["now"](), "answer": answer}
