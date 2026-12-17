"""What the root Episode's model is shown: what its next choice needs, and no more.

These cases build long runs from made-up outcomes folded by the root's own
``internal_summary`` (rows filled by the real statistical tests through
``entered``), and drive the real root folder through the real runner with a
scripted model service for the refusal.

The contracts: whatever the length of the history, the task statement, the
measures, the subject and the conditions, limits, truths, each measure's sheet in compact form with how far it is
established, the ways with their own records and the last go are whole; each distinct thing tried is one line, and
what the latest try of each printed is shown, the latest tried last, while those outputs fit their size, an older
one not shown at all and its line saying so; a row is one line with no sheet; a
design shows how many checks passed of how many, how many principles each
element follows and violations it holds, and only the questions answered
against it with what is wrong, never a quoted line; a built Episode that has not run says so; over a
made-up history of 300 goes the view grows by no more than a few hundred
characters a go; when even the compact view is longer than the size it is to
be brought under, it is shown shorter, every place shown shorter saying so and
how to see it whole again, and a view that fits is the whole view unchanged;
what is shown of work by hand, of each way and of each measure is the yield
estimator's own fit, read with the seconds the run's record holds for each go, a
way never tried saying so beside its starting expectation, running a built
Episode saying it cannot be chosen yet while none is built; the last lines say, once the yield estimator reads work by hand as having
stopped paying and only then, its goes in a row that added nothing and not to choose it on this go, and what to
choose from, which names no way that has stopped paying or cannot be chosen yet and names handing in only while
something to hand in is named and no entry shows it handed in, every choice still taken as before; and
a refusal of the view as too long is a go that did nothing, after which
the next go is shown a view under a smaller size, and the go a continued run
makes again a view brought under that same size by the same shortenings,
while a refusal that is not about length still fails the root's run.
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
from gpal.episodic_workflow.root import task_tried as root_tried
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
NAMING = {"choice": "name_measures", "measures": [MEASURE], "subject": ["the held-out files"], "conditions": [], "limits": [SUBMISSIONS, TIME], "truths": [SCORER]}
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
    return {"choice": "design", "episode": name, "commissioned": [{"child": DESIGN_CHILD, "request": request, "taken": taken}]}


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
            outcomes.append({"choice": "enter", "from_go": go - 1, "way": "calculated", **root_task.entered(entries, step, carried, "calculated", None)})
        elif go % 8 == 0:
            outcomes.append(_design(go, f"Episode{go:04d}"))
        else:
            output = "".join(f"{score}\n" for score in SCORES) + _output(go)
            outcomes.append({"choice": "carry_out", "command": f"python3 look_{go:04d}.py", "truth": None, "spends": None, "exit_code": 0, "output": output, "spent": 0})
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
    assert {way: forecast["goes"] for way, forecast in shown["ways"].items()} == {way: so_far["uses"] for way, so_far in summary["ways"].items()}
    for name, sheet in summary["sheets"].items():
        assert shown["sheets"][name]["established"]["value"] == sheet["established"]["value"]
    # The last go whole, each long text cut to the longest the model takes in one piece, as every text is; the output of
    # a carried-out command stands once, under "carried_out", and the last go says where.
    last = {key: value for key, value in summary["last"].items() if key != "started"}
    if last.get("choice") == "carry_out":
        last["output"] = f'shown under "carried_out", go {len(summary["outcomes"])}'
        assert shown["carried_out"][-1]["output"] == root_view._within_reach(summary["last"]["output"], TEXT_CHARS)
    assert shown["last"] == root_view._within_reach(last, TEXT_CHARS)


def _line(standing, begins):
    """The one line of what was tried that begins with ``begins``."""

    [line] = [line for line in standing["tried"] if line.startswith(f"- {begins}")]
    return line


def test_each_thing_tried_is_one_line_and_what_the_latest_tries_printed_is_shown_while_it_fits(tmp_path):
    summary, text = _view(61, tmp_path)
    shown = _standing(text)
    printed = [step["go"] for step in shown["carried_out"]]

    # Every command of the long run is a different thing, so each has its line; the latest outputs are shown whole as
    # long as they fit together, the latest last, and every older one is not shown at all, its line saying so.
    assert printed == [step["go"] for step in summary["carried_out"]][-len(printed) :] and 1 < len(printed) < len(summary["carried_out"])
    assert len(json.dumps(shown["carried_out"])) <= root_tried.PRINTED_SHOWN
    for step in summary["carried_out"]:
        line = _line(shown, repr(step["command"]))
        assert ("no longer shown" in line) == (step["go"] not in printed) == (f"go {step['go']:04d} line" not in text)
    # Every go of the long run tried something different, the last go among them.
    assert len(shown["tried"]) == len(summary["outcomes"])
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
    # The outputs give way first, the ones tried longest ago whole, each place saying where they are kept; the latest
    # command's output is still shown, if shorter.
    outputs = {step["go"]: step for step in whole["carried_out"]}
    kept = [step for step in shown["carried_out"] if isinstance(step, dict)]
    assert kept and kept[-1]["go"] == whole["carried_out"][-1]["go"]
    for step in kept:
        assert step == outputs[step["go"]] or "saved_in" in json.dumps(step)
    assert all("saved_in" in line for line in shown["carried_out"] if isinstance(line, str))
    assert len(kept) < len(whole["carried_out"])
    gathered = [line for line in shown["tried"] if "lines of what you tried longest ago are left out here" in line]
    if share <= 0.3:
        assert gathered and "saved_in" in gathered[0]
        assert shown["tried"][-root_words.KEPT_WHOLE :] == whole["tried"][-root_words.KEPT_WHOLE :]
    # What each kind of step added is never shown shorter.
    assert shown["kinds"] == whole["kinds"]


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
# Different commands, each printing a long column of numbers: the view grows long with what they printed.
LOOKS = [{"choice": "carry_out", "command": f"python3 -c 'for i in range(600): print(i * {step})'"} for step in range(1, 17)]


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
    model = root.run([*LOOKS, TOO_LONG, NAMING])
    outcomes = root.outcomes()
    refused, after = outcomes[len(LOOKS)], outcomes[len(LOOKS) + 1]
    sent = len(model.asked[len(LOOKS)])

    assert refused["nothing_done"] and "choice" not in refused and "too long" in refused["too_long"]
    assert refused[root_view.VIEW_CHARS] <= sent * root_view.SMALLER
    assert after["choice"] == "name_measures" and after[root_view.VIEW_CHARS] == refused[root_view.VIEW_CHARS]
    assert len(model.asked[len(LOOKS) + 1]) <= refused[root_view.VIEW_CHARS] < sent
    assert "too_long" in _standing(model.asked[len(LOOKS) + 1])["last"]

    # A continued run makes the cut-off go again under the same smaller size: the same shortenings, said the same way.
    # Its length is not compared with the size: with every shortening made this view is about that size, and the
    # code promises only as near as it comes; the digits of the clock's seconds move it by a character or two.
    cut = model.asked[len(LOOKS) + 2]
    again = root.run([NAMING], continued=True)
    shorter = [text.split("SHOWN SHORTER\n", 1)[1].split("\n\n", 1)[0] for text in (cut, again.asked[0])]
    assert shorter[0] == shorter[1] and f"brought under {refused[root_view.VIEW_CHARS]} characters" in shorter[1]
    # What the latest tries printed gives way first, those tried longest ago whole.
    assert shorter[1].split("oldest first: ", 1)[1].startswith("the outputs of ") and "things tried longest ago" in shorter[1].split(";")[0]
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
    ran = {"choice": "run", "commissioned": [{"child": name, "request": {"asked": "which"}, "taken": taken}], "at": 90.0, "started": 0.0}
    summary = internal_summary({"task": TASK}, [*_long_run(8), ran])
    text = root_view.view(summary, Children(tmp_path), 95.0, TEXT_CHARS, tmp_path / "saved").under(None)

    standing = _standing(text)
    assert standing["episodes"][name]["last_run"]["found"]["answer"] == marker
    assert standing["last"]["commissioned"][0]["report"] == root_view.RUN_STANDS.format(name=name)
    # The report stands once, under its Episode; the list of what was tried says the piece in the run's one line.
    assert marker not in json.dumps(standing["last"]) and text.count(marker) == 2 and marker in _line(standing, f"run {name}")


def test_a_lacking_measure_says_it_is_near_the_stop_only_with_no_way_of_working_left_and_the_most_the_next_go_could_add_within_the_factor_of_the_cost(tmp_path):
    cost = root_view.yield_estimator.SETTINGS["continuation_cost"]
    left = root_view.yield_estimator.WAYS_LEFT

    def said(upper, ways_left, known=True):
        return root_view._near_the_stop({"known": known, "upper": upper, "continuation_cost": cost, left: ways_left})

    assert said(root_view.NEAR_THE_STOP * cost, []) == {"near_the_stop": root_view.NEAR_THE_STOP_SAID}
    assert said(root_view.NEAR_THE_STOP * cost * 1.01, []) == {}
    assert said(None, [], known=False) == {}
    # While a way of working is left the measure is not read as stopped moving, so the run is not about to end.
    assert said(cost / 2, [root_view.yield_estimator.DESIGN]) == {}
    # In a view: goes by hand that add nothing, with no Episode ever built, never bring the line or a fulfilled measure,
    # however far the most the next go could add has fallen under the cost.
    flat = {"choice": "carry_out", "command": "true", "truth": None, "spends": None, "exit_code": 0, "output": "", "spent": 0, "started": 0.0}
    for extra in (0, 30, 57):
        outcomes = [*_long_run(3), *({**flat, "at": 10.0 * go} for go in range(4, 4 + extra))]
        goes = len(outcomes)
        summary = internal_summary({"task": TASK}, outcomes)
        seconds = {number: 10.0 for number in range(1, goes + 1)}
        sheet = _standing(root_view.view(summary, Children(tmp_path), 10.0 * goes, TEXT_CHARS, tmp_path / "saved", seconds).under(None))["sheets"][MEASURE["name"]]
        line = root_view.yield_estimator.fit(root_view.timed_record(summary, 10.0 * goes, seconds), dict(root_view.yield_estimator.SETTINGS))["measures"][MEASURE["name"]]
        assert line[left] and "lacking" in sheet and "near_the_stop" not in sheet and "fulfilled" not in sheet, extra
    assert line["known"] and line["upper"] <= cost


def test_how_long_credit_has_not_risen_the_work_by_hand_and_each_measure_shown_are_the_yield_estimators_own(tmp_path):
    goes = 25
    summary = internal_summary({"task": TASK}, _long_run(goes))
    # The seconds the run's record holds for each go, as the view is handed them.
    seconds = {number: 10.0 for number in range(1, goes + 1)}
    text = root_view.view(summary, Children(tmp_path), 10.0 * goes, TEXT_CHARS, tmp_path / "saved", seconds).under(None)
    shown = _standing(text)
    record = root_view.timed_record(summary, 10.0 * goes, seconds)
    assert all(entry["seconds"] == 10.0 for entry in record[:-1]) and "seconds" not in record[-1]
    fitted = root_view.yield_estimator.fit(record, dict(root_view.yield_estimator.SETTINGS))
    assert shown["since_credit_rose"] == root_view.yield_estimator.since_credit_rose(record)
    hand = fitted[root_view.yield_estimator.BY_HAND]
    assert shown["by_hand"]["goes"] == hand["uses"] and shown["by_hand"]["one_more"]["expected_gain"] == hand["expected_gain"]
    assert shown["credit"] == summary["held"]
    line = fitted["measures"][MEASURE["name"]]
    assert line["known"] and shown["sheets"][MEASURE["name"]]["stop_reads"] == root_view._stop_said(line)
    # Without the seconds, what the next go would add to the measure is not known, and the sheet says so.
    bare = _standing(root_view.view(summary, Children(tmp_path), 10.0 * goes, TEXT_CHARS, tmp_path / "saved").under(None))
    assert "not known" in bare["sheets"][MEASURE["name"]]["stop_reads"] and "lacking" in bare["sheets"][MEASURE["name"]]


def test_a_long_output_is_cut_where_it_says_which_file_holds_it_whole_and_how_a_command_prints_any_part():
    output = "".join(f"line {number}\n" for number in range(5000))
    saved = {"path": "/run/state/saved/go_4_output.txt", "chars": len(output)}
    step = {"go": 4, "command": "python3 long.py", "exit_code": 0, "output": output, "saved": saved}
    cut = root_tried.output_cut(step, 1000)["output"]
    assert cut.startswith(output[:500]) and cut.endswith(output[-500:])
    assert saved["path"] in cut and "grep" in cut and "sed -n" in cut and str(len(output)) in cut
    assert f"{len(output) - 1000} characters left out" in cut
    assert root_tried.output_cut(step, len(output)) == step


class BuiltChildren(Children):
    """The children of a root that has built one folder it can find, ``EPISODE``."""

    def __init__(self, folder):
        super().__init__(folder)
        (folder / EPISODE).mkdir(exist_ok=True)

    def names(self):
        return [EPISODE]


def test_a_way_never_tried_shows_not_tried_beside_its_starting_expectation_and_once_tried_only_its_expectation(tmp_path):
    def shown(outcomes, children=None):
        summary = internal_summary({"task": TASK}, outcomes)
        text = root_view.view(summary, children or Children(tmp_path), 95.0, TEXT_CHARS, tmp_path / "saved").under(None)
        fitted = root_view.yield_estimator.fit(root_view.as_of_now(summary["record"], 95.0), dict(root_view.yield_estimator.SETTINGS))
        return _standing(text)["ways"], fitted

    # The long run designs at its eighth go.
    (before, fitted), (after, _) = shown(_long_run(7)), shown(_long_run(8))
    start = root_view.yield_estimator.SETTINGS["first_share"] * fitted["left_to_earn"]
    untried = [way for way, line in before.items() if "one_more" in line and not line["goes"]]
    assert "design" in untried and "simulated" in untried
    for way in untried:
        assert before[way]["one_more"]["not_tried"] == root_view.NOT_TRIED, way
        assert before[way]["one_more"]["expected_gain"] == pytest.approx(start), way
    assert "not_tried" not in after["design"]["one_more"] and after["design"]["one_more"]["expected_gain"] is not None
    # Before an Episode is built there is none to run: that way says why it cannot be chosen yet, with no expectation.
    for ways in (before, after):
        assert ways["child"]["cannot_yet"] == root_view.NO_EPISODE_BUILT and "one_more" not in ways["child"]


def test_once_an_episode_is_built_it_can_be_run_and_once_it_has_run_its_way_has_a_go_of_its_own(tmp_path):
    def ways(outcomes):
        summary = internal_summary({"task": TASK}, outcomes)
        text = root_view.view(summary, BuiltChildren(tmp_path), 99.0, TEXT_CHARS, tmp_path / "saved").under(None)
        return _standing(text)["ways"]

    # The long run designs EPISODE at its eighth go.
    designed = _long_run(8)
    assert designed[-1]["choice"] == "design" and designed[-1]["episode"] == EPISODE
    built = ways(designed)
    assert built["child"]["one_more"]["not_tried"] == root_view.NOT_TRIED and "cannot_yet" not in built["child"]
    ran = ways([*designed, RAN_AND_FOUND, LOOKED_AFTER])
    assert ran["child"]["goes"] == 1 and "not_tried" not in ran["child"]["one_more"]
    assert ran["child"]["one_more"]["expected_gain"] is not None


# -- what a run of a built Episode yielded: told apart where the root's next choice differs ------------------------

EPISODE = "Episode0008"
NEED = json.loads(root_words.WORDS_NEEDS_EXAMPLE)[0]
PIECE = NEED["name"]
THING = "jobs/run3.sh (jobs/run3.log, line 41: timeout after 300 s)"
SENT = {"settle": "which script times out", "for": "to raise its limit", "given": {"folder": "jobs/", "words": "out of memory"}}


def _ran(entry):
    return {"choice": "run", "commissioned": [{"child": EPISODE, "request": SENT, **entry}], "at": 90.0, "started": 0.0}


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
LOOKED_AFTER = {"choice": "carry_out", "command": "ls jobs/", "truth": None, "spends": None, "exit_code": 0, "output": "run3.log\n", "spent": 0, "at": 95.0, "started": 0.0}


def _after(ran, tmp_path):
    """The standing one go after ``ran``, so the run is a line of the history and its report stands under its Episode."""

    summary = internal_summary({"task": TASK}, [*_long_run(8), ran, LOOKED_AFTER])
    return summary, _standing(root_view.view(summary, Children(tmp_path), 99.0, TEXT_CHARS, tmp_path / "saved").under(None))


def test_runs_that_call_for_different_next_choices_give_different_history_lines_and_different_shown_reports(tmp_path):
    shown = [_after(ran, tmp_path)[1] for ran in DIFFERENT_RUNS]
    lines = [_line(standing, f"run {EPISODE}") for standing in shown]
    reports = [json.dumps(standing["episodes"][EPISODE]["last_run"], sort_keys=True) for standing in shown]

    assert len(set(lines)) == len(DIFFERENT_RUNS) and len(set(reports)) == len(DIFFERENT_RUNS)
    found, nothing, not_looked, could_not, failed = lines
    # Every line says the Episode as it was sent; then the found thing itself, or the one word for how it came out.
    assert all(f'once (go 9); {EPISODE} (jobs/, "out of memory")' in line for line in lines)
    assert THING in found
    assert outcome_words.NOTHING_THERE in nothing and outcome_words.NOT_LOOKED in not_looked
    assert outcome_words.COULD_NOT_LOOK in could_not and "Permission denied" in could_not
    assert "failed" in failed
    said = [word for word in outcome_words.OUTCOME_WORDS if word in found] + [THING for line in lines[1:] if THING in line]
    assert said == []


def test_the_word_for_how_a_piece_came_out_is_read_wherever_the_piece_stands_in_the_report(tmp_path):
    lines = [
        _line(_after(_ran(_taken(found, not_settled)), tmp_path)[1], f"run {EPISODE}")
        for found, not_settled in (({PIECE: outcome_words.NOTHING_THERE}, {}), ({}, {PIECE: outcome_words.NOTHING_THERE}))
    ]

    assert lines[0] == lines[1] == f'- run {EPISODE}: once (go 9); {EPISODE} (jobs/, "out of memory"): {outcome_words.NOTHING_THERE}; added nothing'


def test_a_piece_that_says_no_word_and_was_not_settled_is_said_not_settled_and_several_pieces_stand_by_name(tmp_path):
    ran = _ran(_taken({"slowest": "jobs/run5.sh"}, {PIECE: "3 searches were run, 9 logs located, 0 quoted lines"}))

    line = _line(_after(ran, tmp_path)[1], f"run {EPISODE}")

    assert f"slowest: jobs/run5.sh, {PIECE}: not settled" in line and "9 logs" not in line


def test_every_line_of_what_was_tried_ends_with_the_credit_its_goes_added_and_one_that_gained_nothing_says_so(tmp_path):
    summary, standing = _after(RAN_AND_NOTHING, tmp_path)
    added = [entry["credit_after"] - entry["credit_before"] for entry in summary["record"]]

    # Every go of this run tried something different, so each has its line, in the order tried.
    assert len(standing["tried"]) == len(summary["outcomes"])
    for number, line in enumerate(standing["tried"], start=1):
        said = 0.0 if line.endswith("; added nothing") else float(line.rsplit("; added ", 1)[1])
        assert said == pytest.approx(added[number - 1], abs=1e-4)
        assert line.endswith("; added nothing") == (abs(added[number - 1]) < 5e-7)
    # Some thing tried gained and some did not, so both are told.
    assert any(line.endswith("; added nothing") for line in standing["tried"]) and any(not line.endswith("; added nothing") for line in standing["tried"])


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
    # The line of that run names what is too long for a line, and holds none of it.
    line = _line(standing, f"run {EPISODE}")
    assert f": {PIECE}: {outcome_words.FOUND}, cause: not settled" in line and passage[:40] not in line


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
    lines = [_line(_after(_ran(_taken(back, {})), tmp_path)[1], f"run {EPISODE}") for back in (found, nothing, file_found)]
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


# -- a folder commissioned again as it stands: what each time added, and what its reports said when nothing ---------

REVISED = "Episode0011"
NEVER_PRINTED = f"{outcome_words.NOT_LOOKED}: the check never printed its DONE: line"
STILL_OPEN = {"what": "finish the list and check it", "why": f"{outcome_words.NOT_LOOKED}: the check has not printed its count yet"}


def _again(child, at):
    """A commission of ``child`` whose report says the same as every other one made with it."""

    taken = {"found": {}, "not_settled": {PIECE: NEVER_PRINTED}, "needs": [STILL_OPEN], "rows": [], "written": []}
    return {"choice": "run", "commissioned": [{"child": child, "request": SENT, "taken": taken}], "at": at, "started": 0.0}


def _revision(at):
    """A design of REVISED that revises EPISODE: the folder changed, under a name of its own."""

    design = _design(0, REVISED)
    [entry] = design["commissioned"]
    return {**design, "commissioned": [{**entry, "request": {**entry["request"], "revise": EPISODE}}], "at": at, "started": 0.0}


def _episodes_after(outcomes, tmp_path):
    summary = internal_summary({"task": TASK}, outcomes)
    return summary, _standing(root_view.view(summary, Children(tmp_path), 10.0 * len(outcomes), TEXT_CHARS, tmp_path / "saved").under(None))["episodes"]


def test_a_folder_commissioned_again_as_it_stands_says_each_time_what_it_added_and_once_with_its_count_each_line_said_when_nothing(tmp_path):
    outcomes = [*_long_run(8), *(_again(EPISODE, 10.0 * go) for go in (9, 10, 11))]
    summary, episodes = _episodes_after(outcomes, tmp_path)
    stands = episodes[EPISODE][root_view.AS_IT_STANDS]
    added = [root_tried.credit_added(summary, go) for go in (9, 10, 11)]
    nothing = [go for go, gain in zip((9, 10, 11), added) if gain == 0]
    assert len(nothing) >= 2

    assert stands["added_each_time"] == added and len(added) == episodes[EPISODE]["runs"]
    assert stands["added_nothing"]["times"] == len(nothing) and stands["added_nothing"]["goes"] == nothing
    # Every line the reports said stands once, with how many of the commissions that added nothing said it.
    lines = {each["line"]: each["times"] for each in stands["added_nothing"]["said"]}
    assert lines == {f"{PIECE}: {NEVER_PRINTED}": len(nothing), f"{STILL_OPEN['what']}: {STILL_OPEN['why']}": len(nothing)}
    # The design that sends it back holds it in "revise" and all of that in "went_wrong", each line said once.
    send = episodes[EPISODE][root_view.SEND_BACK]
    assert send["choice"] == "design" and send["revise"] == EPISODE
    for line, times in lines.items():
        assert send["went_wrong"].count(line) == 1 and f"({times}) {line}" in send["went_wrong"]


def test_once_the_folder_is_changed_the_count_starts_again_and_a_folder_not_yet_commissioned_shows_neither(tmp_path):
    before = [*_long_run(8), *(_again(EPISODE, 10.0 * go) for go in (9, 10))]
    outcomes = [*before, _revision(110.0), _again(REVISED, 120.0)]
    _, episodes = _episodes_after(outcomes, tmp_path)
    _, kept = _episodes_after(before, tmp_path)

    # The old folder keeps what it was; the revision counts only its own commissions.
    assert episodes[EPISODE][root_view.AS_IT_STANDS] == kept[EPISODE][root_view.AS_IT_STANDS]
    revised = episodes[REVISED][root_view.AS_IT_STANDS]
    assert revised["designed_at_go"] == len(before) + 1 and len(revised["added_each_time"]) == episodes[REVISED]["runs"] == 1
    assert revised.get("added_nothing", {"times": 0})["times"] <= 1 < kept[EPISODE][root_view.AS_IT_STANDS]["added_nothing"]["times"]
    # A folder not yet commissioned shows neither.
    _, designed = _episodes_after([*before, _revision(110.0)], tmp_path)
    assert root_view.AS_IT_STANDS not in designed[REVISED] and root_view.SEND_BACK not in designed[REVISED]


# -- the last lines: what the yield estimator reads as no longer paying, and a run close to its end ---------------

ANSWER_FILE = {"name": "answer_file", "quoted_from_task": HOURS}
NAMING_HANDS_IN = {**NAMING, "handed_in": [ANSWER_FILE]}
LOOK = {"choice": "carry_out", "command": "ls data/", "truth": None, "spends": None, "exit_code": 0, "output": "a.txt\n", "spent": 0}
HAND_STOPPED = "goes by hand added nothing. Do not carry out another command like those on this go."
CHOOSE = "Choose one of: "


def _goes_past_stopped_paying():
    """More goes by hand that add nothing than it takes for work by hand to be read as stopped paying, by the
    estimator's own settings, while a way never tried stands at its starting value."""

    settings = root_view.yield_estimator.SETTINGS
    return int(settings["first_share_goes"] / settings["stopped_paying_share"]) + 5


def _looking(goes, naming=NAMING_HANDS_IN, before=()):
    """Measures named, then ``before``, then ``goes`` commands by hand that add nothing, a minute a go."""

    outcomes = [naming, *before, *([LOOK] * goes)]
    return [{**outcome, "at": 60.0 * place, "started": 0.0} for place, outcome in enumerate(outcomes)]


def _ending(outcomes, tmp_path, children=None):
    """The last lines of the view at the go after ``outcomes`` ("" when there are none), its standing, and the fit."""

    summary = internal_summary({"task": TASK}, outcomes)
    at, seconds = 60.0 * len(outcomes), {number: 60.0 for number in range(1, len(outcomes) + 1)}
    text = root_view.view(summary, children or Children(tmp_path), at, TEXT_CHARS, tmp_path / "saved", seconds).under(None)
    assert text.endswith("Make your next choice.")
    ending = text.split("THE EPISODES YOU HAVE BUILT", 1)[1].split("\n\n", 1)[1].removesuffix("Make your next choice.").strip()
    fitted = root_view.yield_estimator.fit(root_view.timed_record(summary, at, seconds), dict(root_view.yield_estimator.SETTINGS))
    return ending, _standing(text), fitted


def _choose_line(ending):
    return next(line for line in ending.splitlines() if line.startswith(CHOOSE))


def test_the_last_lines_say_when_work_by_hand_has_stopped_paying_with_its_count_and_name_only_what_can_still_be_chosen(tmp_path):
    readings = []
    for goes in range(1, _goes_past_stopped_paying()):
        ending, _, fitted = _ending(_looking(goes), tmp_path)
        hand = fitted[root_view.yield_estimator.BY_HAND]
        said = f"Your last {hand['added_nothing_in_a_row']} {HAND_STOPPED}"
        assert (said in ending) == hand["stopped_paying"] == (CHOOSE in ending), goes
        readings.append(hand["stopped_paying"])
        if hand["stopped_paying"]:
            choose = _choose_line(ending)
            # Something to hand in is named and none is shown handed in; carrying out a command has itself stopped
            # paying, and with no Episode built none can be run.
            assert root_view.HAND_IN_SAID in choose and "having an Episode built (design)" in choose
            assert "carrying out a command" not in choose
            assert "running an Episode you built" not in choose
    # With no way stopped paying the block is absent; once work by hand is read so, the lines stay.
    assert not readings[0] and any(readings) and readings == sorted(readings)


def test_once_an_episode_is_built_running_it_is_among_what_to_choose_from(tmp_path):
    goes = next(goes for goes in range(1, _goes_past_stopped_paying()) if _ending(_looking(goes), tmp_path)[2][root_view.yield_estimator.BY_HAND]["stopped_paying"])
    built = _looking(goes, before=[{**_design(2, EPISODE), "at": 0.0}])
    choose = _choose_line(_ending(built, tmp_path, BuiltChildren(tmp_path))[0])
    assert "running an Episode you built" in choose


SCORED_AND_HANDED_IN = {**LOOK, "command": "python3 score.py", "output": "error 0.62\nanswer.txt: 0.62\n"}


def _handed_in_entry(meets):
    """An enter of a score from the command above, with what its entry says shows the answer file handed in."""

    step = {"go": 2, "command": SCORED_AND_HANDED_IN["command"], "exit_code": 0, "output": SCORED_AND_HANDED_IN["output"], "truth": None}
    entries = [{"measure": MEASURE["name"], "test": "single_measurement", "value": 0.62, "meets": meets}]
    return {"choice": "enter", "from_go": 2, "way": "calculated", **root_task.entered(entries, step, 1, "calculated", None, [MEASURE])}


def test_handing_in_is_named_only_while_something_to_hand_in_is_named_and_no_entry_shows_it_handed_in():
    stopped = {"stopped_paying": True, "added_nothing_in_a_row": 25, "open": True, "expected_gain": 0.01}
    still = {"stopped_paying": False, "added_nothing_in_a_row": 0, "open": True, "expected_gain": 0.5}
    fitted = {"by_hand": stopped, "ways": {"design": still}}
    for to_hand_in in (True, False):
        choose = _choose_line(root_view.stopped_paying_said(fitted, (), to_hand_in))
        assert (root_view.HAND_IN_SAID in choose) == to_hand_in

    def left(naming, meets):
        return root_view._left_to_hand_in(internal_summary({"task": TASK}, _looking(1, naming=naming, before=[SCORED_AND_HANDED_IN, _handed_in_entry(meets)])))

    shown = {"shown_by": {"go": 2, "text": "answer.txt: 0.62"}}
    assert left(NAMING_HANDS_IN, {ANSWER_FILE["name"]: {"word": "not_looked"}})
    assert not left(NAMING_HANDS_IN, {ANSWER_FILE["name"]: shown})
    assert not left(NAMING, {})


def test_every_choice_is_still_taken_while_the_last_lines_say_not_to_choose_it(root):
    model = root.run([NAMING, *[{"choice": "carry_out", "command": "true"}] * _goes_past_stopped_paying()])
    outcomes = root.outcomes()
    said = [go for go, asked in enumerate(model.asked) if HAND_STOPPED in asked.rsplit("THE EPISODES YOU HAVE BUILT", 1)[1]]
    assert said and said[0] < len(outcomes) - 1
    # The go shown that work by hand has stopped paying carries out the command its answer names, as before.
    for go in said:
        if go < len(outcomes):
            assert outcomes[go]["choice"] == "carry_out" and outcomes[go]["exit_code"] == 0, go
