"""The library describes itself, and an entry is shown only when what the Episode holds makes it worth showing."""

from __future__ import annotations

from gpal.episodic_workflow.episode_support import library_entries, statistical_tests
from gpal.episodic_workflow.episode_support.library_entries import ENTRIES, relevant

REPEATS = {"scores_over_splits", "average_of_repeats", "one_more_run"}


def _names(facts):
    return {entry["name"] for entry in relevant(facts)}


def test_with_nothing_in_hand_nothing_is_shown():
    assert relevant({}) == []
    assert relevant({"last_enter_singles": {}, "last_report_unused": [], "share_measures": ["error"], "used": []}) == []
    # One single measurement on a measure that is no share is the whole of what there is: nothing to add to it yet.
    assert relevant({"last_enter_singles": {"designs_found": 1}, "share_measures": []}) == []


def test_a_second_single_measurement_on_a_measure_brings_the_tests_of_repeats_and_names_the_measure():
    shown = relevant({"last_enter_singles": {"error_on_heldout": 3, "other": 1}})
    assert {entry["name"] for entry in shown} == REPEATS
    assert all("error_on_heldout" in entry["shown_because"] and "other" not in entry["shown_because"] for entry in shown)


def test_a_childs_numbers_that_came_together_and_were_not_taken_bring_the_tests_of_repeats_and_name_the_child():
    shown = relevant({"last_report_unused": [{"episode": "fit_model", "numbers": 5}]})
    assert {entry["name"] for entry in shown} == REPEATS
    assert all("fit_model" in entry["shown_because"] and "5 numbers" in entry["shown_because"] for entry in shown)
    assert relevant({"last_report_unused": [{"episode": "fit_model", "numbers": 1}]}) == []


def test_the_test_of_shares_is_shown_only_for_a_measure_that_could_be_a_share():
    # A measure that runs from 0 to 1 was just given one number: the test of a count out of a number tried is shown.
    (shown,) = relevant({"last_enter_singles": {"files_passing_share": 1}, "share_measures": ["files_passing_share"]})
    assert shown["name"] == "count_out_of" and "files_passing_share" in shown["shown_because"]
    # A measure that is a count (its target is 7) is never offered a test whose value is a share.
    assert "count_out_of" not in _names({"last_enter_singles": {"designs_above_2": 1}, "share_measures": ["ndcg_at_20"]})
    assert "count_out_of" not in _names({"last_enter_singles": {"designs_above_2": 4}, "share_measures": []})


def test_every_test_of_the_library_describes_itself():
    described = {entry.name for entry in ENTRIES if entry.kind == "test"}
    assert set(statistical_tests.TESTS) <= described
    assert len(described) == len([entry for entry in ENTRIES if entry.kind == "test"])  # no name twice


def test_each_entrys_example_is_one_its_own_grader_fills_a_whole_sheet_from():
    for entry in ENTRIES:
        # The example is in the form the entry says, and names exactly the measurements its grader takes.
        assert entry.example["test"] == entry.name and entry.name in entry.how
        assert set(entry.example) == {"measure", "test", *entry.measures}
        assert all(f'"{measure}"' in entry.how for measure in entry.measures)
        sheet = entry.grader(*(entry.example[measure] for measure in entry.measures))
        assert sheet["test"] == entry.name and sheet["value"] is not None


def test_what_is_shown_says_what_it_is_for_when_it_fits_how_it_is_used_and_why_now():
    facts = {"last_enter_singles": {"share": 2}, "share_measures": ["share"]}
    shown = relevant(facts)
    assert {entry["name"] for entry in shown} == REPEATS | {"count_out_of"}
    for entry in shown:
        assert all(entry[part] for part in ("name", "kind", "for", "fits_when", "how", "example", "shown_because"))


def test_the_tests_that_look_alike_are_told_apart_by_when_each_fits():
    fits = {entry.name: entry.fits_when for entry in ENTRIES}
    # Fold scores share their fitting data; fresh runs do not. The average closes in; one run does not.
    assert "not independent" in fits["scores_over_splits"] and "randomness of its own" in fits["average_of_repeats"]
    assert "closes in" in fits["average_of_repeats"] and "does not close in" in fits["one_more_run"]
    # A share and a count are told apart where the test of shares says when it fits.
    assert "itself a count" in fits["count_out_of"]
    assert len(set(fits.values())) == len(fits)


def test_a_fact_the_module_does_not_name_changes_nothing():
    facts = {"last_enter_singles": {"error": 2}}
    assert relevant({**facts, "something_else": [1, 2, 3], "unentered": {"go": 2, "numbers": 5, "alike": 5}}) == relevant(facts)
    # Every fact a condition reads is one the module names for whoever works the facts out.
    assert all(name in library_entries.FACTS for name in ("last_enter_singles", "last_report_unused", "share_measures", "used"))


def test_a_test_already_used_is_not_shown_again_and_the_others_that_fit_still_are():
    facts = {"last_enter_singles": {"error": 2}}
    assert _names({**facts, "used": ["scores_over_splits"]}) == REPEATS - {"scores_over_splits"}
    assert relevant({**facts, "used": [entry.name for entry in ENTRIES]}) == []


def test_the_ready_stop_rules_are_shown_to_the_designer_until_its_stop_rule_binds_one():
    from gpal.episodic_workflow.episode_support.library_entries import FOR_DESIGN, relevant_to_design
    from gpal.episodic_workflow.episode_support.stop_rules import RULES, bound_rule

    (entry,) = FOR_DESIGN
    own = 'FORMULA = "mine"\nSETTINGS = {"worth": 0.5}\n'
    assert [shown["name"] for shown in relevant_to_design({"stop_rule_file": None})] == [entry.name]
    assert [shown["name"] for shown in relevant_to_design({"stop_rule_file": own})] == [entry.name]
    assert relevant_to_design({"stop_rule_file": entry.how}) == []
    # What it says to write binds a rule of the library, every rule it names is one, and each example builds its rule.
    assert bound_rule(entry.how) is not None
    assert set(entry.example) == set(RULES)
    assert all(f"{name}(" in entry.fits_when for name in RULES)
    for name, numbers in entry.example.items():
        assert RULES[name](**numbers).SETTINGS == numbers
