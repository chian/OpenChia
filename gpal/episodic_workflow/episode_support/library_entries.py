"""What the library says of itself, and when each thing it holds is worth showing.

The root Episode is not told of the library's tests by a catalogue written into
its instructions, and it does not go looking: code puts an entry in front of it on
the goes where it can use it, and leaves it out on the others. So each thing
in the library is described once, here, with a condition code can test against
what the Episode holds. Adding a thing to the library with its entry is all it
takes for an Episode to be shown it when it fits; nobody's instructions change.

An entry says what the thing is for, when it fits (so that things that look
alike can be told apart), how it is used, and one example. Its condition takes
plain facts about what the Episode holds, worked out by the Episode's own code
(``FACTS`` names them), and gives the reason the entry is shown now, in words,
or None when it is not to be shown.

Every fact is about what the Episode already holds as evidence or was handed
in a report, and about its last go, so an entry stands in front of the Episode
on the go after the thing it bears on happened and on no other. No fact reads
what a command printed: a guess at what printed numbers are was tried and
showed tests of repeats for the repeated keys of a search tool's output, and a
test of shares for a measure that is a count.

``relevant(facts)`` gives the entries to show, each with that reason.
"""

from __future__ import annotations

from typing import Any, Callable, Mapping, NamedTuple

from gpal.episodic_workflow.episode_support import statistical_tests
from gpal.episodic_workflow.episode_support.stop_rules import bound_rule

# The facts a condition may read, each worked out by the code of the Episode that shows the entries:
FACTS = {
    "last_enter_singles": (
        "for each measure to which the Episode's last go, an enter, added a single measurement: how many single "
        "measurements the measure now holds; empty when the last go was no such enter"
    ),
    "last_report_unused": (
        "for the Episode's last go, when it was a run whose report held numbers standing together in one list (two or "
        "more) that were not taken as evidence: a list of {'episode': the child, 'numbers': how many}; empty otherwise"
    ),
    "share_measures": "the names of the measures that could be a share: their value without work and their target both lie from 0 to 1",
    "used": "the names of the library's things the Episode has already used: what it has used it need not be shown again",
}


class Entry(NamedTuple):
    """One thing in the library as it describes itself."""

    name: str
    kind: str  # "test": a statistical test, entered through or bound by name
    what_for: str
    fits_when: str
    how: str
    example: Mapping[str, Any]
    when: Callable[[Mapping[str, Any]], str | None]
    grader: Callable[..., dict] | None  # None for a thing that is no statistical test
    measures: tuple[str, ...]


def _repeats(facts: Mapping[str, Any]) -> str | None:
    """Why a test of several measurements of one thing is worth showing now, or None."""

    for measure, count in sorted((facts.get("last_enter_singles") or {}).items()):
        if count >= 2:
            return (
                f'the measure "{measure}" now holds {count} single measurements; measurements of one thing entered '
                "together state how certain the result is, which each alone cannot"
            )
    for found in facts.get("last_report_unused") or []:
        if found.get("numbers", 0) >= 2:
            return (
                f'the report of {found["episode"]} held {found["numbers"]} numbers together that were not taken as '
                "evidence; given as the sheet of the test that fits, they would be"
            )
    return None


def _share(facts: Mapping[str, Any]) -> str | None:
    """Why the test of a count out of a number tried is worth showing now, or None: a measure that could be a share has
    just been given a single measurement."""

    could_be = set(facts.get("share_measures") or ())
    for measure in sorted(facts.get("last_enter_singles") or {}):
        if measure in could_be:
            return (
                f'the measure "{measure}" runs from 0 to 1 and was just given one number; when that number is a count out '
                "of a number tried, the two entered through this test state its certainty"
            )
    return None


def _never(facts: Mapping[str, Any]) -> str | None:
    """The test every entry goes through when it names none: an Episode that enters at all already uses it."""

    return None


ENTRIES: tuple[Entry, ...] = (
    Entry(
        name="single_measurement",
        kind="test",
        what_for="one number measured once",
        fits_when="there is one measurement and no repeat of it; it has nothing to measure its uncertainty from, so it is the least certain",
        how='{"measure": <measure>, "test": "single_measurement", "value": <the number>}',
        example={"measure": "error_on_heldout", "test": "single_measurement", "value": 0.23},
        when=_never,
        grader=statistical_tests.single_measurement,
        measures=("value",),
    ),
    Entry(
        name="scores_over_splits",
        kind="test",
        what_for="one model scored on several different hold-out parts of the same data",
        fits_when=(
            "the numbers are scores of the same model on different hold-out parts of one data set; the parts share the "
            "cases the model was fitted on, so the scores are not independent, and the sheet says so"
        ),
        how='{"measure": <measure>, "test": "scores_over_splits", "scores": [<one score for each part>]}',
        example={"measure": "error_on_heldout", "test": "scores_over_splits", "scores": [0.21, 0.18, 0.24, 0.20, 0.23]},
        when=_repeats,
        grader=statistical_tests.scores_over_splits,
        measures=("scores",),
    ),
    Entry(
        name="average_of_repeats",
        kind="test",
        what_for="what a procedure with randomness gives on average, from several independent runs of it",
        fits_when=(
            "the numbers are the same quantity from fresh runs, each with randomness of its own (a model trained with "
            "different seeds, a stochastic simulation run again), and the measure is about the procedure: the range is "
            "of its average and closes in as runs are added"
        ),
        how='{"measure": <measure>, "test": "average_of_repeats", "values": [<one value for each run>]}',
        example={"measure": "error_on_heldout", "test": "average_of_repeats", "values": [0.21, 0.19, 0.22, 0.20, 0.23]},
        when=_repeats,
        grader=statistical_tests.average_of_repeats,
        measures=("values",),
    ),
    Entry(
        name="one_more_run",
        kind="test",
        what_for="what one further run of a procedure with randomness is expected to give, from several independent runs of it",
        fits_when=(
            "the numbers are the same quantity from fresh runs, and the measure is about one thing made once, such as the "
            "single model that will be handed in: the range is of a single run and does not close in as runs are added, "
            "so it is less certain than the average and is the honest one for that measure"
        ),
        how='{"measure": <measure>, "test": "one_more_run", "values": [<one value for each run>]}',
        example={"measure": "error_on_heldout", "test": "one_more_run", "values": [0.21, 0.19, 0.22, 0.20, 0.23]},
        when=_repeats,
        grader=statistical_tests.one_more_run,
        measures=("values",),
    ),
    Entry(
        name="count_out_of",
        kind="test",
        what_for="a count out of a number tried",
        fits_when=(
            "the result is how many of a number of tries came out one way (files that pass among files run), and the "
            "measure is the share: the sheet's value is count / tried, from 0 to 1. For a measure that is itself a count, "
            "the count is the measurement and this test does not fit"
        ),
        how='{"measure": <measure>, "test": "count_out_of", "count": <how many>, "tried": <out of how many>}',
        example={"measure": "files_passing", "test": "count_out_of", "count": 6, "tried": 20},
        when=_share,
        grader=statistical_tests.count_out_of,
        measures=("count", "tried"),
    ),
)


def relevant(facts: Mapping[str, Any]) -> list[dict[str, Any]]:
    """The entries worth showing for these facts, each with why it is shown now; none when nothing fits.

    An entry is shown while it fits what the Episode holds and the Episode has not used the thing yet. Once used, it
    is left out: the Episode's own record shows the use, and showing it again would be showing what is not needed.
    """

    used = set(facts.get("used") or ())
    shown = []
    for entry in ENTRIES:
        why = None if entry.name in used else entry.when(facts)
        if why is not None:
            shown.append(
                {
                    "name": entry.name,
                    "kind": entry.kind,
                    "for": entry.what_for,
                    "fits_when": entry.fits_when,
                    "how": entry.how,
                    "example": dict(entry.example),
                    "shown_because": why,
                }
            )
    return shown


# -- for the Episode that designs a folder ---------------------------------------------------------------------------

# The facts a condition of an entry for the designing Episode may read, worked out by that Episode's own code:
DESIGN_FACTS = {
    "stop_rule_file": "the text of yield_estimator.py in the folder being written, or None when the folder has none yet",
}


def _writing_a_stop_rule(facts: Mapping[str, Any]) -> str | None:
    """Why the ready stop rules are worth showing now, or None: the folder has no stop rule yet, or one of its own."""

    text = facts.get("stop_rule_file")
    if text is None:
        return "the folder has no yield_estimator.py yet"
    if bound_rule(text) is None:
        return "the folder's yield_estimator.py writes a stop rule of its own"
    return None


FOR_DESIGN: tuple[Entry, ...] = (
    Entry(
        name="stop_rules",
        kind="stop_rule",
        what_for="the whole of yield_estimator.py: a stop rule fitted to the record's credits and the seconds the runner records for each go",
        fits_when=(
            "finite_target(target=...) when the job is done once the credit reaches a known most (pieces to settle, "
            "files to get through); bounded_quality(most=...) when the credit is a quality with a declared best a run "
            "may never reach (an accuracy, a share of tests passed); open_search(initial_expectation=..., "
            "score_resolution=...) when the credit has no known most (things found), both numbers in the credit's own "
            "units. A credit above a declared most is refused, and the run fails there. The task writes nothing for "
            'the rule but "nothing_done" on a go that did nothing.'
        ),
        how=(
            "# after copying the library's yield_estimators/stop_rules.py into the folder, which puts it in\n"
            "# support/stop_rules.py with the modules it imports\n"
            "from .support.stop_rules import finite_target\n\n"
            "RULE = finite_target(target=1.0)\n"
            "FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop"
        ),
        example={
            "finite_target": {"target": 1.0, "continuation_cost": 0.01, "uncertainty_alpha": 0.05, "time_limit_seconds": None},
            "bounded_quality": {"most": 1.0, "continuation_cost": 0.005, "uncertainty_alpha": 0.05, "time_limit_seconds": None},
            "open_search": {"initial_expectation": 1.0, "score_resolution": 0.035, "time_limit_seconds": None},
        },
        when=_writing_a_stop_rule,
        grader=None,
        measures=(),
    ),
)


def relevant_to_design(facts: Mapping[str, Any]) -> list[dict[str, Any]]:
    """The entries worth showing the designing Episode for these facts (``DESIGN_FACTS``), each with why it is shown
    now, in the form ``relevant`` gives; none when nothing fits."""

    shown = []
    for entry in FOR_DESIGN:
        why = entry.when(facts)
        if why is not None:
            shown.append(
                {
                    "name": entry.name,
                    "kind": entry.kind,
                    "for": entry.what_for,
                    "fits_when": entry.fits_when,
                    "how": entry.how,
                    "example": dict(entry.example),
                    "shown_because": why,
                }
            )
    return shown
