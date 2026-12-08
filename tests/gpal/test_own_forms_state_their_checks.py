"""GPAL's own three Episodes: the form each sends with its ask states what its check of the answer requires.

The root, the designing Episode and the refining Episode each ask their model for one choice, with the form of the
answer as a JSON schema, and then check the answer in code. A check that refuses an answer its form allows refuses
the model for something it was never told. The contracts: for each of the three and each choice its form offers,
the least answer that choice's branch of the form allows, the fullest, and each of the two made the other way at
one place (a piece the form names without requiring it put in or left out, a list at its minimum or one above, an
object of free keys with none or one, a piece of several kinds as another) is admitted, or refused only for the
state of the run; what a check requires that the keywords the forms are written in cannot say is listed here rule
by rule, each still required by the check and still reached by an answer the form allows; and each value the
maker of answers is given, because a form does not say it, is still one the form does not say.

The answers are made here from the form itself, so they follow the forms as they change.
"""

from __future__ import annotations

import copy
from types import SimpleNamespace
from typing import Any, Callable

import pytest

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
from gpal.episodic_workflow.root import task_admit as root_admit
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.refine_child import task as refine_task
from gpal.episodic_workflow.root.task_view import _GoContext
from gpal.episodic_workflow.root.task_words import ONE_MEASUREMENT, USES

# -- answers made from a form ---------------------------------------------------------------------------------------

# The kinds a piece may be when its form names none.
ANY_KIND = ("null", "string", "number", "boolean", "array", "object")


def for_choice(form: dict[str, Any], choice: str) -> dict[str, Any]:
    """The form as it stands for one choice: the pieces every answer gives, with those of the choice's own branch."""

    branch = next(each for each in form["anyOf"] if choice in each["properties"]["choice"]["enum"])
    return {
        "type": "object",
        "properties": {**form["properties"], **branch["properties"], "choice": {"enum": [choice]}},
        "required": [*form["required"], *branch.get("required", ())],
    }


class Maker:
    """Makes a value a form allows: the least, or the ``fullest``, made the other way at the one place ``other``.

    The least holds only the pieces the form requires, each list and each object of free keys with the fewest
    entries, each text at its minimum length, each piece of several kinds as the first. The fullest holds every
    piece the form names, and at least one entry in each list and each object of free keys. A place is where a
    form leaves a choice, said as (path, what): a piece put in or left out ("piece"), a list at its minimum or one
    above ("list"), an object of free keys with none or one ("keys"), a piece as another of its kinds (the kind).
    ``places`` gathers every place met; ``given`` holds, by path, a value to take as it is.
    """

    def __init__(self, fullest: bool, other: tuple[str, str] | None = None, given: dict[str, Any] | None = None) -> None:
        self.fullest, self.other, self.given = fullest, other, given or {}
        self.places: set[tuple[str, str]] = set()

    def _other_way(self, path: str, what: str) -> bool:
        self.places.add((path, what))
        return self.other == (path, what)

    def made(self, schema: dict[str, Any], path: str = "") -> Any:
        if path in self.given:
            return copy.deepcopy(self.given[path])
        if "enum" in schema:
            return schema["enum"][0]
        kinds = schema.get("type", ANY_KIND)
        kinds = [kinds] if isinstance(kinds, str) else list(kinds)
        kind = next((kind for kind in kinds[1:] if self._other_way(path, kind)), kinds[0])
        if kind == "object":
            return self._object(schema, path)
        if kind == "array":
            fewest = schema.get("minItems", 0)
            count = max(fewest, 1) if self.fullest else fewest
            if self._other_way(f"{path}[]", "list"):
                count = fewest + 1 if count == fewest else fewest
            return [self.made(schema.get("items", {}), f"{path}[]") for _ in range(count)]
        if kind == "string":
            return "x" * schema.get("minLength", 0)
        # A number is 1: these forms have no keyword for a number's range, so 0 would try what no form here can say.
        return {"number": 1, "integer": 1, "boolean": False}.get(kind)

    def _object(self, schema: dict[str, Any], path: str) -> dict[str, Any]:
        named, required = schema.get("properties", {}), schema.get("required", ())
        value = {}
        for name in dict.fromkeys([*named, *required]):
            where = f"{path}.{name}" if path else name
            if name in required or self.fullest != self._other_way(where, "piece"):
                value[name] = self.made(named.get(name, {}), where)
        if not named and self.fullest != self._other_way(path, "keys"):
            value["x"] = 1
        return value


# What the maker is given, by path, because the form does not say it and every answer made would break it. A
# measure's target stands on the better side of its without_work (1, with "better" the first of its words), which
# is a rule between two pieces and no keyword says it. The refining Episode's "why" is not empty: a keyword could
# say that, but its form is the one the library's form_and_check makes, which gives text no minimum length while
# its check counts empty text as missing.
GIVEN: dict[tuple[str, str], dict[str, Any]] = {
    ("root", "name_measures"): {"measures[].target": 2},
    ("refine_child", "try"): {"why": "x"},
    ("refine_child", "test"): {"why": "x"},
}


def answers(episode: str, choice: str, without: str | None = None) -> list[tuple[str, dict[str, Any]]]:
    """Each answer tried for one choice, with what it is: the least and the fullest its form allows, and each of the
    two made the other way at one place. ``without`` names a path whose given value the maker is not given."""

    given = {path: value for path, value in GIVEN.get((episode, choice), {}).items() if path != without}
    schema, tried = for_choice(EPISODES[episode][0], choice), []
    for fullest, base in ((False, "the least"), (True, "the fullest")):
        maker = Maker(fullest, given=given)
        tried.append((base, maker.made(schema)))
        tried += [(f"{base}, the other way at {place}", Maker(fullest, place, given).made(schema)) for place in sorted(maker.places)]
    kept: list[tuple[str, dict[str, Any]]] = []
    for what, answer in tried:
        if all(answer != earlier for _, earlier in kept):
            kept.append((what, answer))
    return kept


# -- the three Episodes ---------------------------------------------------------------------------------------------


def _texts(value: Any) -> list[str]:
    if isinstance(value, (dict, list)):
        return [text for each in (value.values() if isinstance(value, dict) else value) for text in _texts(each)]
    return [value] if isinstance(value, str) and value else []


def _whole_numbers(value: Any) -> list[int]:
    if isinstance(value, (dict, list)):
        return [number for each in (value.values() if isinstance(value, dict) else value) for number in _whole_numbers(each)]
    return [value] if isinstance(value, int) and not isinstance(value, bool) else []


def root_run(answer: dict[str, Any], holding: bool) -> _GoContext:
    """A run of the root for ``answer`` to be given in: one that holds nothing, or, ``holding``, one that holds
    everything the answer names (its statement every text of it, and each text an Episode built, a measure, a truth,
    a limit of uses and an item; each whole number the go of a command carried out, which printed the statement;
    each Episode with a run behind it, but for one a refine gives a "run" for) and nothing the answer makes new (the
    measures a name_measures names, the items a note names, the name a design gives)."""

    names = sorted(set(_texts(answer))) if holding else []
    statement = " ".join(names) or "a task"
    summary = internal_summary({"task": statement}, [])
    choice = answer["choice"]
    if choice != "name_measures":
        summary["measures"] = [{"name": name} for name in names]
    summary["limits"] = [{"name": name, "unit": USES} for name in names]
    summary["truths"] = [{"name": name, "limit": None} for name in names]
    if choice != "note":
        summary["situation"] = [{"name": name, "spends": None} for name in names]
    goes = sorted(set(_whole_numbers(answer))) if holding else []
    summary["carried_out"] = [{"go": go, "command": "", "output": statement, "truth": answer.get("truth"), "exit_code": 0} for go in goes]
    built = {name: {} for name in names if not (choice == "design" and name == answer.get("name"))}
    last_run = None if "run" in answer else {"message": {}}
    children = SimpleNamespace(names=lambda: sorted(built), last_run=lambda name: last_run if name in built else None, folder="")
    return _GoContext(summary, {}, children, built, 0.0)


# Each Episode by name: the form it sends, and its check of an answer in a run that holds nothing or, ``holding``,
# everything the answer names. Only the root's check reads the run.
EPISODES: dict[str, tuple[dict[str, Any], Callable[[dict[str, Any], bool], Any]]] = {
    "root": (root_admit.CHOICE_SCHEMA, lambda answer, holding: root_admit._admitter(root_run(answer, holding))(answer)),
    "design_child": (design_task.ANSWER_FORM, lambda answer, holding: design_task._admit_choice(answer)),
    "refine_child": (refine_task.FORM, lambda answer, holding: refine_task.admit(answer)),
}
CHOICES = [(episode, choice) for episode, (form, _) in EPISODES.items() for choice in form["properties"]["choice"]["enum"]]


def refused(episode: str, answer: dict[str, Any], holding: bool) -> Rejection | None:
    """Why the Episode's check refuses ``answer``, or None when it admits it."""

    try:
        EPISODES[episode][1](copy.deepcopy(answer), holding)
    except Rejection as rejection:
        return rejection
    return None


# -- what the keywords of the forms cannot say ----------------------------------------------------------------------


def _entries(answer: dict[str, Any], part: str) -> list[dict[str, Any]]:
    """The entries of a list piece of an answer that are objects; none when it is left out."""

    return [each for each in answer.get(part) or () if isinstance(each, dict)]


def _names_twice(answer: dict[str, Any], *parts: str, name: str = "name") -> bool:
    """Whether two entries of one of the lists hold the same name."""

    listed = [[each.get(name) for each in _entries(answer, part)] for part in parts]
    return any(given in names[:place] for names in listed for place, given in enumerate(names))


def _names_no_other(answer: dict[str, Any], part: str, piece: str, named: list[Any]) -> bool:
    """Whether an entry's piece is a name that is none of ``named``."""

    return any(isinstance(each.get(piece), str) and each[piece] and each[piece] not in named for each in _entries(answer, part))


def _limits_of_uses(answer: dict[str, Any]) -> list[Any]:
    return [limit.get("name") for limit in _entries(answer, "limits") if limit.get("unit") == USES]


def _no_item_says_where_from(answer: dict[str, Any]) -> bool:
    items = _entries(answer, "items")
    return bool(items) and all(item.get("quoted_from_task") is None and item.get("seen_in") is None for item in items)


def _lacks_a_measurement(answer: dict[str, Any]) -> bool:
    tests = [(entry, TESTS.get(entry.get("test", ONE_MEASUREMENT))) for entry in _entries(answer, "entries")]
    return any(test is not None and any(name not in entry for name in test.measures) for entry, test in tests)


def _pair_of_more(answer: dict[str, Any]) -> bool:
    pairs = [pair for part in ("unrelated_pairs", "better_pairs", "filled_pairs") for pair in answer.get(part) or ()]
    return any(isinstance(pair, list) and len(pair) > 2 for pair in pairs)


# What each Episode's check requires of an answer that the keywords its form is written in (type, enum, required,
# properties, items, minItems, minLength) cannot say and that some answer made here breaks: for each choice, each
# rule with whether an answer breaks it. The check alone says these, so an answer that breaks one is refused and
# the form could not have said so.
NOT_SAID: dict[tuple[str, str], dict[str, Callable[[dict[str, Any]], bool]]] = {
    ("root", "name_measures"): {
        "the names within a list differ (a rule between entries)": lambda answer: _names_twice(
            answer, "measures", "conditions", "limits", "truths"
        ),
        "a truth's limit is a limit of uses named with it (a rule between pieces)": lambda answer: _names_no_other(
            answer, "truths", "limit", _limits_of_uses(answer)
        ),
    },
    ("root", "note"): {'an item gives "quoted_from_task" or "seen_in" (one of two pieces)': _no_item_says_where_from},
    ("root", "design"): {
        "every need has a name of its own (a rule between entries)": lambda answer: _names_twice(answer, "needs"),
        "a need's measure is one the Episode scores for (a rule between pieces)": lambda answer: isinstance(answer.get("scores_for"), list)
        and _names_no_other(answer, "needs", "measure", answer["scores_for"]),
    },
    ("root", "run"): {"each Episode is named once (a rule between entries)": lambda answer: _names_twice(answer, "runs", name="episode")},
    ("root", "enter"): {"an entry gives the measurements of its test (a piece required by another's value, in a list)": _lacks_a_measurement},
    ("design_child", "check"): {
        "a pair is no more than two (no maxItems)": _pair_of_more,
        '"records" holds at least one kind (no minProperties)': lambda answer: answer.get("records") == {},
    },
    ("refine_child", "try"): {'"settings" names at least one setting (no minProperties)': lambda answer: answer.get("settings") == {}},
}


def _broken(episode: str, choice: str, answer: dict[str, Any]) -> list[str]:
    return [rule for rule, breaks in NOT_SAID.get((episode, choice), {}).items() if breaks(answer)]


@pytest.mark.parametrize(("episode", "choice"), CHOICES)
def test_every_answer_the_form_allows_is_admitted_or_refused_only_for_the_state_of_the_run(episode, choice):
    within = [(what, answer) for what, answer in answers(episode, choice) if not _broken(episode, choice, answer)]
    assert within, "no answer the form allows keeps what the form cannot say, so nothing was tried"
    for what, answer in within:
        refusal = refused(episode, answer, holding=False)
        # A refusal about the run's state is let through, since no form can know the run. It is told from one for
        # shape by giving the answer again in a run that holds everything it names: there only shape is refused.
        if refusal is not None:
            refusal = refused(episode, answer, holding=True)
        assert refusal is None, f"{what}: the form allows {answer}, which is refused for its shape: {refusal}"


@pytest.mark.parametrize(("episode", "choice"), sorted(NOT_SAID))
def test_what_a_form_cannot_say_is_still_required_by_the_check_and_reached_by_an_answer_the_form_allows(episode, choice):
    breaking = [(answer, _broken(episode, choice, answer)) for _, answer in answers(episode, choice)]
    for rule in NOT_SAID[(episode, choice)]:
        assert any(rule in broken for _, broken in breaking), f"no answer the form allows breaks: {rule}"
    for answer, broken in breaking:
        if broken:
            assert refused(episode, answer, holding=True) is not None, f"{answer} breaks {broken} and is admitted"


@pytest.mark.parametrize(("episode", "choice", "path"), [(*chosen, path) for chosen, given in GIVEN.items() for path in given])
def test_what_the_maker_is_given_is_still_what_the_form_does_not_say(episode, choice, path):
    left_to_the_form = [answer for _, answer in answers(episode, choice, without=path) if not _broken(episode, choice, answer)]
    assert any(refused(episode, answer, holding=True) is not None for answer in left_to_the_form)
