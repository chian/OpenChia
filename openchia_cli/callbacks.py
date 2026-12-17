"""The interface's prompts that answer for a run or store what the human types: approvals and secrets.

``answer_run_approvals`` is what the interface calls, off the screen's own
thread, while it follows a run: each request the run waits on is shown in the
shell's approval modal (``cli._approval_callback``) and settled with the human's
answer, which goes back to the command as its result.

``prompt_for_secret`` is the shell's ``_secret_capture_callback`` backend: a key
the human enters (a provider's API key while choosing a model with ``/model`` or
``/setup``) is stored in the ``.env`` file and never shown to a model.
"""

import queue
import time as _time
from pathlib import Path
from typing import Callable

from openchia_cli.banner import cprint, _DIM, _RST
from openchia_cli.config import save_env_value_secure
from openchia_cli.secret_prompt import masked_secret_prompt
from hermes_constants import display_hermes_home


def answer_run_approvals(cli, folder: Path, *, smart: Callable[[str, str], str] | None = None) -> int:
    """Settle the approval requests of the run whose approval folder is ``folder`` through the shell's modal;
    returns how many were settled. ``smart`` is the smart-mode reader, None in manual mode."""
    from tools.approval_prompt import answer_pending
    return answer_pending(folder, getattr(cli, "_approval_callback", None), smart=smart)


def _invalidate(cli) -> None:
    if hasattr(cli, "_paint_now"):
        cli._paint_now()
    elif getattr(cli, "_app", None):
        cli._app.invalidate()


def _clear_secret_input(cli) -> None:
    """Drop stale draft input so Enter never stores it as the secret."""
    if hasattr(cli, "_clear_secret_input_buffer"):
        cli._clear_secret_input_buffer()
    elif getattr(cli, "_app", None):
        cli._app.current_buffer.reset()


def _skipped(var_name: str, reason: str, message: str) -> dict:
    return {
        "success": True, "reason": reason, "stored_as": var_name,
        "validated": False, "skipped": True, "message": message}


def _secret_result(var_name: str, value: str) -> dict:
    """Store ``value`` (or report a skip when empty) and build the callback result dict."""
    if not value:
        cprint(f"\n{_DIM}  ⏭ Secret entry skipped{_RST}")
        return _skipped(var_name, "cancelled", "Secret setup was skipped.")
    try:
        stored = save_env_value_secure(var_name, value)
    except ValueError as exc:  # a locked or denylisted key: say why here
        cprint(f"\n  ✗ {exc}")
        raise
    cprint(f"\n{_DIM}  ✓ Stored secret in {display_hermes_home()}/.env as {var_name}{_RST}")
    return {
        **stored,
        "skipped": False,
        "message": "Secret stored securely. The secret value was not exposed to the model."}


def prompt_for_secret(cli, var_name: str, prompt: str, metadata=None) -> dict:
    """Ask the human for a secret in the shell's secret modal, or on the terminal without one.

    Returns a dict with keys: success, stored_as, validated, skipped, message.
    """
    if not getattr(cli, "_app", None):
        try:
            value = masked_secret_prompt(f"{prompt} (hidden, ESC or empty Enter to skip): ")
        except (EOFError, KeyboardInterrupt):
            value = ""
        return _secret_result(var_name, value)

    response_queue = queue.Queue()
    cli._secret_state = {
        "var_name": var_name,
        "prompt": prompt,
        "metadata": metadata or {},
        "response_queue": response_queue}
    cli._secret_deadline = _time.monotonic() + 120
    if hasattr(cli, "_ring_bell"):
        cli._ring_bell(prompt=True, context=f"secret needed ({var_name})")
    _clear_secret_input(cli)
    _invalidate(cli)

    while True:
        try:
            value = response_queue.get(timeout=1)
        except queue.Empty:
            if cli._secret_deadline - _time.monotonic() <= 0:
                break
            _invalidate(cli)
            continue
        cli._secret_state = None
        cli._secret_deadline = 0
        _invalidate(cli)
        return _secret_result(var_name, value)

    cli._secret_state = None
    cli._secret_deadline = 0
    _clear_secret_input(cli)
    _invalidate(cli)
    cprint(f"\n{_DIM}  ⏱ Timeout — secret capture cancelled{_RST}")
    return _skipped(var_name, "timeout", "Secret setup timed out and was skipped.")
