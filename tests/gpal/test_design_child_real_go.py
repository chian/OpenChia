"""What the designing Episode is shown of a real go of the folder it writes, and when code makes one by itself.

The real runs here are made as the designing Episode makes them: a parent Episode commissions the built folder, with
no bound as code commissions the real go of a new version or with the bound a try sets, and the runner runs it with
the library's real ask_model and run_command, the model answers from a script and the commands run for real in
a working folder of the test's own. The parent's read_from_child keeps the run's goes and report as the runner hands
them, which is where the designing Episode reads a try. When a real go is due is read from summaries the designing
Episode's own goes make, with the real file tools, tests and checks (``test_design_child``'s ``designing``).

The contracts: the text of a real go holds the command that really ran and what it really printed by its measure, with where the whole is kept; a
command that fails or is cut off is said so, with its exit code and all it printed; an answer the built
Episode's own check refused is marked with the check's words; a go that repeats an earlier step is marked, and marked
differently when its model had not been shown that step; a folder that is not whole, or whose scripted goes do not
go through, is not due a real go; a folder unchanged, in what can change a go, since its last real go is not due
another; the real go of a new version carries no bound and runs until the built folder's own stop rule ends it; a try
bounded at one go makes exactly that go and says the bound ended it, one bounded in seconds is ended between goes
once they have passed, and one whose folder's own stop rule ends it first says so.
"""

from __future__ import annotations

import asyncio
import copy
import json
import textwrap
from pathlib import Path

import time
from types import SimpleNamespace

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.root.design_child import real_go_due, real_go_request, real_go_shown, task_real_go
from gpal.episodic_workflow.episode_support.report_reading import PASS_IN
from gpal.episodic_workflow.root.design_child.messages.msg_to_child import message_of, request_of
from llm_call_library import ModelTransportResponse
from episode_runtime.episode_folder import load, loaded, release
from episode_runtime.episode_folder_run import run_episode
from tests.gpal.test_design_child import ALL_MET, DESIGN_CHILD_FOLDER, NAME, Service, _message, _write, design, designing, shown_section  # noqa: F401
from tests.gpal.test_design_child_tries import SOUND

ASK, RUN = (f"{tool.__module__}.{tool.__qualname__}" for tool in (ask_model, run_command))
CHECK_WORDS = "the answer gives one command as text"
VERSION = "7"
# An answer the built Episode's own check refuses: it gives no "command".
REFUSED_ANSWER = json.dumps({"cmd": "wc -l"})
NUMBERS = [f"row {index} holds {index * 37}" for index in range(1, 13)]
MESSAGE = {
    "settle": "how many rows data/numbers.txt holds",
    "for": "to count the rows",
    "asked": ["count"],
    "given": {"folder": "data"},
}


def _built(shows_tried: bool) -> dict[str, str]:
    """A built Episode: its model gives one command, which the go runs; it shows its model the commands tried so far
    only when ``shows_tried``. Its credit is how many distinct outputs it has read, and it stops after two goes that
    added nothing."""

    tried = ' + " Tried so far: " + json.dumps(summary["tried"])' if shows_tried else ""
    return {
        "goal.py": 'GOAL = "How many rows data/numbers.txt holds."\nRESULT = "The count."\n',
        "task.py": textwrap.dedent(
            f'''\
            import json

            from gpal.episodic_workflow.episode_support.model_asking import Rejection

            FORM = {{"type": "object", "properties": {{"command": {{"type": "string"}}}}, "required": ["command"]}}


            def admit(value):
                if not isinstance(value, dict) or not isinstance(value.get("command"), str):
                    raise Rejection("no_command", "command", "{CHECK_WORDS}")
                return value


            async def go(summary, tools, children):
                shown = "Look in " + summary["given"]["folder"] + "."{tried}
                try:
                    chosen = await tools["ask_model"]("counts", "Give one command.", shown, admit, FORM)
                except Rejection as refused:
                    return {{"nothing_done": True, "why": refused.detail}}
                ran = await tools["run_command"](chosen["command"])
                return {{"command": ran["command"], "output": ran["output"], "nothing_done": False}}
            '''
        ),
        "credit.py": 'MEANING = "Distinct outputs read."\n\n\ndef credit(summary):\n    return float(len(set(summary["printed"])))\n',
        "yield_estimator.py": textwrap.dedent(
            '''\
            FORMULA = "expected_next_gain = 0 after quiet_goes goes that added nothing, else 1"
            SETTINGS = {"quiet_goes": 2}


            def fit(record, settings):
                quiet = 0
                for entry in reversed(record):
                    if entry["credit_after"] > entry["credit_before"]:
                        break
                    quiet += 1
                expected = 0.0 if quiet >= settings["quiet_goes"] else 1.0
                return {"fitted": True, "expected_next_gain": expected, "upper": expected}


            def should_stop(fit_result, settings):
                return fit_result["expected_next_gain"] == 0.0
            '''
        ),
        "messages/read_from_parent.py": (
            'ACCEPTS = {"folder": "where the rows are", "needs": "what the parent needs back"}\nREQUIRED = ()\n\n\n'
            "def read_from_parent(message):\n"
            '    return dict(message["given"])\n'
        ),
        "messages/internal_summary.py": textwrap.dedent(
            '''\
            def internal_summary(given, outcomes):
                return {
                    "given": given,
                    "tried": [outcome["command"] for outcome in outcomes if "command" in outcome],
                    "printed": [outcome["output"] for outcome in outcomes if outcome.get("output")],
                }
            '''
        ),
        "messages/final_to_parent.py": textwrap.dedent(
            '''\
            OFFERS = {"count": "what the latest command printed"}


            def final_to_parent(summary, asked):
                if summary["printed"]:
                    return {"found": {"count": summary["printed"][-1]}, "not_settled": {}, "needs": []}
                return {"found": {}, "not_settled": {"count": "not_looked"}, "needs": []}
            '''
        ),
        "episode.py": (
            "from gpal.episodic_workflow.episode_support.model_asking import ask_model\n"
            "from gpal.episodic_workflow.episode_support.terminal_command import run_command\n\n"
            'TOOLS = {"ask_model": ask_model, "run_command": run_command}\n'
        ),
    }


def _trier(commission: dict) -> dict[str, str]:
    """A parent that commissions the built Episode once, as a try does, and keeps its goes and report as the runner
    hands them to read_from_child."""

    return {
        "goal.py": 'GOAL = "Try the built Episode."\nRESULT = "Its run."\n',
        "task.py": f"async def go(summary, tools, children):\n    return {{'commission': [{commission!r}], 'nothing_done': False}}\n",
        "credit.py": 'MEANING = "Goes made."\n\n\ndef credit(summary):\n    return float(len(summary["outcomes"]))\n',
        "yield_estimator.py": (
            'FORMULA = "stop after one go"\nSETTINGS = {}\n\n\ndef fit(record, settings):\n'
            '    return {"fitted": True, "expected_next_gain": 0.0, "upper": 0.0}\n\n\n'
            "def should_stop(fit_result, settings):\n    return True\n"
        ),
        "messages/read_from_parent.py": "ACCEPTS = {}\nREQUIRED = ()\n\n\ndef read_from_parent(message):\n    return {}\n",
        "messages/internal_summary.py": 'def internal_summary(given, outcomes):\n    return {"outcomes": outcomes}\n',
        "messages/final_to_parent.py": (
            'OFFERS = {"run": "what came of the try"}\n\n\ndef final_to_parent(summary, asked):\n'
            '    return {"found": {"run": summary["outcomes"][-1]["commissioned"][0]}, "not_settled": {}, "needs": []}\n'
        ),
        "messages/msg_to_child.py": 'def msg_to_child(child, summary, request):\n    return request["message"]\n',
        "messages/read_from_child.py": (
            'def read_from_child(child, report, summary, goes):\n    return {"report": report, "goes": goes}\n'
        ),
        "episode.py": "TOOLS = {}\n",
    }


def _folder(at: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        (at / name).parent.mkdir(parents=True, exist_ok=True)
        (at / name).write_text(text, encoding="utf-8")
    return at


class Answers:
    """The model service: each ask is answered with the next text of ``answers``."""

    def __init__(self, answers: list[str]):
        self.answers = list(answers)

    async def __call__(self, request):
        return ModelTransportResponse(self.answers.pop(0), {})


def _commissioned(
    tmp_path: Path, answers: list[str], shows_tried: bool = True, one_go: bool = False, timeout: int = 60, message=None, bound=None
):
    """A real run of the built Episode, commissioned as code commissions the real go of a new version, with no bound;
    with ``bound``, as a try that set it commissions it, and with ``one_go`` as a try bounded at one go: what the
    runner put under "commissioned" for it, and the path of its folder."""

    bound = {"goes": 1} if one_go else (bound or {})
    commission = {**real_go_request.real_go_commission("built"), "request": {"message": message or MESSAGE}, **bound}
    parent = _folder(tmp_path / "trier", _trier(commission))
    built = _folder(parent / "built", _built(shows_tried))
    working = tmp_path / "working"
    (working / "data").mkdir(parents=True)
    (working / "data" / "numbers.txt").write_text("\n".join(NUMBERS) + "\n", encoding="utf-8")
    supplies = {
        "model_transport": Answers(answers),
        "settings": {},
        "terminal": {"backend": "local", "cwd": str(working), "timeout": timeout},
        "state_dir": str(tmp_path / "state"),
    }
    folder = load(parent)
    try:
        result = asyncio.run(
            run_episode(folder, {"settle": "try it", "for": "to see it", "asked": ["run"], "given": {}}, supplies=supplies, work_dir=tmp_path / "work")
        )
    finally:
        release(folder)
    return result["report"]["found"]["run"], built


def _really_run(tmp_path: Path, answers: list[str], shows_tried: bool = True, one_go: bool = False, timeout: int = 60):
    """A real run of the built Episode: its goes, its report, how it ended, and the path of its folder."""

    came, built = _commissioned(tmp_path, answers, shows_tried, one_go, timeout)
    return came["taken"]["goes"], came["taken"]["report"], came.get("ended_by", "yield_stop"), built


def _answer(command: str) -> str:
    return json.dumps({"command": command})


def _go_text(built: Path, goes, report, number: int = 1) -> str:
    with loaded(built) as folder:
        return real_go_shown.go_text(folder, MESSAGE, goes, report, VERSION, number)


def _ran(entry) -> list[dict]:
    """The run_command calls a go recorded, each with what it returned."""

    return [call for call in entry["calls"] if call["library"] == RUN]


def test_the_text_of_a_real_go_holds_the_command_that_really_ran_and_says_what_it_printed_by_its_measure(tmp_path):
    goes, report, _, built = _really_run(tmp_path, [_answer("cat data/numbers.txt")], one_go=True)
    [entry] = goes
    [call] = _ran(entry)
    output = call["returned"]["output"]
    printed = [line for line in output.splitlines() if line.strip()]

    with loaded(built) as folder:
        text = real_go_shown.go_text(folder, MESSAGE, goes, report, VERSION, record="the record")

    assert f"REAL GO of version {VERSION}" in text.splitlines()[0]
    assert call["arguments"]["command"] in text
    # What it printed is said by its size, true to what the command returned, and its content is not carried.
    assert f"printed a text of {len(output):,} characters in {len(output.splitlines()):,} lines" in text
    assert output.strip() not in text and not set(printed) & set(text.splitlines())
    # Where the whole can be read is named, by the go and the call that hold it.
    assert f"kept whole as go {entry['go']} call {call['call']}" in text and "the record" in text
    # The report it would send had it ended there is the run's own, which it sent ending there.
    assert json.dumps(report["found"]["count"])[:40] in text


def test_a_command_that_fails_or_is_cut_off_is_said_so_with_what_it_printed(tmp_path):
    failing, report, _, built = _really_run(tmp_path / "fails", [_answer("ls no_such_file")], one_go=True)
    cut_off, cut_report, _, cut_built = _really_run(tmp_path / "cut", [_answer("sleep 5; echo late")], one_go=True, timeout=1)

    for goes, said, folder in ((failing, report, built), (cut_off, cut_report, cut_built)):
        [call] = _ran(goes[0])
        returned = call["returned"]
        assert returned["exit_code"] not in (0, None)
        text = _go_text(folder, goes, said)
        printed = [line for line in returned["output"].splitlines() if line.strip()]
        assert f"exit code {returned['exit_code']}" in text and all(line.strip() in text for line in printed)
        # Cut off is said of the one the terminal cut off, and of no other.
        assert ("was cut off" in text) == (returned["exit_code"] == real_go_shown.CUT_OFF)
    assert _ran(cut_off[0])[0]["returned"]["exit_code"] == real_go_shown.CUT_OFF


@pytest.fixture(scope="module")
def runs(tmp_path_factory):
    """The same answers given to a built Episode that shows its model what it tried and to one that does not: a
    command, a command that fails, an answer its check refuses, and the first command again; each runs to its own
    stop."""

    answers = [_answer("cat data/numbers.txt"), _answer("ls no_such_file"), REFUSED_ANSWER, _answer("cat data/numbers.txt")]
    made = {}
    for shows in (True, False):
        goes, report, ended_by, built = _really_run(tmp_path_factory.mktemp(f"shows_{shows}"), answers, shows_tried=shows)
        made[shows] = (goes, report, ended_by, built)
    return made


def _line(text: str, go: int) -> str:
    return next(line for line in text.splitlines() if line.startswith(f"go {go}: "))


def test_an_answer_the_episodes_own_check_refused_is_marked_with_the_checks_words(runs):
    goes, report, ended_by, built = runs[True]
    refused = [entry["go"] for entry in goes for call in entry["calls"] if call["library"] == ASK and "raised" in call]
    assert refused, "the script gives one answer the check refuses"
    [go] = refused

    run = real_go_shown.run_text(goes, report, VERSION, ended_by)
    assert CHECK_WORDS in _line(run, go)
    assert all(CHECK_WORDS not in _line(run, entry["go"]) for entry in goes if entry["go"] != go)
    assert CHECK_WORDS in _go_text(built, goes, report, go)
    # The same go with its ask failing for another reason, with the same words: once what was raised is taken out of
    # both, what is left still tells a refusal by its own check apart from an ask that did not come back.
    not_back = copy.deepcopy(goes)
    [ask] = [call for call in not_back[go - 1]["calls"] if call["library"] == ASK]
    raised = ask["raised"]
    words = raised.split(": ", 1)[1]
    ask["raised"] = f"ModelUnavailable: {words}"

    def bare(text):
        return text.replace(raised, "").replace(ask["raised"], "").replace(words, "")

    other = real_go_shown.run_text(not_back, report, VERSION, ended_by)
    assert bare(_line(other, go)) != bare(_line(run, go))
    assert bare(_go_text(built, not_back, report, go)) != bare(_go_text(built, goes, report, go))


def test_a_failed_command_in_a_longer_run_is_marked_on_its_own_go_with_what_it_printed(runs):
    goes, report, ended_by, _ = runs[True]
    run = real_go_shown.run_text(goes, report, VERSION, ended_by)

    for entry in goes:
        for call in _ran(entry):
            code = call["returned"]["exit_code"]
            assert (f"exit code {code}" in _line(run, entry["go"])) == (code != 0)


def test_a_repeated_step_is_marked_and_marked_differently_when_its_model_had_not_been_shown_it(runs):
    texts = {shows: real_go_shown.run_text(goes, report, VERSION, ended_by) for shows, (goes, report, ended_by, _) in runs.items()}
    goes = runs[True][0]
    commands = [(entry["go"], call["arguments"]["command"]) for entry in goes for call in _ran(entry)]
    first = {}
    repeats = [(go, first[command]) for go, command in commands if first.setdefault(command, go) != go]
    assert repeats, "the script gives the first command again"
    for go, earlier in repeats:
        shown_line, hidden_line = _line(texts[True], go), _line(texts[False], go)
        assert f"repeated go {earlier}'s step" in shown_line and f"repeated go {earlier}'s step" in hidden_line
        assert "had been shown that step" in shown_line and "had NOT been shown that step" in hidden_line
        # Which mark stands follows what the record says the model was shown at that go.
        for shows, line in ((True, shown_line), (False, hidden_line)):
            entry = runs[shows][0][go - 1]
            texts_shown = " ".join(text for call in entry["calls"] if call["library"] == ASK for text in call["arguments"].values() if isinstance(text, str))
            assert (dict(commands)[earlier] in texts_shown) == ("had been shown" in line)
    # A go that took a step for the first time is not marked repeated.
    assert all("repeated" not in _line(texts[True], go) for go in first.values())


# -- when a real go is due ---------------------------------------------------------------------------------------------


def _files(summary) -> dict[str, str]:
    return {path: held["text"] for path, held in summary["files"].items() if held["text"] is not None}


def _scripted(summary) -> dict:
    return summary["tests"]["results"][real_go_due.SCRIPTED_TEST]


def test_every_new_version_of_a_whole_folder_is_due_whatever_file_changed_and_a_version_already_run_is_not(designing):
    designing.write_all(SOUND, ALL_MET)
    summary = designing.summary()
    assert real_go_due.not_whole(summary) == [] and real_go_due.scripted_not_through(summary) is None

    assert real_go_due.due(summary)["due"] is True
    first = _files(summary)
    assert real_go_due.due(summary, [first])["due"] is False

    # A change to a file no go reads is a new version all the same.
    designing.go(_write("credit.py", SOUND["credit.py"] + "# a change no go reads\n"), ALL_MET)
    changed = designing.summary()
    assert real_go_due.due(changed, [first])["due"] is True
    assert real_go_due.due(changed, [first, _files(changed)])["due"] is False
    # Going back to a version already run is not due again.
    designing.go(_write("credit.py", SOUND["credit.py"]), ALL_MET)
    assert real_go_due.due(designing.summary(), [first, _files(changed)])["due"] is False
    # The version store holds a version's files as bytes.
    assert real_go_due.due(summary, [{path: text.encode() for path, text in first.items()}])["due"] is False


def test_a_folder_that_is_not_whole_or_of_which_no_scripted_go_could_be_made_is_not_due(designing):
    without = {file: text for file, text in SOUND.items() if file != "messages/final_to_parent.py"}
    designing.write_all(without, ALL_MET)
    missing = real_go_due.due(designing.summary())
    assert missing["due"] is False and "messages/final_to_parent.py" in missing["why"][0]

    designing.go(_write("messages/final_to_parent.py", SOUND["messages/final_to_parent.py"]), ALL_MET)
    assert real_go_due.due(designing.summary())["due"] is True
    raising = SOUND["task.py"].replace("async def go(summary, tools, children):\n", "async def go(summary, tools, children):\n    raise RuntimeError('broken')\n")
    designing.go(_write("task.py", raising), ALL_MET)
    summary = designing.summary()
    assert real_go_due.not_whole(summary) == []
    assert not _scripted(summary)["numbers"].get(real_go_due.GOES_MADE)
    assert real_go_due.due(summary)["due"] is False


def test_a_folder_some_scripted_goes_of_which_could_be_made_is_due_though_not_every_go_went_through(designing):
    # Its form offers two choices of step, and a go of one of them raises.
    one_choice_raises = textwrap.dedent(
        '''\
        """The model chooses to measure, with a command, or to look; looking is broken."""
        from gpal.episodic_workflow.episode_support.model_asking import Rejection

        FORM = {
            "type": "object",
            "properties": {"choice": {"type": "string", "enum": ["measure", "look"]}, "command": {"type": "string"}},
            "required": ["choice", "command"],
        }


        def admit(value):
            return value


        async def go(summary, tools, children):
            try:
                chosen = await tools["ask_model"]("measures", 'Answer {"choice": "measure", "command": "cat tok/errors.txt"}.', "tok/", admit, FORM)
            except Rejection as refused:
                return {"nothing_done": True, "why": refused.detail}
            if chosen["choice"] == "look":
                raise RuntimeError("looking is broken")
            measured = await tools["run_command"](chosen["command"])
            return {"output": measured["output"], "nothing_done": False}
        '''
    )
    designing.write_all({**SOUND, "task.py": one_choice_raises}, ALL_MET)
    summary = designing.summary()
    scripted = _scripted(summary)

    assert scripted["numbers"][real_go_due.GOES_MADE] >= 1 and scripted["share"] < 1.0
    assert real_go_due.due(summary)["due"] is True


# -- a refused answer the record holds, the time bound, the one go -----------------------------------------------------


def test_a_refused_answer_is_shown_when_the_record_holds_it_and_only_the_checks_words_when_it_does_not(runs):
    goes, report, ended_by, built = runs[True]
    [(go, ask)] = [(entry["go"], call) for entry in goes for call in entry["calls"] if call["library"] == ASK and "raised" in call]
    # The runner kept what the model answered beside the refusal: the very text the script gave it.
    assert ask[real_go_shown.REJECTED] == REFUSED_ANSWER
    # The same record as a runner that did not keep it would have written it.
    without = copy.deepcopy(goes)
    for call in without[go - 1]["calls"]:
        call.pop(real_go_shown.REJECTED, None)

    for record, holds in ((goes, True), (without, False)):
        text, line = _go_text(built, record, report, go), _line(real_go_shown.run_text(record, report, VERSION, ended_by), go)
        assert CHECK_WORDS in text and CHECK_WORDS in line
        assert (REFUSED_ANSWER in text) == holds and (REFUSED_ANSWER in line) == holds


def test_the_real_go_of_a_new_version_carries_no_bound_and_runs_until_the_built_folders_own_stop_rule_ends_it(tmp_path):
    # Two goes that gain, then the two goes that add nothing after which the built Episode's own stop rule says stop.
    answers = [_answer("echo one"), _answer("echo two"), _answer("echo two"), _answer("echo two")]

    came, _ = _commissioned(tmp_path, answers)

    assert not {"seconds", "goes"} & set(real_go_request.real_go_commission("built"))
    goes = came["taken"]["goes"]
    assert len(goes) == len(answers) > 1
    assert goes[-1]["stop"] is True and not any(go["stop"] for go in goes[:-1])
    assert "ended_by" not in came


def test_a_try_bounded_at_one_go_makes_exactly_that_go_and_says_the_bound_ended_it(tmp_path):
    # The script has answers for more goes, and the built Episode's own stop rule goes on after a go that gained.
    came, _ = _commissioned(tmp_path, [_answer("echo quick")] * 3, one_go=True)

    [go] = came["taken"]["goes"]
    assert go["credit_after"] > go["credit_before"] and go["stop"] is False and came["ended_by"] == "goes_given"


SLOW_GO = 1.0


def test_a_try_bounded_in_seconds_is_ended_between_goes_once_they_have_passed(tmp_path):
    given = 1.5 * SLOW_GO  # passes during the second go
    answers = [_answer(f"sleep {SLOW_GO}; echo {number}") for number in range(6)]

    came, _ = _commissioned(tmp_path, answers, bound={"seconds": given})

    goes = came["taken"]["goes"]
    assert came["ended_by"] == "time_given" and len(goes) < len(answers)
    # Checked between goes: the time had not passed before the last go began, and the own rule never said stop.
    assert sum(go["seconds"] for go in goes[:-1]) < given
    assert not any(go["stop"] for go in goes)


def test_a_try_whose_folders_own_stop_rule_ends_it_before_its_bound_says_so(tmp_path):
    # One go that gains and two that add nothing: the built Episode's own stop rule ends it at the third.
    answers = [_answer("echo same")] * 3

    came, _ = _commissioned(tmp_path, answers, bound={"goes": 10, "seconds": 3600})

    goes = came["taken"]["goes"]
    assert len(goes) == 3 and goes[-1]["stop"] is True and "ended_by" not in came


HANGS = "import time\n\n\ndef internal_summary(given, outcomes):\n    while True:\n        time.sleep(0.05)\n"


def test_the_text_of_a_real_go_ends_within_the_time_the_real_tests_give_a_folders_code(tmp_path, monkeypatch):
    goes, report, _, _ = _really_run(tmp_path / "run", [_answer("cat data/numbers.txt")], one_go=True)
    hanging = _folder(tmp_path / "hangs" / "built", {**_built(True), "messages/internal_summary.py": HANGS})
    monkeypatch.setattr(folder_tests, "SECONDS_A_TEST", 1.0)

    began = time.monotonic()
    text = _go_text(hanging, goes, report)

    assert time.monotonic() - began < 10 * folder_tests.SECONDS_A_TEST
    said = next(line for line in text.splitlines() if line.startswith("Summary after it:"))
    assert "internal_summary" in said and folder_tests._RAN_OVER in said
    # What the record holds is still shown: the command that ran.
    assert _ran(goes[0])[0]["arguments"]["command"] in text


# -- the pieces the root would pass ------------------------------------------------------------------------------------

DESIGN_GIVEN = {
    "settle": MESSAGE["settle"],
    "needs": [{"name": "count", "what": "the number of rows", "for": "to count the rows"}],
}


def test_a_real_go_is_sent_the_pieces_the_root_would_pass_beside_what_code_adds_and_code_wins_a_shared_name():
    plain = message_of(DESIGN_GIVEN)
    passing = request_of({**DESIGN_GIVEN, PASS_IN: {"folder": "data", "needs": "not these"}})

    assert request_of(DESIGN_GIVEN) == plain
    assert request_of({**DESIGN_GIVEN, PASS_IN: {}}) == plain
    assert passing["given"] == {**plain["given"], "folder": "data"}
    assert {part: passing[part] for part in ("settle", "for", "asked")} == {part: plain[part] for part in ("settle", "for", "asked")}


def test_the_pieces_the_root_would_pass_reach_the_built_episodes_model_in_a_real_go(tmp_path):
    passing = request_of({**DESIGN_GIVEN, PASS_IN: {"folder": "data"}})
    came, built = _commissioned(tmp_path / "passing", [_answer("cat data/numbers.txt")], one_go=True, message=passing)
    without, _ = _commissioned(tmp_path / "without", [_answer("cat data/numbers.txt")], one_go=True, message=request_of(DESIGN_GIVEN))

    [go] = came["taken"]["goes"]
    [ask] = [call for call in go["calls"] if call["library"] == ASK]
    assert "Look in data." in ask["arguments"]["text"]
    with loaded(built) as folder:
        text = real_go_shown.go_text(folder, passing, came["taken"]["goes"], came["taken"]["report"], VERSION)
    [line] = [line for line in text.splitlines() if line.startswith("Its model was shown")]
    # What it was shown is said by its measure; the text itself is in the ask, as the record keeps it.
    assert f"a text of {len(ask['arguments']['text']):,} characters" in line and real_go_shown.model_shown(ask) == line
    # Without the piece, the built Episode's intake fails at its first go, as it would in the root's run.
    assert "failed" in without and "folder" in without["failed"]


# -- the real go wired into the designing Episode, made through the runner ---------------------------------------------

# The real go of a new version has no bound, so the folder designed here must be one its own stop rule ends: SOUND,
# with credit for each distinct output only, so the same command run again adds nothing and its rule stops it.
SOUND_THAT_STOPS = {
    **SOUND,
    "credit.py": (
        '"""How many distinct outputs were read."""\n'
        'MEANING = "How many distinct measuring outputs were read."\n\n\n'
        "def credit(summary):\n"
        '    return float(len(set(summary["outputs"])))\n'
    ),
}
# The estimator of SOUND gives no "upper", which a real run refuses; FIXED gives it one, BROKEN takes it back.
FIXED = {"choice": "patch", "file": "yield_estimator.py", "old": '"upper": None', "new": '"upper": report.yield_expectation'}
BROKEN = {**FIXED, "old": FIXED["new"], "new": FIXED["old"]}
BUILT_ROLE = "measures"
BUILT_COMMAND = "cat tok/errors.txt"
ERRORS = ["bpe 0.142", "char 0.201", "word 0.188"]
PASSED = {"folder": "tok"}


class DesignService(Service):
    """The designing Episode's choices from a list and then reads of task.py; every grader answered "met"; the built
    Episode's ask for its command answered with a real command."""

    def __init__(self, folder, choices):
        super().__init__(folder)
        self.choices = list(choices)
        self.verdicts = dict(ALL_MET)

    async def __call__(self, request):
        role = request.call_role or ""
        if role == BUILT_ROLE:
            return ModelTransportResponse(json.dumps({"command": BUILT_COMMAND}), {})
        if not role.startswith("episode_graders.") and not self.choices:
            self.chooser_saw.append(request.messages[-1]["content"])
            return ModelTransportResponse(json.dumps({"choice": "read", "file": "task.py"}), {})
        return await super().__call__(request)


def _design(base: Path, name: str, message: dict, choices: list) -> SimpleNamespace:
    events: list[dict] = []
    service = DesignService(base / "designs" / name, choices)
    supplies = {"model_transport": service, "settings": {}, "terminal": {"backend": "local", "cwd": str(base / "working")}, "state_dir": str(base / "state")}
    folder = load(DESIGN_CHILD_FOLDER)
    try:
        asyncio.run(run_episode(folder, message, supplies=supplies, work_dir=base / f"work_{name}", on_event=events.append))
    finally:
        release(folder)
    return SimpleNamespace(events=events, views=service.chooser_saw, child=f"{DESIGN_CHILD_FOLDER.name}/{name}")


@pytest.fixture(scope="module")
def designed(tmp_path_factory):
    """SOUND_THAT_STOPS written with what the root would pass in, its estimator fixed, broken again and fixed again; then a
    revision of the folder, which only reads."""

    base = tmp_path_factory.mktemp("designed")
    (base / "working" / "tok").mkdir(parents=True)
    (base / "working" / "tok" / "errors.txt").write_text("\n".join(ERRORS) + "\n", encoding="utf-8")
    choices = [_write(file, text) for file, text in SOUND_THAT_STOPS.items()] + [FIXED, BROKEN, FIXED]
    first = _design(base, NAME, _message(base / "designs", **{PASS_IN: PASSED}), choices)
    revising = _message(base / "designs", revise=NAME)
    revising["given"]["name"] = f"{NAME}_two"
    return SimpleNamespace(first=first, revision=_design(base, f"{NAME}_two", revising, []))


def _goes(run) -> list[dict]:
    return [event for event in run.events if event["event"] == "go" and event["episode"] == DESIGN_CHILD_FOLDER.name]


def test_the_go_that_saves_a_new_version_due_a_real_go_makes_it_and_never_a_second_for_a_version_that_has_one(designed):
    goes = _goes(designed.first)
    made = [event["go"] for event in goes if "commissioned" in event["outcome"]]
    saved = {event["go"]: event["outcome"]["saved"] for event in goes if "saved" in event["outcome"]}
    # The real goes were made by the goes whose change saved a version new to the tree once the folder was whole: the
    # last write, and the first fix; going back to the broken version and forward again saved no new version.
    assert made and all(goes[go - 1]["outcome"]["did"] in ("write", "patch") and saved[go]["new"] for go in made)
    later = [go for go in saved if go > made[0] and go not in made]
    assert later and all(not saved[go]["new"] for go in later)
    assert all("already has a real go" in goes[go - 1]["outcome"]["no_real_go"] for go in later)
    # Each carried no bound, and ran until the built folder's own stop rule ended it.
    commissions = [event for event in designed.first.events if event["event"] == "commission"]
    assert [event["go"] for event in commissions] == made
    assert all(not {"seconds", "goes"} & set(entry) for event in commissions for entry in event["commission"])
    reports = [event for event in designed.first.events if event["event"] == "report" and event["episode"] == designed.first.child]
    assert reports and all(event["ended_by"] == "yield_stop" for event in reports)


def test_the_next_go_shows_the_real_go_of_the_version_it_works_from_with_the_command_that_ran_and_what_it_printed(designed):
    goes = _goes(designed.first)
    [ran] = [go for go in goes if "taken" in go["outcome"].get("commissioned", [{}])[0]]
    child = designed.first.child
    commands = [event["arguments"]["command"] for event in designed.first.events if event["event"] == "tool_call" and event["episode"] == child and event["tool"] == "run_command"]
    printed = [event["returned"]["output"] for event in designed.first.events if event["event"] == "tool_return" and event["episode"] == child and "returned" in event and isinstance(event["returned"], dict) and "output" in event["returned"]]
    assert commands and printed
    view = designed.first.views[ran["go"]]
    block = shown_section(view, task_real_go.HEAD)
    version = ran["outcome"]["saved"]["version"]
    assert f"of version {version}" in block and commands[-1] in block
    last = printed[-1]
    assert f"a text of {len(last):,} characters" in block or all(line in block for line in last.splitlines() if line.strip())
    # The line of the change in what was tried says what its real go came to: a run of several goes, which its own
    # stop rule ended, since a real go has no bound.
    line = next(line for line in view.splitlines() if line.startswith(f"- {ran['outcome']['did']} {ran['outcome']['file']}"))
    made = ran["outcome"]["commissioned"][0]["taken"]["goes"]
    assert made > 1 and f"its real go: {made} goes, ended by its own stop rule" in line


def test_the_pieces_the_root_would_pass_are_sent_to_the_real_go_and_the_scripted_goes(designed):
    child = designed.first.child
    [sent] = [event["message"] for event in designed.first.events if event["event"] == "message" and event["episode"] == child][:1]
    assert {piece: sent["given"][piece] for piece in PASSED} == PASSED
    scripted = [event["arguments"]["message"] for event in designed.first.events if event["event"] == "tool_call" and event["tool"] == "tests_after_change"]
    assert scripted and all({piece: message["given"].get(piece) for piece in PASSED} == PASSED for message in scripted)


def test_a_revision_is_shown_the_real_go_its_starting_version_had_and_a_real_go_that_failed_too(designed):
    goes = _goes(designed.first)
    [ran] = [go for go in goes if "taken" in go["outcome"].get("commissioned", [{}])[0]]
    [failed] = [go for go in goes if "failed" in go["outcome"].get("commissioned", [{}])[0]]
    first = designed.revision.views[0]
    block = shown_section(first, task_real_go.HEAD)
    # It starts from the best version, the one whose real go went through, and is shown that go as it was kept.
    assert ran["outcome"]["commissioned"][0]["taken"]["shown"] in block
    # The version whose real go failed shows it in the versions block, though its run was never handed back.
    number = failed["outcome"]["saved"]["version"]
    row = next(line for line in first.split("VERSIONS OF THE FOLDER", 1)[1].splitlines() if line.startswith(f"{number} "))
    assert "run failed" in row


# -- what a model was shown is the text itself ----------------------------------------------------------------------


def _asked(instructions: str, text: str) -> dict:
    return {"library": ASK, "arguments": {"instructions": instructions, "text": text}, "returned": {"command": "x"}}


def test_what_a_model_was_shown_is_said_by_the_size_of_each_piece_and_none_of_its_content_is_cut_off_by_position():
    # A need named "errors" and a file named errors.txt: words looked for in a text once said the need was shown.
    short = "Count the rows of tok/errors.txt."
    long = "row holds a number.\n" * 100
    said_short, said_long = real_go_shown.model_shown(_asked("Answer.", short)), real_go_shown.model_shown(_asked("Answer.", long))

    assert f"a text of {len('Answer.')} characters" in said_short and f"a text of {len(short)} characters" in said_short
    assert f"a text of {len(long):,} characters in 100 lines" in said_long
    assert "cut" not in said_long and "row holds" not in said_long
    assert "kept whole as go 4 call 0" in real_go_shown.model_shown(_asked("Answer.", long) | {"call": 0}, {"go": 4}, "the record")


def _go(number: int, shown: str, command: str) -> dict:
    ran = {"library": RUN, "arguments": {"command": command}, "returned": {"exit_code": 0, "output": "3\n"}}
    return {"go": number, "seconds": 1.0, "calls": [_asked("Answer.", shown), ran], "outcome": {}}


def test_a_repeated_step_is_said_shown_only_when_its_own_text_stands_whole_in_what_the_model_was_shown():
    command = "cat tok/errors.txt | wc -l"
    whole = f"Tried so far: {command} printed 3."
    scattered = "Tried so far: cat tok/errors.txt and then | wc -l on it."
    spaced = "Tried so far: cat tok/errors.txt  |  wc -l printed 3."
    as_json = "Tried so far: " + json.dumps({"command": command})

    def mark(shown: str) -> str:
        run = real_go_shown.run_text([_go(1, "Begin.", command), _go(2, shown, command)], None, VERSION, "yield_stop")
        return next(line for line in run.splitlines() if line.startswith("go 2:"))

    assert "had been shown that step" in mark(whole) and "had been shown that step" in mark(as_json)
    assert "had NOT been shown that step" in mark(scattered) and "had NOT been shown that step" in mark(spaced)
