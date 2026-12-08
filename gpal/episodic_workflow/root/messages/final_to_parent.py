"""What the root Episode reports when its own record of credit says another go is not worth it.

Everything here is read off the summary by plain code: where each measure stands
is what its sheet holds, column by way of learning, and what was shown for it
is the rows traced to what a command printed, whether the command ran inside a
built Episode or was carried out by the root itself. What a built Episode's
last report expected and what the root's own carried-out steps printed are both
given, so they can be read side by side, and so are what each way of learning
was given and what it added, and what the task allowed and what was spent of
it.
"""

OFFERS = {
    "measures": (
        "Each measure the work is judged on, with its meaning, the words of the task statement it was named from, "
        "and its sheet under \"stands\": the truths that tell about it, and a column for each way of learning "
        "(observed, for a measure a truth tells about: the task's own source of truth "
        "returned it; calculated: worked out from what the run had; simulated: from running a model the run built of "
        "what the task would return), each with how many different task scores it holds, their weight, how "
        "well they make it known, the latest of them, and what one more piece there would have added to the credit "
        "where the measure stood; how well the columns together make the measure known, how far "
        "it has been shown to move, how far that move counts (in full when the task's own truth showed it, as far "
        "as the measure is known when the run worked it out itself) and how much of it the credit counted, "
        "and where it stands, beside its value with no work and its target; the gap, the latest observed value less the latest value the "
        "run worked out itself; and how many results showed it. Then the rows shown for it: each row says its value "
        "and range, its statistical test, its way of learning and the truth it asked, which run of which built "
        "Episode showed it, or that it came from the root's own carried-out step, and in which go and command, and "
        "the exit code of that command, its certainty as its test read it, and, for a sheet a built Episode's own "
        "grader filled, which grader. Runs, goes and commands are counted from 1; for the root's own step the go "
        "is the go it was and the command is 1."
    ),
    "held": (
        "What the root's credit holds, what its measures hold (the sum over measures of weight * (2 * knowing + the move it "
        "counted)) and the most either could hold; the credit combines what the measures hold with the situation's share "
        "and the share of the Episodes built, with that sheet: each Episode by its design's share and its best refine."
    ),
    "situation": (
        "What the root sussed out that the task provides, each item with what it is, how it is used, the words it was "
        "sussed out from, the limit each use spends if any, and the goes whose carried-out command used it; with the "
        "situation's held and share."
    ),
    "limits": (
        "What the task statement limits, each with the words it was named from, its unit (uses, or seconds), the "
        "amount allowed (none when the statement gives none), what was spent and what was left at the end."
    ),
    "truths": (
        "What the task returns during the run that tells about one measure or more, each with the words it was named "
        "from, the measures it tells about under \"measure\" (one name, or a list of names) and the limit each asking "
        "spends (none when asking is free)."
    ),
    "elapsed": "The seconds from the start of the root's first go to the start of its last.",
    "ways": (
        "For each way of learning (observed, calculated, simulated), for running built Episodes (child), for having "
        "them designed (design) and refined (refine), and for sussing out the situation (situation): how many "
        "goes went to it, what they added to the credit, the seconds they and the goes leading up to them took, and "
        "for observed how many uses were left of what its truths spend."
    ),
    "episodes_built": (
        "Each Episode built during the run: its name, what its designing Episode found when it wrote and checked the "
        "folder (or, when that run failed, what went wrong), how many times it ran, what its last run was asked "
        "and found (including any step it prepared and what it expected of it), could not settle and needed, or, "
        "when that run failed, what went wrong, and each refine of it: the weights given and what the refining "
        "Episode reported and earned, or what went wrong."
    ),
    "carried_out": (
        "Each step the root carried out itself: the go it was (the first go is 1), the command, its exit code, "
        "everything it printed, the truth it asked and what it spent."
    ),
    "held_back": (
        "Each carry_out go that carried nothing out, because its command was begun in a go that was cut off and may "
        "already have been carried out: the go it was (the first go is 1), the command and the words held back."
    ),
    "cut_off": (
        "Each command begun in a go that was cut off, which may already have run, and which the root had not since "
        "held back or carried out: the go that was made again (the first go is 1), the command, and the error it "
        'raised under "raised" when it raised one.'
    ),
    "unsettled": (
        "What could not be settled: measures with nothing shown for them, what Episodes built could not settle or "
        "still need, and each design or last run that failed, with what went wrong."
    ),
}

# What identifies the measure itself.
MEASURE_PARTS = ("name", "meaning", "better", "without_work", "target", "change_that_matters", "weight", "quoted_from_task")


def _measure(measure, summary):
    return {
        **{part: measure[part] for part in MEASURE_PARTS if part in measure},
        "stands": summary["sheets"][measure["name"]],
        "shown": [row for row in summary["rows"] if row["measure"] == measure["name"]],
    }


def _measures(summary):
    return [_measure(measure, summary) for measure in summary["measures"]]


def _held(summary):
    return {"held": summary["held"], "measures_held": summary["measures_held"], "most": summary["most"], "episodes": summary["episodes_sheet"]}


def _situation(summary):
    return {"items": list(summary["situation"]), **summary["situation_sheet"]}


def _limits(summary):
    return list(summary["limits"])


def _truths(summary):
    return list(summary["truths"])


def _elapsed(summary):
    return summary["elapsed"]


def _ways(summary):
    return dict(summary["ways"])


def _episodes_built(summary):
    return [
        {
            "episode": name,
            "design": episode["design"],
            "runs": episode["runs"],
            "last_run": episode["last_run"],
            "refines": episode["refines"],
        }
        for name, episode in summary["episodes"].items()
    ]


def _carried_out(summary):
    return list(summary["carried_out"])


def _held_back(summary):
    return list(summary["held_back"])


def _cut_off(summary):
    return list(summary["cut_off"])


def _unsettled(summary):
    out = []
    if not summary["measures"]:
        out.append({"what": "the task", "why": "no measures were named, so no row could be entered for anything"})
    for measure in summary["measures"]:
        if summary["sheets"][measure["name"]]["runs"] == 0:
            out.append({"what": measure["name"], "why": "no run of an Episode built and no step the root carried out showed a number for this measure"})
    for name, episode in summary["episodes"].items():
        design = episode["design"]
        if isinstance(design, dict) and "failed" in design:
            out.append({"what": f"{name}: its design", "why": design["failed"]})
        last = episode["last_run"]
        if last is None:
            out.append({"what": name, "why": "built but never run"})
            continue
        if "failed" in last:
            out.append({"what": f"{name}: its last run", "why": last["failed"]})
            continue
        for piece, why in last["not_settled"].items():
            out.append({"what": f"{name}: {piece}", "why": why})
        for need in last["needs"]:
            out.append({"what": f"{name} needs: {need['what']}", "why": need["why"]})
    return out


PIECES = {
    "measures": _measures,
    "held": _held,
    "situation": _situation,
    "limits": _limits,
    "truths": _truths,
    "elapsed": _elapsed,
    "ways": _ways,
    "episodes_built": _episodes_built,
    "carried_out": _carried_out,
    "held_back": _held_back,
    "cut_off": _cut_off,
    "unsettled": _unsettled,
}


def final_to_parent(summary, asked):
    """Each asked piece, worked out from the summary; an asked piece that is not offered is said so."""

    found, not_settled = {}, {}
    for piece in asked:
        if piece in PIECES:
            found[piece] = PIECES[piece](summary)
        else:
            not_settled[piece] = "the root Episode does not offer this piece"
    return {"found": found, "not_settled": not_settled, "needs": []}
