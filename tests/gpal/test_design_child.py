"""Behaviour of GPAL's designing Episode (design_child), its goes made as a run makes them.

Its folder is loaded as a run loads it, and its goes are made on the summary
of the outcomes so far, with its credit read after each. Its tools are the
ones its episode.py binds, all real: the file tools acting in a working folder
of the test's own, the code checks and the graders. Every ask of a model, its
own choice and each grader's, goes through the library's ask_model to a
scripted model service: a choice is answered from a list, and a grader by a
verdict set for its element, quoting lines the folder holds when it has a
verdict to quote.

The contracts: after a write the outcome holds the code checks and a sheet
for every element (the other steps are in ``test_design_child_steps``); the credit is the scoring sheet's and rises when an
element's share rises with the checks unchanged; every check passed with no
question answered the folder's way is not the most credit; a grader whose
answer could not be used leaves its column out and lowers nothing; an element
nothing of which changed keeps its sheet and its grader is not asked again;
the stop rule does not stop on a full pass of the checks alone and does stop
when writes stop changing the sheets; a go whose answer could not be used is
no observation; the report to the root holds what the root reads and the
sheets, and nothing made up for a check; what the Episode is to be built
around and the time are taken from the message and shown at every go;
the model is shown, with each part open, every question answered against it
with its quoted lines and why, and at every go what its parent's message said;
the part open shows its file whole however long, with its lines numbered, and
each other part one line naming what it defines; and every example the words
show about the library runs as written.
"""

from __future__ import annotations

import ast
import asyncio
import copy
import importlib
import inspect
import json
import re
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import file_tools, folder_tests, model_asking, terminal_command
from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS
from gpal.episodic_workflow.episode_support.episode_graders_questions import QUESTIONS
from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model
from gpal.episodic_workflow.episode_support import example_lookup
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child.credit import checks_of, scoring
from gpal.episodic_workflow.root.design_child.versions import BEST, VERSIONS, WORKING, standings
from gpal.episodic_workflow.root.design_child.yield_estimator import most
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_ASKED, DESIGN_CHILD, msg_to_child
from gpal.episodic_workflow.episode_support.outcome_words import NOT_LOOKED
from gpal.episodic_workflow.root.messages.read_from_child import design_held, read_from_child
from llm_call_library import ModelTransportResponse
from episode_runtime.episode_folder import PARTS, loaded
from gpal.episodic_workflow.root.design_child.messages.internal_summary_parts import FOLDER_PARTS, OPEN, part_of
from gpal.episodic_workflow.root.design_child.task_parts import numbered
from episode_runtime.episode_folder_messages import message_problems, report_problems

DESIGN_CHILD_FOLDER = Path(design_task.__file__).resolve().parent
NAME = "tokens"

# A small Episode folder, the one the scripted writes give: it loads and binds the library's tools.
TINY = {
    "goal.py": (
        '"""Which tokenizer in tok/ gives the lowest held-out error."""\n'
        'GOAL = "Which of the three tokenizers in tok/ gives the lowest error on the held-out files."\n'
        'RESULT = "The error of each tokenizer, and the lowest."\n'
    ),
    "task.py": (
        '"""The model gives one measuring command, and the go runs it."""\n'
        "from gpal.episodic_workflow.episode_support.model_asking import Rejection\n\n"
        'FORM = {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}\n\n\n'
        "def admit(value):\n"
        "    return value\n\n\n"
        "async def go(summary, tools, children):\n"
        "    try:\n"
        '        chosen = await tools["ask_model"]("measures", "Give one command, such as cat tok/errors.txt.", "tok/", admit, FORM)\n'
        "    except Rejection as refused:\n"
        '        return {"nothing_done": True, "why": refused.detail}\n'
        '    measured = await tools["run_command"](chosen["command"])\n'
        '    return {"output": measured["output"], "nothing_done": False}\n'
    ),
    "credit.py": (
        '"""How many outputs were read."""\n'
        'MEANING = "How many measuring outputs were read."\n\n\n'
        "def credit(summary):\n"
        '    return float(len(summary["outputs"]))\n'
    ),
    "yield_estimator.py": (
        '"""The line through the record."""\n'
        "from gpal.episodic_workflow.episode_support.accumulation import accumulation_curve, accumulation_yield\n\n"
        'FORMULA = "expected_next_gain = (initial_expectation + gained) / (n + 1)"\n'
        'SETTINGS = {"initial_expectation": 2.0, "score_resolution": 0.5}\n\n\n'
        "def fit(record, settings):\n"
        '    credits = [record[0]["credit_before"], *(entry["credit_after"] for entry in record)]\n'
        "    report = accumulation_yield(accumulation_curve(credits), initial_expectation=settings[\"initial_expectation\"], "
        'score_resolution=settings["score_resolution"])\n'
        '    return {"fitted": True, "expected_next_gain": report.yield_expectation, "upper": None, "stop": report.should_yield}\n\n\n'
        "def should_stop(fit_result, settings):\n"
        '    return fit_result["stop"]\n'
    ),
    "messages/read_from_parent.py": (
        '"""What it is given."""\n'
        'ACCEPTS = {"folder": "where the tokenizers are"}\n'
        'REQUIRED = ("folder",)\n\n\n'
        "def read_from_parent(message):\n"
        '    return dict(message["given"])\n'
    ),
    "messages/internal_summary.py": (
        '"""Where it stands."""\n\n\n'
        "def internal_summary(given, outcomes):\n"
        '    return {"given": given, "outputs": [outcome["output"] for outcome in outcomes if "output" in outcome]}\n'
    ),
    "messages/final_to_parent.py": (
        '"""Its report."""\n'
        'OFFERS = {"errors": "what the measuring command printed"}\n\n\n'
        "def final_to_parent(summary, asked):\n"
        '    return {"found": {"errors": summary["outputs"]}, "not_settled": {}, "needs": []}\n'
    ),
    "episode.py": (
        '"""Its tools."""\n'
        "from gpal.episodic_workflow.episode_support.model_asking import ask_model\n"
        "from gpal.episodic_workflow.episode_support.terminal_command import run_command\n\n"
        'TOOLS = {"ask_model": ask_model, "run_command": run_command}\n'
    ),
}


def _write(file, text):
    return {"choice": "write", "file": file, "text": text}


# A look at the folder: it changes nothing.
READ = {"choice": "read", "file": "task.py"}
REFUSED = {"choice": "neither"}
GIVEN = {"folder": "tok"}
SUMMARY_OF_TINY = [{"given": GIVEN, "outputs": []}, {"given": GIVEN, "outputs": ["0.142"]}]
CHECK = {
    "choice": "check",
    "asked": ["errors"],
    "given": GIVEN,
    "outcomes": [{"output": "0.142", "nothing_done": False}],
    "more_established": SUMMARY_OF_TINY,
    "unrelated_pairs": [],
    "records": {
        "nothing_earned_yet": [[{"go": 1, "credit_before": 0.0, "credit_after": 0.0, "outcome": {"output": ""}}]],
    },
}


# -- scripted model service -------------------------------------------------------


def _asked(text):
    """The questions a grader's ask puts to the model, in order."""
    return re.findall(r"^\d+\. (.+)$", text.split("\nQUESTIONS\n", 1)[1], re.MULTILINE)


KIND = {question["ask"]: question["kind"] for questions in QUESTIONS.values() for question in questions}


class Service:
    """The model service behind the library's ask_model.

    A choice is answered from ``choices`` in order. A grader is answered by the verdict ``verdicts`` holds for its
    element (not_met when none is set): "met" answers every principle yes and every violation no, "not_met" the
    other way round, a yes quoting the first line of the first file the grader reads that the folder holds; and
    "unusable" is no JSON at all. ``graded`` keeps, for each ask, the element it was about.
    """

    def __init__(self, folder: Path):
        self.folder = folder
        self.choices: list[dict] = []
        self.verdicts: dict[str, str] = {}
        self.chooser_saw: list[str] = []
        # The words the model that chooses was sent with each view: the system message.
        self.chooser_words: list[str] = []
        self.graded: list[str] = []

    def _quoted(self, element: str) -> tuple[str, str]:
        reads = ELEMENTS[element]["reads"]
        for file in PARTS if reads == "all" else reads:
            if (self.folder / file).is_file():
                return file, (self.folder / file).read_text().splitlines()[0]
        raise AssertionError(f"the folder holds no file {element} reads")

    def _judged(self, element: str, text: str) -> str:
        verdict = self.verdicts.get(element, "not_met")
        if verdict == "unusable":
            return "I will now judge the folder."
        file, quote = self._quoted(element)
        answers = []
        for number, question in enumerate(_asked(text), start=1):
            yes = (KIND[question] == "principle") == (verdict == "met")
            answers.append(
                {"question": number, "answer": "yes" if yes else "no", "file": file if yes else None,
                 "quote": quote if yes else None, "why": f"{file} is as quoted"}
            )
        return json.dumps({"answers": answers})

    async def __call__(self, request):
        role = request.call_role or ""
        if role.startswith("episode_graders."):
            element = role.split(".", 1)[1]
            self.graded.append(element)
            return ModelTransportResponse(self._judged(element, request.messages[-1]["content"]), {})
        self.chooser_saw.append(request.messages[-1]["content"])
        self.chooser_words.append(request.messages[0]["content"])
        return ModelTransportResponse(json.dumps(self.choices.pop(0)), {})


class NoChildren:
    """What a run hands a go of its children: the folder where it may write child Episode folders, and none yet."""

    def __init__(self, directory: Path):
        self.folder = directory / "children"
        self.folder.mkdir(parents=True, exist_ok=True)

    def names(self):
        return []

    def goes(self, name):
        return []


def _handed(tools):
    """The tools as a run hands them to a go: each awaited, whether the bound function is plain or async."""

    def awaited(tool):
        async def call(*args, **kwargs):
            returned = tool(*args, **kwargs)
            return await returned if inspect.isawaitable(returned) else returned

        return call

    return {name: awaited(tool) for name, tool in tools.items()}


def _plain(value):
    return json.loads(json.dumps(value))


# -- design_child's goes, as a run makes them ----------------------------------------


def _message(directory: Path, measures=None, **more):
    """The message the root sends design_child, made by the root's own msg_to_child; ``more`` are further pieces of
    what it gives, as the root's half of the contract hands them."""

    request = {
        "name": NAME,
        "settle": "which of the three tokenizers in tok/ gives the lowest error on the held-out files",
        "needs": [{"name": "errors", "what": "the error of each, measured", "for": "to choose one"}],
        "known": "the tokenizers are in tok/; nothing has been measured",
        "directory": str(directory),
    }
    message = msg_to_child(DESIGN_CHILD, {"measures": measures or []}, request)
    message["given"] |= more
    return message


class Designing:
    """One run of design_child: each go is made on the summary of the outcomes so far, and kept in its record."""

    def __init__(self, design, directory: Path, service: Service, **more):
        self.design = design
        self.message = _message(directory, **more)
        assert message_problems(design, self.message) == []
        self.given = design.parts["read_from_parent"].read_from_parent(copy.deepcopy(self.message))
        self.folder = directory / NAME
        self.service = service
        self.tools = _handed(design.parts["episode"].TOOLS)
        self.children = NoChildren(directory)
        self.outcomes: list[dict] = []
        self.record: list[dict] = []
        # The real runs a go's commission is answered with, in order, each (goes, report) as the runner hands them;
        # a commission with none left is taken off the outcome and kept here, as a go whose run nobody made.
        self.runs: list[tuple[list, dict]] = []
        self.not_run: list[dict] = []

    def summary(self):
        return self.design.parts["internal_summary"].internal_summary(copy.deepcopy(self.given), copy.deepcopy(self.outcomes))

    def credit(self):
        return self.design.parts["credit"].credit(self.summary())

    def go(self, answer, verdicts=None):
        self.service.choices.append(answer)
        self.service.verdicts = dict(verdicts or {})
        before, summary = self.credit(), self.summary()
        returned = _plain(asyncio.run(self.design.parts["task"].go(summary, self.tools, self.children)))
        outcome = {key: value for key, value in returned.items() if key != "commission"}
        for entry in returned.get("commission", ()):
            if not self.runs:
                self.not_run.append(entry)
                continue
            goes, report = self.runs.pop(0)
            reader = self.design.parts["read_from_child"].read_from_child
            taken = _plain(reader(entry["child"], copy.deepcopy(report), copy.deepcopy(summary), copy.deepcopy(goes)))
            # As the runner says it: "ended_by" only when the bound the commission gave ended the run.
            bounded = {"ended_by": taken["ended_by"]} if taken["ended_by"] != "yield_stop" else {}
            outcome.setdefault("commissioned", []).append({"child": entry["child"], "request": entry["request"], "taken": taken, **bounded})
        self.outcomes.append(outcome)
        self.record.append({"go": len(self.record) + 1, "credit_before": before, "credit_after": self.credit(), "outcome": outcome})
        return outcome

    def write_all(self, files, verdicts=None):
        """One write go for each file, in order; the outcome of the last."""

        for file, text in files.items():
            outcome = self.go(_write(file, text), verdicts)
        return outcome

    def shown(self):
        """What the model that chooses was shown at the latest go."""

        return self.service.chooser_saw[-1]

    def words(self):
        """The words the model that chooses was sent at the latest go."""

        return self.service.chooser_words[-1]

    def fit(self, record=None):
        estimator = self.design.parts["yield_estimator"]
        return estimator.fit(copy.deepcopy(self.record if record is None else record), copy.deepcopy(estimator.SETTINGS))

    def stops_now(self):
        """Whether a run asking the stop rule on the record as it stands stops."""

        estimator = self.design.parts["yield_estimator"]
        fitted = self.fit()
        return fitted["fitted"] and estimator.should_stop(fitted, copy.deepcopy(estimator.SETTINGS))

    def stopped_at(self):
        """The go, counted from 1, at which a run walking the record go by go stops, or None."""

        estimator = self.design.parts["yield_estimator"]
        for count in range(1, len(self.record) + 1):
            fitted = self.fit(self.record[:count])
            if fitted["fitted"] and estimator.should_stop(fitted, copy.deepcopy(estimator.SETTINGS)):
                return count
        return None


@pytest.fixture
def design():
    with loaded(DESIGN_CHILD_FOLDER) as folder:
        yield folder


def _supplied(monkeypatch, tmp_path, service):
    """The run's supplies: the scripted model service, and a working folder of the test's own for the file tools."""

    working = tmp_path / "working"
    (working / "notes").mkdir(parents=True)
    (working / "notes" / "listing.txt").write_text("measure: python3 tok/measure.py NAME\nprints: error N\n", encoding="utf-8")
    supplies = {
        "model_transport": service,
        "settings": {},
        "terminal": {"backend": "local", "cwd": str(working)},
        "state_dir": str(tmp_path / "state"),
    }
    for module in (model_asking, file_tools, terminal_command):
        monkeypatch.setattr(module, "supplied", supplies.__getitem__)


@pytest.fixture
def designing(design, tmp_path, monkeypatch):
    service = Service(tmp_path / NAME)
    _supplied(monkeypatch, tmp_path, service)
    return Designing(design, tmp_path, service)


ALL_MET = dict.fromkeys(ELEMENTS, "met")


# The headings that begin a section of what the designing Episode is shown, each at the start of the view or after an
# empty line; "{" begins what else its summary says.
SECTION_HEADS = (
    "THE OTHER EXAMPLE FILES",
    "THE EXAMPLE FILES",
    "THE OTHER FILES OF THE FOLDER",
    "THE PART OPEN:",
    "VERSIONS OF THE FOLDER",
    "REAL GO OF THE VERSION YOU WORK FROM",
    "WHAT YOUR READS, SEARCHES, LOOKUPS AND REPLAYS RETURNED",
    "WHAT YOU HAVE TRIED",
    "{\n",
    "WHAT YOUR PARENT ASKED OF THIS DESIGN",
    "THE PARTS OF THE FOLDER",
)


def section_at(view, heading):
    """Where the section ``heading`` begins in ``view``, or None when it is not there."""

    found = re.search(rf"(?:\A|\n\n)({re.escape(heading)})", view)
    return None if found is None else found.start(1)


def shown_section(view, heading):
    """The section of ``view`` that ``heading`` begins, up to the next section of SECTION_HEADS; empty when there is
    none."""

    start = section_at(view, heading)
    if start is None:
        return ""
    rest = view[start + len(heading) :]
    ends = [found.start() for head in SECTION_HEADS if (found := re.search(rf"\n\n{re.escape(head)}", rest))]
    return view[start : start + len(heading) + min(ends, default=len(rest))]


def checklist_lines(text, part):
    """The lines of ``text`` that are ``part``'s line of the checklist: its marker in brackets, then its name."""

    return [line for line in text.splitlines() if re.match(rf"- \[[^\]]*\] {re.escape(part)} \(", line)]


def _passed(outcome):
    return {name: found["passed"] for name, found in outcome["checks"].items()}


def _sheet(element, share):
    of = len(QUESTIONS[element])
    return {"element": element, "questions": [], "met": round(share * of), "of": of, "share": share, "failed": None}


def _changed(checks, sheets, given):
    """A write's outcome cut to what the summary reads of it, holding these checks and sheets and their scoring."""

    return {
        "did": "write",
        "file": "task.py",
        "error": None,
        "wrote": {},
        "loads": {},
        "checks": checks,
        "sheets": sheets,
        "scoring": scoring(sheets, checks, given),
        "nothing_done": True,
    }


# -- the contracts ---------------------------------------------------------------------


def test_after_a_write_the_outcome_holds_the_code_checks_and_a_sheet_for_every_element(designing):
    outcome = designing.write_all(TINY, ALL_MET)

    assert outcome["did"] == "write" and outcome["error"] is None
    assert (designing.folder / "episode.py").read_text() == TINY["episode.py"]
    assert outcome["checks"] and all(isinstance(found["passed"], bool) for found in outcome["checks"].values())
    assert set(outcome["sheets"]) == set(ELEMENTS)
    assert all(sheet["element"] == element and sheet["failed"] is None for element, sheet in outcome["sheets"].items())
    # The graders judged the folder the writes left: every yes of a grader rests on a line code found in it.
    yeses = [each for sheet in outcome["sheets"].values() for each in sheet["questions"] if each["by"] == "grader" and each["answer"] == "yes"]
    assert yeses and all(each["quote_found"] for each in yeses)


def test_a_check_go_makes_every_check_on_its_inputs_and_grades_again(designing):
    designing.write_all(TINY)
    outcome = designing.go(CHECK, verdicts=ALL_MET)

    assert set(outcome["checks"]) == set(checks_of(designing.given))
    assert set(outcome["sheets"]) == set(ELEMENTS)
    # With made-up inputs a_go_can_adjust makes the dry goes, and the folder's go calls the library's ask_model.
    assert outcome["checks"]["a_go_can_adjust"]["passed"] is True


def test_the_credit_is_the_scoring_sheets_and_rises_when_an_elements_share_rises_with_the_checks_unchanged(designing):
    first = designing.write_all(TINY, {**ALL_MET, "goal": "not_met"})
    second = designing.go(_write("goal.py", TINY["goal.py"] + "# read again\n"), ALL_MET)

    assert _passed(first) == _passed(second)
    assert second["scoring"]["columns"]["goal"] > first["scoring"]["columns"]["goal"]
    for entry in designing.record:
        assert entry["credit_after"] == entry["outcome"]["scoring"]["credit"]
    assert designing.record[-1]["credit_after"] > designing.record[-2]["credit_after"]


def test_every_check_passed_with_no_element_met_is_not_the_most_credit_and_does_not_stop_the_design(design):
    given = design.parts["read_from_parent"].read_from_parent(_message(Path("/designs")))
    checks = {name: {"passed": True, "seen": {}, "reason": "passed"} for name in checks_of(given)}
    nothing_met = {element: _sheet(element, 0.0) for element in ELEMENTS}
    all_met = {element: _sheet(element, 1.0) for element in ELEMENTS}
    summary = design.parts["internal_summary"].internal_summary
    credit = design.parts["credit"].credit

    only_checks = credit(summary(given, [_changed(checks, nothing_met, given)]))
    every_column = credit(summary(given, [_changed(checks, all_met, given)]))
    # Every element and check full, but no test made and no real run: the levels count as nothing, not as left out.
    assert only_checks < every_column < scoring(all_met, checks, given)["most"]
    assert every_column == scoring(all_met, checks, given, None, dict.fromkeys(folder_tests.LEVELS, 0.0))["credit"]
    assert every_column < most()

    estimator = design.parts["yield_estimator"]
    outcome = {**_changed(checks, nothing_met, given), "started": 0.0, "ended": 60.0}
    record = [{"go": 1, "credit_before": 0.0, "credit_after": only_checks, "outcome": outcome}]
    fitted = estimator.fit(record, dict(estimator.SETTINGS))
    assert fitted["fitted"] and not estimator.should_stop(fitted, dict(estimator.SETTINGS))


def test_a_grader_that_failed_leaves_its_column_out_and_lowers_nothing(designing):
    judged = designing.write_all(TINY, {**ALL_MET, "task": "not_met"})
    failed = designing.go(_write("task.py", TINY["task.py"] + "# read again\n"), {**ALL_MET, "task": "unusable"})

    assert failed["sheets"]["task"]["failed"] and failed["sheets"]["task"]["share"] is None
    assert "task" in failed["scoring"]["left_out"] and "task" not in failed["scoring"]["columns"]
    others = {name: share for name, share in judged["scoring"]["columns"].items() if name != "task"}
    assert {name: failed["scoring"]["columns"][name] for name in others} == others


def test_a_later_go_whose_grader_failed_makes_a_lower_version_and_the_credit_and_the_folder_stay_at_the_best(designing):
    designing.write_all(TINY, ALL_MET)
    before = designing.summary()
    designing.go(_write("credit.py", TINY["credit.py"] + "# read again\n"), {**ALL_MET, "credit": "unusable"})
    after = designing.summary()
    stood = standings(after[VERSIONS], after["given"])

    # The change is a version of its own, worked from and lower than the one before it; the credit reads the best.
    assert after[WORKING] != before[WORKING] and stood[after[WORKING]]["score"] < stood[before[WORKING]]["score"]
    assert after[BEST] == before[WORKING]
    assert designing.record[-1]["credit_after"] == designing.record[-2]["credit_after"] == stood[after[BEST]]["score"]
    # The folder on disk is the best version, which is what the parent is handed; the summary shows the version worked from.
    assert (designing.folder / "credit.py").read_text() == TINY["credit.py"]
    assert after["files"]["credit.py"]["text"] == TINY["credit.py"] + "# read again\n"


def test_the_stop_rule_ends_the_design_when_writes_stop_changing_the_sheets_and_not_before_the_folder_is_written(designing):
    verdicts = {**ALL_MET, "fit": "not_met", "yield_estimator": "not_met"}
    designing.write_all(TINY, verdicts)
    written = len(designing.record)
    assert designing.stopped_at() is None
    # A run asks the stop rule after every go, so each new go needs only the record it ends.
    while not designing.stops_now() and len(designing.record) < 60:
        designing.go(_write("task.py", TINY["task.py"]), verdicts)

    stopped = designing.stopped_at()
    assert stopped is not None and stopped > written
    assert len({entry["credit_after"] for entry in designing.record[written - 1 :]}) == 1


def test_every_go_records_when_it_started_and_ended_and_the_model_is_not_shown_them(designing):
    outcomes = [designing.go(_write("goal.py", TINY["goal.py"]), ALL_MET), designing.go(READ, ALL_MET), designing.go(REFUSED)]
    designing.go(READ, ALL_MET)

    for outcome in outcomes:
        assert outcome["ended"] >= outcome["started"]
        assert repr(outcome["started"]) not in designing.shown() and repr(outcome["ended"]) not in designing.shown()


def test_a_go_whose_answer_could_not_be_used_is_observed_as_a_go_that_added_nothing(designing):
    designing.write_all(TINY, ALL_MET)
    without = copy.deepcopy(designing.record)
    refused = designing.go(REFUSED)

    assert refused["did"] == "nothing" and refused["nothing_done"] is True
    assert designing.summary()["rejected"]["why"]
    # However a go comes to nothing, it is a zero: it is counted, and it can only lower what the next is expected to add.
    with_it, before = designing.fit(), designing.fit(without)
    assert with_it["actions"] == before["actions"] + 1
    assert with_it["expected_next_gain"] <= before["expected_next_gain"]


def test_the_report_says_what_came_of_the_whole_design_and_keeps_the_checks_and_sheets_to_itself(designing):
    designing.write_all(TINY, {**ALL_MET, "goal": "not_met"})
    designing.go(CHECK, verdicts={**ALL_MET, "goal": "not_met"})
    report = designing.design.parts["final_to_parent"].final_to_parent(designing.summary(), list(DESIGN_ASKED))

    assert report_problems(designing.design, list(DESIGN_ASKED), report) == []
    taken = read_from_child(DESIGN_CHILD, report, {"measures": [], "episodes": {}}, [])
    levels = designing.summary()["levels"]
    assert taken["found"]["episode"] == NAME and taken["found"]["levels"] == levels
    # No real go was made of it, so it is not ready, and the report says so with the word for that.
    assert "ready" not in taken["found"] and taken["not_settled"]["ready"].startswith(NOT_LOOKED)
    # What each check saw and the graders' sheets stay with the designing Episode: only the asked pieces go up.
    assert set(taken["found"]) | set(taken["not_settled"]) == set(DESIGN_ASKED)
    assert design_held(taken) == {"episode": NAME, "levels": levels, "not_ready": taken["not_settled"]["ready"]}


def _opened_in_turn(designing, parts, verdicts=None):
    """Each part in turn named under "open" by a go that changes nothing, and the view of the go after: by part."""

    views = {}
    for part in parts:
        designing.go({"choice": "search", "pattern": "error", "where": "working_folder", OPEN: part}, verdicts)
        designing.go({"choice": "search", "pattern": "prints", "where": "working_folder"}, verdicts)
        views[part] = designing.shown()
    return views


def test_with_each_part_open_the_model_is_shown_every_question_answered_against_it_with_its_lines_and_why(designing):
    first = designing.write_all(TINY, {**ALL_MET, "goal": "not_met", "credit": "not_met", "messages": "unusable"})
    views = _opened_in_turn(designing, FOLDER_PARTS, ALL_MET)

    against = [(element, each) for element, sheet in first["sheets"].items() for each in sheet["questions"] if not each["counts"]]
    assert {"goal", "credit"} <= {element for element, _ in against}
    for _, each in against:
        text = views[part_of(each["about"])]
        # Named as answered against the folder, not only listed among the questions every grader asks.
        assert f"AGAINST ({each['kind']}, answered {each['answer']} by {each['by']}): {each['question']}" in text
        assert each["why"] in text
        if each["quote"]:
            assert each["quote"] in text
    # The grader that could not judge is said with every part its questions are about.
    for question in QUESTIONS["messages"]:
        assert first["sheets"]["messages"]["failed"] in views[part_of(question["file"])]


def test_the_parents_settle_and_for_are_shown_to_the_model_that_chooses_at_every_go(designing):
    designing.write_all(TINY, ALL_MET)

    for shown in designing.service.chooser_saw:
        assert designing.message["settle"] in shown
        assert designing.message["for"] in shown


SITUATION = [
    {"name": "the measuring script", "kind": "tool", "what": "prints the error of each tokenizer", "how": "run it on tok/",
     "mark": "tok/errors.txt"},
    {"name": "the held-out rows", "kind": "data", "what": "rows nobody trains on", "how": "read, never written",
     "mark": "data/heldout.csv"},
]
TIME = {"allowed": 7200, "elapsed": 1800}


@pytest.fixture
def built_around(design, tmp_path, monkeypatch):
    service = Service(tmp_path / NAME)
    _supplied(monkeypatch, tmp_path, service)
    return Designing(design, tmp_path, service, situation=SITUATION, time=TIME)


def test_what_it_is_built_around_and_the_time_are_taken_kept_and_shown_at_every_go(built_around):
    assert message_problems(built_around.design, built_around.message) == []
    built_around.write_all(TINY, ALL_MET)
    built_around.go(READ, ALL_MET)

    assert built_around.summary()["given"]["situation"] == SITUATION
    assert built_around.summary()["given"]["time"] == {"allowed": 7200.0, "elapsed": 1800.0}
    for text in built_around.service.chooser_saw:
        assert "WHAT THE EPISODE IS TO BE BUILT AROUND" in text and "THE TIME" in text
        for item in SITUATION:
            assert all(item[part] in text for part in ("name", "what", "how", "mark"))
        # The model is told the child's task reaches them through run_command and is handed the same list.
        assert 'under "given", as "situation"' in text and "run_command" in text


def test_a_request_with_neither_shows_neither(designing):
    designing.write_all(TINY, ALL_MET)
    text = designing.shown()
    assert "WHAT THE EPISODE IS TO BE BUILT AROUND" not in text and "THE TIME\n" not in text
    assert "built_around_used" not in designing.outcomes[-1]["checks"]


def test_being_built_around_is_paid_for_by_a_check_and_a_question_of_the_fit_grader(built_around):
    outcome = built_around.write_all(TINY, ALL_MET)

    used = outcome["checks"]["built_around_used"]
    # TINY's task reads tok/errors.txt and nothing reads data/heldout.csv: the check names the item not used.
    assert used["passed"] is False and "the held-out rows" in used["reason"]
    assert [each["found_in"] != [] for each in used["seen"]["items"]] == [True, False]
    fit_questions = [each["question"] for each in outcome["sheets"]["fit"]["questions"]]
    assert any("situation" in question for question in fit_questions)
    assert "built_around_used" in checks_of(built_around.given)


def test_nothing_made_up_for_a_check_leaves_the_designing_episode(designing):
    invented = 0.4082731
    designing.write_all(TINY, ALL_MET)
    check = {
        **CHECK,
        "outcomes": [{"output": str(invented), "nothing_done": False}],
        "more_established": [{"given": GIVEN, "outputs": []}, {"given": GIVEN, "outputs": [str(invented)]}],
    }
    designing.go(check, verdicts=ALL_MET)
    report = designing.design.parts["final_to_parent"].final_to_parent(designing.summary(), list(DESIGN_ASKED))

    # The trial produced the invented number, and the designing Episode's own record keeps it ...
    assert str(invented) in json.dumps(designing.outcomes[-1]["checks"])
    # ... and none of it is in what goes up.
    assert str(invented) not in json.dumps(report)
    assert set(report["found"]) | set(report["not_settled"]) == set(DESIGN_ASKED)
    assert report_problems(designing.design, list(DESIGN_ASKED), report) == []


def test_a_write_that_changes_one_file_asks_only_the_graders_that_read_it(designing):
    designing.write_all(TINY, ALL_MET)
    designing.service.graded.clear()
    outcome = designing.go(_write("yield_estimator.py", TINY["yield_estimator.py"] + "# read again\n"), ALL_MET)

    readers = {element for element, entry in ELEMENTS.items() if entry["reads"] == "all" or "yield_estimator.py" in entry["reads"]}
    assert set(designing.service.graded) == readers
    assert {element for element, sheet in outcome["sheets"].items() if not sheet["kept"]} == readers
    designing.service.graded.clear()
    designing.go(READ, ALL_MET)
    assert designing.service.graded == []  # nothing changed: nothing is judged again, and the credit holds
    assert designing.record[-1]["credit_after"] == designing.record[-2]["credit_after"]


COMMANDS = [{"command": "python3 tok/measure.py", "exit_code": 0, "output": "error 0.142"}]
ANSWERS = [{"command": "python3 tok/measure.py"}]


def test_a_check_go_tries_whether_credit_and_stop_follow_the_work_and_counts_them(designing):
    designing.write_all(TINY, ALL_MET)
    check = {
        **CHECK,
        "better_pairs": [[[{"output": "0.142"}], [{"output": "0.131"}]]],
        "improving": [{"output": "0.142"}, {"output": "0.137"}, {"output": "0.131"}],
        "commands": COMMANDS,
        "answers": ANSWERS,
    }
    outcome = designing.go(check, verdicts=ALL_MET)

    made = outcome["checks"]
    for name in ("credit_rises_with_better", "stop_holds_while_improving", "work_of_a_command_counts"):
        assert name in made and name in checks_of(designing.given)
    # TINY's credit counts the outputs read, so a better output earns nothing more.
    assert made["credit_rises_with_better"]["passed"] is False
    passed = sum(found["passed"] for found in made.values())
    assert outcome["scoring"]["columns"]["code_checks"] == passed / len(checks_of(designing.given))


def test_the_designing_folder_loads_and_its_words_build(design):
    assert set(design.parts) >= {"task", "credit", "yield_estimator", "episode"}
    assert design_task._choosing()
    for element in ELEMENTS:
        assert element in design_task._grading()


# -- the examples the words show -------------------------------------------------------


def test_the_python_example_the_words_hold_runs_as_written(tmp_path, monkeypatch):
    folder = tmp_path / "built"
    folder.mkdir()
    (folder / "__init__.py").write_text("", encoding="utf-8")
    (folder / "example.py").write_text(design_task.OWN_GRADER_EXAMPLE, encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    importlib.import_module(f"{folder.name}.example")


def test_the_whole_check_answer_shown_is_one_the_task_admits():
    admitted = design_task._admit_choice(json.loads(design_task.CHECK_EXAMPLE))

    assert admitted["choice"] == "check"


def test_the_part_open_shows_its_file_whole_however_long_with_its_lines_numbered_and_each_other_part_one_line(designing):
    designing.write_all(TINY, ALL_MET)
    long_task = TINY["task.py"] + "".join(f"# line {number} of a long file\n" for number in range(900)) + "# the last line\n"
    designing.go(_write("task.py", long_task), ALL_MET)
    # A read of another file, which would open its part, with "open" naming the part to show next.
    designing.go({"choice": "read", "file": "goal.py", OPEN: "task"}, ALL_MET)
    designing.go({"choice": "search", "pattern": "^GOAL ="}, ALL_MET)
    shown = designing.shown()
    checklist = shown_section(shown, "THE PARTS OF THE FOLDER")

    assert len(long_task) > 20_000
    assert numbered(long_task) in shown
    for file, text in TINY.items():
        if part_of(file) != "task":
            # Every other file written stands whole too, once, and its part in one line of the checklist.
            assert shown.count(numbered(text)) == 1, file
            assert len(checklist_lines(checklist, part_of(file))) == 1, file


# -- the copy step: the library copied into the folder ----------------------------------------------


def test_a_copy_puts_the_librarys_file_in_the_folders_support_and_shows_an_unchanged_copy_as_one_line(designing):
    outcome = designing.go({"choice": "copy", "file": "yield_estimators/stop_rules.py"}, ALL_MET)
    support = designing.folder / "support"

    # The rule, with the library modules it imports, each importing its neighbours in the folder's own support.
    assert outcome["did"] == "write" and outcome["copied_from"] == "yield_estimators/stop_rules.py"
    assert {"support/stop_rules.py", "support/accumulation.py", "support/completion.py"} <= set(outcome["wrote"])
    for copy in support.glob("*.py"):
        tree = ast.parse(copy.read_text(encoding="utf-8"))
        assert not [node for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.level == 0 and (node.module or "").startswith("function_library")]
    # It changed the folder as a write does, so the checks and graders followed it.
    assert "checks" in outcome and "sheets" in outcome
    designing.go(READ, ALL_MET)
    shown = designing.shown()
    assert "support/stop_rules.py: the library's yield_estimators/stop_rules.py as copied, unchanged" in shown
    assert (support / "stop_rules.py").read_text(encoding="utf-8") not in shown
    # A second copy keeps the folder's own, which may have been changed on purpose.
    again = designing.go({"choice": "copy", "file": "yield_estimators/stop_rules.py"}, ALL_MET)
    assert "support/stop_rules.py" in again["kept"] and not again["wrote"]
