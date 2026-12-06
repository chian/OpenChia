"""What the root Episode reports when its own evidence says another go is not worth it.

Everything here is read off the summary by plain code: where each claim stands
is what its sheet holds, and what was shown for it is the rows traced to what a
command printed, whether the command ran inside a built Episode or was carried
out by the root itself. What a built Episode's last report expected and what
the root's own carried-out steps printed are both given, so they can be read
side by side.
"""

OFFERS = {
    "claims": (
        "Each claim the work is judged on, with its meaning, the words of the task statement it was named from, "
        "where it stands (how well it is known, how far it has been shown to move, the latest value) and the rows "
        "shown for it: each row says which run of which built Episode showed it, or that it came from the root's own "
        "carried-out step, and in which go and command, and the exit code of that command. Runs, goes and commands "
        "are counted from 1; for the root's own step the go is the go it was and the command is 1."
    ),
    "held": "What the root's credit holds, and the most it could hold.",
    "episodes_built": (
        "Each Episode built during the run: its name, what its designing Episode found when it wrote and checked the "
        "folder (or, when that run failed, what went wrong), how many times it ran, and what its last run was asked "
        "and found (including any step it prepared and what it expected of it), could not settle and needed, or, "
        "when that run failed, what went wrong."
    ),
    "carried_out": (
        "Each step the root carried out itself: the go it was (the first go is 1), the command, its exit code and "
        "everything it printed."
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
        "What could not be settled: claims with nothing shown for them, what Episodes built could not settle or "
        "still need, and each design or last run that failed, with what went wrong."
    ),
}

# What identifies the claim itself.
CLAIM_PARTS = ("name", "meaning", "better", "without_work", "target", "change_that_matters", "weight", "quoted_from_task")


def _claim(claim, summary):
    return {
        **{part: claim[part] for part in CLAIM_PARTS if part in claim},
        "stands": summary["sheets"][claim["name"]],
        "shown": [row for row in summary["rows"] if row["claim"] == claim["name"]],
    }


def _claims(summary):
    return [_claim(claim, summary) for claim in summary["claims"]]


def _held(summary):
    return {"held": summary["held"], "most": summary["most"]}


def _episodes_built(summary):
    return [
        {
            "episode": name,
            "design": episode["design"],
            "runs": episode["runs"],
            "last_run": episode["last_run"],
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
    if not summary["claims"]:
        out.append({"what": "the task", "why": "no claims were named, so no row could be entered for anything"})
    for claim in summary["claims"]:
        if summary["sheets"][claim["name"]]["runs"] == 0:
            out.append({"what": claim["name"], "why": "no run of an Episode built and no step the root carried out showed a number for this claim"})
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
    "claims": _claims,
    "held": _held,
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
