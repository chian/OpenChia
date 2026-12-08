"""Scripted goes of a built Episode folder: its own task, go after go, as the runner makes it, with no model, no
command and no file outside memory.

Each folder is written into pytest's tmp_path from the files of a small sound Episode, with one file changed where a
test needs a fault, and loaded as a run loads it.
"""

import asyncio
import shutil
import textwrap
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN
from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS, scoring_sheet
from gpal.episodic_workflow.episode_support.file_tools import read_file, write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.scripted_goes import FAILURE_LINE, FILLER_LINES, NOTHING_LINE, scripted_goes
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from method_loop.episode_folder import loaded

ROOT = Path(__file__).resolve().parents[3]
FIXTURES = Path(__file__).resolve().parent / "episode_folders"
ENTRY_KEYS = {"go", "outcome", "calls", "seconds", "credit_before", "credit_after", "fit", "stop"}


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


EPISODE = """\
from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.file_tools import read_file, write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"ask": ask_model, "run": run_command, "read": read_file, "write": write_file, "now": now}
"""

# Three kinds of step; the form requires every piece any of them needs, and the check asks for the command of a run.
TASK = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection

FORM = {
    "type": "object",
    "properties": {
        "choice": {"type": "string", "enum": ["run", "write", "read"]},
        "why": {"type": "string"},
        "command": {"type": "string"},
    },
    "required": REQUIRED,
}


def admit(value):
    if value.get("choice") == "run" and not value.get("command"):
        raise Rejection("missing_part", "command", "step 'run' needs a command")
    return value


async def go(summary, tools, children):
    try:
        answer = await tools["ask"]("step", "Answer in JSON.", f"done so far: {summary['done']}", admit, FORM)
    except Rejection as refused:
        return {"refused": refused.detail}
    at = await tools["now"]()
    if answer["choice"] == "run":
        ran = await tools["run"](answer["command"])
        return {"did": "run", "output": ran["output"], "at": at}
    if answer["choice"] == "write":
        wrote = await tools["write"]("notes/made.txt", "first line\\nsecond line\\n")
        return {"did": "write", "written": wrote["written"], "at": at}
    read = await tools["read"]("notes/made.txt")
    return {"did": "read", "found": read["found"], "text": read["text"], "at": at}
"""

SOUND_TASK = TASK.replace("REQUIRED", '["choice", "why", "command"]')
COMMAND_OPTIONAL = TASK.replace("REQUIRED", '["choice", "why"]')

FILES = {
    "goal.py": 'GOAL = "Try each kind of step once."\nRESULT = "What each step did."\n',
    "episode.py": EPISODE,
    "task.py": SOUND_TASK,
    "credit.py": textwrap.dedent(
        """\
        MEANING = "How many goes did something."


        def credit(summary):
            return float(len(summary["done"]))
        """
    ),
    "yield_estimator.py": textwrap.dedent(
        """\
        FORMULA = "The expected gain of the next go is the mean gain of the goes so far."
        SETTINGS = {"worth": 0.5}


        def fit(record, settings):
            if not record:
                return {"fitted": False, "expected_next_gain": None, "upper": None}
            mean = sum(entry["credit_after"] - entry["credit_before"] for entry in record) / len(record)
            return {"fitted": True, "expected_next_gain": mean, "upper": mean}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["worth"]
        """
    ),
    "messages/read_from_parent.py": textwrap.dedent(
        """\
        ACCEPTS = {"topic": "what the steps are about"}
        REQUIRED = ("topic",)


        def read_from_parent(message):
            return dict(message["given"])
        """
    ),
    "messages/internal_summary.py": textwrap.dedent(
        """\
        def internal_summary(given, outcomes):
            return {"topic": given["topic"], "done": [outcome for outcome in outcomes if "did" in outcome]}
        """
    ),
    "messages/final_to_parent.py": textwrap.dedent(
        """\
        OFFERS = {"done": "what each step did"}


        def final_to_parent(summary, asked):
            return {"found": {piece: summary["done"] for piece in asked}, "not_settled": {}, "needs": []}
        """
    ),
}

MESSAGE = {"settle": "what each step does", "for": "a test", "asked": ["done"], "given": {"topic": "steps"}}


def write_folder(tmp_path, changed=None):
    """The sound folder in tmp_path, with the files named in ``changed`` replaced by its texts."""
    folder = tmp_path / "steps"
    for name, text in {**FILES, **(changed or {})}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def scripted(path, message=MESSAGE, goes=None):
    with loaded(path) as folder:
        return asyncio.run(scripted_goes(folder, message, goes))


def test_a_sound_task_with_three_kinds_of_step_gets_one_go_of_each_recorded_as_the_runner_records_it(tmp_path):
    result = scripted(write_folder(tmp_path))

    assert result["choices"] == ["run", "write", "read"]
    assert [go["outcome"]["did"] for go in result["goes"]] == result["choices"]
    assert result["findings"] == {}
    for number, entry in enumerate(result["goes"], start=1):
        assert set(entry) == ENTRY_KEYS
        assert entry["go"] == number
        assert entry["credit_after"] - entry["credit_before"] == 1.0
        assert entry["fit"]["fitted"] is True and isinstance(entry["stop"], bool)
        for index, call in enumerate(entry["calls"], start=1):
            assert call["call"] == index
            assert {"call", "tool", "library", "arguments", "returned"} == set(call)
    run_go = result["goes"][0]
    ran = next(call for call in run_go["calls"] if call["library"] == _library(run_command))
    assert ran["returned"]["output"] == run_go["outcome"]["output"]
    assert ran["returned"]["exit_code"] == 0
    asked = next(call for call in run_go["calls"] if call["library"] == _library(ask_model))
    assert asked["returned"]["choice"] == "run"
    assert all(each["asks"][0]["admitted"] and each["asks"][0]["at_try"] == 1 for each in result["scripted"])


def test_the_clock_moves_forward_at_each_reading(tmp_path):
    result = scripted(write_folder(tmp_path))

    readings = [go["outcome"]["at"] for go in result["goes"]]
    assert readings == sorted(readings) and len(set(readings)) == len(readings)


def test_a_form_that_leaves_optional_what_the_check_requires_is_a_finding_and_admitted_on_the_second_try(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": COMMAND_OPTIONAL}))

    said = " ".join(result["findings"]["task.py"])
    assert "'run'" in said and "step 'run' needs a command" in said
    run_ask = result["scripted"][0]["asks"][0]
    assert run_ask["choice"] == "run"
    assert [each["admitted"] for each in run_ask["tries"]] == [False, True]
    assert run_ask["at_try"] == 2 and run_ask["answer"]["command"]
    assert result["goes"][0]["outcome"]["did"] == "run"


REFUSES_ALL = SOUND_TASK.replace(
    "def admit(value):\n",
    'def admit(value):\n    raise Rejection("unusable_answer", "answer", "no answer is ever taken")\n',
)


def test_a_check_that_refuses_everything_its_form_allows_meets_a_rejection_and_the_go_is_still_recorded(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": REFUSES_ALL}), goes=1)

    entry = result["goes"][0]
    assert entry["outcome"] == {"refused": "no answer is ever taken"}
    assert entry["calls"][0]["raised"].startswith("Rejection:")
    assert "no answer is ever taken" in " ".join(result["findings"]["task.py"])
    assert result["scripted"][0]["asks"][0]["admitted"] is False


TWICE = """\
async def go(summary, tools, children):
    first = await tools["run"]("python measure.py --seed 7")
    second = await tools["run"]("python measure.py --seed 7")
    other = await tools["run"]("python measure.py --seed 8")
    return {"did": "run", "outputs": [first["output"], second["output"], other["output"]]}
"""


def test_the_same_command_gets_the_same_output_holding_its_text_and_a_number(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": TWICE}), goes=1)

    first, second, other = result["goes"][0]["outcome"]["outputs"]
    assert first == second != other
    assert "python measure.py --seed 7" in first
    assert any(line.replace(".", "", 1).isdigit() for line in first.splitlines())


def test_a_file_written_on_one_go_is_read_back_on_a_later_one(tmp_path):
    result = scripted(write_folder(tmp_path))

    read = next(go for go in result["goes"] if go["outcome"]["did"] == "read")
    wrote = next(go for go in result["goes"] if go["outcome"]["did"] == "write")
    assert wrote["go"] < read["go"]
    assert read["outcome"]["found"] is True
    assert "first line" in read["outcome"]["text"] and "second line" in read["outcome"]["text"]
    returned = next(call["returned"] for call in read["calls"] if call["library"] == _library(read_file))
    assert returned["lines_in_file"] == 2
    assert any(call["library"] == _library(write_file) for call in wrote["calls"])


RAISES_ON_SECOND = SOUND_TASK.replace(
    "async def go(summary, tools, children):\n",
    'async def go(summary, tools, children):\n    if summary["done"]:\n        raise KeyError("missing piece")\n',
)


def test_a_task_that_raises_on_its_second_go_is_a_finding_against_task_py_and_the_first_go_stands(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": RAISES_ON_SECOND}))

    assert [go["go"] for go in result["goes"]] == [1]
    said = " ".join(result["findings"]["task.py"])
    assert "Go 2" in said and "KeyError" in said and "missing piece" in said and "task.py line" in said
    assert "Go 2" in result["ended"]


SUMMARY_RAISES = """\
def internal_summary(given, outcomes):
    if outcomes:
        return {"topic": given["topic"], "done": outcomes[0]["nowhere"]}
    return {"topic": given["topic"], "done": []}
"""

CREDIT_RAISES = """\
MEANING = "How many goes did something."


def credit(summary):
    return float(len(summary["done"])) / len(summary["done"])
"""


@pytest.mark.parametrize(
    ("changed", "file"),
    [
        ({"messages/internal_summary.py": SUMMARY_RAISES}, "messages/internal_summary.py"),
        ({"credit.py": CREDIT_RAISES}, "credit.py"),
    ],
)
def test_a_summary_or_credit_that_raises_is_a_finding_against_its_own_file(tmp_path, changed, file):
    result = scripted(write_folder(tmp_path, changed))

    assert file in result["findings"]
    assert "Go 1" in " ".join(result["findings"][file])
    assert "task.py" not in result["findings"]


COMMISSIONS = SOUND_TASK.replace(
    "async def go(summary, tools, children):\n",
    'async def go(summary, tools, children):\n    if summary["done"]:\n'
    '        return {"did": "commission", "commission": [{"child": "helper", "request": {}}]}\n',
)


def test_a_go_that_commissions_without_the_message_files_is_a_finding_against_each_and_the_goes_go_on(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": COMMISSIONS}))

    assert len(result["goes"]) > 2
    [entry] = result["goes"][1]["outcome"]["commissioned"]
    assert entry == {"child": "helper", "request": {}, "failed": entry["failed"]}
    for file in ("messages/msg_to_child.py", "messages/read_from_child.py"):
        assert file in entry["failed"] and "Go 2" in " ".join(result["findings"][file])
    assert "task.py" not in result["findings"]


# -- a parent: its goes carried through each commission, the child's run stood in for ------------------------------

PARENT_TASK = """\
async def go(summary, tools, children):
    last = children.last_run("helper")
    seen = len(last["goes"]) if last else 0
    return {"did": "commission", "seen": seen,
            "commission": [{"child": "helper", "request": {"turn": len(summary["done"])}}]}
"""

PARENT_FILES = {
    "task.py": PARENT_TASK,
    "episode.py": "TOOLS = {}\n",
    "messages/msg_to_child.py": textwrap.dedent(
        """\
        def msg_to_child(child, summary, request):
            return {"settle": f"turn {request['turn']}", "for": "the parent", "asked": ["done"],
                    "given": {"topic": summary["topic"]}}
        """
    ),
    "messages/read_from_child.py": textwrap.dedent(
        """\
        def read_from_child(child, report, summary, goes):
            return {"child": child, "report": report, "topic": summary["topic"],
                    "rose_on": [go["go"] for go in goes if go["credit_after"] > go["credit_before"]]}
        """
    ),
}

READ_RAISES = """\
def read_from_child(child, report, summary, goes):
    return report["found"]["done"]
"""


def write_parent(tmp_path, changed=None):
    """A parent Episode whose every go commissions the child ``helper`` (the sound folder, held inside it)."""
    parent = tmp_path / "parent"
    for name, text in {**FILES, **PARENT_FILES, **(changed or {})}.items():
        path = parent / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    shutil.copytree(write_folder(tmp_path), parent / "helper")
    return parent


def test_a_parent_whose_goes_commission_is_carried_through_each_commission_in_the_runners_shape(tmp_path):
    result = scripted(write_parent(tmp_path))

    assert len(result["goes"]) > 2 and result["findings"] == {}
    for number, go in enumerate(result["goes"], start=1):
        assert set(go) == ENTRY_KEYS
        [entry] = go["outcome"]["commissioned"]
        assert set(entry) == {"child", "request", "taken"} and "commission" not in go["outcome"]
        assert entry["request"] == {"turn": number - 1}
        taken = entry["taken"]
        assert (taken["child"], taken["topic"]) == ("helper", "steps")
        assert set(taken["report"]) == {"found", "not_settled", "needs"}
        assert taken["rose_on"] and go["credit_after"] > go["credit_before"]
    first, second = (go["outcome"]["commissioned"][0]["taken"]["report"] for go in result["goes"][:2])
    assert set(first["found"]) == {"done"} and "done" in first["found"]["done"] and not first["not_settled"]
    assert set(second["not_settled"]) == {"done"} and not second["found"]
    # A later go is told of the run an earlier go commissioned, as children.last_run tells it.
    assert result["goes"][0]["outcome"]["seen"] == 0 < result["goes"][1]["outcome"]["seen"]
    assert "stood in for" in result["ended"]


def test_the_goes_of_a_parent_read_as_working_goes_by_the_reading_of_real_runs(tmp_path):
    from gpal.episodic_workflow.episode_support.trial_run_reading import read_trial_run

    result = scripted(write_parent(tmp_path))
    read = read_trial_run(result["goes"])

    assert read["task.py"]["goes_with_a_step"] == len(result["goes"])
    assert read["credit.py"]["rose_share"] == 1.0


def test_a_read_from_child_that_raises_is_a_finding_against_it_and_the_goes_go_on(tmp_path):
    result = scripted(write_parent(tmp_path, {"messages/read_from_child.py": READ_RAISES}))

    said = " ".join(result["findings"]["messages/read_from_child.py"])
    assert "KeyError" in said and "Go 2" in said
    entries = [go["outcome"]["commissioned"][0] for go in result["goes"]]
    assert len(entries) > 2
    assert "taken" in entries[0] and "failed" in entries[1] and "read_from_child" in entries[1]["failed"]
    assert "task.py" not in result["findings"]


def test_a_child_there_is_none_of_is_recorded_in_the_runners_words_and_is_no_finding(tmp_path):
    result = scripted(write_parent(tmp_path, {"task.py": PARENT_TASK.replace('"child": "helper"', '"child": "nobody"')}))

    [entry] = result["goes"][0]["outcome"]["commissioned"]
    assert "there is no child Episode named 'nobody'; there are: helper." in entry["failed"]
    assert len(result["goes"]) > 2 and result["findings"] == {}


def test_a_message_the_child_refuses_is_a_finding_against_msg_to_child(tmp_path):
    asks_more = PARENT_FILES["messages/msg_to_child.py"].replace('"asked": ["done"]', '"asked": ["done", "score"]')

    result = scripted(write_parent(tmp_path, {"messages/msg_to_child.py": asks_more}))

    assert "score" in " ".join(result["findings"]["messages/msg_to_child.py"])
    [entry] = result["goes"][0]["outcome"]["commissioned"]
    assert "the message it was sent was refused" in entry["failed"]


def test_gpals_own_root_episode_can_be_given_scripted_goes_and_says_where_they_stop(tmp_path):
    root = ROOT / "gpal" / "episodic_workflow" / "root"
    with loaded(root) as folder:
        offers = list(folder.parts["final_to_parent"].OFFERS)
    message = {"settle": "s", "for": "a test", "asked": offers, "given": {"task": "Count the rows of data.csv."}}

    result = scripted(root, message)

    assert {"goes", "scripted", "findings", "choices", "ended"} <= set(result)
    assert "children.folder" in result["ended"]
    assert not any("children.folder" in words for said in result["findings"].values() for words in said)


def test_the_result_is_read_by_the_readings_of_real_runs(tmp_path):
    try:
        from gpal.episodic_workflow.episode_support.pieces_read import pieces_read_of_folder
        from gpal.episodic_workflow.episode_support.trial_run_reading import read_trial_run
    except Exception as exc:  # another builder's file, changing alongside this one
        pytest.skip(f"a reading of real runs does not import: {type(exc).__name__}: {exc}")
    path = write_folder(tmp_path)
    with loaded(path) as folder:
        result = asyncio.run(scripted_goes(folder, MESSAGE))
        given = folder.parts["read_from_parent"].read_from_parent(MESSAGE)
        pieces = pieces_read_of_folder(folder, given, MESSAGE["asked"], result["goes"])

    read = read_trial_run(result["goes"])
    assert read["task.py"]["goes"] == len(result["goes"])
    assert "findings" in pieces


def test_gpals_own_refining_episode_can_be_given_scripted_goes(tmp_path):
    tuned = tmp_path / "files_with_word_by_asking"
    shutil.copytree(FIXTURES / "files_with_word_by_asking", tuned, ignore=shutil.ignore_patterns("__pycache__"))
    message = {
        "settle": "the settings of the stop rule",
        "for": "a test",
        "asked": ["settings"],
        "given": {
            "episode": tuned.name,
            "folder": str(tuned),
            "message": {"settle": "s", "for": "f", "asked": ["containing"], "given": {"word": "x", "files": ["a.txt"]}},
        },
    }

    result = scripted(ROOT / "gpal" / "episodic_workflow" / "root" / "refine_child", message)

    assert {"goes", "scripted", "findings", "choices", "ended"} <= set(result)
    assert result["goes"] and all(set(entry) == ENTRY_KEYS for entry in result["goes"])
    assert isinstance(result["ended"], str)
    tries = [ask for each in result["scripted"] for ask in each["asks"] if ask["choice"] == "try"]
    assert tries and all(ask["at_try"] == 1 for ask in tries)


NEVER_RETURNS = """\
import asyncio


async def go(summary, tools, children):
    if summary["done"]:
        while True:
            await tools["run"]("sleep 1")
    await tools["run"]("echo start")
    return {"did": "run"}
"""


def test_a_go_that_never_returns_is_a_finding_and_the_goes_before_it_stand(tmp_path, monkeypatch):
    monkeypatch.setattr("gpal.episodic_workflow.episode_support.scripted_goes.SECONDS_GIVEN", 0.5)

    result = scripted(write_folder(tmp_path, {"task.py": NEVER_RETURNS}))

    assert [go["go"] for go in result["goes"]] == [1]
    said = " ".join(result["findings"]["task.py"])
    assert "Go 2" in said and "did not return" in said


# A try needs its settings; a test needs nothing more. BRANCHES is where the form says so, or does not.
BY_CHOICE = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection

FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["try", "test"]}, "why": {"type": "string"}},
    "required": ["choice", "why"],
    BRANCHES
}


def admit(value):
    if value["choice"] == "try" and not (isinstance(value.get("settings"), dict) and value["settings"]):
        raise Rejection("missing_part", "settings", "a try names its settings")
    return value


async def go(summary, tools, children):
    try:
        answer = await tools["ask"]("step", "Answer in JSON.", "choose", admit, FORM)
    except Rejection as refused:
        return {"refused": refused.detail}
    return {"did": answer["choice"], "answer": answer}
"""

TRY_BRANCH = (
    '"anyOf": [{"properties": {"choice": {"enum": ["try"]}, "settings": {"type": "object"}}, "required": ["settings"]}, '
    '{"properties": {"choice": {"const": "test"}}}],'
)


def _asks(result):
    return {ask["choice"]: ask for each in result["scripted"] for ask in each["asks"]}


def test_a_piece_a_branch_of_the_form_requires_for_a_choice_is_in_its_first_answer_and_no_finding_is_made(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": BY_CHOICE.replace("BRANCHES", TRY_BRANCH)}), goes=2)

    asks = _asks(result)
    assert asks["try"]["at_try"] == 1 and asks["try"]["tries"][0]["answer"]["settings"]
    assert "settings" not in asks["test"]["answer"]
    assert "task.py" not in result["findings"]


def test_the_same_form_without_the_branch_still_gets_the_finding_for_that_choice(tmp_path):
    result = scripted(write_folder(tmp_path, {"task.py": BY_CHOICE.replace("BRANCHES", "")}), goes=2)

    assert _asks(result)["try"]["admitted"] is False
    assert "'try'" in " ".join(result["findings"]["task.py"])


def test_a_branch_that_says_nothing_of_the_choice_adds_what_it_requires_to_every_choice(tmp_path):
    every = '"allOf": [{"properties": {"note": {"type": "string"}}, "required": ["note"]}], ' + TRY_BRANCH
    result = scripted(write_folder(tmp_path, {"task.py": BY_CHOICE.replace("BRANCHES", every)}), goes=2)

    asks = _asks(result)
    assert set(asks) == {"try", "test"}
    assert all("note" in ask["tries"][0]["answer"] for ask in asks.values())


PLANTED = ["planted line about B16-F10 melanoma cells", "a second planted line, about leukocytes"]


def _outputs(result):
    return [
        call["returned"]["output"]
        for entry in result["goes"]
        for call in entry["calls"]
        if call["library"] == _library(run_command)
    ]


def test_with_planted_lines_every_command_output_holds_each_on_a_line_of_its_own_after_what_it_returns(tmp_path):
    path = write_folder(tmp_path, {"task.py": TWICE})
    plain = scripted(path, goes=2)
    with loaded(path) as folder:
        planted = asyncio.run(scripted_goes(folder, MESSAGE, 2, planted=PLANTED))

    with_lines, without = _outputs(planted), _outputs(plain)
    assert with_lines and len(with_lines) == len(without)
    for output, before in zip(with_lines, without):
        assert output.startswith(before)
        assert output.splitlines()[-len(PLANTED):] == PLANTED


def test_without_planted_lines_no_output_holds_them(tmp_path):
    for output in _outputs(scripted(write_folder(tmp_path, {"task.py": TWICE}), goes=2)):
        assert not any(line in output for line in PLANTED)


# -- planted lines in what the file tools return, and in a child's report ------------------------------------------

LOOKS_EPISODE = """\
from gpal.episodic_workflow.episode_support.file_tools import read_file, search_files

TOOLS = {"read": read_file, "search": search_files}
"""

# Looks in a file nobody wrote and searches the folder it would be in.
LOOKS = """\
async def go(summary, tools, children):
    return {"did": "look", "read": await tools["read"]("logs/run.log"), "found": await tools["search"]("Error", "logs")}
"""


def _looked(result):
    """What each go's read held, line by line without its number, and the text of each match of its search."""
    return [
        ([line.split("|", 1)[1] for line in go["outcome"]["read"]["text"].splitlines()], [match["text"] for match in go["outcome"]["found"]["matches"]])
        for go in result["goes"]
    ]


def test_planted_lines_come_back_in_what_a_read_and_a_search_return_as_in_what_a_command_returns(tmp_path):
    path = write_folder(tmp_path, {"episode.py": LOOKS_EPISODE, "task.py": LOOKS})
    with loaded(path) as folder:
        plain = asyncio.run(scripted_goes(folder, MESSAGE, 1))
        empty = asyncio.run(scripted_goes(folder, MESSAGE, 1, empty=True))
        planted = asyncio.run(scripted_goes(folder, MESSAGE, 4, planted=PLANTED, first_half=True, empty=True))
        in_bulk = asyncio.run(scripted_goes(folder, MESSAGE, 1, planted=PLANTED, in_bulk=True))

    # A file nobody wrote is not found, as a run finds it; looked in and empty of what was asked, it holds one line.
    assert plain["goes"][0]["outcome"]["read"]["found"] is False and plain["planted_in"] == []
    assert _looked(empty) == [([NOTHING_LINE], [])]
    # On the goes of the first half both hold the planted lines; after it, neither.
    assert _looked(planted) == [([NOTHING_LINE, *PLANTED], PLANTED)] * 2 + [([NOTHING_LINE], [])] * 2
    assert planted["planted_in"] == planted["planted_by_tools"] == [1, 2]
    # In bulk they stand in the opposite order with the filler lines around them, in the read and in the search.
    for held in _looked(in_bulk)[0]:
        assert held.index(PLANTED[1]) < held.index(PLANTED[0]) and set(FILLER_LINES) <= set(held)


def test_a_stood_in_childs_report_holds_the_planted_lines_alone_even_in_bulk_and_is_no_tools_return(tmp_path):
    with loaded(write_parent(tmp_path)) as folder:
        result = asyncio.run(scripted_goes(folder, MESSAGE, 2, planted=PLANTED, in_bulk=True))

    reports = [go["outcome"]["commissioned"][0]["taken"]["report"] for go in result["goes"]]
    # A report is already what the child chose to send: the things found, and nothing around them.
    assert [report["found"]["done"].splitlines() for report in reports] == [PLANTED, PLANTED]
    assert result["planted_in"] == [1, 2] and result["planted_by_tools"] == []


# -- what GPAL's own designing and refining Episodes bind: stood in for, nothing loaded, judged or replayed --------

LEARNS_EPISODE = """\
from gpal.episodic_workflow.episode_support.episode_folder_checks import folder_loads
from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import passes_on_what_matters
from gpal.episodic_workflow.episode_support.episode_graders import grade_all
from gpal.episodic_workflow.episode_support.folder_tests import tests_after_change
from gpal.episodic_workflow.episode_support.settings_replay import replay_settings

TOOLS = {"loads": folder_loads, "measured": passes_on_what_matters, "graded": grade_all, "tested": tests_after_change, "replayed": replay_settings}
"""

# A folder that is nowhere, and a record of two goes: nothing of either can be loaded.
LEARNS = """\
RECORD = [
    {"go": 1, "credit_before": 0.0, "credit_after": 1.0, "outcome": {}},
    {"go": 2, "credit_before": 1.0, "credit_after": 1.0, "outcome": {}},
]


async def go(summary, tools, children):
    return {
        "did": "learn",
        "loads": await tools["loads"]("nowhere"),
        "measured": await tools["measured"]("nowhere", "a question", []),
        "graded": await tools["graded"]({}, {}, {}),
        "tested": await tools["tested"]("nowhere", {}, None),
        "replayed": await tools["replayed"]("nowhere", RECORD, {"wait": 3}),
        "last_go": RECORD[-1]["go"],
    }
"""


def test_the_checks_graders_tests_and_replay_gpals_own_episodes_bind_come_back_in_a_form_their_callers_take(tmp_path):
    path = write_folder(tmp_path, {"episode.py": LEARNS_EPISODE, "task.py": LEARNS})
    with loaded(path) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE, 1))
        failing = asyncio.run(scripted_goes(folder, MESSAGE, 1, failing=True))

    # Every bound tool was answered: none is said to be unavailable, and the go came back.
    assert made["findings"] == {} and failing["findings"] == {}
    came, failed = made["goes"][0]["outcome"], failing["goes"][0]["outcome"]
    assert came["loads"]["passed"] is True and came["measured"]["seen"]["measured"][COLUMN] is not None
    # No grader was asked, so the scoring sheet leaves every element's column out, and no test was made.
    assert set(ELEMENTS) <= set(scoring_sheet(came["graded"], 0, 0)["left_out"])
    assert came["tested"]["results"] == {} and set(came["tested"]["levels"].values()) == {None}
    # No rule was replayed: the record ends at its last go, and the changes stand in the settings it gives back.
    assert came["replayed"]["refused"] is None and came["replayed"]["stopped_at"] == came["last_go"]
    assert came["replayed"]["settings"]["wait"] == 3
    # Failing, a check is not passed and a replay could not be tried, each holding the failure's line.
    assert (failed["loads"]["passed"], failed["loads"]["reason"], failed["replayed"]["refused"]) == (False, FAILURE_LINE, FAILURE_LINE)
    assert failing["failed_in"] == [1]
