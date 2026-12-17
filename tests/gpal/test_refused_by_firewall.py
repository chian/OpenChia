"""A request refused in front of the model service for what its text holds.

A firewall in front of a model service answers HTTP 403 with a page of its own
when a request's text matches one of its patterns for attacks on web sites, and
an ordinary line of Python can match one. The same text is refused however
often it is sent, so an Episode that keeps showing it to its model can never
go on. These cases drive the real root folder through the real runner, with
real commands in a temporary working folder, and a scripted model service that
refuses, as the firewall did, every request whose text holds a marker line;
the designing Episode's steps are carried out by the real file tools.

The contracts: a refusal in front of the service is told from the service's own
403; a file the designing Episode wrote that holds the line no longer ends the
run: the ask that showed it does nothing, and the next ask is made without that
file's text and passes; a root go whose
ask is refused does nothing, is no observation, and the next ask is made
without what the go before added, with a line saying so, and passes; each
refusal in a row leaves out one go further back, and with none left the run
fails saying so; a run continued after a refusal shows the same view and does
not make the refused ask again; a child Episode whose every ask is refused
fails, and its parent is told why without the refused text; and the parts code
works out stand whole in the view whatever is left out.
"""

from __future__ import annotations

import asyncio
import copy
import json
import re
from collections.abc import Mapping
from pathlib import Path
from types import SimpleNamespace

import jsonschema
import pytest

from episode_runtime.folder_runner import continue_tree, run_tree
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.episode_support import clock
from gpal.episodic_workflow.episode_support.model_asking import ModelUnavailable, RefusedByFirewall, firewall_refusal
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child import yield_estimator as design_estimator
from gpal.episodic_workflow.root.design_child.messages.internal_summary import internal_summary as design_summary
from gpal.episodic_workflow.root.design_child.messages.internal_summary_parts import OPEN_PART, WHOLE
from gpal.episodic_workflow.root.messages.internal_summary import LEFT_OUT_GOES, REFUSED, internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_CHILD
from gpal.run import ROOT_FOLDER, root_message, supplies_for
from llm_call_library.transport import ModelCallFailed, ModelTransportResponse
from tests.gpal.test_root_view import MEASURE, NAMING, TASK, TEXT_CHARS, Children, _long_run, _standing

# The line the firewall refuses wherever it stands in a request: an ordinary line of Python.
MARKER = "if (count or 0) > 0: total += 0.5"
BLOCK_PAGE = (
    "<!DOCTYPE html><html><head><title>Attention Required! | Example Firewall</title></head>"
    "<body><h1>Sorry, you have been blocked</h1></body></html>"
)
OWN_403 = '{"error": {"message": "this token is not allowed to use the model", "type": "forbidden"}}'
NOTES = "notes.py"
SHOWS_NOTES = f"cat {NOTES}"
# A go that passes and adds nothing the firewall reads: the measures named again, which stay as first named.
AGAIN = {"choice": "name_measures", "measures": [MEASURE]}
ROOT, DESIGN_PATH = ROOT_FOLDER.name, f"{ROOT_FOLDER.name}/{DESIGN_CHILD}"
NAME = "Counter"
DESIGN = {
    "choice": "design",
    "name": NAME,
    "settle": "How many lines the files in the working folder hold.",
    "needs": [{"name": "lines", "what": "the number of lines", "for": "to weigh it"}],
    "known": "the files are in the working folder",
}
GRADER = "episode_graders."


def _blocked() -> ModelCallFailed:
    """What the transport raises for a request the firewall refused, its page passed on as a 400's words are."""

    return ModelCallFailed(f"the model service replied HTTP 403: {BLOCK_PAGE}", {"model": "scripted"})


def _judged(request) -> dict:
    """A grader's answer that sees nothing either way, in the graders' form: no to every question its ask carries."""

    questions = request.messages[-1]["content"].rsplit("\n\nQUESTIONS\n", 1)[1]
    numbers = re.findall(r"(?m)^(\d+)\. ", questions)
    return {"answers": [{"question": int(number), "answer": "no", "file": None, "quote": None, "why": "not told"} for number in numbers]}


def _thawed(value):
    """A form as the transport is handed it, read-only views and tuples within, as plain JSON."""

    if isinstance(value, Mapping):
        return {key: _thawed(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_thawed(item) for item in value]
    return value


class Cut(BaseException):
    """Ends the process where a script ends, as a process that is cut off ends."""


class Service:
    """The model service behind a firewall: a request whose text holds MARKER is refused with the firewall's page,
    and any other is answered by its role from the scripts; a role with no answer left cuts the process.

    ``refusing_after`` is how many asks are answered before the firewall begins to refuse, as when its owner adds
    a pattern while a run goes on; by default it refuses from the first.
    """

    def __init__(self, root=(), design=(), first=None, refusing_after=0):
        self.scripts = {root_task.ROLE: list(root), design_task.ROLE: list(design)}
        self.first = first
        self.refusing_after = refusing_after
        self.asked: list[tuple[str, str]] = []
        self.refused: list[tuple[str, str]] = []

    async def __call__(self, request):
        role = request.call_role or ""
        text = "\n".join(message["content"] for message in request.messages)
        if self.first is not None:
            failure, self.first = self.first, None
            raise failure
        if MARKER in text and len(self.asked) >= self.refusing_after:
            self.refused.append((role, request.messages[-1]["content"]))
            raise _blocked()
        self.asked.append((role, request.messages[-1]["content"]))
        if role.startswith(GRADER):
            answer = _judged(request)
            jsonschema.validate(answer, _thawed(request.answer_schema))
            return ModelTransportResponse(text=json.dumps(answer), route={"model": "scripted"})
        script = self.scripts[role]
        if not script:
            raise Cut()
        return ModelTransportResponse(text=json.dumps(script.pop(0)), route={"model": "scripted"})

    def views(self, role=root_task.ROLE):
        return [text for asked_role, text in self.asked if asked_role == role]


@pytest.fixture
def world(tmp_path, monkeypatch):
    working = tmp_path / "working"
    working.mkdir()
    (working / NOTES).write_text(f"{MARKER}\n", encoding="utf-8")
    out = tmp_path / "run"
    # One reading for every go, so a go made again after a cut is shown what the cut attempt was shown.
    monkeypatch.setattr(clock, "time", SimpleNamespace(time=lambda: 1000.0))

    def run(service, continued=False):
        supplies = supplies_for(
            transport=service,
            terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(working)}),
            out_dir=out,
            settings=settings_from({}),
        )
        tree = (
            continue_tree(ROOT_FOLDER, record_dir=out, supplies=supplies)
            if continued
            else run_tree(ROOT_FOLDER, root_message(TASK), record_dir=out, supplies=supplies)
        )
        return asyncio.run(tree)

    def cut(service, continued=False):
        with pytest.raises(Cut):
            run(service, continued)
        return service

    def outcomes(episode=ROOT):
        lines = (out / "record.jsonl").read_text(encoding="utf-8").splitlines()
        return [event["outcome"] for event in map(json.loads, lines) if event["event"] == "go" and event["episode"] == episode]

    return SimpleNamespace(run=run, cut=cut, outcomes=outcomes)


# -- telling a refusal in front of the service from the service's own 403 ----------------------------------------


def test_a_block_page_is_a_refusal_in_front_of_the_service_and_the_services_own_403_is_not():
    refused = firewall_refusal(f"ModelCallFailed: the model service replied HTTP 403: {BLOCK_PAGE}")

    assert refused is not None and "Attention Required! | Example Firewall" in refused
    assert firewall_refusal(f"ModelCallFailed: the model service replied HTTP 403: {OWN_403}") is None
    # A 403 that comes with nothing said cannot be told either way.
    assert firewall_refusal("ModelCallFailed: the model service replied HTTP 403") is None


@pytest.mark.parametrize("said", [OWN_403, None])
def test_the_services_own_403_still_stops_the_run(world, said):
    words = "the model service replied HTTP 403" + (f": {said}" if said else "")
    service = Service(root=[NAMING], first=ModelCallFailed(words, {"model": "scripted"}))

    with pytest.raises(ModelUnavailable):
        world.run(service)
    assert world.outcomes() == []


# -- the sequence of the run that was stopped ------------------------------------------------------------------------


def test_a_file_the_designing_episode_wrote_that_holds_the_line_no_longer_ends_the_run_and_the_ask_after_leaves_it_out(world):
    written = {"choice": "write", "why": "the measure is to be written", "file": "credit.py", "text": f"{MARKER}\n"}
    clean = {"choice": "read", "why": "look again", "file": "goal.py"}
    service = world.cut(Service(root=[NAMING, DESIGN], design=[written, clean]))
    first, refused, after = world.outcomes(DESIGN_PATH)

    # The write went through: the file holds the line, as the record does.
    assert first["did"] == "write" and first["wrote"] == {"credit.py": f"{MARKER}\n"}
    # The next ask showed that file and was refused: it did nothing, and the write is left out from then on.
    assert refused["nothing_done"] and refused[design_task.REFUSED] and refused[design_task.LEFT_OUT_GOES] == [1]
    # The ask after it was made without the file's text, with the line in its place, and its answer was carried out.
    asked = service.views(design_task.ROLE)
    assert MARKER not in asked[-1] and design_task.not_shown(1) in asked[-1]
    assert after["did"] == "read"
    # The refused go did nothing: it is observed all the same, as a go that added nothing, beside the write and the read.
    record = [{"go": go, "credit_before": 0.0, "credit_after": 0.0, "outcome": outcome} for go, outcome in enumerate((first, refused, after), start=1)]
    assert [entry["go"] for entry in design_estimator.actions(record)] == [1, 2, 3]


def _carried(command):
    return {"choice": "carry_out", "command": command}


def test_a_root_go_whose_ask_is_refused_does_nothing_and_the_next_ask_leaves_out_what_the_go_before_added(world):
    service = world.cut(Service(root=[NAMING, _carried(SHOWS_NOTES), AGAIN]))
    outcomes = world.outcomes()
    refused, after = outcomes[2], outcomes[3]
    shown = _standing(service.views()[2])

    assert refused["nothing_done"] and "choice" not in refused and refused[REFUSED]
    assert refused[LEFT_OUT_GOES] == [2] and MARKER not in json.dumps(refused)
    # No observation: no way of learning counts it.
    assert internal_summary({"task": TASK}, outcomes[:3])["ways"] == internal_summary({"task": TASK}, outcomes[:2])["ways"]
    # The next ask holds nothing of go 2's command or output, says so in its place, and passes.
    assert MARKER not in service.views()[2] and after["choice"] == "name_measures"
    step = shown["carried_out"][0]
    assert step["go"] == 2 and step["exit_code"] == 0 and "output" not in step and step[root_words.NOT_SHOWN] == root_view.not_shown(2)
    assert len(service.refused) == 1
    # What go 2 did is whole in the record.
    assert MARKER in outcomes[1]["output"]


def test_each_refusal_in_a_row_leaves_out_one_go_further_back(world):
    # Go 2 shows the line and go 3 shows something else; the firewall refuses the line only from the fourth ask.
    service = world.cut(Service(root=[NAMING, _carried(SHOWS_NOTES), _carried("echo other"), AGAIN], refusing_after=3))
    outcomes = world.outcomes()

    assert [outcome.get(LEFT_OUT_GOES) for outcome in outcomes[3:5]] == [[3], [2, 3]]
    assert all("choice" not in outcome for outcome in outcomes[3:5])
    assert outcomes[5]["choice"] == "name_measures" and len(service.refused) == 2
    assert MARKER not in service.views()[3]


def test_with_no_go_left_to_leave_out_the_run_fails_saying_so(world):
    # The measure's own words hold the line, and the measures are shown whatever is left out.
    naming = {**NAMING, "measures": [{**MEASURE, "meaning": f"the error, counted as in {MARKER}"}]}
    service = Service(root=[naming, AGAIN])

    with pytest.raises(RefusedByFirewall, match="nothing left to leave out") as failed:
        world.run(service)
    outcomes = world.outcomes()

    assert [outcome.get(LEFT_OUT_GOES) for outcome in outcomes] == [None, [1]]
    assert len(service.refused) == 2 and MARKER not in str(failed.value)


def test_a_run_continued_after_a_refusal_shows_the_same_view_and_does_not_make_the_refused_ask_again(world):
    cut = world.cut(Service(root=[NAMING, _carried(SHOWS_NOTES)]))
    assert world.outcomes()[2][LEFT_OUT_GOES] == [2]

    again = world.cut(Service(root=[AGAIN]), continued=True)

    assert again.views()[0] == cut.views()[-1] and MARKER not in again.views()[0]
    assert again.refused == [] and len(cut.refused) == 1
    assert world.outcomes()[3]["choice"] == "name_measures"


def test_a_child_whose_every_ask_is_refused_fails_and_its_parent_is_told_why_without_the_refused_text(world):
    design = {**DESIGN, "known": f"the files are in the working folder; one holds the line {MARKER}"}
    service = world.cut(Service(root=[NAMING, design, AGAIN]))
    outcomes = world.outcomes()
    failed = outcomes[1]["commissioned"][0]["failed"]

    assert "nothing left to leave out" in failed and MARKER not in failed
    # The root's next ask carried the design go's message in "last", so that go is left out, and the ask after passes.
    assert outcomes[2][LEFT_OUT_GOES] == [2] and outcomes[3]["choice"] == "name_measures"
    shown = _standing(service.views()[2])
    assert MARKER not in service.views()[2]
    assert shown["episodes"][NAME]["design"] == {"failed": True, root_words.NOT_SHOWN: root_view.not_shown(2, root_view.SEE_DESIGN_AGAIN)}


# -- what code works out stands whole ---------------------------------------------------------------------------------


@pytest.mark.parametrize("left_out", ["all", "latest", "every_other"])
def test_the_parts_code_works_out_stand_whole_whatever_is_left_out(tmp_path, left_out):
    outcomes = _long_run(40)
    goes = range(1, len(outcomes) + 1)
    chosen = {"all": list(goes), "latest": list(goes)[-6:], "every_other": list(goes)[::2]}[left_out]
    refusal = {"nothing_done": True, REFUSED: "refused", "at": 400.0, "started": 0.0}
    whole = internal_summary({"task": TASK}, [*outcomes, refusal])
    shorter = internal_summary({"task": TASK}, [*outcomes, {**refusal, LEFT_OUT_GOES: chosen}])
    whole_view = _standing(root_view.view(whole, Children(tmp_path), 410.0, TEXT_CHARS, tmp_path / "saved").under(None))
    shown_text = root_view.view(shorter, Children(tmp_path), 410.0, TEXT_CHARS, tmp_path / "saved").under(None)
    shown = _standing(shown_text)

    for part in ("measures", "subject", "conditions", "situation", "limits", "truths", "sheets", "held", "most", "ways", "by_hand", "since_credit_rose", "time_left", "elapsed", "task_scores"):
        assert shown[part] == whole_view[part]
    for kept, step in zip(shown["carried_out"], whole_view["carried_out"], strict=True):
        assert {key: kept.get(key) for key in ("go", "exit_code", "truth", "spends", "spent")} == {
            key: step.get(key) for key in ("go", "exit_code", "truth", "spends", "spent")
        }
        assert (step["go"] in chosen) == (root_words.NOT_SHOWN in kept) == ("output" not in kept)
    for name, episode in whole_view["episodes"].items():
        # Of a design a left-out go brought, the numbers stand: the share of each level of its tests.
        assert shown["episodes"][name]["design"]["levels"] == episode["design"]["levels"]
        assert (root_words.NOT_SHOWN in shown["episodes"][name]["design"]) == (whole["brought_by"]["episodes"][name]["design"] in chosen)
    # What a left-out go carried out is nowhere in the view, and a quote of what a design met is never shown.
    for step in whole["carried_out"]:
        assert (step["command"] in shown_text) == (step["go"] not in chosen)
    assert "q" * 150 not in shown_text


def test_the_designing_episodes_view_keeps_what_code_works_out_and_leaves_out_what_the_go_added():
    question = {"question": "q", "kind": "principle", "about": "goal.py", "by": "grader", "answer": "yes", "file": "goal.py",
                "quote": MARKER, "quote_found": True, "found_as": "as written", "not_found": None, "why": "w", "counts": True}
    sheet = {"element": "goal", "questions": [question], "principles": {"followed": 1, "of": 1}, "violations": {"found": 0, "of": 0},
             "unproven": 0, "met": 1, "of": 1, "share": 1.0, "failed": None, "kept": False}
    sat = {
        "did": "write", "why": "w", "file": "goal.py", "error": None,
        "wrote": {"goal.py": f"# {MARKER}\n"}, "loads": {"goal.py": True}, "measured": None,
        "checks": {"folder_loads": {"passed": True, "seen": MARKER, "reason": MARKER}},
        "sheets": {"goal": sheet}, "scoring": {"credit": 1.0, "most": 2.0, "columns": {"goal": 1.0}, "left_out": []},
        "nothing_done": False,
    }
    refusal = {"did": "nothing", "nothing_done": True, design_task.REFUSED: "refused", design_task.LEFT_OUT_GOES: [1]}
    given = {"name": NAME, "directory": "/nowhere", "settle": "s", "needs": [{"name": "p", "what": "p", "for": "p"}], "known": "k", "from_parent": {"settle": "s", "for": "f"}}
    summary = design_summary(given, [copy.deepcopy(sat), refusal])
    # With the part the write opened, and with the folder as a whole, where the checks and the sheets stand.
    shown, whole = (
        design_task._shown(design_task._as_shown({**summary, OPEN_PART: part}), Path("/nowhere") / NAME, None) for part in ("goal", WHOLE)
    )

    assert summary[OPEN_PART] == "goal"
    for view in (shown, whole):
        assert MARKER not in view and design_task.not_shown(1) in view
    scored = summary["scoring"]
    assert "goal: share 1.00, 1 of 1 principles followed, 0 of 0 violations found" in whole
    assert f"credit {scored['credit']:.4g} of the most {scored['most']:.4g}" in shown and "folder_loads passed" in whole
    # The summary itself keeps everything whole, for code to read.
    assert summary["files"]["goal.py"]["text"] == f"# {MARKER}\n" and summary["checks"]["folder_loads"]["seen"] == MARKER
