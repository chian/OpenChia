"""Which tests of an Episode folder a change triggers, and what they found, by file and by level.

Each folder is written into pytest's tmp_path from the files of a small sound Episode, with one file changed where a
test needs a fault. Real runs are built by hand in the shape the runner hands a parent.
"""

import asyncio
import copy
import json
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.folder_tests import CHILD_RUNS, CRITERIA, LEVELS, LOADS, TESTS
from gpal.episodic_workflow.episode_support.takes_in import NAME as TAKES_IN
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.scripted_goes import scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import measured
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from episode_runtime.episode_folder import PARTS, SETTINGS_FILE, loaded

TASK, CREDIT, SUMMARY, ESTIMATOR, REPORT = (
    "task.py",
    "credit.py",
    "messages/internal_summary.py",
    "yield_estimator.py",
    "messages/final_to_parent.py",
)

TASK_TEXT = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection, RequestRefused

INSTRUCTIONS = (
    'Answer in JSON, one of: {"choice": "run", "why": "to see the files", "command": "ls"}, '
    '{"choice": "write", "why": "to keep a note", "command": "none"}, '
    '{"choice": "read", "why": "to read the note", "command": "none"}.'
)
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
        answer = await tools["ask"]("step", INSTRUCTIONS, f"done so far: {summary['done']}", admit, FORM)
    except Rejection as refused:
        return {"refused": refused.detail}
    except RequestRefused as refused:
        return {"refused": str(refused)}
    if answer["choice"] == "run":
        ran = await tools["run"](answer["command"])
        return {"did": "run", "output": ran["output"]}
    if answer["choice"] == "write":
        wrote = await tools["write"]("notes/made.txt", "first line\\nsecond line\\n")
        return {"did": "write", "path": "notes/made.txt", "written": wrote["written"]}
    read = await tools["read"]("notes/made.txt")
    return {"did": "read", "text": read["text"]}
"""

FILES = {
    "goal.py": 'GOAL = "Try each kind of step once."\nRESULT = "What each step did."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.file_tools import read_file, write_file
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command, "read": read_file, "write": write_file}
        """
    ),
    "task.py": TASK_TEXT.replace("REQUIRED", '["choice", "why", "command"]'),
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
            return {"topic": given["topic"], "done": [dict(outcome) for outcome in outcomes if "did" in outcome]}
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

COMMAND_OPTIONAL = {"task.py": TASK_TEXT.replace("REQUIRED", '["choice", "why"]')}
# Counts the goes and keeps nothing any of them returned.
SUMMARY_READS_NOTHING = {
    SUMMARY: textwrap.dedent(
        """\
        def internal_summary(given, outcomes):
            return {"topic": given["topic"], "done": [1 for _ in outcomes]}
        """
    )
}
CREDIT_READS_WHAT_NO_SUMMARY_HOLDS = {
    CREDIT: textwrap.dedent(
        """\
        MEANING = "How many scores were established."


        def credit(summary):
            return float(len(summary.get("scores", [])))
        """
    )
}

STATIC_AND_SCRIPTED = [name for name, test in TESTS.items() if test["level"] in ("static", "scripted")]
# The criteria tests made after a change, which wait for a request that hands criteria, and the one of a real run.
CRITERIA_TESTS = [name for name, test in TESTS.items() if test["level"] == CRITERIA]
CRITERIA_REAL = "criteria_met_in_the_real_run"
SCRIPTED = [name for name, test in TESTS.items() if test["level"] == "scripted"]
REAL = [name for name, test in TESTS.items() if test["level"] == "real"]
# Shown and not scored: their share is None on purpose.
FLOW_SCRIPTED, FLOW_REAL = "information_flow_in_scripted_goes", "information_flow_in_the_real_run"
STOP_RULE, EACH_CHOICE, PASSES = (
    "stop_rule_lets_a_gaining_run_go_on",
    "a_go_can_be_made_of_each_choice",
    "credit_passes_through_children",
)
# Made only of a folder whose stop rule declares the most its credit can be; the sound folder's rule declares none.
WITHIN = "credit_stays_within_the_declared_most"
# Made only of a folder whose credit tells two results apart; the sound folder's counts the goes that did something.
BEST = "report_carries_the_best_not_the_latest"
# The tests the sound folder has nothing to try for, each waiting and saying for what.
WAITING = {WITHIN: "declare the most", BEST: "tells two results apart"}


def write_folder(tmp_path, changed=None, without=()):
    folder = tmp_path / "steps"
    for name, text in {**FILES, **(changed or {})}.items():
        if name in without:
            continue
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def after_change(path, changed=None, kept=None, message=MESSAGE):
    return asyncio.run(folder_tests.tests_after_change(path, message, changed, kept))


def _sentences(by_file):
    return " ".join(sentence for said in by_file.values() for sentence in said)


def _level_of_the_others(result, level, left_out=()):
    """A level's share worked out from its entries by hand: their shares weighted by worth, over those with a share
    and not named in ``left_out``."""
    counted = [
        (TESTS[name]["worth"], entry["share"])
        for name, entry in result["results"].items()
        if entry["level"] == level and name not in left_out and (entry["made"] or entry["kept"])
        and entry["share"] is not None
    ]
    return sum(worth * share for worth, share in counted) / sum(worth for worth, _ in counted)


def _keys(value):
    if isinstance(value, dict):
        for key, inner in value.items():
            yield key, inner
            yield from _keys(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from _keys(inner)


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


# --- the table -----------------------------------------------------------------------------------------------------


def test_every_test_in_the_table_is_made_by_one_of_the_two_functions_and_reads_files_a_folder_can_hold(tmp_path):
    path = write_folder(tmp_path)
    made = set(after_change(path)["results"]) | set(folder_tests.tests_of_real_run(path, MESSAGE, [], None, None)["results"])

    assert made == set(TESTS)
    holdable = set(PARTS) | {SETTINGS_FILE, "*"}
    for test in TESTS.values():
        assert test["level"] in (*LEVELS, CRITERIA)
        assert test["reads"] and set(test["reads"]) <= holdable
        assert test["worth"] > 0
        assert test["about"].strip()


# --- after a change ------------------------------------------------------------------------------------------------


def test_a_folder_with_a_part_missing_gets_the_static_test_and_no_scripted_one(tmp_path):
    result = after_change(write_folder(tmp_path, without=(CREDIT,)))

    static = result["results"]["reads_clean"]
    assert static["made"] and static["share"] < 1.0
    assert CREDIT in result["by_file"]
    for name in SCRIPTED:
        assert result["results"][name]["made"] is False
        assert result["results"][name]["needs"] == [LOADS]
        assert result["not_made"][name] == [LOADS]
    assert result["levels"]["scripted"] is None
    assert result["levels"]["static"] == static["share"]


def test_a_sound_folder_gets_every_static_and_scripted_test_made_with_a_share(tmp_path):
    result = after_change(write_folder(tmp_path))

    # MESSAGE hands no criteria, so the criteria tests have nothing to try and wait; the stop rule declares no most and
    # the credit tells no two results apart, so the tests that need those wait too, saying for what.
    for name, needs in WAITING.items():
        assert name in result["not_made"] and needs in result["results"][name]["needs"][0]
    # Whether what a parent passes is taken in reads no criteria, so it is made of any request.
    assert set(result["not_made"]) - set(WAITING) == set(CRITERIA_TESTS) - {TAKES_IN}
    assert result["results"][TAKES_IN]["made"] and result["results"][TAKES_IN]["share"] is not None
    for name in STATIC_AND_SCRIPTED:
        entry = result["results"][name]
        if name in WAITING:
            continue
        assert entry["made"] and not entry["kept"] and entry["needs"] == []
        if name == FLOW_SCRIPTED:
            assert entry["share"] is None
        else:
            assert 0.0 <= entry["share"] <= 1.0
    for level in ("static", "scripted"):
        assert 0.0 <= result["levels"][level] <= 1.0
    # How long the stop rule waits with no gain is shown whatever it is.
    assert result["results"]["stop_rule_lets_a_gaining_run_go_on"]["by_file"][ESTIMATOR]
    assert "waits_at_start" in result["results"]["stop_rule_lets_a_gaining_run_go_on"]["numbers"]


def test_a_change_to_credit_alone_remakes_what_reads_credit_and_keeps_the_rest_from_what_was_kept(tmp_path):
    path = write_folder(tmp_path)
    first = after_change(path)
    kept = copy.deepcopy(first["results"])
    # A mark only a kept entry can carry: a test made again would not find it.
    for name in STATIC_AND_SCRIPTED:
        kept[name]["numbers"]["marked"] = name
    write_folder(tmp_path, CREDIT_READS_WHAT_NO_SUMMARY_HOLDS)

    second = after_change(path, [CREDIT], kept)

    for name in STATIC_AND_SCRIPTED:
        entry = second["results"][name]
        reads = TESTS[name]["reads"]
        if name in WAITING:
            # Remade, since it reads credit, and still waiting for what it needs.
            assert not entry["made"] and not entry["kept"] and entry["needs"] == first["results"][name]["needs"]
        elif CREDIT in reads or "*" in reads:
            assert entry["made"] and not entry["kept"] and "marked" not in entry["numbers"]
        else:
            assert entry["kept"] and not entry["made"]
            assert entry["numbers"]["marked"] == name and entry["share"] == kept[name]["share"]
    before = first["results"]["credit_reads_what_the_summary_holds"]
    after = second["results"]["credit_reads_what_the_summary_holds"]
    assert after["share"] < before["share"]
    assert "scores" in after["by_file"][CREDIT] and after["by_file"][CREDIT] in second["by_file"][CREDIT]
    assert CREDIT not in first["by_file"]


def test_a_form_that_leaves_optional_a_piece_its_check_requires_is_said_under_task_py(tmp_path):
    result = after_change(write_folder(tmp_path, COMMAND_OPTIONAL))

    entry = result["results"]["form_asks_what_check_requires"]
    assert entry["share"] < 1.0
    assert "step 'run' needs a command" in entry["by_file"][TASK]
    assert entry["by_file"][TASK] in result["by_file"][TASK]
    sound = after_change(write_folder(tmp_path / "sound"))
    assert sound["results"]["form_asks_what_check_requires"]["share"] > entry["share"]
    assert TASK not in sound["by_file"]


def test_a_summary_that_reads_nothing_the_task_returns_is_said_under_internal_summary(tmp_path):
    result = after_change(write_folder(tmp_path, SUMMARY_READS_NOTHING))
    sound = after_change(write_folder(tmp_path / "sound"))

    entry = result["results"]["summary_carries_what_the_task_returns"]
    assert "read nothing the task returned" in entry["by_file"][SUMMARY]
    assert entry["by_file"][SUMMARY] in result["by_file"][SUMMARY]
    assert entry["share"] < sound["results"]["summary_carries_what_the_task_returns"]["share"]
    assert SUMMARY not in sound["results"]["summary_carries_what_the_task_returns"]["by_file"]


# The same task with every command a few thousand characters longer, which every stood-in command prints back.
LONGER_COMMANDS = {"task.py": FILES["task.py"].replace('tools["run"](answer["command"])', 'tools["run"](answer["command"] + " # " + "x" * 4000)')}


@pytest.mark.parametrize("changed", [{}, COMMAND_OPTIONAL, SUMMARY_READS_NOTHING, CREDIT_READS_WHAT_NO_SUMMARY_HOLDS])
def test_what_is_returned_is_json_holds_no_goes_or_calls_does_not_grow_with_what_tools_return_and_has_no_empty_list(tmp_path, changed):
    path = write_folder(tmp_path, changed)
    result = after_change(path)
    with loaded(path) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE))
    longer_path = write_folder(tmp_path / "longer", {**LONGER_COMMANDS, **{file: text for file, text in changed.items() if file != "task.py"}})
    longer = after_change(longer_path)
    with loaded(longer_path) as folder:
        made_longer = asyncio.run(scripted_goes(folder, MESSAGE))

    written = json.dumps(result, allow_nan=False)
    assert json.loads(written) == result
    # What the tools returned is not handed on: the goes grow by thousands of characters and what is returned by
    # a small part of that (a few counts of characters, written in more digits).
    grown = len(json.dumps(made_longer, default=repr)) - len(json.dumps(made, default=repr))
    assert grown > 4000 and len(json.dumps(longer)) - len(written) < grown / 10
    held = {key for key, inner in _keys(result) if isinstance(inner, (list, dict))}
    assert not held & {"goes", "calls", "outcome", "asks", "tries", "findings"}
    assert all(said for said in result["by_file"].values())
    assert all(sentence for said in result["by_file"].values() for sentence in said)


def test_a_test_whose_folder_code_never_ends_is_not_made_and_says_why(tmp_path, monkeypatch):
    monkeypatch.setattr("gpal.episodic_workflow.episode_support.scripted_goes.SECONDS_GIVEN", 0.3)
    monkeypatch.setattr(folder_tests, "SECONDS_A_TEST", 0.5)
    never = textwrap.dedent(
        """\
        import time

        MEANING = "Never ends once a go is done."


        def credit(summary):
            while summary["done"]:
                time.sleep(0.05)
            return 0.0
        """
    )

    result = after_change(write_folder(tmp_path, {CREDIT: never}))

    entry = result["results"]["credit_reads_what_the_summary_holds"]
    assert entry["made"] is False and "did not end" in entry["why"]
    assert result["not_made"]["credit_reads_what_the_summary_holds"] == [entry["why"]]
    assert result["results"]["reads_clean"]["made"]


# --- after a real run ------------------------------------------------------------------------------------------------


def _ran(command, output):
    return {"tool": "run", "library": _library(run_command), "arguments": {"command": command},
            "returned": {"command": command, "exit_code": 0, "output": output}}


def _asked(choice):
    return {"tool": "ask", "library": _library(ask_model), "arguments": {"role": "step"}, "returned": {"choice": choice}}


def _real(steps, credits, stop_at=None):
    """One go per (command, output) of ``steps``, credit after each from ``credits``, the stop rule saying stop at go
    ``stop_at``."""
    goes, before = [], 0.0
    for number, ((command, output), after) in enumerate(zip(steps, credits), start=1):
        goes.append({
            "go": number,
            "outcome": {"did": "run", "output": output},
            "calls": [{"call": 1, **_asked("run")}, {"call": 2, **_ran(command, output)}],
            "seconds": 2.0,
            "credit_before": before,
            "credit_after": after,
            "fit": {"fitted": True, "expected_next_gain": 0.1, "upper": 0.1},
            "stop": number == stop_at,
        })
        before = after
    return goes


REPEATS = _real([("python measure.py", "rows: 12")] * 4, [0.0] * 4, stop_at=4)
NOTHING_CAME = {"found": {}, "not_settled": {"done": "every go ran the same command"}, "needs": []}
VARIES = _real(
    [
        ("ls data", "a.csv holds the first site\nb.csv holds the second site"),
        ("python count.py a.csv", "rows counted in a.csv: 12"),
        ("python count.py b.csv", "rows counted in b.csv: 30"),
    ],
    [1.0, 2.0, 3.0],
)
CAME_BACK = {"found": {"done": ["rows counted in a.csv: 12", "rows counted in b.csv: 30"]}, "not_settled": {}, "needs": []}


def test_a_run_repeating_one_step_with_credit_never_rising_reads_lower_than_one_of_new_steps_with_credit_rising(tmp_path):
    path = write_folder(tmp_path)

    stuck = folder_tests.tests_of_real_run(path, MESSAGE, REPEATS, NOTHING_CAME, "yield_stop")
    moving = folder_tests.tests_of_real_run(path, MESSAGE, VARIES, CAME_BACK, "time_given")

    assert stuck["goes"] == len(REPEATS) and moving["goes"] == len(VARIES)
    # No runs of children were handed in, so the one test that reads them waits for them; MESSAGE hands no
    # criteria, so the criteria test waits too.
    assert set(stuck["not_made"]) == set(moving["not_made"]) == {PASSES, CRITERIA_REAL}
    assert stuck["not_made"][PASSES] == moving["not_made"][PASSES] == [CHILD_RUNS]
    for name in ("goes_return_something_new", "credit_rises_on_working_goes",
                 "not_ended_before_anything_was_earned", "what_was_asked_came_back"):
        assert stuck["results"][name]["share"] < moving["results"][name]["share"]
    assert stuck["levels"]["real"] < moving["levels"]["real"]
    for file, said in ((TASK, "python measure.py"), (CREDIT, "did not rise"), (ESTIMATOR, "before credit ever rose"),
                       (REPORT, "every go ran the same command")):
        assert said in " ".join(stuck["by_file"][file])
    # What is said of the moving run is only what the information flow shows, which no share reads.
    scored = {file for name, entry in moving["results"].items() if name != FLOW_REAL for file in entry["by_file"]}
    assert not {TASK, CREDIT, ESTIMATOR, REPORT} & scored
    json.dumps(stuck, allow_nan=False)
    assert all(key not in {"calls", "outcome"} for key, _ in _keys(stuck))


def test_with_a_folder_that_does_not_load_the_real_tests_that_read_only_the_goes_are_still_made(tmp_path):
    path = write_folder(tmp_path, without=(CREDIT,))

    result = folder_tests.tests_of_real_run(path, MESSAGE, REPEATS, NOTHING_CAME, "yield_stop")

    assert result["results"]["summary_remembers_real_goes"]["made"] is False
    # Not made: what needs the folder, and what needs the runs of children, which were not handed in.
    missing = {LOADS, CHILD_RUNS}
    assert {name: said for name, said in result["not_made"].items() if name != CRITERIA_REAL} == {
        name: [need for need in TESTS[name]["needs"] if need in missing]
        for name in REAL
        if missing & set(TESTS[name]["needs"])
    }
    for name in REAL:
        # The criteria test has nothing to try: MESSAGE hands no criteria.
        if not missing & set(TESTS[name]["needs"]) and name != CRITERIA_REAL:
            assert result["results"][name]["made"]


def test_a_run_that_made_no_go_makes_no_real_test_and_reads_nothing_earned(tmp_path):
    result = folder_tests.tests_of_real_run(write_folder(tmp_path), MESSAGE, [], None, None)

    assert set(result["not_made"]) == set(REAL)
    assert result["levels"]["real"] == 0.0 and result["goes"] == 0
    assert "no go was made" in " ".join(result["by_file"][TASK])


# The task's own check refused the model's answer, so the go took no step and brought back nothing.
REFUSED_GO = [{
    "go": 1,
    "outcome": {"refused": "step 'run' needs a command"},
    "calls": [{"call": 1, "tool": "ask", "library": _library(ask_model), "arguments": {"role": "step"},
               "raised": "Rejection: missing_part at command: step 'run' needs a command"}],
    "seconds": 2.0, "credit_before": 0.0, "credit_after": 0.0,
    "fit": {"fitted": True, "expected_next_gain": 0.1, "upper": 0.1}, "stop": False,
}]


def _real_share(tmp_path, goes, report, ended_by):
    return folder_tests.tests_of_real_run(write_folder(tmp_path), MESSAGE, goes, report, ended_by)["levels"]["real"]


def test_a_run_whose_only_go_was_refused_reads_nothing_earned(tmp_path):
    for ended_by in ("time_given", "yield_stop", None):
        assert _real_share(tmp_path, REFUSED_GO, None, ended_by) < 0.1


def test_a_go_that_took_a_step_and_earned_nothing_reads_well_below_a_run_that_earned(tmp_path):
    one_step = _real([("python count.py a.csv", "rows counted in a.csv: 12")], [0.0])
    earned = _real(
        [(f"python count.py {name}.csv", f"rows counted in {name}.csv: {rows}") for name, rows in
         (("a", 12), ("b", 30), ("c", 7), ("d", 19), ("e", 4))],
        [0.0, 1.0, 1.0, 2.0, 3.0],
    )

    nothing = _real_share(tmp_path, one_step, NOTHING_CAME, "time_given")
    rose = _real_share(tmp_path, earned, CAME_BACK, "time_given")

    assert rose - nothing > 0.5


def test_a_run_its_own_stop_rule_ended_before_any_rise_reads_below_the_same_run_ended_by_its_time(tmp_path):
    stopped = _real([("python count.py a.csv", "rows counted in a.csv: 12")], [0.0], stop_at=1)
    timed = _real([("python count.py a.csv", "rows counted in a.csv: 12")], [0.0])

    assert _real_share(tmp_path, stopped, NOTHING_CAME, "yield_stop") < _real_share(tmp_path, timed, NOTHING_CAME, "time_given")


# --- what each test is worth in its level ----------------------------------------------------------------------------


def _scripted_level(path, shares):
    """The scripted level when every static and scripted test keeps an entry whose share is fixed by hand: 1.0 for
    each test, but those named in ``shares``."""
    kept = copy.deepcopy(after_change(path)["results"])
    for name in SCRIPTED:
        kept[name]["share"] = shares.get(name, 1.0)
    return after_change(path, [], kept)["levels"]["scripted"]


def test_a_scripted_test_of_more_worth_moves_its_level_more_than_one_of_less_worth_by_the_same_change(tmp_path):
    path = write_folder(tmp_path)
    more = max(SCRIPTED, key=lambda name: TESTS[name]["worth"])
    less = min(SCRIPTED, key=lambda name: TESTS[name]["worth"])
    assert TESTS[more]["worth"] > TESTS[less]["worth"]

    full = _scripted_level(path, {})

    assert full == 1.0
    assert full - _scripted_level(path, {more: 0.5}) > full - _scripted_level(path, {less: 0.5})


def test_a_test_with_no_share_takes_no_part_in_its_level(tmp_path):
    path = write_folder(tmp_path)

    assert _scripted_level(path, {SCRIPTED[0]: None}) == 1.0
    assert _scripted_level(path, {SCRIPTED[0]: None, SCRIPTED[1]: 0.0}) < 1.0


# Every go took a new step that came back with new lines, and the summary keeps each; credit never rose, the stop
# rule ended the run before it did, and nothing asked came back.
EARNED_NOTHING = _real(
    [
        ("ls data", "a.csv holds the first site\nb.csv holds the second site"),
        ("python count.py a.csv", "rows counted in a.csv: 12"),
        ("python count.py b.csv", "rows counted in b.csv: 30"),
    ],
    [0.0, 0.0, 0.0],
    stop_at=3,
)


def test_a_run_that_worked_on_every_go_and_earned_nothing_reads_low_at_the_real_level(tmp_path):
    result = folder_tests.tests_of_real_run(write_folder(tmp_path), MESSAGE, EARNED_NOTHING, NOTHING_CAME, "yield_stop")

    # Of the tests made with a share (no runs of children were handed in, and the information flow is not scored).
    shares = {name: entry["share"] for name, entry in result["results"].items() if entry["share"] is not None}
    outcome = {name for name in shares if TESTS[name]["worth"] == max(TESTS[each]["worth"] for each in shares)}
    assert all(shares[name] == 0.0 for name in outcome)
    assert all(shares[name] == 1.0 for name in set(shares) - outcome)
    assert result["levels"]["real"] < 0.25



# --- the stop rule, read with every outcome of a scripted go that took a step -----------------------------------------


def _estimator(fit_body, stop):
    return {
        ESTIMATOR: textwrap.dedent(
            """\
            FORMULA = "The expected gain of the next go is the mean gain of the goes counted so far."
            SETTINGS = {"worth": 0.5}


            def fit(record, settings):
            FIT
                if not record:
                    return {"fitted": False, "expected_next_gain": None, "upper": None}
                mean = sum(entry["credit_after"] - entry["credit_before"] for entry in record) / len(record)
                return {"fitted": True, "expected_next_gain": mean, "upper": mean}


            def should_stop(fit_result, settings):
                return STOP
            """
        ).replace("FIT", fit_body).replace("STOP", stop)
    }


# Counts only goes whose outcome holds a measurement, which no scripted go's does: it never counts a made-up go.
LEAVES_OUT_SCRIPTED_GOES = _estimator(
    '    record = [entry for entry in record if "measured" in entry["outcome"]]', 'fit_result["expected_next_gain"] < settings["worth"]'
)
# Stops whenever the next go is expected to gain less than a hundred times the worth: a run gaining 1 a go too.
STOPS_A_GAINING_RUN = _estimator("    pass", 'fit_result["expected_next_gain"] < 100 * settings["worth"]')


def test_a_stop_rule_that_counts_no_scripted_go_could_not_be_read_and_takes_no_part_in_the_level(tmp_path):
    result = after_change(write_folder(tmp_path, LEAVES_OUT_SCRIPTED_GOES))

    entry = result["results"][STOP_RULE]
    assert entry["made"] and entry["share"] is None
    assert "could not be read" in entry["by_file"][ESTIMATOR]
    assert entry["by_file"][ESTIMATOR] in result["by_file"][ESTIMATOR]
    assert result["levels"]["scripted"] == pytest.approx(_level_of_the_others(result, "scripted", {STOP_RULE}), abs=1e-4)


def test_a_stop_rule_that_stops_a_gaining_run_reads_below_one_that_lets_it_go_on(tmp_path):
    stops = after_change(write_folder(tmp_path / "stops", STOPS_A_GAINING_RUN))["results"][STOP_RULE]
    goes_on = after_change(write_folder(tmp_path / "goes_on"))["results"][STOP_RULE]

    assert stops["share"] == 0.0 and goes_on["share"] == 1.0
    # The gain the reading made its records of is the one each scripted go that took a step earned.
    assert stops["numbers"]["gain"] == goes_on["numbers"]["gain"] == 1.0
    for entry in (stops, goes_on):
        assert entry["numbers"]["waits_at_start"]["least"] <= entry["numbers"]["waits_at_start"]["most"]


# --- a job with a finite target: a stop at the target is no stop of a gaining run -------------------------------------

# A quarter of the way for each go that did something, and no more than the whole: four such goes reach the target.
REACHES_A_TARGET = {
    CREDIT: textwrap.dedent(
        """        MEANING = "How far the steps are done, from 0 to 1: a quarter for each go that did something."


        def credit(summary):
            return min(1.0, 0.25 * len(summary["done"]))
        """
    )
}


def _completion(stop):
    """A stop rule on the library's estimator for a finite target, each go observed with its rise of credit and, as
    its time, its number in minutes; ``stop`` is what should_stop returns."""
    return {
        **REACHES_A_TARGET,
        ESTIMATOR: textwrap.dedent(
            """            from fractions import Fraction

            from gpal.episodic_workflow.episode_support.completion import (
                PROGRESS_TIME_VERSION,
                STATUS_NORMAL,
                CompletionYieldEstimator,
                predicted_gain_upper_bound,
            )

            FORMULA = "The library's completion estimator, TARGET its target; stop when the upper bound of the next gain is at or below continuation_cost."
            SETTINGS = {"continuation_cost": 0.05, "uncertainty_alpha": 0.05}
            TARGET = 1.0
            CLOCK = "this_record"
            MINUTE = 60_000_000_000


            def _receipt(go, first):
                return {"version": PROGRESS_TIME_VERSION, "status": "available", "point_kind": "progress_receipt", "run_id": CLOCK,
                        "episode_id": CLOCK, "boot_id": CLOCK, "origin_monotonic_ns": 0, "observed_monotonic_ns": go * MINUTE,
                        "reference_observation_monotonic_ns": first * MINUTE, "reference_elapsed_seconds": first * 60.0,
                        "elapsed_seconds": go * 60.0}


            def fit(record, settings):
                estimator = CompletionYieldEstimator(record[0]["credit_before"], TARGET, {"uncertainty_alpha": settings["uncertainty_alpha"]})
                held = Fraction(record[0]["credit_before"])
                for entry in record:
                    rise = float(Fraction(entry["credit_after"]) - held)
                    held += Fraction(rise)
                    estimator.observe(rise, context={"progress_time": _receipt(entry["go"], record[0]["go"])})
                band = estimator.state().expected_next_gain
                known = band.status_code == STATUS_NORMAL
                return {
                    "fitted": known,
                    "expected_next_gain": band.value if known else None,
                    "upper": band.upper if known else None,
                    "stop": known and predicted_gain_upper_bound(band, settings["continuation_cost"]).stop,
                    "left": TARGET - record[-1]["credit_after"],
                    "last": record[-1]["credit_after"] - record[-1]["credit_before"],
                }


            def should_stop(fit_result, settings):
                return STOP
            """
        ).replace("STOP", stop),
    }


STOPS_AT_ITS_TARGET = _completion('fit_result["stop"]')
# The same rule, made to stop as soon as one more gain like the last would reach the target.
STOPS_ONE_GAIN_SHORT = _completion('fit_result["stop"] or fit_result["left"] <= fit_result["last"]')
# Ends every run after its fourth go, which is the very go on which gains of a quarter reach the target.
STOPS_AFTER_FOUR_GOES = {
    **REACHES_A_TARGET,
    ESTIMATOR: textwrap.dedent(
        """        FORMULA = "The run is given most_goes goes."
        SETTINGS = {"most_goes": 4}


        def fit(record, settings):
            return {"fitted": True, "expected_next_gain": 1.0 / len(record), "upper": 1.0 / len(record), "goes": len(record)}


        def should_stop(fit_result, settings):
            return fit_result["goes"] >= settings["most_goes"]
        """
    ),
}


def test_a_rule_that_stops_at_its_target_passes_and_the_same_rule_made_to_stop_one_gain_short_of_it_fails(tmp_path):
    at_target = after_change(write_folder(tmp_path / "at_target", STOPS_AT_ITS_TARGET))["results"][STOP_RULE]
    short = after_change(write_folder(tmp_path / "short", STOPS_ONE_GAIN_SHORT))["results"][STOP_RULE]

    # Both end the run gaining a quarter on every go; only the first does so where the credit reaches what it can.
    assert at_target["numbers"]["gain"] == short["numbers"]["gain"] == 0.25
    assert (at_target["share"], short["share"]) == (1.0, 0.0)
    assert "not of a run still gaining" in at_target["by_file"][ESTIMATOR]
    assert "ends a run that is still gaining" in short["by_file"][ESTIMATOR]


def test_a_rule_that_ends_a_gaining_run_after_a_fixed_number_of_goes_fails_though_the_target_is_reached_on_that_go(tmp_path):
    entry = after_change(write_folder(tmp_path, STOPS_AFTER_FOUR_GOES))["results"][STOP_RULE]

    assert entry["numbers"]["gain"] == 0.25 and entry["share"] == 0.0
    assert "ends a run that is still gaining" in entry["by_file"][ESTIMATOR]


# --- the information flow: shown under its files, not scored ---------------------------------------------------------

REPORT_SAYS_A_COUNT = {
    REPORT: textwrap.dedent(
        """\
        OFFERS = {"done": "how many steps were done"}


        def final_to_parent(summary, asked):
            return {"found": {piece: f"{len(summary['done'])} steps" for piece in asked}, "not_settled": {}, "needs": []}
        """
    )
}


@pytest.mark.parametrize("changed, file", [(SUMMARY_READS_NOTHING, SUMMARY), (REPORT_SAYS_A_COUNT, REPORT)])
def test_where_what_the_tools_returned_stops_is_said_under_that_file_and_does_not_move_the_level(tmp_path, changed, file):
    result = after_change(write_folder(tmp_path, changed))

    entry = result["results"][FLOW_SCRIPTED]
    assert entry["made"] and entry["share"] is None
    assert entry["by_file"][file] in result["by_file"][file]
    hops = entry["numbers"]["hops"]
    assert all(hop["through"] <= hop["of"] for hop in hops.values())
    assert any(hop["through"] == 0 for hop in hops.values())
    assert result["levels"]["scripted"] == pytest.approx(_level_of_the_others(result, "scripted", {FLOW_SCRIPTED}), abs=1e-4)


def test_a_sound_folder_that_passes_everything_on_gets_no_information_flow_sentence(tmp_path):
    entry = after_change(write_folder(tmp_path))["results"][FLOW_SCRIPTED]

    assert entry["made"] and entry["by_file"] == {}
    assert entry["numbers"]["hops"] and all(hop["through"] == hop["of"] for hop in entry["numbers"]["hops"].values())


def test_a_real_run_whose_report_holds_none_of_what_its_last_summary_holds_is_said_under_final_to_parent(tmp_path):
    result = folder_tests.tests_of_real_run(write_folder(tmp_path), MESSAGE, VARIES, NOTHING_CAME, "time_given")

    entry = result["results"][FLOW_REAL]
    assert entry["made"] and entry["share"] is None
    assert entry["numbers"]["hops"]["summary_to_report"]["through"] == 0
    assert entry["by_file"][REPORT] in result["by_file"][REPORT]
    assert result["levels"]["real"] == pytest.approx(_level_of_the_others(result, "real", {FLOW_REAL}), abs=1e-4)
    written = json.dumps(entry)
    assert not [go for go in VARIES if go["outcome"]["output"].splitlines()[0] in written]


# --- a test with nothing to try has no share -------------------------------------------------------------------------

def _go_begins_with(line):
    return {TASK: FILES[TASK].replace("async def go(summary, tools, children):\n", f"async def go(summary, tools, children):\n    {line}\n")}


NO_CHOICE = {TASK: FILES[TASK].replace('"enum": ["run", "write", "read"]', '"description": "run, write or read"')}
# Every go reaches the folder where new child Episode folders are written, which a scripted go does not offer.
REACHES_CHILDREN_FOLDER = _go_begins_with("children.folder")
RAISES = _go_begins_with("raise ValueError('broken before any step')")


@pytest.mark.parametrize("changed", [NO_CHOICE, REACHES_CHILDREN_FOLDER])
def test_with_no_choice_named_or_no_go_scripted_goes_can_follow_each_choice_is_not_made_and_has_no_share(tmp_path, changed):
    result = after_change(write_folder(tmp_path, changed))

    entry = result["results"][EACH_CHOICE]
    assert entry["made"] is False and entry["share"] is None
    assert entry["needs"] and LOADS not in entry["needs"] and result["not_made"][EACH_CHOICE] == entry["needs"]
    assert result["levels"]["scripted"] == pytest.approx(_level_of_the_others(result, "scripted"), abs=1e-4)


def test_a_go_that_raises_is_a_finding_against_the_folder_and_each_choice_reads_zero(tmp_path):
    result = after_change(write_folder(tmp_path, RAISES))

    entry = result["results"][EACH_CHOICE]
    assert entry["made"] and entry["share"] == 0.0
    assert "broken before any step" in entry["by_file"][TASK]


# --- credit passing through children ---------------------------------------------------------------------------------


def _commissioning(children, credits):
    """One go per child name of ``children``, each commissioning that child and getting its report back, credit after
    each from ``credits``."""
    goes, before = [], 0.0
    for number, (child, after) in enumerate(zip(children, credits), start=1):
        goes.append({
            "go": number,
            "outcome": {"commissioned": [{"child": child, "request": {"file": f"{child}.csv"}, "taken": {"rows": number}}]},
            "calls": [{"call": 1, **_asked("commission")}],
            "seconds": 2.0,
            "credit_before": before,
            "credit_after": after,
            "fit": {"fitted": True, "expected_next_gain": 0.5, "upper": 0.5},
            "stop": False,
        })
        before = after
    return goes


def _child_run(go, child, credit):
    return {"go": go, "child": child, "goes": _real([("python count.py", "rows counted: 12")], [credit]),
            "report": CAME_BACK, "message": MESSAGE, "ended_by": "yield_stop", "child_runs": []}


# Credit rose on go 1 and not on go 2.
PARENT = _commissioning(["count_a", "count_b"], [1.0, 1.0])


def test_a_child_that_earned_with_the_parents_credit_not_moving_reads_lower_than_both_passing_through(tmp_path):
    path = write_folder(tmp_path)

    half = folder_tests.tests_of_real_run(path, MESSAGE, PARENT, CAME_BACK, "yield_stop",
                                          [_child_run(1, "count_a", 1.0), _child_run(2, "count_b", 1.0)])
    both = folder_tests.tests_of_real_run(path, MESSAGE, PARENT, CAME_BACK, "yield_stop",
                                          [_child_run(1, "count_a", 1.0), _child_run(1, "count_b", 1.0)])

    entry = half["results"][PASSES]
    assert entry["share"] == 0.5 and entry["numbers"] == {"earned": 2, "passed": 1}
    assert "count_b" in entry["by_file"][CREDIT] and entry["by_file"][CREDIT] in half["by_file"][CREDIT]
    assert both["results"][PASSES]["share"] == 1.0 and CREDIT not in both["results"][PASSES]["by_file"]
    assert half["levels"]["real"] < both["levels"]["real"]
    steps = half["results"]["goes_take_steps"]["numbers"]
    assert steps["commissioned"] == len(PARENT) and steps["commissions_not_back"] == 0


def test_with_no_runs_of_children_handed_in_the_test_waits_and_the_level_is_what_the_others_give(tmp_path):
    path = write_folder(tmp_path)

    without = folder_tests.tests_of_real_run(path, MESSAGE, PARENT, CAME_BACK, "yield_stop")
    none_earned = folder_tests.tests_of_real_run(path, MESSAGE, PARENT, CAME_BACK, "yield_stop",
                                                 [_child_run(1, "count_a", 0.0)])

    assert without["results"][PASSES]["made"] is False and without["not_made"][PASSES] == [CHILD_RUNS]
    assert without["levels"]["real"] == pytest.approx(_level_of_the_others(without, "real"), abs=1e-4)
    assert none_earned["results"][PASSES]["made"] and none_earned["results"][PASSES]["share"] is None
    assert none_earned["levels"]["real"] == without["levels"]["real"]


@pytest.mark.parametrize("child_runs", [None, [_child_run(1, "count_a", 1.0)]])
def test_what_a_real_run_returns_is_json_and_holds_no_goes_calls_or_returned_lines(tmp_path, child_runs):
    result = folder_tests.tests_of_real_run(write_folder(tmp_path), MESSAGE, VARIES, CAME_BACK, "time_given", child_runs)

    written = json.dumps(result, allow_nan=False)
    assert json.loads(written) == result
    held = {key for key, inner in _keys(result) if isinstance(inner, (list, dict))}
    assert not held & {"goes", "calls", "outcome", "asks", "tries", "findings", "runs", "returned_lines"}
    assert "a.csv holds the first site" not in written


# --- what a failing test saw -------------------------------------------------------------------------------------------

# A stop rule that is a count of goes in disguise: it ends any run at its third go, whatever it gains.
STOPS_AT_THE_THIRD_GO = {
    ESTIMATOR: textwrap.dedent(
        """\
        FORMULA = "Nothing more is expected once three goes are made."
        SETTINGS = {"most": 3}


        def fit(record, settings):
            expected = 0.0 if len(record) >= settings["most"] else 1.0
            return {"fitted": True, "expected_next_gain": expected, "upper": 1.0}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] == 0.0
        """
    )
}


def test_a_summary_that_reads_nothing_the_task_returns_shows_the_outcome_beside_the_summary_after_it(tmp_path):
    path = write_folder(tmp_path, SUMMARY_READS_NOTHING)
    entry = after_change(path)["results"]["summary_carries_what_the_task_returns"]
    with loaded(path) as folder:
        outcome = asyncio.run(scripted_goes(folder, MESSAGE))["goes"][0]["outcome"]

    seen = "\n".join(entry["seen"][SUMMARY])
    # Every piece the task returned on the first go is named with its size, beside the summary that kept none of it.
    assert "The outcome of scripted go 1" in seen
    for piece, held in outcome.items():
        assert f'"{piece}": {measured(held)}' in seen
    assert 'Your summary after go 1: {"topic": "steps", "done": [1]}' in seen


def test_a_stop_rule_that_ends_a_gaining_run_shows_the_go_its_fit_and_its_settings(tmp_path):
    entry = after_change(write_folder(tmp_path, STOPS_AT_THE_THIRD_GO))["results"][STOP_RULE]

    assert entry["share"] == 0.0
    seen = "\n".join(entry["seen"][ESTIMATOR])
    assert "at go 3" in seen and "expected 0 of the next go" in seen and "should_stop returned True" in seen
    assert '{"most": 3}' in seen


@pytest.mark.parametrize("changed", [{}, SUMMARY_READS_NOTHING, STOPS_AT_THE_THIRD_GO, COMMAND_OPTIONAL])
def test_what_a_test_saw_changes_no_share_and_a_test_that_passes_shows_nothing(tmp_path, monkeypatch, changed):
    from tests.gpal.episode_support.test_tells_apart import _verdicts, _without_what_was_seen

    shown = after_change(write_folder(tmp_path / "shown", changed))
    _without_what_was_seen(monkeypatch)
    unshown = after_change(write_folder(tmp_path / "unshown", changed))

    assert _verdicts(shown) == _verdicts(unshown) and shown["levels"] == unshown["levels"]
    for entry in shown["results"].values():
        if entry["share"] is None or entry["share"] >= 1.0:
            assert entry["seen"] == {}
        assert set(entry["seen"]) <= set(entry["by_file"])


# --- nothing named is cut away ---------------------------------------------------------------------------------------


def test_the_static_test_names_every_problem_of_a_file_and_says_a_repeat_once_with_all_its_lines(tmp_path):
    uses = "\n".join(f"x{n} = undefined_{n}" for n in range(12))
    repeat = "\n".join("y = same_missing" for _ in range(3))
    path = write_folder(tmp_path, {TASK: TASK_TEXT + "\n" + uses + "\n" + repeat + "\n"})
    problems = folder_tests.static_reading(path)["problems"][TASK]

    _, by_file, _ = folder_tests._reads_clean(folder_tests._State(path=path, message=MESSAGE))

    sentence = by_file[TASK]
    for p in problems:
        assert p["what"] in sentence
    once = [p for p in problems if "same_missing" in p["what"]][0]
    assert sentence.count(once["what"]) == 1
    for p in problems:
        if "same_missing" in p["what"]:
            assert str(p["line"]) in sentence


def test_a_file_missing_many_criteria_for_one_test_is_said_with_every_one_of_them():
    from gpal.episodic_workflow.episode_support.criteria_tests import TESTS as criteria_rows

    test = next(iter(criteria_rows))
    rows = [
        {"level": "static", "met": False, "where": TASK, "test": test, "kind": "condition", "criterion": f"c{n}"}
        for n in range(9)
    ]
    result = {"criteria": [1], "tests": rows, "by_level": {"static": {"share": 0.0, "met": 0, "made": 9}}}

    _, by_file, _, _ = folder_tests._criteria_rows(result, "static")

    for n in range(9):
        assert f"'c{n}'" in by_file[TASK]


def test_a_folder_that_cannot_load_is_a_zero_on_the_static_level_however_many_of_its_files_read_clean(tmp_path):
    whole = write_folder(tmp_path / "whole", {})
    clean_files = {f"support/tool_{n}.py": "VALUE = 1\n" for n in range(12)}
    with_tools = write_folder(tmp_path / "tools", clean_files)
    missing = write_folder(tmp_path / "missing", clean_files)
    (missing / TASK).unlink()

    def share(path):
        return folder_tests._reads_clean(folder_tests._State(path=path, message=MESSAGE))[0]

    # The same clean tools beside it, and the one part the runner cannot load without: the level is a zero.
    assert share(whole) == share(with_tools) > 0.0
    assert folder_tests.static_reading(missing)["share_clean"] > 0.5 and share(missing) == 0.0
