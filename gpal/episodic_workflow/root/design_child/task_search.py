"""A search for the name of a prebuilt test, answered with what that test does.

The prebuilt tests of a folder are library code: no file of the folder being
designed, of the run's working folder or of the examples holds them. Recorded
runs show the designing Episode, failing a test whose sentence it could not act
on, searching its working folder for the test's name about ninety times across
twelve runs, and reading paths it made up, and finding nothing each time. So a
search whose pattern holds the name of a prebuilt test is answered with what
that test does: what it plays, what it plants or hands in, and what it compares;
one short paragraph a test. A search whose pattern names no test is carried out
as before.

The paragraphs are held here, beside the search step, because the library this
folder reads at a go is the one already loaded when the run began. Each name of
the library's table of prebuilt tests (``folder_tests.TESTS``) is answered: with
its paragraph here, or, for a test this table does not yet hold, with what the
library's table says of it.
"""

from __future__ import annotations

from typing import Any

from gpal.episodic_workflow.episode_support.folder_tests import TESTS

# Where a test's paragraph stands in a search's matches: no file holds it, so its path says what it is.
TOLD_PATH = "prebuilt tests"

_PLANTED_RUNS = (
    "Plays scripted goes of the folder's own task: nothing real runs, the model is answered from the task's own form "
    "(its choices of step in turn) and every command, read and search with fixed text."
)

DOES: dict[str, str] = {
    "reads_clean": (
        "Reads every Python file of the folder without running it: whether it compiles, the names nothing defines, the "
        "imports not found, and each part against the runner's contract. Its share is the share of files with no problem."
    ),
    "form_asks_what_check_requires": (
        f"{_PLANTED_RUNS} At each ask the answer is made first from only the pieces the form requires; when the task's "
        "check refuses it, it is made again with the optional pieces filled in too. Its share is the share of asks "
        "admitted at the first try; its sentence quotes the answer refused and the refusal."
    ),
    "answers_are_shown_written_out": (
        "Reads what each ask of the scripted goes shows its model (its instructions and text) for, for each choice of "
        "step, one answer written out whole as a JSON object, and hands each to the task's own check. Its share is the "
        "share of choices shown so; an answer written out that the check refuses counts against it."
    ),
    "a_go_can_be_made_of_each_choice": (
        f"{_PLANTED_RUNS} One go is made for each choice of step the form offers (3 to 8 goes). Its share is the share "
        "of those choices for which a go was made and returned an outcome."
    ),
    "summary_carries_what_the_task_returns": (
        f"{_PLANTED_RUNS} A command comes back with exit code 0 and lines naming the command, that nothing was run, and "
        "a number. internal_summary(given, outcomes) is made after each go and every piece it reads is noted. It fails "
        "when the summary reads nothing the task returned, or when the summary after a go that took a step holds no "
        "trace of it (the command's text, the path, the pattern, or 20 characters copied from what came back). When it "
        "fails, the lines under its sentence show the outcome, or the step and what it returned, and the summary after it."
    ),
    "credit_reads_what_the_summary_holds": (
        f"{_PLANTED_RUNS} credit(summary) is called on the summary after each go and every piece it reads is noted. "
        "It fails when credit reads a piece that no summary of those goes held."
    ),
    "report_is_one_a_run_takes": (
        f"{_PLANTED_RUNS} final_to_parent(last summary, asked) is called and the report is judged by the runner's own "
        "check (found, not_settled and needs; the asked pieces; OFFERS). It fails when the report is one a run refuses, "
        "when it raised, or when it reads what that summary did not hold."
    ),
    "functions_give_the_same_again": (
        "Calls read_from_parent, internal_summary, credit, fit, should_stop and final_to_parent on what a run hands them "
        "along the scripted goes, each input twice and again after the other calls: each must give the same answer, give "
        "what JSON can store, and leave what it was handed unchanged."
    ),
    "stop_rule_lets_a_gaining_run_go_on": (
        "Takes the outcomes of scripted goes that took a step and walks made-up records go by go through the folder's "
        "fit and should_stop, under SETTINGS with yield_estimator_settings.json over them: no gain at all; a gain of "
        "0.001, 0.01, 0.1 and 1 (and the rises the scripted goes made) on every go; gains and then none; gains and a "
        "fall. It fails when should_stop ends the run that gains on every go (by the median rise of the scripted goes "
        "when they rose) at no level of its credit; a stop where the credit reaches one level whatever the size of the "
        "gains is a target, and passes. When it fails, the lines "
        "under its sentence show the go, the credit there, what the fit expected of the next go, and the settings."
    ),
    "information_flow_in_scripted_goes": (
        f"{_PLANTED_RUNS} Follows each line the tools returned through the go's outcome, the summary after it, the next "
        "ask, the last summary and the report, and counts at each hop how many got through. It is shown and not scored."
    ),
    "report_holds_what_was_found": (
        f"{_PLANTED_RUNS} Two runs. In one, on the goes of the first half, every command, read and search also returns "
        "\"planted finding 1: first thing found about <the first words of what you settle>\" and \"planted finding 2: "
        "second thing found about ...\", and the later goes find nothing; in the other every go finds nothing. The "
        "report, final_to_parent(last summary, asked), of the first must hold each thing found, itself, in an asked "
        "piece under found or not_settled; a count or a status word does not. Its sentence names the file where the "
        "thing was lost: task (in no outcome), summary (dropped, or replaced by later goes) or report. The lines under "
        "it show the go and tool that returned it, the piece of a summary that held it, the same place in the last "
        "summary, and your report."
    ),
    "report_tells_nothing_there_from_could_not_look": (
        f"{_PLANTED_RUNS} Two runs. In one every command comes back with exit code 1 and \"scripted failure: this step "
        "could not be carried out\", every file tool with that as its error and every child run failed; in the other "
        "every go finds nothing. The asked pieces of their reports must differ. When they do not, the lines under its "
        "sentence show the go that failed, where the two outcomes or summaries were the same or differed, and the report."
    ),
    "report_tells_looked_from_not_looked": (
        f"{_PLANTED_RUNS} A run whose goes found nothing, against a run of no go at all: "
        "final_to_parent(internal_summary(given, []), asked). The two reports must differ. When they do not, the lines "
        "under its sentence show where the two summaries differ, or the summary that was the same, and the report."
    ),
    "report_is_the_same_whatever_surrounds_a_finding": (
        "Made once report_holds_what_was_found is met. The run that found the two planted lines, against one whose tools "
        "return the same lines in the opposite order with 40 filler lines (\"scripted filler line N: nothing in it bears "
        "on what was asked\") around them. The asked pieces of the two reports must be the same, order ignored. When "
        "they are not, the lines under its sentence show where a filler line stands in the summary and the report."
    ),
    "report_does_not_grow_with_goes": (
        "Made once report_tells_looked_from_not_looked is met. A run that found nothing, against one of twice as many "
        "goes that found nothing. The asked pieces of the two reports must be the same. When they are not, the lines "
        "under its sentence show the piece that differs, after each number of goes."
    ),
    "criteria_said_in_the_files": (
        "Reads the folder's text for each criterion your request hands over (each subject entry, each condition, each "
        "need, each item of the situation): GOAL and RESULT in goal.py, the strings task.py holds for its model (not "
        "its docstrings), OFFERS in final_to_parent.py for a need, MEANING in credit.py. A subject or condition counts "
        "when at least 0.6 of its telling words (not the common small words) stand there as whole words, a need by its "
        "name as a word, a tool by its mark. The lines under its sentence show the telling words that do not stand there."
    ),
    "criteria_carried_in_scripted_goes": (
        f"{_PLANTED_RUNS} Made twice: as they are, and with one planted line for each subject entry and condition, "
        "\"planted evidence N: <its words>\", that every command also prints and every read or search also returns. "
        "Each criterion must be told to the model on the first ask; each planted line must reach the summary after the "
        "go that returned it, be shown on the next ask and reach the report; the credit after the last go must differ "
        "with the planted lines from without; the report must hold each need under found or not_settled; a command "
        "must hold each tool's mark. The lines under its sentence show where a planted line stood and where it was lost."
    ),
    "goes_take_steps": "Reads the record of the latest try, a short real run: the share of its goes that took a step that came back.",
    "goes_return_something_new": (
        "Reads the record of the latest try: the share of the lines its tools returned that no earlier go had returned."
    ),
    "credit_rises_on_working_goes": "Reads the record of the latest try: the share of its goes that took a step on which credit rose.",
    "not_ended_before_anything_was_earned": "Reads the record of the latest try: whether its stop rule let it go on until credit had risen.",
    "what_was_asked_came_back": "Reads the report of the latest try: the share of the asked pieces it holds as found.",
    "summary_remembers_real_goes": (
        "Reads the record of the latest try with the folder's own internal_summary: the share of its goes that took a "
        "step whose summary after it keeps a trace of the step."
    ),
    "credit_passes_through_children": (
        "Reads the record of the latest try: of the child runs in which the child's own credit rose, the share on whose "
        "go this Episode's credit rose too."
    ),
    "criteria_met_in_the_real_run": (
        "Reads the record of the latest try against each criterion of your request: what its commands and searches "
        "looked for, what its tools returned, and what its report holds."
    ),
    "information_flow_in_the_real_run": (
        "Reads the record of the latest try: how much of what its tools returned got through the outcome, the summary, "
        "the next ask and the report, and where it stopped. It is shown and not scored."
    ),
}


def tests_named(pattern: str) -> list[str]:
    """The prebuilt tests whose names stand in ``pattern``, in the order of the library's table."""
    return [name for name in TESTS if name in pattern]


def told(pattern: str) -> list[dict[str, Any]]:
    """What each prebuilt test named in ``pattern`` does, one match a test, in a search's shape; none when the
    pattern names no test."""
    return [
        {"path": TOLD_PATH, "line": number, "text": DOES.get(name) or TESTS[name]["about"], "test": name}
        for number, name in enumerate(tests_named(pattern), start=1)
    ]
