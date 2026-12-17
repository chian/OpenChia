"""The designing Episode's lookup of example Episodes, and its reads and searches among them.

Its goes are made as ``test_design_child`` makes them, with the real file tools, the real lookup pointed at an
examples place of the test's own and a scripted model service. The contracts: a lookup go makes one call of the
lookup and its outcome holds what came back; it changes nothing and the next go's view shows what came back, the
like example before the other; with no example registered the step says so and does not fail; a read in the
examples place reads a registered example's file and a search finds its lines, a read cannot reach above that place,
and nothing is written there; the form's branch for a lookup requires what its check requires, as scripted goes of
the designing Episode show; and the yield estimator counts a lookup as an action.
"""

from __future__ import annotations

import asyncio

import pytest

from gpal.episodic_workflow.episode_support import example_lookup
from gpal.episodic_workflow.episode_support import scripted_goes as scripting
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child.yield_estimator import ACTIONS, actions
from episode_runtime.episode_folder import loaded
from tests.gpal.episode_support.test_example_lookup import _card, register
from tests.gpal.test_design_child import ALL_MET, DESIGN_CHILD_FOLDER, READ, TINY, _message, _write, design, designing, shown_section  # noqa: F401

LIKE = _card("errors_of_tokenizers", title="Error of each tokenizer", subject="held-out error", use_when="measuring an error")
OTHER = _card("lines_with_word", title="Lines that hold a word", use_when="files to count in, on held-out data")
LOOKUP = {"choice": "lookup", "about": "the error of each tokenizer on held-out files"}


@pytest.fixture
def examples(tmp_path, monkeypatch):
    place = tmp_path / "examples"
    monkeypatch.setattr(example_lookup, "EXAMPLES", place)
    return place


def _counted(designing):
    """The lookup as the go is handed it, with every call of it kept."""

    calls = []
    lookup = designing.tools["look_up_examples"]

    async def counted(*args, **kwargs):
        calls.append((args, kwargs))
        return await lookup(*args, **kwargs)

    designing.tools["look_up_examples"] = counted
    return calls


def test_a_lookup_go_makes_one_call_and_the_next_go_is_shown_the_like_example_first(designing, examples):
    register(examples, OTHER, LIKE)
    designing.write_all(TINY, ALL_MET)
    calls = _counted(designing)
    graded = len(designing.service.graded)

    outcome = designing.go(LOOKUP, ALL_MET)
    designing.go(READ, ALL_MET)

    assert calls == [((LOOKUP["about"],), {})]
    assert outcome["did"] == "lookup" and outcome["nothing_done"] is False and "checks" not in outcome
    assert [example["name"] for example in outcome["found"]["examples"]] == ["errors_of_tokenizers", "lines_with_word"]
    # It changed nothing: no grader was asked and the credit held.
    assert len(designing.service.graded) == graded and designing.record[-2]["credit_after"] == designing.record[-2]["credit_before"]
    shown = shown_section(designing.service.chooser_saw[-1], "WHAT YOUR READS, SEARCHES, LOOKUPS AND REPLAYS RETURNED")
    assert outcome["found"]["said"] in shown
    assert shown.index("errors_of_tokenizers") < shown.index("lines_with_word")
    assert "errors_of_tokenizers/task.py" in shown and LIKE["shown_by"] in shown
    tried = shown_section(designing.service.chooser_saw[-1], "WHAT YOU HAVE TRIED")
    # The line names the examples brought back, then how many lessons of the library came with them, if any did.
    [line] = [line for line in tried.splitlines() if "lookup that brought back errors_of_tokenizers, lines_with_word" in line]
    assert ": once; asked about 'the error of each tokenizer" in line


def test_with_no_example_registered_the_lookup_says_so_and_does_not_fail(designing, examples):
    register(examples)

    outcome = designing.go(LOOKUP, ALL_MET)
    designing.go(READ, ALL_MET)

    assert outcome["did"] == "lookup" and outcome["found"]["examples"] == []
    assert outcome["found"]["said"] in designing.shown() and "no example" in outcome["found"]["said"].casefold()


def test_a_read_and_a_search_among_the_examples_take_a_registered_examples_file(designing, examples):
    register(examples, LIKE)

    read = designing.go({"choice": "read", "file": "errors_of_tokenizers/task.py", "where": "examples"}, ALL_MET)
    searched = designing.go({"choice": "search", "pattern": "its summary", "where": "examples"}, ALL_MET)

    assert read["read"]["found"] and "the task of errors_of_tokenizers" in read["read"]["text"]
    assert searched["found"]["count"] == 1
    assert searched["found"]["matches"][0]["path"].endswith("errors_of_tokenizers/messages/internal_summary.py")


@pytest.mark.parametrize("file", ["../outside.txt", "/etc/hostname"])
def test_a_read_among_the_examples_cannot_reach_outside_that_place(designing, examples, file):
    register(examples, LIKE)
    (examples.parent / "outside.txt").write_text("not an example\n", encoding="utf-8")

    outcome = designing.go({"choice": "read", "file": file, "where": "examples"}, ALL_MET)

    assert outcome["did"] == "nothing" and "examples" in outcome["rejected"]["why"]


def test_nothing_is_written_among_the_examples(designing, examples):
    register(examples, LIKE)
    before = {path: path.read_bytes() for path in examples.rglob("*") if path.is_file()}

    for answer in (
        {**_write("errors_of_tokenizers/task.py", "X = 1\n"), "where": "examples"},
        _write("../examples/errors_of_tokenizers/task.py", "X = 1\n"),
        {"choice": "patch", "file": "errors_of_tokenizers/task.py", "old": "the task", "new": "X", "where": "examples"},
    ):
        designing.go(answer, ALL_MET)

    assert {path: path.read_bytes() for path in examples.rglob("*") if path.is_file()} == before


def test_the_lookup_branch_of_the_form_requires_what_its_check_requires(monkeypatch, tmp_path):
    branch = next(each for each in design_task.ANSWER_FORM["anyOf"] if each["properties"]["choice"]["enum"] == ["lookup"])
    assert set(branch["required"]) == set(design_task.REQUIRED_PIECES["lookup"])
    with pytest.raises(Rejection):
        design_task._admit_choice({"choice": "lookup"})

    # Scripted goes of the designing Episode, the model answering from the form alone: the lookup answer is admitted at
    # the first try and its go is carried out with the library's own lookup, finding nothing against the folder.
    for name in ("write", "patch"):
        plain = getattr(scripting._Script, name)
        monkeypatch.setattr(scripting._Script, name, lambda self, *args, _plain=plain: {**_plain(self, *args), "tested": None})
    with loaded(DESIGN_CHILD_FOLDER) as folder:
        made = asyncio.run(scripting.scripted_goes(folder, _message(tmp_path / "designs")))

    [ask] = [ask for each in made["scripted"] for ask in each["asks"] if ask["choice"] == "lookup"]
    assert ask["admitted"] and ask["at_try"] == 1
    assert not [words for words in sum(made["findings"].values(), []) if "lookup" in words or "look_up_examples" in words]


def test_the_yield_estimator_counts_a_lookup_as_an_action(designing, examples):
    register(examples, LIKE)
    designing.write_all(TINY, ALL_MET)
    designing.go(LOOKUP, ALL_MET)

    assert "lookup" in ACTIONS
    assert actions(designing.record)[-1]["outcome"]["did"] == "lookup"
    assert designing.fit()["actions"] == len(designing.record)
