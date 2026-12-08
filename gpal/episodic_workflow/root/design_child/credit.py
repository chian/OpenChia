"""What the design Episode's work is worth: the scoring sheet of the graders' sheets and the code checks.

After every go that changes the folder and every check go, code checks the folder as it stands and
the graders judge it, one grader for each element of a proper Episode, each
filling its own sheet. The library's ``scoring_sheet`` combines the latest
sheets, with the code checks as one more column, into the credit. So every go
changes or confirms the credit at once, and a folder that regresses loses it.

The code checks' column is the share of this design's checks passed: those in
CHECKS, reports_rows too when the parent gave measures, needs_come_back and
credit_rises_with_needs when it gave needs, built_around_used when it
gave what the Episode is to be built around, and own_grader_behaves when the folder holds a grader of its own. A check not yet made counts as not passed,
so the checks made before any check go never fill the column. A grader whose
answer could not be used gave no share; ``scoring_sheet`` leaves its column out
rather than counting it as nothing met. Once a check go has given made-up
commands, what passes_on_what_matters measured is one more column, a measured
share (``scoring_sheet``'s ``measured``); before that it is left out.

The prebuilt tests (``folder_tests``) give three more measured columns, one per
level: "static" and "scripted", the shares of the tests made after the latest
change, and "real", the share of the latest real run of the folder, kept after
later changes until another real run is made. A level with no share (its tests
could not be made yet, or no real run has been made) counts as 0.0 and is not
left out: a folder that has never been tried does not read as finished. They
weigh most of all the columns (episode_graders' SETTINGS), real most of the
three, since what a folder does in a real go tells most about how it will do.

One more measured column is the criteria share (``folder_tests``' "criteria"):
how far the folder meets what the root sussed out and handed over (the subject,
the conditions, what must come back, what it is built around) and how far its
report tells apart what the root must choose between (the thing found, itself,
against nothing there, could not look and not looked, the same whatever
surrounded a finding and however many goes it took). It is a fixed fraction of
the whole (SETTINGS["criteria_fraction"], one third, to be tuned): no other
column can make up for it. Before its tests are made it counts as 0.0.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN as MEASURED
from gpal.episodic_workflow.episode_support.episode_graders import CRITERIA, scoring_sheet
from gpal.episodic_workflow.episode_support.folder_tests import LEVELS

# Every check made of a design; MEASURES_CHECK is made too when the parent's message gave measures, SITUATION_CHECK
# when it gave what the Episode is to be built around, and OWN_GRADER_CHECK when the folder holds a grader of its own.
CHECKS = (
    "folder_loads",
    "binds_library_tools",
    "a_go_can_adjust",
    "runs_its_own_chain",
    "a_go_can_be_made",
    "credit_responds",
    "credit_rises_with_better",
    "work_of_a_command_counts",
    "estimator_behaviour",
    "stop_holds_while_improving",
    "asked_is_offered",
    "report_is_a_report",
)
MEASURES_CHECK = "reports_rows"
# Made when the parent's message gave needs: the folder takes the message the parent's code builds and its report is
# one a run takes, and its credit rises with one more need found.
NEEDS_CHECKS = ("needs_come_back", "credit_rises_with_needs")
SITUATION_CHECK = "built_around_used"
OWN_GRADER_CHECK = "own_grader_behaves"

MEANING = (
    "How far the folder, as it stands, is a sound Episode for its question, as the scoring sheet reads it. Each "
    "element of a proper Episode (its goal, its task, its credit, its yield estimator, its messages, the rules that "
    "always hold, and how it fits what its parent asked) is asked basic questions, each answered yes or no by code "
    "where code can and by that element's grader on lines code finds quoted; each is a principle (yes is good) or a "
    "violation (yes is bad), and the element's share is the principles followed and the violations not found, out of "
    "all its questions. One more column is the code checks: the share of this design's checks passed when they were "
    "last made (a check not yet made counts as not passed). The checks on made-up inputs are facts about the folder "
    "and are this one column, not the whole "
    "credit. The scoring sheet multiplies 1 + K x share over the columns, each to its weight, and takes 1 away, "
    "with K = (1 - epsilon) / epsilon. Zero means nothing met and no check passed; the most, when every column is "
    "full, is what the scoring sheet gives as most (with epsilon 0.5 K is 1, so a full column doubles the credit). A "
    "principle not followed, a violation found, or a check that fails, earns nothing by itself: it says what the next change "
    "should change. A grader whose answer could not be used has its column left out, which is not a zero. Once a check "
    "go has given made-up commands, the share passes_on_what_matters measured (how little of what a go's commands "
    "return the folder hands on, and how much of what its parent needs still comes back) is one more column. Three "
    "more are the prebuilt tests by level: static (the folder read without running it) and scripted (goes of its own "
    "task made with scripted tools), the shares of the tests made after the latest change, and real, the share of the "
    "latest real run of the folder; a level not yet made counts 0. They weigh the most of these, real the most of "
    "all, since what a folder does in a real go tells most about how it will do. One column stands apart, the "
    "criteria share: how far the folder meets what its request hands over (the subject of the result, the conditions "
    "on what counts, what must come back, what it is built around) and how far its report serves its parent's next "
    "choice: it holds the thing found, itself, and not a count of what was found; it tells nothing there from could "
    "not look and from not looked; and it is the same whatever stood around a finding and however many goes the run "
    "took. That column is one third of the whole, on the scale the columns multiply on, whatever the others hold: a "
    "folder whose files are all there and load, and that meets none of it, stops two thirds of the way, and nothing "
    "else makes up for it. Its tests are made by themselves after every change; before they are made it counts 0."
)


def checks_of(given: dict) -> tuple[str, ...]:
    """The checks this design has whatever its folder holds: CHECKS, reports_rows when the parent's message gave
    measures, the checks of the needs when it gave needs, built_around_used when it gave what the Episode is to be
    built around."""

    return (
        *CHECKS,
        *((MEASURES_CHECK,) if "measures" in given else ()),
        *(NEEDS_CHECKS if given.get("needs") else ()),
        *((SITUATION_CHECK,) if given.get("situation") else ()),
    )


def scoring(sheets: dict, checks: dict, given: dict, measured: dict | None = None, levels: dict | None = None) -> dict:
    """The scoring sheet of these element sheets and these code checks, out of every check this design has and any
    other check that was made (own_grader_behaves, made when the folder holds a grader of its own), with the share
    ``measured`` (what passes_on_what_matters returned) as a measured column when one was measured, and the share of
    each level of the tests in ``levels`` and the criteria share it holds beside them, 0.0 for one with none."""

    passed = sum(1 for found in checks.values() if found.get("passed") is True)
    # Before anything was measured the column is named, and left out: never counted as nothing.
    columns = measured["seen"]["measured"] if measured is not None else {MEASURED: None}
    # The criteria share counts 0.0 before its tests are made, as a level does.
    tested = {level: (levels or {}).get(level) for level in (*LEVELS, CRITERIA)}
    columns = {**columns, **{level: 0.0 if share is None else share for level, share in tested.items()}}
    return scoring_sheet(sheets, passed, len(set(checks_of(given)) | set(checks)), measured=columns)


def credit(summary: dict) -> float:
    return float(summary["scoring"]["credit"])
