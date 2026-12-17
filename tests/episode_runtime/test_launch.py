"""Behaviour contracts for the one command that launches a tree of Episodes, ``python -m episode_runtime``.

The command is run as a person runs it, in a process of its own, on a parent Episode and its child. The parent
commissions the child once; the child takes one step a go, each with a command of the wrapped terminal tool that adds
a line to a file in the working folder, so ``steps.txt`` says what was really done, whatever the record says. A step
waits while the file ``hold`` lies in the working folder, which is how a test finds a run in the middle of a go and
kills it there.
"""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import textwrap
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from episode_runtime.folder_runner import recorded_runs

REPOSITORY = Path(__file__).resolve().parents[2]
STEPS = 4

_LAST_GAIN = """
    FORMULA = "The next gain in credit is expected to equal the last one; the most it can reach is the credit now plus that gain."
    SETTINGS = {}

    def fit(record, settings):
        last = record[-1]["credit_after"] - record[-1]["credit_before"]
        return {"fitted": True, "expected_next_gain": last, "upper": record[-1]["credit_after"] + last}

    def should_stop(fit_result, settings):
        return fit_result["expected_next_gain"] <= 0
"""

_CHILD = {
    "goal.py": """
        GOAL = "Take the steps, one per go."
        RESULT = "How many steps were taken."
    """,
    "episode.py": """
        from function_library.commands.terminal_command import run_command

        TOOLS = {"run_command": run_command}
    """,
    "task.py": f"""
        async def go(summary, tools, children):
            if summary["done"] >= {STEPS}:
                return {{"nothing_done": True}}
            step = summary["done"] + 1
            await tools["run_command"](f"while [ -e hold ] && [ {{step}} -gt 1 ]; do sleep 0.1; done; echo {{summary['word']}} {{step}} >> steps.txt")
            return {{"step": step}}
    """,
    "credit.py": f"""
        MEANING = "The share of the steps that have been taken."

        def credit(summary):
            return summary["done"] / {STEPS}
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {"word": "the word each step writes"}
        REQUIRED = ("word",)

        def read_from_parent(message):
            return {"word": message["given"]["word"]}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {**given, "done": sum(1 for outcome in outcomes if "step" in outcome)}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"done": "how many steps were taken"}

        def final_to_parent(summary, asked):
            return {"found": {"done": summary["done"]}, "not_settled": {}, "needs": []}
    """,
}

_PARENT = {
    "goal.py": """
        GOAL = "Have the steps the task statement names taken."
        RESULT = "How many steps the child took."
    """,
    "episode.py": "TOOLS = {}\n",
    "task.py": """
        async def go(summary, tools, children):
            if summary["done"] is not None:
                return {"nothing_done": True}
            return {"commission": [{"child": "child", "request": {"word": summary["task"].split()[0]}}]}
    """,
    "credit.py": """
        MEANING = "One once the child has reported."

        def credit(summary):
            return float(summary["done"] is not None)
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {"task": "the statement"}
        REQUIRED = ("task",)

        def read_from_parent(message):
            return {"task": message["given"]["task"]}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            taken = [entry["taken"] for outcome in outcomes for entry in outcome.get("commissioned", ())]
            return {**given, "done": taken[-1] if taken else None}
    """,
    "messages/msg_to_child.py": """
        def msg_to_child(summary, child, request):
            return {"settle": "the steps", "for": "the count is reported", "asked": ["done"], "given": request}
    """,
    "messages/read_from_child.py": """
        def read_from_child(child, report, summary, goes):
            return report["found"].get("done")
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"done": "how many steps were taken"}

        def final_to_parent(summary, asked):
            return {"found": {"done": summary["done"]}, "not_settled": {}, "needs": []}
    """,
}


def _write(folder: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        file = folder / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(textwrap.dedent(text), encoding="utf-8")


def _files(folder: Path) -> dict[str, bytes]:
    return {str(file.relative_to(folder)): file.read_bytes() for file in sorted(folder.rglob("*")) if file.is_file()}


@pytest.fixture
def episodes(tmp_path) -> Path:
    folder = tmp_path / "designs" / "counting"
    _write(folder, _PARENT)
    _write(folder / "child", _CHILD)
    return folder


class Run:
    """One run's problem, working folder and --out, and the command that launches it."""

    def __init__(self, place: Path, episodes: Path, word: str, out: Path | None = None) -> None:
        self.work, self.out = place / "work", out or place / "out"
        self.work.mkdir(parents=True)
        problem = place / "problem.txt"
        problem.write_text(f"{word} is the word each step writes.\n", encoding="utf-8")
        self.command = [
            sys.executable, "-B", "-m", "episode_runtime", "--episodes", str(episodes), "--problem", str(problem),
            "--work", str(self.work), "--out", str(self.out), "--model-url", "http://127.0.0.1:1", "--model", "none",
        ]

    def start(self) -> subprocess.Popen:
        return subprocess.Popen(self.command, cwd=REPOSITORY, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)

    def to_its_end(self) -> tuple[int, str]:
        started = self.start()
        said, _ = started.communicate(timeout=120)
        return started.returncode, said

    @property
    def steps(self) -> list[str]:
        file = self.work / "steps.txt"
        return file.read_text(encoding="utf-8").splitlines() if file.is_file() else []

    @property
    def result(self) -> dict:
        return json.loads((self.out / "result.json").read_text(encoding="utf-8"))

    def goes_made(self) -> dict[str, int]:
        return {run.path: len(run.goes) for run in recorded_runs(self.out / "record.jsonl")}


def _until(true, process: subprocess.Popen) -> None:
    deadline = time.monotonic() + 90
    while not true():
        assert process.poll() is None, process.stdout.read()
        assert time.monotonic() < deadline, "it never came to that"
        time.sleep(0.05)


def _holding_in_its_second_step(run: Run) -> subprocess.Popen:
    (run.work / "hold").touch()
    process = run.start()

    def in_the_second_go() -> bool:
        record = run.out / "record.jsonl"
        events = [json.loads(line) for line in record.read_bytes().split(b"\n")[:-1]] if record.is_file() else []
        return any(event["event"] == "tool_call" and event["go"] == 2 for event in events)

    _until(in_the_second_go, process)
    return process


def _kill(process: subprocess.Popen, run: Run) -> None:
    """End the whole run at once, as a machine going down does. The step's own command leads a session of its own, so
    it is let end by itself and takes its step away with it."""
    os.killpg(process.pid, signal.SIGKILL)
    process.wait(timeout=30)
    (run.work / "hold").unlink()


@pytest.mark.platforms("posix")
def test_a_tree_runs_to_its_own_end_from_the_folder_given_and_nothing_of_it_is_copied(tmp_path, episodes):
    before = _files(episodes)
    run = Run(tmp_path / "one", episodes, "apple")
    code, said = run.to_its_end()

    assert code == 0, said
    assert run.result["report"]["found"] == {"done": STEPS}
    assert run.steps == [f"apple {step}" for step in range(1, STEPS + 1)]
    assert json.loads((run.out / "episode.json").read_text())["episodes"] == str(episodes)
    assert _files(episodes) == before
    of_the_episodes = set(before.values())
    made = {name for place in (run.work, run.out) for name, content in _files(place).items() if content in of_the_episodes}
    assert not made


@pytest.mark.platforms("posix")
def test_the_same_command_takes_up_a_run_that_was_cut_off_and_makes_no_finished_go_again(tmp_path, episodes):
    run = Run(tmp_path / "one", episodes, "apple")
    _kill(_holding_in_its_second_step(run), run)
    assert run.goes_made()[f"{episodes.name}/child"] == 1
    assert not (run.out / "result.json").exists()

    code, said = run.to_its_end()
    assert code == 0, said
    assert run.result["report"]["found"] == {"done": STEPS}
    assert run.steps.count("apple 1") == 1
    assert set(run.steps) == {f"apple {step}" for step in range(1, STEPS + 1)}

    # Given once more, the run that has ended is answered from its record: nothing is done.
    done, record = run.steps, (run.out / "record.jsonl").read_bytes()
    result = run.result
    assert run.to_its_end()[0] == 0
    assert (run.steps, (run.out / "record.jsonl").read_bytes(), run.result) == (done, record, result)


@pytest.mark.platforms("posix")
def test_a_command_given_again_while_its_run_is_going_on_is_refused_and_the_run_goes_on(tmp_path, episodes):
    run = Run(tmp_path / "one", episodes, "apple")
    going = _holding_in_its_second_step(run)
    record = (run.out / "record.jsonl").read_bytes()
    code, said = run.to_its_end()
    assert code == 2 and "going on" in said
    assert (run.out / "record.jsonl").read_bytes() == record

    (run.work / "hold").unlink()
    said, _ = going.communicate(timeout=120)
    assert going.returncode == 0, said
    assert run.steps == [f"apple {step}" for step in range(1, STEPS + 1)]


@pytest.mark.platforms("posix")
def test_another_problem_on_the_same_out_is_refused_and_changes_nothing(tmp_path, episodes):
    first = Run(tmp_path / "one", episodes, "apple")
    assert first.to_its_end()[0] == 0
    before = _files(first.out)

    second = Run(tmp_path / "two", episodes, "pear", out=first.out)
    code, said = second.to_its_end()
    assert code == 2 and "another problem" in said
    assert _files(first.out) == before
    assert second.steps == []


@pytest.mark.platforms("posix")
def test_two_runs_of_one_folder_at_once_do_not_touch_each_other(tmp_path, episodes):
    runs = [Run(tmp_path / word, episodes, word) for word in ("apple", "pear")]
    processes = [_holding_in_its_second_step(run) for run in runs]
    for run in runs:
        (run.work / "hold").unlink()
    for process in processes:
        said, _ = process.communicate(timeout=120)
        assert process.returncode == 0, said
    for run, word, other in zip(runs, ("apple", "pear"), ("pear", "apple")):
        assert run.steps == [f"{word} {step}" for step in range(1, STEPS + 1)]
        assert not [name for place in (run.work, run.out) for name, content in _files(place).items() if other.encode() in content]


@pytest.mark.platforms("posix")
@pytest.mark.parametrize("wrong", ["no_folder", "no_statement", "takes_no_task"])
def test_what_cannot_be_run_is_refused_before_a_record_is_begun(tmp_path, episodes, wrong):
    run = Run(tmp_path / "one", episodes, "apple")
    if wrong == "no_folder":
        (episodes / "goal.py").unlink()
    elif wrong == "no_statement":
        (tmp_path / "one" / "problem.txt").write_text(" \n", encoding="utf-8")
    else:
        _write(episodes, {"messages/read_from_parent.py": _PARENT["messages/read_from_parent.py"].replace('REQUIRED = ("task",)', 'REQUIRED = ("number",)')})
    code, said = run.to_its_end()
    assert code == 2 and said.strip() and "Traceback" not in said
    assert not (run.out / "record.jsonl").exists()


_FORM = {"type": "object", "properties": {"choice": {"type": "string", "enum": ["step"]}}, "required": ["choice"]}


@pytest.fixture
def model_service():
    """A Responses service on this machine that answers every request, and keeps what each held and its authorisation."""
    asked = []
    answer = {"status": "completed", "output": [{"type": "message", "content": [{"type": "output_text", "text": json.dumps({"choice": "step"})}]}]}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            asked.append((self.headers["Authorization"], json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
            said = json.dumps(answer).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(said)))
            self.end_headers()
            self.wfile.write(said)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}", asked
    server.shutdown()
    server.server_close()


@pytest.mark.platforms("posix")
def test_openchia_starts_any_folder_of_episodes_by_the_same_command_with_the_settings_the_human_chose(tmp_path, episodes, model_service):
    from openchia_cli import cli_episode_turn_mixin as openchia

    url, asked = model_service
    _write(episodes / "child", {
        "episode.py": """
            from function_library.commands.terminal_command import run_command
            from function_library.model_asking.model_asking import ask_model

            TOOLS = {"run_command": run_command, "ask_model": ask_model}
        """,
        "task.py": _CHILD["task.py"].replace("            step = summary", f'            await tools["ask_model"]("steps", "Answer in JSON.", "Step?", dict, {_FORM!r})\n            step = summary'),
    })
    run = Run(tmp_path / "one", episodes, "apple")
    run.command = openchia.launch_command(episodes, tmp_path / "one" / "problem.txt", run.out, {
        "GPAL_MODEL_URL": url, "GPAL_MODEL_NAME": "chosen", "GPAL_MODEL_EFFORT": "low", "GPAL_WORKING_DIRECTORY": str(run.work),
        "GPAL_MODEL_TOKEN_COMMAND": json.dumps([sys.executable, "-c", "print('a made-up token'.replace(' ', '-'))"]),
        "GPAL_TERMINAL": json.dumps({"timeout": 60}), "PATH": "not a setting of a run",
    })

    code, said = run.to_its_end()
    assert code == 0, said
    assert run.steps == [f"apple {step}" for step in range(1, STEPS + 1)]
    assert openchia.episodes_of(run.out) == episodes  # what /continue takes up is what was run
    assert len(asked) == STEPS
    for authorised, sent in asked:
        assert authorised == "Bearer a-made-up-token"
        assert (sent["model"], sent["reasoning"]["effort"]) == ("chosen", "low")
        assert _FORM.items() <= sent["text"]["format"]["schema"].items()
