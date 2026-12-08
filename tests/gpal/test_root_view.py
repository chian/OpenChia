"""What the root Episode's model is shown: what its next choice needs, and no more.

These cases build long runs from made-up outcomes folded by the root's own
``internal_summary`` (rows filled by the real statistical tests through
``entered``), and drive the real root folder through the real runner with a
scripted model service for the refusal.

The contracts: whatever the length of the history, the task statement, the
measures, the subject and the conditions, limits, truths, each measure's sheet in compact form, the ways with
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
from gpal.episodic_workflow.episode_support import clock, outcome_words
from gpal.episodic_workflow.episode_support.model_asking import RequestRefused
from gpal.episodic_workflow.episode_support.report_reading import need_problems, needs_answered, outcome_of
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
MEASURE = {
    "name": "error_on_heldout",
    "meaning": "the error of the tokenizer on the held-out files",
    "better": "lower",
    "without_work": 1.0,
    "target": 0.15,
    "change_that_matters": 0.01,
    "weight": 1,
    "quoted_from_task": JUDGED,
}
SUBMISSIONS = {"name": "submissions", "what": "submissions to the scorer", "unit": "uses", "amount": 3, "quoted_from_task": SUBMITS}
TIME = {"name": "time", "what": "the time allowed", "unit": "seconds", "amount": 7200, "quoted_from_task": HOURS}
SCORER = {"name": "scorer", "what": "the error of a submission", "measure": "error_on_heldout", "limit": "submissions", "quoted_from_task": SCORED}
NAMING = {"choice": "name_measures", "why": "from the statement", "measures": [MEASURE], "subject": ["the held-out files"], "conditions": [], "limits": [SUBMISSIONS, TIME], "truths": [SCORER], "how_hard": "hard"}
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


# What a design's report says stands against running the folder: long, since it is shown whole.
NOT_READY = "not_looked: no real go of it was made; messages/final_to_parent.py: its report drops what its goes return " + "w" * 400
LEVELS = {"static": 1.0, "scripted": 0.62, "real": None, "criteria": 0.5}


def _design(go, name):
    found = {"episode": name, "levels": dict(LEVELS)}
    request = {"name": name, "settle": "which tokenizer", "needs": [{"name": "error", "what": "its error", "for": "to choose"}], "known": "data/"}
    taken = {"found": found, "not_settled": {"ready": f"{NOT_READY} ({name})"}, "needs": []}
    return {"choice": "design", "why": "a question", "episode": name, "commissioned": [{"child": DESIGN_CHILD, "request": request, "taken": taken}]}


SCORES = [0.21, 0.18, 0.24, 0.2, 0.23]


def _long_run(goes):
    """The outcomes of a long run: measures named, then in every eight goes six commands carried out, an enter from the
    first of them, and a design."""

    outcomes = [{**NAMING, "at": 0.0, "started": 0.0}]
    carried = 0
    while len(outcomes) < goes:
        go = len(outcomes) + 1
        if go % 8 == 3:
            step = {"go": go - 1, "command": outcomes[-1]["command"], "exit_code": 0, "output": outcomes[-1]["output"], "truth": None}
            entries = [{"measure": MEASURE["name"], "test": "scores_over_splits", "scores": SCORES[: 2 + go % 4]}]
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
    for part in ("measures", "subject", "conditions", "truths", "held", "most"):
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
        added = f"; credit {root_view._credit_added(summary, step['go']):+g}"
        assert shown["goes"][step["go"] - 1] == line + ("; entered for error_on_heldout" if step["go"] in entered else "") + added
    assert len(shown["goes"]) == len(summary["outcomes"]) - 1
    # A task score is one line, and no sheet of one is shown.
    assert len(shown["task_scores"]) == len(summary["rows"]) and all(isinstance(row, str) for row in shown["task_scores"])
    assert '"measured_by"' not in text


def test_a_design_shows_its_levels_and_whether_it_is_ready_whole_and_a_built_episode_not_run_says_so(tmp_path):
    summary, text = _view(61, tmp_path)
    shown = _standing(text)
    assert shown["episodes"]
    for name, episode in shown["episodes"].items():
        design = summary["episodes"][name]["design"]
        # What stands against running it is shown whole, however long: it is what a revision would be told.
        assert design["not_ready"] == f"{NOT_READY} ({name})"
        assert episode["design"]["not_ready"] == design["not_ready"] and "ready" not in episode["design"]
        assert episode["design"]["levels"] == "static 1.00, scripted 0.62, real not made, criteria 0.50"
        assert episode["never_run"] is True and episode["runs"] == 0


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
    for part in ("measures", "subject", "conditions", "limits", "truths", "sheets", "situation", "ways", "last"):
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


# -- what a run of a built Episode yielded: told apart where the root's next choice differs ------------------------

EPISODE = "Episode0008"
NEED = json.loads(root_words.WORDS_NEEDS_EXAMPLE)[0]
PIECE = NEED["name"]
THING = "jobs/run3.sh (jobs/run3.log, line 41: timeout after 300 s)"
SENT = {"settle": "which script times out", "for": "to raise its limit", "given": {"folder": "jobs/", "words": "out of memory"}}


def _ran(entry):
    return {"choice": "run", "why": "run it", "commissioned": [{"child": EPISODE, "request": SENT, **entry}], "at": 90.0, "started": 0.0}


def _taken(found, not_settled):
    return {"taken": {"found": found, "not_settled": not_settled, "needs": [], "rows": [], "written": []}}


# Runs after which the root should choose differently: the thing was found; nothing was there; the run ended before it
# looked; the step failed; and the Episode itself failed.
RAN_AND_FOUND = _ran(_taken({PIECE: THING}, {}))
RAN_AND_NOTHING = _ran(_taken({PIECE: outcome_words.NOTHING_THERE}, {}))
RAN_AND_NOT_LOOKED = _ran(_taken({}, {PIECE: outcome_words.NOT_LOOKED}))
RAN_AND_COULD_NOT = _ran(_taken({}, {PIECE: f"{outcome_words.COULD_NOT_LOOK}: Permission denied"}))
RAN_AND_FAILED = _ran({"failed": "the Episode's task.py raised KeyError('hits') in go 2"})
DIFFERENT_RUNS = (RAN_AND_FOUND, RAN_AND_NOTHING, RAN_AND_NOT_LOOKED, RAN_AND_COULD_NOT, RAN_AND_FAILED)
LOOKED_AFTER = {"choice": "carry_out", "why": "a look", "command": "ls jobs/", "truth": None, "spends": None, "exit_code": 0, "output": "run3.log\n", "spent": 0, "at": 95.0, "started": 0.0}


def _after(ran, tmp_path):
    """The standing one go after ``ran``, so the run is a line of the history and its report stands under its Episode."""

    summary = internal_summary({"task": TASK}, [*_long_run(8), ran, LOOKED_AFTER])
    return summary, _standing(root_view.view(summary, Children(tmp_path), 99.0, TEXT_CHARS, tmp_path / "saved").under(None))


def test_runs_that_call_for_different_next_choices_give_different_history_lines_and_different_shown_reports(tmp_path):
    shown = [_after(ran, tmp_path)[1] for ran in DIFFERENT_RUNS]
    lines = [standing["goes"][8] for standing in shown]
    reports = [json.dumps(standing["episodes"][EPISODE]["last_run"], sort_keys=True) for standing in shown]

    assert len(set(lines)) == len(DIFFERENT_RUNS) and len(set(reports)) == len(DIFFERENT_RUNS)
    found, nothing, not_looked, could_not, failed = lines
    # Every line says the Episode as it was sent; then the found thing itself, or the one word for how it came out.
    assert all(line.startswith(f'go 9: run {EPISODE} (jobs/, "out of memory")') for line in lines)
    assert THING in found
    assert outcome_words.NOTHING_THERE in nothing and outcome_words.NOT_LOOKED in not_looked
    assert outcome_words.COULD_NOT_LOOK in could_not and "Permission denied" in could_not
    assert "failed" in failed
    said = [word for word in outcome_words.OUTCOME_WORDS if word in found] + [THING for line in lines[1:] if THING in line]
    assert said == []


def test_the_word_for_how_a_piece_came_out_is_read_wherever_the_piece_stands_in_the_report(tmp_path):
    lines = [
        _after(_ran(_taken(found, not_settled)), tmp_path)[1]["goes"][8]
        for found, not_settled in (({PIECE: outcome_words.NOTHING_THERE}, {}), ({}, {PIECE: outcome_words.NOTHING_THERE}))
    ]

    assert lines[0] == lines[1] == f'go 9: run {EPISODE} (jobs/, "out of memory"): {outcome_words.NOTHING_THERE}; credit +0'


def test_a_piece_that_says_no_word_and_was_not_settled_is_said_not_settled_and_several_pieces_stand_by_name(tmp_path):
    ran = _ran(_taken({"slowest": "jobs/run5.sh"}, {PIECE: "3 searches were run, 9 logs located, 0 quoted lines"}))

    line = _after(ran, tmp_path)[1]["goes"][8]

    assert f"slowest: jobs/run5.sh, {PIECE}: not settled" in line and "9 logs" not in line


def test_every_line_of_the_history_ends_with_the_credit_that_go_added_and_a_go_that_gained_nothing_says_so(tmp_path):
    summary, standing = _after(RAN_AND_NOTHING, tmp_path)
    added = [entry["credit_after"] - entry["credit_before"] for entry in summary["record"]]

    assert len(standing["goes"]) == len(summary["outcomes"]) - 1
    for number, line in enumerate(standing["goes"], start=1):
        said = float(line.rsplit("; credit ", 1)[1])
        assert said == pytest.approx(added[number - 1], abs=1e-6)
        assert line.endswith("; credit +0") == (abs(added[number - 1]) < 5e-7)
    # Some go of the history gained and some did not, so both are told.
    assert any(line.endswith("; credit +0") for line in standing["goes"]) and any(not line.endswith("; credit +0") for line in standing["goes"])


def test_an_asked_piece_is_shown_whole_whatever_its_length_with_the_credit_its_run_added(tmp_path):
    passage = "the log line that says why, with what stands around it. " * 400
    assert len(passage) > 3 * TEXT_CHARS
    needs = [{"what": "the archive opened to the run", "why": "jobs/archive/ could not be read. " * 20}]
    ran = _ran({"taken": {"found": {PIECE: passage}, "not_settled": {"cause": passage[::-1]}, "needs": needs, "rows": [], "written": []}})

    summary, standing = _after(ran, tmp_path)
    last = standing["episodes"][EPISODE]["last_run"]

    assert last["found"] == {PIECE: passage} and last["not_settled"] == {"cause": passage[::-1]}
    assert last["it_needs"] == [f"{needs[0]['what']}: {needs[0]['why']}"]
    assert last["credit_added"] == pytest.approx(summary["record"][8]["credit_after"] - summary["record"][8]["credit_before"], abs=1e-6)
    # The line of that go names what is too long for a line, and holds none of it.
    assert f": {PIECE}: {outcome_words.FOUND}, cause: not settled" in standing["goes"][8] and passage[:40] not in standing["goes"][8]


def test_the_examples_the_root_is_shown_of_needs_and_what_comes_back_are_ones_its_code_takes(tmp_path):
    examples = ("WORDS_NEEDS_EXAMPLE", "WORDS_FOUND_EXAMPLE", "WORDS_NOTHING_EXAMPLE", "FILE_NEEDS_EXAMPLE", "FILE_FOUND_EXAMPLE")
    words, found, nothing, files, file_found = (json.loads(getattr(root_words, name)) for name in examples)

    assert all(getattr(root_words, name) in root_words.INSTRUCTIONS for name in examples)
    assert need_problems(words, []) == [] and need_problems(files, [MEASURE["name"]]) == []
    # What comes back answers every need of its example, each need a piece of its own, found or not.
    names = [need["name"] for need in words]
    assert needs_answered(words, found) == needs_answered(words, nothing) == names
    assert needs_answered(files, file_found) == [need["name"] for need in files]
    # Found, a piece is the thing itself; not found, it is the library's one word, never a number or a sentence.
    assert all(outcome_of(found[name]) == (None, found[name]) for name in names)
    assert all(outcome_of(nothing[name]) == (outcome_words.NOTHING_THERE, None) for name in names)
    assert all(word in root_words.INSTRUCTIONS for word in outcome_words.OUTCOME_WORDS if word != outcome_words.FOUND)
    # The history tells the three apart, and the file's score stands in its line by its value.
    lines = [_after(_ran(_taken(back, {})), tmp_path)[1]["goes"][8] for back in (found, nothing, file_found)]
    assert len(set(lines)) == 3 and found["times_out"] in lines[0] and found["times_out"] not in lines[1]
    assert f"heldout_error: {file_found['heldout_error']['value']:g}" in lines[2] and file_found["tokenizer"] in lines[2]


def test_a_report_shown_shorter_still_tells_how_each_asked_piece_came_out(tmp_path):
    needs = [{"what": "the archive opened to the run", "why": "jobs/archive/ could not be read. " * 40}]
    lines = {}
    for name, ran in (("found", RAN_AND_FOUND), ("nothing", RAN_AND_NOTHING), ("failed_step", RAN_AND_COULD_NOT)):
        entry = ran["commissioned"][0]
        summary = _after({**ran, "commissioned": [{**entry, "taken": {**entry["taken"], "needs": needs}}]}, tmp_path)[0]
        text = root_view.view(summary, Children(tmp_path), 99.0, TEXT_CHARS, tmp_path / "saved").under(1)
        lines[name] = _standing(text)["episodes"][EPISODE]["last_run"]

    # Brought under a size no view fits, the report is one line: still the found thing, or the word, never a count of pieces.
    assert all(isinstance(line, str) for line in lines.values()) and len(set(lines.values())) == 3
    assert THING in lines["found"] and outcome_words.NOTHING_THERE in lines["nothing"] and outcome_words.COULD_NOT_LOOK in lines["failed_step"]
    assert not any("saved_in" in line or "pieces found" in line for line in lines.values())
