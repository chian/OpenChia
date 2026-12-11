"""The configuration of a GPAL run, read from environment variables.

GPAL_MODEL_URL                 base address of a Responses service; requests go to <url>/responses
GPAL_MODEL_NAME                the model's name at that address
GPAL_MODEL_EFFORT              reasoning effort sent with each request (default: medium)
GPAL_MODEL_TOKEN_COMMAND       optional argv, as a JSON list, that prints a bearer token, run afresh before each
                               model request (host-side testing; behind a gateway that holds the credentials,
                               leave it unset)
GPAL_WORKING_DIRECTORY         the run's working folder: where every single command and every file tool act
GPAL_TERMINAL                  optional JSON object of further settings of the run's terminal, written as a
                               terminal: section of the repository's config.yaml without cwd, e.g.
                               {"backend": "docker", "docker_image": "python:3.12"} (default backend: local).
                               With the local backend the working folder is a directory on this machine; with
                               another it is the directory there, such as a path inside the container.
GPAL_SHOWN_TEXT_CHARS          optional: longest text the model is shown in one piece; a property of the model
GPAL_WHOLE_VIEW_CHARS          optional: longest whole view the root's model is shown in one ask, in characters
                               (default 200000); a property of the model, which the root brings what it is
                               shown under by showing older material shorter

The run's terminal is set once, when the run starts, and every Episode of the run acts in it.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from llm_call_library import ModelTransport
from llm_call_library.responses_transport import ResponsesTransport, TokenCommandTransport

MODEL_TYPE = "reasoning"
DEFAULT_EFFORT = "medium"
SHOWN_TEXT_CHARS = 6000
FEWEST_SHOWN_TEXT_CHARS = 200
# A model that reads 128,000 tokens takes about 380,000 characters of indented JSON at some 3 characters a token.
# The root's own instructions, about 36,000 characters, come on top of its view, and the model needs room to
# reason and answer, so its view is brought under about half of what the model reads.
WHOLE_VIEW_CHARS = 200_000
# The seconds a command of the run may take when GPAL_TERMINAL names no "timeout", in place of the wrapped tool's own
# 180. A day: long enough that it ends only a command that is stuck, never one that is working (a search, a training
# run). In 23,210 recorded commands none hung, and the short limit ended 179 that were still working. A run whose task
# allows a known time sets that time here through GPAL_TERMINAL, as the MLE-bench launcher does.
COMMAND_SECONDS = 86_400


class ConfigError(ValueError):
    pass


def _required(env: Mapping[str, str], name: str) -> str:
    value = env.get(name, "").strip()
    if not value:
        raise ConfigError(f"{name} is not set")
    return value


def _json(env: Mapping[str, str], name: str) -> Any:
    raw = env.get(name, "").strip()
    if not raw:
        return None
    try:
        return json.loads(raw)
    except ValueError as exc:
        raise ConfigError(f"{name} must be JSON: {exc}") from exc


def _token_command(env: Mapping[str, str]) -> list[str] | None:
    value = _json(env, "GPAL_MODEL_TOKEN_COMMAND")
    if value is None:
        return None
    if not isinstance(value, list) or not value or any(not isinstance(part, str) or not part for part in value):
        raise ConfigError("GPAL_MODEL_TOKEN_COMMAND must be a non-empty JSON list of non-empty strings")
    return value


def _effort(env: Mapping[str, str]) -> str:
    return env.get("GPAL_MODEL_EFFORT", "").strip() or DEFAULT_EFFORT


def transport_from(env: Mapping[str, str]) -> ModelTransport:
    """The transport every ``ask_model`` of the run goes through.

    Each ``ask_model`` carries the form of its answer, and the transport sends that form to the service with the question.
    """

    url, model = _required(env, "GPAL_MODEL_URL"), _required(env, "GPAL_MODEL_NAME")
    token_command = _token_command(env)
    if token_command:
        return TokenCommandTransport(url, model, token_command, effort=_effort(env))
    return ResponsesTransport(url, model, effort=_effort(env))


def terminal_from(env: Mapping[str, str]) -> dict[str, Any]:
    """What ``gpal.episodic_workflow.episode_support.terminal_command`` and ``file_tools`` read as ``supplied("terminal")``.

    A ``terminal:`` section of the repository's ``config.yaml``: which backend
    runs commands, with the run's working folder as its ``cwd``.
    """

    folder = env.get("GPAL_WORKING_DIRECTORY", "").strip()
    if not folder:
        raise ConfigError(
            "GPAL_WORKING_DIRECTORY is not set: it names the run's working folder, where every single command "
            "and every file tool act"
        )
    further = _json(env, "GPAL_TERMINAL")
    if further is None:
        further = {}
    if not isinstance(further, dict):
        raise ConfigError("GPAL_TERMINAL must be a JSON object of terminal settings, e.g. {\"backend\": \"docker\"}")
    if "cwd" in further:
        raise ConfigError("GPAL_TERMINAL must not set cwd: the working folder is GPAL_WORKING_DIRECTORY")
    terminal = {"backend": "local", "timeout": COMMAND_SECONDS, **further, "cwd": folder}
    if terminal["backend"] == "local":
        path = Path(folder).expanduser().resolve()
        if not path.is_dir():
            raise ConfigError(f"GPAL_WORKING_DIRECTORY {folder} is not a directory on this machine")
        terminal["cwd"] = str(path)
    return terminal


def settings_from(env: Mapping[str, str]) -> dict[str, Any]:
    """The run-wide settings every Episode can read as ``supplied("settings")``. None of them stops an Episode."""

    shown = _chars(env, "GPAL_SHOWN_TEXT_CHARS", SHOWN_TEXT_CHARS)
    if shown < FEWEST_SHOWN_TEXT_CHARS:
        raise ConfigError(f"GPAL_SHOWN_TEXT_CHARS must be at least {FEWEST_SHOWN_TEXT_CHARS}, to leave room for readable output")
    whole = _chars(env, "GPAL_WHOLE_VIEW_CHARS", WHOLE_VIEW_CHARS)
    if whole < shown:
        raise ConfigError(f"GPAL_WHOLE_VIEW_CHARS must be at least GPAL_SHOWN_TEXT_CHARS ({shown}): a whole view holds such texts")
    # model_type: which model slot the transport is asked for; the transport decides what that means.
    # shown_text_chars: a property of the model, which can take only so much in one request; the record keeps the whole text.
    # whole_view_chars: the same property for all the root is shown in one ask; the record keeps everything whole.
    return {"model_type": MODEL_TYPE, "shown_text_chars": shown, "whole_view_chars": whole}


def _chars(env: Mapping[str, str], name: str, default: int) -> int:
    raw = env.get(name, "").strip()
    try:
        return int(raw) if raw else default
    except ValueError as exc:
        raise ConfigError(f"{name}: {exc}") from exc
