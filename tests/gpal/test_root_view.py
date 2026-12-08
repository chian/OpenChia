"""What the root Episode's model is shown: what its next choice needs, and no more.

These cases build long runs from made-up outcomes folded by the root's own
``internal_summary`` (rows filled by the real statistical tests through
``entered``), and drive the real root folder through the real runner with a
scripted model service for the refusal.

The contracts: whatever the length of the history, the task statement, the
claims, limits, truths, each claim's sheet in compact form, the ways with
their forecast and the last go are whole; a carried-out command older than the
latest three is one line, with its go, the start of its command and its exit
code, and what it printed is not shown; a row is one line with no sheet; a
design shows how many checks passed of how many, how many principles each
element follows and violations it holds, and only the questions answered
against it with what is wrong, never a quoted line; a built Episode that has not run says so; over a
made-up history of 300 goes the view grows by no more than a few hundred
characters a go; when even the compact view is longer than the size it is to
be brought under, it is shown shorter, every place shown shorter saying so and
how to see it whole again, and a view that fits is the whole view unchanged;
the "design" line is marked "estimate_only" only while no Episode has been
designed; and
a refusal of the view as too long is a go that did nothing, after which
the next go, and the go a continued run makes again, is shown a view under a
smaller size, while a refusal that is not about length still fails the root's
run.
"""

from __future__ import annotations

import asyncio
import json
import time
from types import SimpleNamespace

import pytest

from episode_runtime.folder_runner import continue_tree, run_tree
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.episode_support import clock
from gpal.episodic_workflow.episode_support.model_asking import RequestRefused
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_CHILD
from gpal.run import ROOT_FOLDER, root_message, supplies_for
from llm_call_library.transport import REFUSED_REQUEST, ModelCallFailed, ModelTransportResponse

JUDGED = "The result is judged on the error on the held-out files."
SUBMITS = "You may submit to the scorer at most 3 times."
SCORED = "Each submission is scored on the held-out files and its error is returned."
HOURS = "You have 2 hours."
TASK = f"Build a tokenizer for the files in data/. {JUDGED} {SUBMITS} {SCORED} {HOURS}"
CLAIM = {
    "name": "error_on_heldout",
    "meaning": "the error of the tokenizer on the held-out files",
    "better": "lower",
    "without_work": 1.0,
    "target": 0.15,
    "change_that_matters": 0.01,
    "weight": 1,
    "quoted_from_task": JUDGED,
    "about": ["the held-out files"],
    "conditions": [],
}
SUBMISSIONS = {"name": "submissions", "what": "submissions to the scorer", "unit": "uses", "amount": 3, "quoted_from_task": SUBMITS}
TIME = {"name": "time", "what": "the time allowed", "unit": "seconds", "amount": 7200, "quoted_from_task": HOURS}
SCORER = {"name": "scorer", "what": "the error of a submission", "claim": "error_on_heldout", "limit": "submissions", "quoted_from_task": SCORED}
NAMING = {"choice": "name_claims", "why": "from the statement", "claims": [CLAIM], "limits": [SUBMISSIONS, TIME], "truths": [SCORER], "how_hard": "hard"}
ELEMENTS = ("goal", "task", "credit", "yield_estimator", "messages", "always_holds", "fit")
TEXT_CHARS = 6000


class Children:
    """The children a go is handed, of a root that has built no folder it can still find."""

    def __init__(self, folder):
        self.folder = str(folder)

    def names(self):
        return []

    def goes(self, name):
        raise LookupError(name)


def _output(go):
    """What a carried-out command printed: hundreds of lines, the same length for every go."""

    return "".join(f"go {go:04d} line {line:04d}: " + "x" * 30 + "\n" for line in range(150))


def _sheet(element, design):
    """An element's sheet in the graders' form: two principles followed, quoting long lines, one not followed, and a
    violation not found."""

    def question(number, kind, answer, counts):
        quoted = answer == "yes"
        return {
            "question": f"question {number} of {element}?",
            "kind": kind,
            "about": f"{element}.py",
            "by": "grader",
            "answer": answer,
            "file": f"{element}.py" if quoted else None,
            "quote": f"# design {design}, {element}, line {number}: " + "q" * 150 if quoted else None,
            "quote_found": True if quoted else None,
            "found_as": "as written" if quoted else None,
            "not_found": None,
            "why": "the quoted lines say so" if counts else f"what {element} lacks in design {design}",
            "counts": counts,
        }

    questions = [question(1, "principle", "yes", True), question(2, "principle", "yes", True), question(3, "principle", "no", False),
                 question(4, "violation", "no", True)]
    return {"element": element, "questions": questions, "principles": {"followed": 2, "of": 3}, "violations": {"found": 0, "of": 1},
            "unproven": 0, "met": 3, "of": 4, "share": 3 / 4, "failed": None, "kept": False}


def _design(go, name):
    found = {
        "episode": name,
        "checks": {"it_loads": {"passed": True, "tried": name, "seen": "it loads", "reason": "it loads"}},
        "sheets": {element: _sheet(element, name) for element in ELEMENTS},
        "scoring": {"credit": 1.2, "most": 2.0},
    }
    request = {"name": name, "settle": "which tokenizer", "needs": [{"name": "error", "what": "its error", "for": "to choose"}], "known": "data/"}
    taken = {"found": found, "not_settled": {}, "needs": []}
    return {"choice": "design", "why": "a question", "episode": name, "commissioned": [{"child": DESIGN_CHILD, "request": request, "taken": taken}]}


SCORES = [0.21, 0.18, 0.24, 0.2, 0.23]


def _long_run(goes):
    """The outcomes of a long run: claims named, then in every eight goes six commands carried out, an enter from the
    first of them, and a design."""

    outcomes = [{**NAMING, "at": 0.0, "started": 0.0}]
    carried = 0
    while len(outcomes) < goes:
        go = len(outcomes) + 1
        if go % 8 == 3:
            step = {"go": go - 1, "command": outcomes[-1]["command"], "exit_code": 0, "output": outcomes[-1]["output"], "truth": None}
            entries = [{"claim": CLAIM["name"], "test": "scores_over_splits", "scores": SCORES[: 2 + go % 4]}]
            outcomes.append({"choice": "enter", "why": "the numbers", "from_go": go - 1, "way": "calculated", **root_task.entered(entries, step, carried, "calculated", None)})
        elif go % 8 == 0:
            outcomes.append(_design(go, f"Episode{go:04d}"))
        else:
            output = "".join(f"{score}\n" for score in SCORES) + _output(go)
            outcomes.append({"choice": "carry_out", "why": "a look", "command": f"python3 look_{go:04d}.py", "truth": None, "spends": None, "exit_code": 0, "output": output, "spent": 0})
            carried += 1
        outcomes[-1].update({"at": 10.0 * go, "started": 0.0})
    return outcomes


def _view(goes, tmp_path, size=None):
    summary = internal_summary({"task": TASK}, _long_run(goes))
    return summary, root_view.view(summary, Children(tmp_path), 10.0 * goes, TEXT_CHARS, tmp_path / "saved").under(size)


def _standing(text):
    return json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])


SIZE = settings_from({})["whole_view_chars"]


@pytest.mark.parametrize("goes", [12, 61, 300])
def test_whatever_the_length_of_the_history_the_parts_steering_needs_are_whole(tmp_path, goes):
    summary, text = _view(goes, tmp_path)
    shown = _standing(text)

    assert f"THE TASK STATEMENT\n{TASK}" in text
    for part in ("claims", "truths", "held", "most"):
        assert shown[part] == summary[part]
    assert [limit["left"] for limit in shown["limits"]] == [limit["left"] for limit in summary["limits"]]
    for name, sheet in summary["sheets"].items():
        kept = shown["sheets"][name]
        for part in ("knowing", "moving", "counts", "moving_counted", "gap", "stands_at", "target", "without_work"):
            assert kept[part] == sheet[part]
        for way, column in sheet["columns"].items():
            assert {part: kept["columns"][way][part] for part in ("pieces", "knowing", "latest", "a_new_piece_adds")} == {
                part: column[part] for part in ("pieces", "knowing", "latest", "a_new_piece_adds")
            }
    assert {way: forecast["uses"] for way, forecast in shown["ways"].items()} == {way: so_far["uses"] for way, so_far in summary["ways"].items()}
    # The last go whole, each long text cut to the longest the model takes in one piece, as every text is; the output of
    # a carried-out command stands once, under "carried_out", and the last go says where.
    last = {key: value for key, value in summary["last"].items() if key != "started"}
    if last.get("choice") == "carry_out":
        last["output"] = f'shown under "carried_out", go {len(summary["outcomes"])}'
        assert shown["carried_out"][-1]["output"] == root_view._within_reach(summary["last"]["output"], TEXT_CHARS)
    assert shown["last"] == root_view._within_reach(last, TEXT_CHARS)


def test_a_command_older_than_the_latest_three_is_one_line_and_what_it_printed_is_not_shown(tmp_path):
    summary, text = _view(61, tmp_path)
    shown = _standing(text)
    entered = {outcome.get("from_go") for outcome in summary["outcomes"] if outcome.get("choice") == "enter"}

    assert shown["carried_out"] == root_view._within_reach(summary["carried_out"][-root_words.KEPT_WHOLE :], TEXT_CHARS)
    for step in summary["carried_out"][: -root_words.KEPT_WHOLE]:
        assert f"go {step['go']:04d} line" not in text
        line = f"go {step['go']}: carry_out {step['command']!r} exited {step['exit_code']}"
        assert shown["goes"][step["go"] - 1] == line + ("; entered for error_on_heldout" if step["go"] in entered else "")
    assert len(shown["goes"]) == len(summary["outcomes"]) - 1
    # A task score is one line, and no sheet of one is shown.
    assert len(shown["task_scores"]) == len(summary["rows"]) and all(isinstance(row, str) for row in shown["task_scores"])
    assert '"measured_by"' not in text


def test_a_design_shows_its_checks_passed_its_counts_and_only_what_counts_against_it_and_a_built_episode_not_run_says_so(tmp_path):
    summary, text = _view(61, tmp_path)
    shown = _standing(text)

    assert shown["episodes"]
    for name, episode in shown["episodes"].items():
        design = summary["episodes"][name]["design"]
        assert episode["design"]["checks_passed"] == f"{len(design['checks'])} of {len(design['checks'])}"
        for element, sheet in design["sheets"].items():
            counted = f"{sheet['principles']['followed']} of {sheet['principles']['of']} principles followed"
            assert episode["design"]["elements"][element].startswith(counted)
        against = [(element, each) for element, sheet in design["sheets"].items() for each in sheet["questions"] if not each["counts"]]
        assert len(episode["design"]["against"]) == len(against)
        assert all(each["question"] in line and each["why"] in line for line, (_, each) in zip(episode["design"]["against"], against))
        # A question answered the folder's way is not shown.
        assert not any(each["question"] in json.dumps(episode) for sheet in design["sheets"].values() for each in sheet["questions"] if each["counts"])
        assert episode["never_run"] is True and episode["runs"] == 0
    assert "q" * 150 not in text


def test_over_three_hundred_goes_the_view_grows_by_no_more_than_a_few_hundred_characters_a_go(tmp_path):
    lengths = {goes: len(_view(goes, tmp_path)[1]) for goes in (100, 300)}
    assert (lengths[300] - lengths[100]) / 200 < 400


@pytest.mark.parametrize("share", [0.9, 0.6, 0.3])
def test_a_view_longer_than_its_size_is_shown_shorter_each_place_saying_so(tmp_path, share):
    _, whole_text = _view(300, tmp_path)
    size = int(len(whole_text) * share)
    _, text = _view(300, tmp_path, size)
    shown, whole = _standing(text), _standing(whole_text)

    assert len(text) <= size and "SHOWN SHORTER" in text and "saved_in" in text.split("SHOWN SHORTER", 1)[1]
    for part in ("claims", "limits", "truths", "sheets", "situation", "ways", "last"):
        assert shown[part] == whole[part]
    for kept, step in zip(shown["carried_out"], whole["carried_out"], strict=True):
        assert kept == step or "saved_in" in json.dumps(kept)
    gathered = [line for line in shown["goes"] if "older goes are left out here" in line]
    if share <= 0.3:
        assert gathered and "saved_in" in gathered[0]
        assert shown["goes"][-root_words.KEPT_WHOLE :] == whole["goes"][-root_words.KEPT_WHOLE :]


def test_a_view_that_fits_is_the_whole_view_unchanged(tmp_path):
    _, whole = _view(24, tmp_path)
    _, under = _view(24, tmp_path, SIZE)

    assert under == whole and "SHOWN SHORTER" not in whole
    assert len(_view(24, tmp_path, len(whole) - 1)[1]) < len(whole)


def test_only_a_refusal_that_says_too_long_or_of_a_long_view_is_taken_as_too_long():
    schema = RequestRefused("the model service replied HTTP 400: the answer schema is not one this service takes")
    status = RequestRefused("the model service replied HTTP 413: Request Entity")
    words = RequestRefused("the model service replied HTTP 400: this model's maximum context length is 131072 tokens")

    assert not root_view.too_long(schema, 1000, 200_000)
    assert root_view.too_long(schema, 60_000, 200_000)
    assert root_view.too_long(status, 1000, 200_000) and root_view.too_long(words, 1000, 200_000)


# -- the real root, with a model service that refuses -----------------------------------


class Cut(BaseException):
    """Ends the process where the script ends, as a process that is cut off ends."""


class ScriptedModel:
    """A model transport that answers each ask with the next reply, raises a reply that is a failure, and cuts the
    process when there is none."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.asked = []

    async def __call__(self, request):
        self.asked.append(request.messages[-1]["content"])
        if not self.replies:
            raise Cut()
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return ModelTransportResponse(text=json.dumps(reply), route={"model": "scripted"})


TOO_LONG = ModelCallFailed("the model service replied HTTP 413: Request Entity Too Large", {"model": "scripted", REFUSED_REQUEST: 413})
NOT_TAKEN = ModelCallFailed(
    "the model service replied HTTP 400: the answer schema is not one this service takes", {"model": "scripted", REFUSED_REQUEST: 400}
)
PRINTS = "python3 -c 'for i in range(600): print(i * 7)'"
LOOKS = [{"choice": "carry_out", "why": "a look", "command": PRINTS}] * 16


@pytest.fixture
def root(tmp_path, monkeypatch):
    working = tmp_path / "working"
    working.mkdir()
    out = tmp_path / "run"
    monkeypatch.setattr(clock, "time", SimpleNamespace(time=time.time))

    def run(replies, continued=False):
        model = ScriptedModel(replies)
        supplies = supplies_for(
            transport=model,
            terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(working)}),
            out_dir=out,
            settings=settings_from({}),
        )
        tree = (
            continue_tree(ROOT_FOLDER, record_dir=out, supplies=supplies)
            if continued
            else run_tree(ROOT_FOLDER, root_message(TASK), record_dir=out, supplies=supplies)
        )
        with pytest.raises(Cut):
            asyncio.run(tree)
        return model

    def outcomes():
        lines = (out / "record.jsonl").read_text(encoding="utf-8").splitlines()
        return [event["outcome"] for event in map(json.loads, lines) if event["event"] == "go" and event["episode"] == ROOT_FOLDER.name]

    return SimpleNamespace(run=run, outcomes=outcomes, out=out, working=working)


def test_a_view_refused_as_too_long_is_a_go_that_did_nothing_and_every_later_view_is_under_a_smaller_size(root):
    model = root.run([*LOOKS, TOO_LONG, {"choice": "end", "why": "nothing more"}])
    outcomes = root.outcomes()
    refused, after = outcomes[len(LOOKS)], outcomes[len(LOOKS) + 1]
    sent = len(model.asked[len(LOOKS)])

    assert refused["nothing_done"] and "choice" not in refused and "too long" in refused["too_long"]
    assert refused[root_view.VIEW_CHARS] <= sent * root_view.SMALLER
    assert after["choice"] == "end" and after[root_view.VIEW_CHARS] == refused[root_view.VIEW_CHARS]
    assert len(model.asked[len(LOOKS) + 1]) <= refused[root_view.VIEW_CHARS] < sent
    assert "too_long" in _standing(model.asked[len(LOOKS) + 1])["last"]

    # A continued run makes the cut-off go again under the same smaller size.
    again = root.run([{"choice": "end", "why": "nothing more"}], continued=True)
    assert len(again.asked[0]) <= refused[root_view.VIEW_CHARS]
    assert root.outcomes()[-1][root_view.VIEW_CHARS] == refused[root_view.VIEW_CHARS]


def test_a_refusal_that_is_not_about_length_still_fails_the_roots_run(root):
    model = ScriptedModel([NOT_TAKEN])
    supplies = supplies_for(
        transport=model,
        terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(root.working)}),
        out_dir=root.out,
        settings=settings_from({}),
    )
    with pytest.raises(RequestRefused, match="schema"):
        asyncio.run(run_tree(ROOT_FOLDER, root_message(TASK), record_dir=root.out, supplies=supplies))

    assert root.outcomes() == []


def test_a_run_report_is_said_once_under_its_episode_and_the_last_go_points_to_it(tmp_path):
    name, marker = "Episode0008", "the tokenizer splits on whitespace and loses 31 of 400 words"
    taken = {"found": {"answer": marker}, "not_settled": {}, "needs": [], "rows": [], "written": []}
    ran = {"choice": "run", "why": "run it", "commissioned": [{"child": name, "request": {"asked": "which"}, "taken": taken}], "at": 90.0, "started": 0.0}
    summary = internal_summary({"task": TASK}, [*_long_run(8), ran])
    text = root_view.view(summary, Children(tmp_path), 95.0, TEXT_CHARS, tmp_path / "saved").under(None)

    standing = _standing(text)
    assert standing["episodes"][name]["last_run"]["found"]["answer"] == marker
    assert standing["last"]["commissioned"][0]["report"] == root_view.RUN_STANDS.format(name=name)
    assert text.count(marker) == 1


def test_how_long_credit_has_not_risen_and_the_work_by_hand_shown_are_the_yield_estimators_own(tmp_path):
    summary, text = _view(61, tmp_path)
    shown = _standing(text)
    record = root_view.as_of_now(summary["record"], 10.0 * 61)
    fitted = root_task.yield_estimator.fit(record, dict(root_task.yield_estimator.SETTINGS))
    assert shown["since_credit_rose"] == root_task.yield_estimator.since_credit_rose(record)
    hand = fitted[root_task.yield_estimator.BY_HAND]
    assert shown["by_hand"] == {
        "goes": hand["uses"],
        "goes_that_added_credit": hand["added_credit"],
        "added": hand["credit_added"],
        "expected_gain": hand["expected_gain"],
        "upper": hand["upper"],
    }
    assert shown["credit"] == summary["held"]


def test_a_long_output_is_cut_where_it_says_which_file_holds_it_whole_and_how_a_command_prints_any_part():
    output = "".join(f"line {number}\n" for number in range(5000))
    saved = {"path": "/run/state/saved/go_4_output.txt", "chars": len(output)}
    step = {"go": 4, "command": "python3 long.py", "exit_code": 0, "output": output, "saved": saved}
    cut = root_view._output_cut(step, 1000)["output"]
    assert cut.startswith(output[:500]) and cut.endswith(output[-500:])
    assert saved["path"] in cut and "grep" in cut and "sed -n" in cut and str(len(output)) in cut
    assert root_view._output_cut(step, len(output)) == step


def test_the_design_line_is_marked_as_the_roots_own_estimate_only_while_no_episode_has_been_designed(tmp_path):
    def line(outcomes, way="design"):
        summary = internal_summary({"task": TASK}, outcomes)
        text = root_view.view(summary, Children(tmp_path), 95.0, TEXT_CHARS, tmp_path / "saved").under(None)
        return _standing(text)["ways"][way]["one_more"]

    # The long run designs at its eighth go.
    before = line(_long_run(7))
    assert before["expected_gain"] is not None and NAMING["how_hard"] in before[root_view.ESTIMATE_ONLY]
    assert root_view.ESTIMATE_ONLY not in line(_long_run(8)) and line(_long_run(8))["expected_gain"] is not None
    # No other line is marked: running a built Episode holds nothing before it is used.
    assert line(_long_run(7), "child")["expected_gain"] is None and root_view.ESTIMATE_ONLY not in line(_long_run(7), "child")
    # A naming with no estimate shows no figure for the design line, and so no mark.
    bare = line([{key: value for key, value in outcome.items() if key != "how_hard"} for outcome in _long_run(7)])
    assert bare["expected_gain"] is None and root_view.ESTIMATE_ONLY not in bare
