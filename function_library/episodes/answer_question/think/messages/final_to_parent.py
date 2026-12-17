from ..credit import bearing, cited, unaccounted
from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

OFFERS = {
    "points": 'the points the answer should make, [{"id", "point"}]',
    "sections": 'the report from the findings, [{"point", "title", "text"}], citing findings as [F#]; or nothing_there',
    "goals": 'evidence still needed, [{"point", "need"}]; or nothing_there',
}


def _left(summary):
    """Each point the best answer leaves unaccounted for, and each it drops, as what is still to do and why."""
    answer, texts = summary["answer"], summary["texts"]
    shown_by = {str(f["point"]) for f in summary["findings"] if bearing(f) > 0}
    cited_for = {s["point"] for s in answer["sections"] if cited(s["text"])}
    left = []
    for pid in unaccounted(summary):
        if pid not in {p["id"] for p in answer["points"]}:
            why = "it was given before, and the answer neither makes it nor drops it saying why"
        elif pid in shown_by:
            why = ("its section cites no finding that shows some of it" if pid in cited_for else
                   "findings show some of it, and no section of the answer is written citing one")
        else:
            why = "no finding shows any of it, and no goal of the answer that is new or not looked for yet asks evidence for it"
        left.append({"what": f"point {pid}: {texts.get(pid, '')}", "why": f"{NOT_LOOKED}: {why}"})
    left += [{"what": f"point {d['id']}: {texts.get(d['id'], '')}", "why": f"{NOT_LOOKED}: the answer dropped it: {d['why']}"}
             for d in answer["dropped"]]
    return left


def final_to_parent(summary, asked):
    # Every refused answer and refused request goes up with what its refusal said, and so does every point the answer
    # leaves unaccounted for or drops; a piece thought through that holds nothing is nothing_there.
    needs = [{"what": "an answer of the model thinking the question through", "why": r["why"]} for r in summary["refused"]]
    needs += [{"what": "what thinking is given, shown to the model whole", "why": f"refused, so it was shown in parts, in turn: {why}"}
              for why in summary["cuts"]]
    if not summary["answer"]:
        if summary["refused"]:
            word = f"{COULD_NOT_LOOK}: every answer the model gave was refused, the last because: {summary['refused'][-1]['why']}"
        else:
            word = f"{NOT_LOOKED}: the run ended before an answer was given"
        return {"found": {}, "not_settled": {p: word for p in asked}, "needs": needs}
    return {"found": {p: summary["answer"][p] or NOTHING_THERE for p in asked}, "not_settled": {}, "needs": needs + _left(summary)}
