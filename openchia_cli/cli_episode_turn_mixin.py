"""The Episode turn: what the human's plain words start, and how the Episode's goes stream back.

Plain words are a message to an Episode, in the seat of that Episode's parent:

- with a run being followed whose Episode is still at work, they are a further
  message from its parent, recorded in the run and shown to it at its next go;
- with a folder open, they go to the designing Episode working on that folder;
- with nothing open, they are the task of a new run of GPAL's root Episode.

Every run is a separate process of the one launch command, ``python -m episode_runtime``, on the folder that is open, or GPAL's root when none is, so
closing the interface never stops one. The turn follows the run's record and
streams each event as it is written; it closes only when the Episode it is
about reports, with its stop rule's decision in words, or, when the run's
process ends before that, says so and how to continue it. No line of the
interface ends an Episode.
"""

from __future__ import annotations

import datetime
import importlib
import json
import os
import shlex
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any, Mapping

from gpal.config import ConfigError
from gpal.run import ROOT_FOLDER, recorded_run, run_to_continue
from episode_runtime.episode_folder import EpisodeFolderError
from episode_runtime.folder_runner import RECORD
from episode_runtime.launch import STARTED

from openchia_cli.cli_chat_error_copy import turn_failure_text
from openchia_cli.inspector.gpal_record import RecordTail, Runs, stop_in_words

REPOSITORY = Path(__file__).resolve().parents[1]
TASK_FILE = "openchia_task.txt"  # the task a run started here was given, kept beside its record
CONSOLE_FILE = "openchia_console.txt"  # what the run's process printed
# The settings of a run the human chose, each with the launch command's argument it is given as.
GPAL_SETTINGS = {
    "GPAL_MODEL_URL": "--model-url",
    "GPAL_MODEL_NAME": "--model",
    "GPAL_MODEL_EFFORT": "--effort",
    "GPAL_MODEL_TOKEN_COMMAND": "--token-command",
    "GPAL_WORKING_DIRECTORY": "--work",
    "GPAL_TERMINAL": "--terminal",
    "GPAL_SHOWN_TEXT_CHARS": "--shown-text-chars",
    "GPAL_WHOLE_VIEW_CHARS": "--whole-view-chars",
}
POLL_SECONDS = 0.5


def gpal_entry(module: str, name: str) -> Any:
    """A public call of GPAL or its runner, or None while that call is not there yet (see the interface page's
    "What GPAL must expose")."""

    return getattr(importlib.import_module(module), name, None)


def run_environment(config: Mapping[str, Any], environ: Mapping[str, str] = os.environ) -> dict[str, str]:
    """The environment a run's process gets: this one, with the run settings saved under ``openchia.gpal`` in the
    config laid over it."""

    saved = ((config.get("openchia") or {}).get("gpal") or {}) if isinstance(config, Mapping) else {}
    return {**environ, **{key: str(value) for key, value in saved.items() if key in GPAL_SETTINGS and value is not None}}


def launch_command(episodes: Path, task_file: Path, out: Path, env: Mapping[str, str]) -> list[str]:
    """The launch command that runs the Episodes in ``episodes`` on the task in ``task_file`` with the settings ``env``
    holds. A setting that is not there is left to the command, which says what it needs."""

    chosen = {name: env[name].strip() for name in GPAL_SETTINGS if env.get(name, "").strip()}
    if "GPAL_MODEL_TOKEN_COMMAND" in chosen:  # kept as a JSON list; the command takes it as one is typed
        chosen["GPAL_MODEL_TOKEN_COMMAND"] = shlex.join(json.loads(chosen["GPAL_MODEL_TOKEN_COMMAND"]))
    return [
        sys.executable, "-m", "episode_runtime", "--episodes", str(episodes), "--problem", str(task_file), "--out", str(out),
        *(f"{GPAL_SETTINGS[name]}={value}" for name, value in chosen.items()),
    ]


def episodes_of(run_dir: Path) -> Path:
    """The folder of Episodes the run kept in ``run_dir`` was launched on."""

    started = run_dir / STARTED
    return Path(json.loads(started.read_text(encoding="utf-8"))["episodes"]) if started.is_file() else ROOT_FOLDER


def new_run_dir(runs_dir: Path) -> Path:
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    place, number = runs_dir / stamp, 1
    while place.exists():
        number += 1
        place = runs_dir / f"{stamp}-{number}"
    return place


class CLIEpisodeTurnMixin:
    """Starts or messages an Episode and streams its goes from the record. Mixin on ``OpenChiaCLI``."""

    # --- where runs are kept ------------------------------------------------------------------------------------

    def _runs_dir(self) -> Path:
        configured = (self.config.get("openchia") or {}).get("runs_dir") or "runs/openchia"
        path = Path(configured).expanduser()
        return path if path.is_absolute() else REPOSITORY / path

    # --- the turn ------------------------------------------------------------------------------------------------

    def _episode_turn(self, words: str) -> None:
        """Hand the human's words to the Episode they are for."""

        if self._turn_open():
            self._message_live(words)
        elif self.folder is not None:
            self._start_design(words)
        else:
            self._start_task_run(words)

    def _turn_open(self) -> bool:
        return self._follower is not None and self._follower.is_alive()

    def _message_live(self, words: str) -> None:
        send = gpal_entry("episode_runtime.folder_runner", "message_to_run")
        if send is None:
            self._say("error", turn_failure_text("no_live_messages"))
            return
        send(self.run_dir, self._turn_episode, words)
        self._say("human", f"  ✉ to {self._turn_episode}: {words}")

    def _start_task_run(self, task: str, out_dir: Path | None = None) -> None:
        if not task.strip():
            self._say("error", "the task is empty")
            return
        out = Path(out_dir) if out_dir is not None else new_run_dir(self._runs_dir())
        out.mkdir(parents=True, exist_ok=True)
        task_file = out / TASK_FILE
        task_file.write_text(task, encoding="utf-8")
        self._launch(Path(self.folder) if self.folder is not None else ROOT_FOLDER, task_file, out)

    def _start_design(self, words: str) -> None:
        self._say("error", turn_failure_text("no_design_entry"))

    def _continue_run(self, run_dir: Path) -> None:
        try:
            held = recorded_run(run_dir)
        except (ConfigError, EpisodeFolderError) as refused:  # a damaged record, or one that holds no root run
            self._say("error", turn_failure_text("cannot_continue", f"{run_dir}: {refused}"))
            return
        if held is None:
            self._say("error", f"{run_dir} holds no record of a run")
            return
        if held["ended"]:
            self._say("dim", f"the run in {run_dir} has ended; /watch {run_dir} shows its record")
            return
        task_file = run_dir / TASK_FILE
        if not task_file.is_file():
            task_file.write_text(held["task"], encoding="utf-8")
        episodes = episodes_of(run_dir)
        try:
            run_to_continue(held["task"], run_dir, episodes)  # refuses a root changed since the run began, before anything starts
        except (ConfigError, EpisodeFolderError) as refused:
            self._say("error", turn_failure_text("cannot_continue", str(refused)))
            return
        self._launch(episodes, task_file, run_dir)

    def _launch(self, episodes: Path, task_file: Path, out: Path) -> None:
        """Start the Episodes in ``episodes`` on the task in their own process and session, and follow their record."""

        if self._turn_open():
            self._say("error", f"a turn is open on {self.run_dir}; its Episode is still at work")
            return
        env = run_environment(self.config)
        console = (out / CONSOLE_FILE).open("ab")
        try:
            process = subprocess.Popen(
                launch_command(episodes, task_file, out, env),
                cwd=REPOSITORY,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=console,
                stderr=subprocess.STDOUT,
                start_new_session=True,  # closing the interface never stops a run
            )
        finally:
            console.close()
        self._say("dim", f"run started in {out} (process {process.pid})")
        self._follow(out, process)

    # --- following a record --------------------------------------------------------------------------------------

    def _follow(self, run_dir: Path, process: subprocess.Popen | None = None) -> None:
        """Stream the record of ``run_dir`` until the Episode at its top reports or fails, or its process ends."""

        if self._turn_open():
            self._stop_following.set()
            self._follower.join()
        self.run_dir, self.process = Path(run_dir), process
        self._stop_following = threading.Event()
        self._turn_episode = None
        self._follower = threading.Thread(target=self._follow_record, args=(self.run_dir, process), daemon=True)
        self._follower.start()

    def _follow_record(self, run_dir: Path, process: subprocess.Popen | None) -> None:
        tail, runs, top = RecordTail(run_dir), Runs(), None
        while not self._stop_following.is_set():
            for event in tail.read_new():
                run, lines = runs.fold(event)
                for style, text in lines:
                    self._say(style, text)
                if run is not None and run.parent_run is None and top is None:
                    top = run
                    self._turn_episode = run.path
                if top is not None and top.ended:
                    self._close_turn(stop_in_words(top))
                    return
            if process is not None and process.poll() is not None:
                for event in tail.read_new():  # what was written as it ended
                    for style, text in runs.fold(event)[1]:
                        self._say(style, text)
                if top is not None and top.ended:
                    self._close_turn(stop_in_words(top))
                else:
                    detail = self._console_tail(run_dir)
                    self._close_turn(turn_failure_text("process_ended", f"exit code {process.returncode}; /continue {run_dir}\n{detail}"), "error")
                return
            self._stop_following.wait(POLL_SECONDS)
        self._say("dim", f"stopped following {run_dir}; the run goes on in its own process")

    def _close_turn(self, words: str, style: str = "report") -> None:
        self._say(style, words)
        self._invalidate()

    @staticmethod
    def _console_tail(run_dir: Path, lines: int = 8) -> str:
        console = run_dir / CONSOLE_FILE
        if not console.is_file():
            return ""
        return "\n".join(console.read_text(encoding="utf-8", errors="replace").splitlines()[-lines:])

    def _stop_follow(self) -> bool:
        """Stop following the record (the run goes on); whether a turn was open."""

        if not self._turn_open():
            return False
        self._stop_following.set()
        return True

    def _record_path(self) -> Path | None:
        return self.run_dir / RECORD if self.run_dir is not None else None
