"""What the designing Episode is shown of a failing prebuilt test, and what a search for a test's name answers.

Its goes are made as ``test_design_child`` makes them, with the real file tools acting in a working folder of the
test's own and a scripted model service. In recorded runs a failing test's sentence said what was wrong and not what
the test did; the Episode rewrote the file the sentence named five times, then searched its working folder for the
test's name about ninety times and read paths it made up. The contracts: under the sentence of a failing test, shown
with the part of the file it is about, stand, indented, the lines of what that test saw, with the line it planted among them; a search whose pattern holds the name
of a prebuilt test is answered with what that test does, and every prebuilt test has such an answer; and a search
that names no test is carried out on the files as before.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.folder_tests import TESTS
from gpal.episodic_workflow.episode_support.tells_apart import FOUND_PAIR, planted_findings
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child.messages.internal_summary_parts import OPEN, part_of
from gpal.episodic_workflow.root.design_child.task_search import DOES, told
from tests.gpal.test_design_child import ALL_MET, READ, TINY, design, designing  # noqa: F401
from tests.gpal.test_design_child_steps import TAKES_THE_ROOTS_MESSAGE

FOUND = "WHAT THE TESTS SAY OF IT"
RETURNED = "WHAT YOUR READS, SEARCHES, LOOKUPS AND REPLAYS RETURNED"
# TINY taking the message the root's own code builds, with a fit a run takes, and a summary that keeps how many goes
# were made and nothing any of them returned.
COUNTS_GOES = {
    **TINY,
    "messages/read_from_parent.py": TAKES_THE_ROOTS_MESSAGE,
    "yield_estimator.py": TINY["yield_estimator.py"].replace('"upper": None', '"upper": report.yield_expectation'),
    "messages/internal_summary.py": (
        '"""Where it stands."""\n\n\n'
        "def internal_summary(given, outcomes):\n"
        '    return {"given": given, "outputs": [], "goes": len(outcomes)}\n'
    ),
}


def _section(shown, head, end):
    return shown.split(head, 1)[1].split(end, 1)[0]


def test_under_the_sentence_of_a_failing_test_stand_the_lines_of_what_it_saw(designing):
    outcome = designing.write_all(COUNTS_GOES, ALL_MET)
    entry = outcome["tests"]["results"][FOUND_PAIR]
    assert entry["share"] == 0.0
    (file, sentence), = entry["by_file"].items()
    # The sentence stands with the part of the file it is about, which a go names to show next.
    designing.go({**READ, OPEN: part_of(file)}, ALL_MET)
    designing.go(READ, ALL_MET)
    seen = entry["seen"][file]
    planted = planted_findings(design_task.request_of(designing.given))[0][0]
    assert any(planted in line for line in seen)
    lines = _section(designing.shown(), FOUND, "\n\n").splitlines()
    [at] = [number for number, line in enumerate(lines) if line.startswith(f"  {file}") and line.endswith(sentence)]
    # The lines it saw follow its sentence at once, indented beneath it.
    assert lines[at + 1 : at + 1 + len(seen)] == [f"    {line}" for line in seen]


def test_a_search_for_a_prebuilt_tests_name_is_answered_with_what_that_test_does(designing):
    designing.write_all(TINY, ALL_MET)
    asked = {"choice": "search", "pattern": f"def {FOUND_PAIR}|criteria_carried_in_scripted_goes", "where": "working_folder"}
    outcome = designing.go(asked, ALL_MET)
    designing.go(READ, ALL_MET)

    # Each test the pattern names, in the order of the library's table, and no line of any file.
    named = [match["test"] for match in outcome["found"]["matches"]]
    assert named == [name for name in TESTS if name in asked["pattern"]] == [FOUND_PAIR, "criteria_carried_in_scripted_goes"]
    assert outcome["found"]["count"] == len(named)
    returned = _section(designing.shown(), RETURNED, "\n\n")
    for name in named:
        assert f"prebuilt test {name}: {DOES[name]}" in returned


def test_every_prebuilt_test_has_an_answer_and_every_answer_is_of_a_prebuilt_test():
    for name in TESTS:
        [match] = told(name)
        assert match["test"] == name and match["text"].strip()
    assert set(DOES) <= set(TESTS)


def test_a_search_that_names_no_test_is_carried_out_on_the_files_as_before(designing):
    designing.write_all(TINY, ALL_MET)
    outcome = designing.go({"choice": "search", "pattern": "^FORM =", "where": "folder"}, ALL_MET)

    assert told("^FORM =") == []
    assert outcome["found"]["count"] == 1 and outcome["found"]["matches"][0]["path"].endswith("task.py")
    assert all("test" not in match for match in outcome["found"]["matches"])
