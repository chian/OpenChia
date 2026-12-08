"""What a claim is about and what an item of the situation can show, as the root admits, credits, shows and hands them on.

A real run answered a literature question from statements of other studies than the one the question named, and
nothing in the root asked which particular thing the answer had to be about. The contracts here: a claim keeps, as
the model gave them, the particular thing it concerns ("about") and each condition the statement puts on what
counts, and one without "about", or whose words the statement does not hold, is kept, those parts unpaid; an item
keeps what it can show for each claim, what it covers and what it leaves out as given, and sussing credit pays only
for the entries whose words code finds, in the statement or in what its "seen_in" command printed, the outcome
saying of each other where code looked; sussing credit does not rise for the same part again; the view shows them
beside each claim and item; a design or run that concerns a claim carries its "about" and "conditions" under
"given", and the needs go as the model named them, a part a need carries beyond its own left behind.
"""

from __future__ import annotations

import json

import pytest

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_CHILD, msg_to_child
from gpal.episodic_workflow.root.credit import PARTS_FOUND
from gpal.episodic_workflow.root.task_admit import PARTS_NOT_FOUND, _admitter
from gpal.episodic_workflow.root.task_view import _GoContext

ASKED = "How many otters did the 2015 survey of Mill Brook count, counting only adults seen by day?"
JUDGED = "The result is judged on the count the survey reports."
OFFERED = "You can search the survey reports with python tools/search.py."
TASK = f"{ASKED} {JUDGED} {OFFERED}"
CLAIM = {
    "name": "otter_count",
    "meaning": "the count of otters the 2015 survey of Mill Brook reports",
    "better": "higher",
    "without_work": 0.0,
    "target": 1.0,
    "change_that_matters": 1.0,
    "weight": 1,
    "quoted_from_task": JUDGED,
    "about": ["the 2015 survey of Mill Brook"],
    "conditions": [
        {"name": "adults_only", "quoted_from_task": "counting only adults"},
        {"name": "by_day", "quoted_from_task": "seen by day"},
    ],
}
BARE = {key: value for key, value in CLAIM.items() if key not in ("about", "conditions")}
HELP = "python tools/search.py --help"
# What the search tool's own help printed: what it searches and what it leaves out.
PRINTED = "usage: search.py WORDS [--help]\nSearches report titles and years.\nDoes not search the text of a report.\n"
SEARCH = {
    "name": "search",
    "kind": "tool",
    "what": "searches the survey reports by title",
    "how": 'python tools/search.py "<words>"',
    "mark": "tools/search.py",
    "quoted_from_task": OFFERED,
    "seen_in": {"go": 2, "text": "Searches report titles and years."},
    "spends": None,
}
CAN_SHOW = {"claim": "otter_count", "shows": "identifies", "quoted": "Searches report titles"}


class Children:
    folder = "/nonexistent/built"

    def names(self):
        return []

    def goes(self, name):
        raise LookupError(name)

    def last_run(self, name):
        return None


def _naming(*claims):
    return {"choice": "name_claims", "why": "the statement says so", "claims": list(claims), "how_hard": "medium"}


def _context(outcomes):
    return _GoContext(internal_summary({"task": TASK}, outcomes), {}, Children(), {}, 10.0)


def _admitted(outcomes, choice):
    """What the root's admitter takes of ``choice`` after ``outcomes``, as the go's outcome records it."""
    return {**_admitter(_context(outcomes))(choice), "at": 0.0}


def _helped():
    """Claims named, then the search tool's help carried out at go 2."""
    named = _admitted([], _naming(CLAIM))
    carried = {"choice": "carry_out", "why": "its help", "command": HELP, "truth": None, "spends": None, "exit_code": 0, "output": PRINTED, "at": 1.0}
    return [named, carried]


def _note(*items):
    return {"choice": "note", "why": "what the task provides", "items": list(items)}


# -- what a claim is about and its conditions --------------------------------------------------------------------


def test_a_claim_without_about_is_kept_and_one_with_it_is_kept_with_its_conditions():
    bare = _admitted([], _naming(BARE))
    assert bare["claims"][0]["about"] == [] and bare["claims"][0]["conditions"] == [] and PARTS_FOUND not in bare["claims"][0]

    named = _admitted([], _naming(CLAIM))
    assert named["claims"][0]["about"] == CLAIM["about"] and named["claims"][0]["conditions"] == CLAIM["conditions"]
    assert named["claims"][0][PARTS_FOUND] == ["about[0]", "conditions[0]", "conditions[1]"]
    # A statement that puts no condition gives an empty list, and the claim is kept.
    kept = _admitted([], _naming({**CLAIM, "conditions": []}))
    assert kept["claims"][0]["conditions"] == []


def test_words_the_statement_does_not_hold_are_kept_unpaid_and_where_code_looked_is_said():
    wrong = {**CLAIM, "about": ["the 2016 survey of Mill Brook"], "conditions": [{"name": "by_night", "quoted_from_task": "seen by night"}]}
    named = _admitted([], _naming(wrong))
    [claim] = named["claims"]
    assert claim["about"] == wrong["about"] and claim["conditions"] == wrong["conditions"] and PARTS_FOUND not in claim
    assert {each["part"] for each in named[PARTS_NOT_FOUND]} == {"about[0]", "conditions[0]"}
    assert all("task statement" in each["why"] for each in named[PARTS_NOT_FOUND])
    assert root_credit.credit({"claims": [claim], "rows": [], "truths": [], "situation": []}) == 0.0


def test_a_condition_named_twice_is_refused():
    twice = {**CLAIM, "conditions": [CLAIM["conditions"][0], {**CLAIM["conditions"][1], "name": "adults_only"}]}
    with pytest.raises(Rejection) as refused:
        _admitted([], _naming(twice))
    assert refused.value.where == "claims[0].conditions"


# -- what an item can show, covers and leaves out ---------------------------------------------------------------


def test_an_items_parts_are_kept_as_given_and_only_the_entries_whose_words_are_found_are_paid():
    item = {
        **SEARCH,
        "can_show": [CAN_SHOW, {"claim": "speed", "shows": "result", "quoted": "Searches report titles"}],
        "covers": ["report titles and years"],
        "leaves_out": ["Does not search the text of a report", "Leaves out the figures"],
    }
    noted = _admitted(_helped(), _note(item))
    kept = noted["noted"][0]

    # Every part stays as given; the entries whose words the statement or the seen_in command's output holds are found.
    assert {part: kept[part] for part in ("can_show", "covers", "leaves_out")} == {part: item[part] for part in ("can_show", "covers", "leaves_out")}
    assert kept[PARTS_FOUND] == ["can_show[0]", "covers[0]", "leaves_out[0]"]
    left = {each["part"]: each["why"] for each in noted[PARTS_NOT_FOUND]}
    assert set(left) == {"can_show[1]", "leaves_out[1]"}
    assert "otter_count" in left["can_show[1]"]
    assert "task statement" in left["leaves_out[1]"] and "go 2" in left["leaves_out[1]"]
    # An entry whose words were not found adds nothing; one whose words were found adds sussing credit.
    unfound = _admitted(_helped(), _note({**SEARCH, "leaves_out": ["Leaves out the figures"]}))
    found = _admitted(_helped(), _note({**SEARCH, "leaves_out": ["Does not search the text of a report"]}))
    bare = _admitted(_helped(), _note(SEARCH))

    def held(noted):
        return internal_summary({"task": TASK}, [*_helped(), noted])["held"]

    assert held(unfound) == held(bare) < held(found)


def test_words_that_stand_in_the_command_itself_do_not_show_what_an_item_can_do():
    item = {**SEARCH, "covers": ["--help"]}
    noted = _admitted(_helped(), _note(item))
    assert noted["noted"][0]["covers"] == ["--help"] and PARTS_FOUND not in noted["noted"][0]
    assert noted[PARTS_NOT_FOUND][0]["part"] == "covers[0]"


def test_sussing_credit_rises_with_each_checked_part_and_not_for_the_same_part_again():
    def credit(outcomes):
        return internal_summary({"task": TASK}, outcomes)["held"]

    bare = [_admitted([], _naming(BARE))]
    about_only = [_admitted([], _naming({**CLAIM, "conditions": []}))]
    goes = _helped()
    assert credit(bare) < credit(about_only) < credit(goes[:1])

    noted = goes + [_admitted(goes, _note(SEARCH))]
    shown = noted + [_admitted(noted, _note({**SEARCH, "can_show": [CAN_SHOW]}))]
    assert credit(goes) < credit(noted) < credit(shown)
    assert shown[-1]["parts_added"] == [{"name": "search", "can_show": [CAN_SHOW], PARTS_FOUND: ["can_show[0]"]}]
    # Naming the same part again adds nothing: the item already holds it, and the sussing go is refused.
    with pytest.raises(Rejection) as refused:
        _admitted(shown, _note({**SEARCH, "can_show": [CAN_SHOW]}))
    assert "does not hold yet" in refused.value.detail
    assert internal_summary({"task": TASK}, shown)["situation_sheet"]["a_part_adds"] > 0


# -- what the root is shown and hands on ------------------------------------------------------------------------


def test_the_view_shows_what_each_claim_is_about_and_what_each_item_can_show_and_leaves_out(tmp_path):
    goes = _helped()
    goes.append(_admitted(goes, _note({**SEARCH, "can_show": [CAN_SHOW], "leaves_out": ["Does not search the text of a report"]})))
    summary = internal_summary({"task": TASK}, goes)
    text = root_view.view(summary, Children(), 20.0, 6000, tmp_path / "saved").under(None)
    shown = json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])

    assert shown["claims"][0]["about"] == CLAIM["about"] and shown["claims"][0]["conditions"] == CLAIM["conditions"]
    assert shown["situation"][0]["can_show"] == [CAN_SHOW]
    assert shown["situation"][0]["leaves_out"] == ["Does not search the text of a report"]


NEED = {"name": "count", "what": "the count", "for": "to answer"}


def _design(outcomes, **parts):
    return _admitter(_context(outcomes))({"choice": "design", "why": "w", "name": "Counter", "settle": "s", "needs": [NEED], "known": "k", **parts})


def test_a_design_concerning_a_claim_carries_its_parts_and_its_needs_as_named():
    goes = _helped()
    chosen = _design(goes)
    assert chosen["needs"] == [NEED]

    request = {**{piece: chosen[piece] for piece in ("name", "settle", "needs", "known")}, "directory": "/tmp/built"}
    message = msg_to_child(DESIGN_CHILD, _context(goes).summary, request)
    assert message["given"]["claims"] == [{part: CLAIM[part] for part in ("name", "meaning", "about", "conditions")}]


def test_a_need_that_carries_a_form_does_not_refuse_the_design_and_the_form_is_not_passed_on():
    chosen = _admitter(_context(_helped()))(
        {"choice": "design", "why": "w", "name": "Counter", "settle": "s", "known": "k", "needs": [{**NEED, "form": "table"}]}
    )
    assert chosen["needs"] == [NEED]


def test_every_run_of_an_episode_built_for_a_claim_is_given_its_about_and_conditions():
    goes = _helped()
    chosen = _design(goes)
    request = {**{piece: chosen[piece] for piece in ("name", "settle", "needs", "known")}, "directory": "/tmp/built"}
    designed = {"choice": "design", "why": "w", "episode": "Counter", "commissioned": [{"child": DESIGN_CHILD, "request": request, "taken": {"found": {}}}], "at": 3.0}
    summary = internal_summary({"task": TASK}, [*goes, designed])

    message = msg_to_child("Counter", summary, {"settle": "count", "for": "answer", "given": {}})
    assert message["given"]["claims"] == [{part: CLAIM[part] for part in ("name", "meaning", "about", "conditions")}]
    assert message["given"]["needs"] == [NEED] and message["asked"] == [NEED["name"]]
    assert CLAIM["name"] in message["for"]
    # The claims of an Episode built for none are not handed, nor named in what its report is for.
    request_for_none = {**request, "name": "Planner", "rows_for": []}
    planned = {**designed, "episode": "Planner", "commissioned": [{"child": DESIGN_CHILD, "request": request_for_none, "taken": {"found": {}}}]}
    summary = internal_summary({"task": TASK}, [*goes, planned])
    plan = msg_to_child("Planner", summary, {"settle": "plan", "for": "x", "given": {}})
    assert "claims" not in plan["given"] and CLAIM["name"] not in plan["for"]


def test_the_credit_says_what_a_claims_parts_and_an_items_can_show_add():
    [claim] = _admitted([], _naming(CLAIM))["claims"]
    named = {"claims": [claim], "rows": [], "truths": [], "situation": []}
    bare = {**named, "claims": [BARE]}
    assert root_credit.credit(bare) == 0.0 < root_credit.credit(named)
    sheet = root_credit.situation(named)
    assert sheet["claims"] == [{"name": "otter_count", "weight": 3 * root_credit.SETTINGS["part"], "parts": 3}]
