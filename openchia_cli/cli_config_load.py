"""The interface's own settings, read from and written to ``config.yaml`` in the process home.

The interface keeps two things there, under ``openchia:``: ``runs_dir``, where
the runs it starts are kept (inside the repository, as GPAL requires), and
``gpal``, the run settings a GPAL run reads from its environment
(``GPAL_MODEL_URL``, ``GPAL_WORKING_DIRECTORY``, ...), laid over the process
environment when a run starts. ``display.status_bar`` turns the status bar off.
"""

from __future__ import annotations

import copy
import os
from pathlib import Path
from typing import Any, Dict

from hermes_constants import get_hermes_home
from utils import atomic_yaml_write, fast_safe_load

DEFAULTS: Dict[str, Any] = {
    "openchia": {"runs_dir": "runs/openchia", "gpal": {}},
    "display": {"status_bar": True},
}


def config_path() -> Path:
    return get_hermes_home() / "config.yaml"


def _read(path: Path) -> Dict[str, Any]:
    if not path.is_file():
        return {}
    with path.open("r", encoding="utf-8-sig") as handle:
        found = fast_safe_load(handle) or {}
    return found if isinstance(found, dict) else {}


def _merged(defaults: Dict[str, Any], found: Dict[str, Any]) -> Dict[str, Any]:
    merged = copy.deepcopy(defaults)
    for key, value in found.items():
        if isinstance(merged.get(key), dict) and isinstance(value, dict):
            merged[key] = _merged(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_cli_config(path: Path | None = None) -> Dict[str, Any]:
    """The file's settings over the defaults; the file's other sections are carried as they are."""

    if os.environ.get("HERMES_IGNORE_USER_CONFIG") == "1":
        return copy.deepcopy(DEFAULTS)
    return _merged(DEFAULTS, _read(path or config_path()))


def save_config_value(key_path: str, value: Any, path: Path | None = None) -> Dict[str, Any]:
    """Set the dotted ``key_path`` in the file to ``value``, keeping everything else in it; the merged settings."""

    path = path or config_path()
    found = _read(path)
    place = found
    *heads, last = key_path.split(".")
    for head in heads:
        if not isinstance(place.get(head), dict):
            place[head] = {}
        place = place[head]
    place[last] = value
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_yaml_write(path, found)
    return _merged(DEFAULTS, found)
