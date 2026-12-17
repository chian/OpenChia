"""The interface's ``/approvals [manual|smart|off]``: show or set ``approvals.mode``.

The mode is the human's setting in the config, not part of a conversation. A run
reads the interface's settings from its approval folder at every check, so after
a change the setting is published again to every run the interface follows
(``followed``, their approval folders) and their next command is checked under it.
"""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from dataclasses import dataclass
from io import StringIO
from pathlib import Path
from typing import Iterable, Optional

VALID_APPROVAL_MODES = ("manual", "smart", "off")


@dataclass(frozen=True)
class ApprovalModeResult:
    ok: bool
    mode: str
    changed: bool
    message: str


def _effective_mode() -> str:
    """The mode the interface's config gives the runs it follows."""
    from tools.approval_context import _get_approval_mode
    return _get_approval_mode()


def run_approval_mode_command(requested_mode: Optional[str], followed: Iterable[Path] = ()) -> ApprovalModeResult:
    """Show or persist ``approvals.mode`` through the config's own writer, then publish it to ``followed``."""
    current = _effective_mode()
    requested = (requested_mode or "").strip().lower()

    if not requested:
        return ApprovalModeResult(True, current, False, f"Approval mode: {current}.")
    if requested not in VALID_APPROVAL_MODES:
        return ApprovalModeResult(False, current, False, "Usage: /approvals [manual|smart|off]")

    # set_config_value reports a managed setting through stderr + SystemExit, and its guard raises
    # RuntimeError on an unparseable config.yaml; both become the command's message.
    from openchia_cli.config import set_config_value
    output = StringIO()
    try:
        with redirect_stdout(output), redirect_stderr(output):
            set_config_value("approvals.mode", requested)
    except SystemExit:
        detail = output.getvalue().strip() or "Approval mode is managed and cannot be changed."
        return ApprovalModeResult(False, current, False, detail)
    except Exception as exc:
        return ApprovalModeResult(False, current, False, f"Failed to save approval mode: {exc}")

    effective = _effective_mode()
    if effective != requested:
        return ApprovalModeResult(
            False, effective, False,
            f"Approval mode remains {effective}; the requested value did not become effective.",
        )
    from tools.approval import publish_interface_settings
    folders = list(followed)
    for folder in folders:
        publish_interface_settings(folder)
    reach = f" Runs followed now: {len(folders)}." if folders else ""
    return ApprovalModeResult(True, effective, effective != current, f"Approval mode: {effective}.{reach}")
