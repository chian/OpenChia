"""The settings a GPAL run is started with, as setup saves them and doctor and status read them.

The interface starts every run as its own ``python -m gpal`` process, and that
process reads its settings from ``GPAL_*`` variables (``gpal/config.py``).
Setup keeps the human's choices in ``config.yaml``: the model in ``model:``,
where the provider picker writes it and ``runtime_provider_transport`` resolves
it, and the rest in a ``gpal:`` section (an optional token command, the working
directory, the terminal settings and where run records are kept).
``run_environment`` turns them into the variables a run is started with. A
variable already set in the environment is kept as it is, so a launcher that
sets its own (a benchmark run) is never overridden by saved settings.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Mapping

REPOSITORY = Path(__file__).resolve().parents[1]
SECTION = "gpal"
# Run records stay inside the repository, untracked (``python -m gpal`` refuses an --out outside it).
DEFAULT_RECORDS = "runs"


def section(config: Mapping[str, Any]) -> dict[str, Any]:
    """The ``gpal:`` section of ``config``, empty when it is missing or not a mapping."""
    value = config.get(SECTION)
    return value if isinstance(value, dict) else {}


def writable_section(config: dict[str, Any]) -> dict[str, Any]:
    """The ``gpal:`` section of ``config`` to write into, made when it is missing."""
    value = config.get(SECTION)
    if not isinstance(value, dict):
        value = config[SECTION] = {}
    return value


def resolved_model() -> tuple[Any, str]:
    """``(ResolvedModel, "")`` for the model the provider picker saved, or ``(None, why not)``.

    Resolving reads the provider's credential but never shows it; a provider
    that cannot be reached with what is configured is said in words.
    """
    from openchia_cli.auth import AuthError
    from openchia_cli.runtime_provider_transport import resolve_model

    try:
        return resolve_model(), ""
    except (AuthError, ValueError) as exc:
        return None, str(exc)


def model_environment(resolved: Any) -> dict[str, str]:
    """The variables that give a run's process the resolved model, never holding its credential."""
    from openchia_cli.runtime_provider_transport import gpal_environment

    return {key: value for key, value in gpal_environment(resolved).items() if value}


def saved_environment(config: Mapping[str, Any]) -> dict[str, str]:
    """The ``GPAL_*`` variables the saved settings give, only those that are set."""
    settings = section(config)
    resolved, _failure = resolved_model()
    token_command = settings.get("model_token_command")
    terminal = settings.get("terminal")
    values = {
        **(model_environment(resolved) if resolved is not None else {}),
        "GPAL_MODEL_TOKEN_COMMAND": json.dumps(token_command) if token_command else "",
        "GPAL_WORKING_DIRECTORY": str(settings.get("working_directory") or "").strip(),
        "GPAL_TERMINAL": json.dumps(terminal) if terminal else "",
    }
    return {key: value for key, value in values.items() if value}


def run_environment(config: Mapping[str, Any], env: Mapping[str, str] | None = None) -> dict[str, str]:
    """The ``GPAL_*`` variables a run is started with: those set in ``env`` as they are, the saved ones for the rest."""
    env = os.environ if env is None else env
    found = saved_environment(config)
    for key, value in env.items():
        if key.startswith("GPAL_") and value.strip():
            found[key] = value
    return found


def records_directory(config: Mapping[str, Any]) -> Path:
    """Where the interface puts the directory of each new run: ``gpal.records_directory``, relative to the repository."""
    chosen = Path(str(section(config).get("records_directory") or DEFAULT_RECORDS)).expanduser()
    return (chosen if chosen.is_absolute() else REPOSITORY / chosen).resolve()


def run_directories(records: Path) -> list[Path]:
    """Each directory directly under ``records`` that holds a run's record, by name. Nothing in them is read."""
    from episode_runtime.folder_runner import RECORD

    if not records.is_dir():
        return []
    return sorted(path for path in records.iterdir() if (path / RECORD).is_file())


def ended(run_directory: Path) -> bool:
    """Whether the run kept in ``run_directory`` has written its result."""
    from gpal.run import RESULT

    return (run_directory / RESULT).is_file()
