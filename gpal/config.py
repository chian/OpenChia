"""The configuration of a GPAL run, read from environment variables.

GPAL_MODEL_URL                 base address of a Responses service; requests go to <url>/responses
GPAL_MODEL_NAME                the model's name at that address
GPAL_MODEL_EFFORT              reasoning effort sent with each request (default: medium)
GPAL_MODEL_TOKEN_COMMAND       optional argv, as a JSON list, that prints a bearer token, run afresh before each
                               model request and each sitting (host-side testing; behind a gateway that holds
                               the credentials, leave it unset)
GPAL_MODEL_API_MODE            optional: the wire the repository's agent loop speaks to that address in a sitting
                               (default: codex_responses, the agent loop's name for the Responses wire)
GPAL_WORKING_DIRECTORY         the run's working folder: where every sitting's tools and every single command act
GPAL_TERMINAL                  optional JSON object of further settings of the run's terminal, written as a
                               terminal: section of the repository's config.yaml without cwd, e.g.
                               {"backend": "docker", "docker_image": "python:3.12"} (default backend: local).
                               With the local backend the working folder is a directory on this machine; with
                               another it is the directory there, such as a path inside the container.
GPAL_SHOWN_TEXT_CHARS          optional: longest text the model is shown in one piece; a property of the model

The run's terminal is set once, when the run starts, and every Episode of the run acts in it.
"""

from __future__ import annotations

import json
from collections.abc import Mapping as MappingABC
from pathlib import Path
from typing import Any, Iterator, Mapping

from llm_call_library import ModelTransport
from llm_call_library.responses_transport import ResponsesTransport, TokenCommandTransport, bearer_token

MODEL_TYPE = "reasoning"
DEFAULT_EFFORT = "medium"
# The agent loop names its Responses wire after the first service it spoke it to;
# it is the same wire every model request of GPAL_MODEL_URL goes over.
RESPONSES_WIRE = "codex_responses"
SHOWN_TEXT_CHARS = 6000
FEWEST_SHOWN_TEXT_CHARS = 200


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


class SittingModel(MappingABC):
    """The model connection a sitting reads: the same service and model as ``transport_from``.

    A sitting copies it when it starts. With a token command, the copy runs the
    command, so each sitting starts with a token of its own time.
    """

    def __init__(self, connection: Mapping[str, str], token_command: list[str] | None) -> None:
        self._connection = dict(connection)
        self._token_command = token_command

    def __getitem__(self, key: str) -> str:
        if key == "api_key" and self._token_command:
            return bearer_token(self._token_command)
        return self._connection[key]

    def __iter__(self) -> Iterator[str]:
        yield from self._connection
        if self._token_command:
            yield "api_key"

    def __len__(self) -> int:
        return len(self._connection) + (1 if self._token_command else 0)


def sitting_model_from(env: Mapping[str, str]) -> SittingModel:
    """What ``gpal.episodic_workflow.episode_support.sitting`` reads as ``supplied("model")``."""

    connection = {
        "base_url": _required(env, "GPAL_MODEL_URL").rstrip("/"),
        "model": _required(env, "GPAL_MODEL_NAME"),
        "api_mode": env.get("GPAL_MODEL_API_MODE", "").strip() or RESPONSES_WIRE,
        "reasoning_effort": _effort(env),
    }
    return SittingModel(connection, _token_command(env))


def terminal_from(env: Mapping[str, str]) -> dict[str, Any]:
    """What ``gpal.episodic_workflow.episode_support.sitting`` and ``gpal.episodic_workflow.episode_support.terminal_command`` read as ``supplied("terminal")``.

    A ``terminal:`` section of the repository's ``config.yaml``: which backend
    runs commands, with the run's working folder as its ``cwd``.
    """

    folder = env.get("GPAL_WORKING_DIRECTORY", "").strip()
    if not folder:
        raise ConfigError(
            "GPAL_WORKING_DIRECTORY is not set: it names the run's working folder, where every sitting's tools "
            "and every single command act"
        )
    further = _json(env, "GPAL_TERMINAL")
    if further is None:
        further = {}
    if not isinstance(further, dict):
        raise ConfigError("GPAL_TERMINAL must be a JSON object of terminal settings, e.g. {\"backend\": \"docker\"}")
    if "cwd" in further:
        raise ConfigError("GPAL_TERMINAL must not set cwd: the working folder is GPAL_WORKING_DIRECTORY")
    terminal = {"backend": "local", **further, "cwd": folder}
    if terminal["backend"] == "local":
        path = Path(folder).expanduser().resolve()
        if not path.is_dir():
            raise ConfigError(f"GPAL_WORKING_DIRECTORY {folder} is not a directory on this machine")
        terminal["cwd"] = str(path)
    return terminal


def settings_from(env: Mapping[str, str]) -> dict[str, Any]:
    """The run-wide settings every Episode can read as ``supplied("settings")``. None of them stops an Episode."""

    raw = env.get("GPAL_SHOWN_TEXT_CHARS", "").strip()
    try:
        shown = int(raw) if raw else SHOWN_TEXT_CHARS
    except ValueError as exc:
        raise ConfigError(f"GPAL_SHOWN_TEXT_CHARS: {exc}") from exc
    if shown < FEWEST_SHOWN_TEXT_CHARS:
        raise ConfigError(f"GPAL_SHOWN_TEXT_CHARS must be at least {FEWEST_SHOWN_TEXT_CHARS}, to leave room for readable output")
    # model_type: which model slot the transport is asked for; the transport decides what that means.
    # shown_text_chars: a property of the model, which can take only so much in one request; the record keeps the whole text.
    return {"model_type": MODEL_TYPE, "shown_text_chars": shown}
