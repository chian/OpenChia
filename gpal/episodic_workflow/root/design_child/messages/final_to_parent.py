"""What the Episode that designs a child Episode folder reports to its parent, once, when its own stop rule ends it.

The parent responds by what it commissions next: a run of the folder as it
stands, or a new run of this designing Episode that revises the folder, with
what is to change in its message. So the report says which folder was written,
whether each check passed with why, each element's sheet from its grader, and
the scoring sheet that combined them (code checks and grades the folder after
every change, so all of it is of the folder handed back).

Nothing made up leaves this Episode. A check go tries the folder on inputs
and outcomes this Episode makes up, and what that trial produced (a credit, a
report holding an invented number) is no fact about the task: it stays in this
Episode's own record and in what its own model is shown. For each check
the report holds only whether it passed and a reason built here, in words that
say what was tried and what was or was not seen, never a value the trial
produced. The reasons of the checks made on the folder alone (whether it
loads, whether its tools are the library's, whether it uses what it was asked
to be built around) hold nothing made up and are kept, cut to two sentences.
A check this design has that no check go ever made stands as not passed,
saying so, since the design's credit counts it so: the parent's count of
checks passed is then the design's own.
"tests" says what the prebuilt tests found: the share of each level (static,
scripted, real), the sentences by file of those made after the latest change,
and what the latest real run of the folder (a try) showed, with how many goes it
made and how it ended, or that no real run was made. So the root can see
whether a built Episode worked when it was tried before it runs it. A real run
is a run of the folder as the root will run it, and its reading names files
and what they did, never a value a model or a command gave. "never_run" says
whether no real run of the folder was ever made. Its needs name what a revision
would have to be told: the checks the folder did not pass, the questions whose
answers counted against it, and, when no check go was made, that the checks
needing made-up inputs never were.
"""

from __future__ import annotations

import re
from typing import Any

from ..credit import checks_of

OFFERS = {
    "episode": "the name of the Episode folder that was written or revised",
    "checks": (
        "each check this design has, by name, as {passed, reason}: whether it passed on the folder as it stands, and "
        "what was tried and seen, in words that hold no value of the made-up inputs it was tried on; a check never "
        "made is not passed, as the design's credit counts it. These are facts to weigh, not a verdict"
    ),
    "sheets": (
        "each element's sheet from its grader, by element: every question asked of the folder, a principle or a "
        "violation, its answer yes or no, who answered (code or the grader), the lines quoted and whether code found "
        'them, and why; with the principles followed, the violations found, "met", "of" and "share", or "failed" when '
        "the grader's answer could not be used"
    ),
    "scoring": (
        "the scoring sheet that combines the sheets and the code checks: each column's share, the columns left "
        "out, the credit, the most there is, and the settings"
    ),
    "tests": (
        'what the prebuilt tests found: "levels", the share of each level (static, scripted, real; null for one not '
        'made); "by_file", the sentences of the tests made after the latest change, by file; and "real_run", what the '
        'latest short real run of the folder showed ({"go", "goes", "ended_by", "changes_since", "by_file"}, or '
        '{"go", "failed", "changes_since"} for a run that failed), or null when no real run was made'
    ),
    "never_run": "true when no real run of the folder was ever made, so every check and test tried it with tools that run nothing",
}

# What the report holds of the latest real run: how it came out, never what its goes did.
REAL_RUN_REPORTED = ("go", "goes", "ended_by", "changes_since", "by_file", "failed")

# For each check tried on made-up inputs: what was tried, what passing shows, and what not passing shows.
TRIED: dict[str, tuple[str, str, str]] = {
    "a_go_can_adjust": (
        "Trial goes of the task were made with stand-ins for its tools.",
        "A go calls the library's ask_model, so it can look at what came back and adjust.",
        "No trial go called the library's ask_model with a call that fits, so every go is fixed code.",
    ),
    "runs_its_own_chain": (
        "The folder's files were driven in the order a run drives them, on a made-up message and outcomes.",
        "Each file read what the one before it wrote, and the report is one a run takes.",
        "One file did not read what another wrote, or the report is one a run refuses.",
    ),
    "a_go_can_be_made": (
        "Trial goes of the task were made with stand-ins for its tools, its commands read and not run.",
        "Every call fitted what its tool takes, every command could be read, and go returned a dict.",
        "A call did not fit what its tool takes, a command could not be read, or go did not return a dict.",
    ),
    "credit_responds": (
        "Credit was read on made-up summaries, from less established to more, and on pairs that differ only in what "
        "the goal is not about.",
        "Credit rose with what is established and ignored the rest.",
        "Credit did not rise with what is established, or moved with what the goal is not about.",
    ),
    "credit_rises_with_better": (
        "Credit was read on made-up outcomes that differ only in one measured result, better in the second.",
        "Credit gave more to every better result.",
        "Credit did not give more to a better result, or no such pair was tried.",
    ),
    "work_of_a_command_counts": (
        "A trial go was made whose commands were answered with made-up output that holds a measured result.",
        "The credit rose on that go's outcome: the task reads what its command returned and keeps it.",
        "The credit did not rise on that go's outcome: the task keeps nothing of what its command printed, or the go "
        "did not reach its command.",
    ),
    "estimator_behaviour": (
        "The stop rule was walked over made-up records and over records code makes.",
        "It stops when nothing more comes and not before, and answers to the credits, not to a count of goes.",
        "It stopped where credit was coming, did not stop where nothing came, or answered only to a count of goes.",
    ),
    "stop_holds_while_improving": (
        "The stop rule was walked over a made-up run of goes whose measured result keeps improving.",
        "It did not stop while the work kept improving.",
        "It stopped while the work was still improving, or no such run was tried.",
    ),
    "asked_is_offered": (
        "The pieces a parent would ask for were compared with OFFERS.",
        "Every such piece is offered.",
        "A piece a parent would ask for is not offered.",
    ),
    "report_is_a_report": (
        "final_to_parent was called on made-up summaries, and what it returned judged as a run judges a report.",
        "Every return is a report a run takes.",
        "A return is one a run would refuse.",
    ),
    "reports_rows": (
        "final_to_parent was called on made-up summaries, and what it returned read for rows of the parent's claims.",
        "A report holds a row for one of the claims.",
        "No report holds a row for one of the parent's claims.",
    ),
    "needs_come_back": (
        "The message the root's own code builds for a run was tried on the folder, and the report after a trial go "
        "was judged as a run judges one.",
        "The message was taken and the report holds every asked need in found or in not_settled.",
        "The message was refused, or the report after the trial go is one a run refuses.",
    ),
    "credit_rises_with_needs": (
        "Credit was read on made-up summaries whose reports differ by one more need filled.",
        "Credit gave more to every summary that fills one more need.",
        "Credit did not give more to a summary that fills one more need, or no such pair was tried.",
    ),
    "own_grader_behaves": (
        "The folder's own grader was called on made-up measurements.",
        "It returned a whole sheet, the same twice on the same measurements, and was more certain of the surer ones.",
        "Its sheet lacked a part, changed between two calls on the same measurements, or was not more certain of the "
        "surer ones.",
    ),
}


# A check of this design that was never made, as the report holds it: not passed, as the design's credit counts it.
NOT_MADE = {
    "passed": False,
    "reason": "Never made: it tries the folder on made-up inputs, and no check go gave any before this Episode ended.",
}


def _two_sentences(text: str) -> str:
    return " ".join(re.split(r"(?<=[.!?])\s+", text.strip())[:2])


def reported(name: str, found: dict[str, Any]) -> dict[str, Any]:
    """A check as the report holds it: whether it passed, and a reason that holds no value of made-up inputs."""

    passed = found.get("passed") is True
    if name in TRIED:
        tried, shows, does_not = TRIED[name]
        return {"passed": passed, "reason": f"{tried} {shows if passed else does_not}"}
    return {"passed": passed, "reason": _two_sentences(str(found.get("reason") or "No reason was recorded."))}


def _revision(name: str, went_wrong: str) -> str:
    return f'a new run of this designing Episode with "{name}" in "revise", a new name in "name", and in "went_wrong": {went_wrong}'


def _against(sheets: dict[str, Any]) -> list[str]:
    """Each question whose answer counted against the folder, as "element: question (answered yes, by the grader)"."""

    said = []
    for element, sheet in sheets.items():
        for each in sheet.get("questions") or []:
            if not each["counts"]:
                said.append(f"{element}: {each['question']} (answered {each['answer']}, by {each['by']})")
    return said


def _needs(name: str, checks: dict[str, Any], made: list[str], sheets: dict[str, Any], made_up: Any) -> list[dict[str, str]]:
    needs = []
    failed = {check: found for check, found in checks.items() if not found["passed"] and check in made}
    if failed:
        needs.append(
            {
                "what": _revision(name, "what these checks saw"),
                "why": f"the design ended with {len(failed)} of the {len(made)} checks made not passed: "
                + "; ".join(f"{check}: {found['reason']}" for check, found in failed.items()),
            }
        )
    against = _against(sheets)
    if against:
        needs.append(
            {
                "what": _revision(name, "the questions answered against the folder"),
                "why": f"{len(against)} answers counted against the folder: " + "; ".join(against),
            }
        )
    if not checks:
        needs.append(
            {
                "what": _revision(name, "that the folder was never checked"),
                "why": "no check was made of the folder, so nothing is known of whether it loads or how its parts behave",
            }
        )
    elif made_up is None:
        needs.append(
            {
                "what": _revision(name, "that its parts were never tried on made-up inputs"),
                "why": "only "
                + ", ".join(made)
                + " were made: the checks that run its parts need made-up inputs, which only a check go gives, and "
                "none was made",
            }
        )
    return needs


def _tests(summary: dict[str, Any]) -> dict[str, Any]:
    """The tests as the report holds them: the share of each level, the sentences by file after the latest change,
    and what the latest real run showed."""

    real = summary["real_run"]
    return {
        "levels": summary["levels"],
        "by_file": summary["tests"]["by_file"] if summary["tests"] else {},
        "real_run": {part: real[part] for part in REAL_RUN_REPORTED if part in real} if real else None,
    }


def final_to_parent(summary: dict[str, Any], asked: list[str]) -> dict[str, Any]:
    name = summary["given"]["name"]
    checks = {check: reported(check, found) for check, found in summary["checks"].items()}
    if checks:
        # A check this design has that was never made counts as not passed in its credit, so the parent counts it so.
        checks |= {check: dict(NOT_MADE) for check in checks_of(summary["given"]) if check not in checks}
    sheets = summary["sheets"]
    found: dict[str, Any] = {"never_run": summary["real_run"] is None}
    not_settled: dict[str, str] = {}
    if "episode" in asked:
        found["episode"] = name
    if "checks" in asked:
        if checks:
            found["checks"] = checks
        else:
            not_settled["checks"] = "no check was made of the folder before this Episode ended"
    if summary["tests"] or summary["real_run"]:
        found["tests"] = _tests(summary)
    elif "tests" in asked:
        not_settled["tests"] = "no test was made of the folder before this Episode ended"
    if sheets:
        found["sheets"] = sheets
        found["scoring"] = summary["scoring"]
    else:
        not_settled |= {piece: "no grader judged the folder before this Episode ended" for piece in ("sheets", "scoring") if piece in asked}
    return {"found": found, "not_settled": not_settled, "needs": _needs(name, checks, list(summary["checks"]), sheets, summary["made_up"])}
