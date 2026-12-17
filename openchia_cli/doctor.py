"""``openchia doctor`` (and ``/doctor`` in the conversation): can a GPAL run start, and where does it keep its record.

Four checks, in order, each printing its own rows and returning a ``Finding``:
the settings a ``python -m gpal`` process is started with (``setup_gpal``), as
``gpal/config.py`` reads them; that the chosen model answers one short request
through the transport made from the provider choice; that the run's terminal
backend runs one command in the working directory, through the same terminal
tool and sandbox a run's command uses; and where run records are kept. Nothing
here starts, stops or reads a run.
"""

import asyncio
import os
import shutil
import subprocess
from pathlib import Path

from openchia_cli.colors import Colors, color
from openchia_cli.config import load_config
from openchia_cli.doctor_report import (
    Finding, _section, check_bool, check_fail, check_info, check_ok, check_warn, doctor_check, ensure_dir,
)
from openchia_cli import setup_gpal

# Seconds the model and the terminal are each given to answer the one request the doctor sends.
_ANSWER_SECONDS = 120
_ASKED = "Reply with the single word: ready"
_COMMAND = "pwd"


@doctor_check()
def _check_run_settings(should_fix: bool, f: Finding) -> None:
    """The settings a run's process would be started with, read as ``gpal/config.py`` reads them."""
    from gpal import config as gpal_config
    found = setup_gpal.run_environment(load_config())
    for name, read in (("Model", gpal_config.transport_from), ("Terminal", gpal_config.terminal_from),
                       ("Run settings", gpal_config.settings_from)):
        try:
            read(found)
        except gpal_config.ConfigError as exc:
            check_fail(name, f"({exc})")
            f.issues.append(f"{name}: {exc}. Set it with `openchia setup`.")
            if "GPAL_MODEL_PROVIDER" in found and read is gpal_config.transport_from:
                check_info("The chosen provider is named by GPAL_MODEL_PROVIDER, which gpal/config.py does not read yet.")
        else:
            check_ok(name)


@doctor_check()
def _model_to_ask():
    """``(transport, label, "")`` for the model a run asks, or ``(None, "", why not)``.

    The transport a run's process makes from its variables when ``gpal/config.py``
    accepts them (so a token command is used as the run uses it); otherwise the
    one the interface makes from the provider choice.
    """
    from gpal import config as gpal_config
    from llm_call_library.provider_transport import transport_for

    found = setup_gpal.run_environment(load_config())
    try:
        return gpal_config.transport_from(found), f"{found['GPAL_MODEL_NAME']} at {found['GPAL_MODEL_URL']}", ""
    except gpal_config.ConfigError:
        pass  # a provider the run's variables cannot name yet; the provider stack's transport is asked instead
    resolved, failure = setup_gpal.resolved_model()
    if resolved is None:
        return None, "", failure
    shown = resolved.shown()
    return transport_for(resolved), f"{shown['model']} at {shown['provider'] or shown['base_url']} ({shown['wire']})", ""


@doctor_check()
def _check_model_answers(should_fix: bool, f: Finding) -> None:
    """One short request to the run's model."""
    from gpal.config import MODEL_TYPE
    from llm_call_library.transport import ModelTransportRequest

    transport, label, failure = _model_to_ask()
    if transport is None:
        check_fail("Model", f"({failure})")
        f.issues.append(f"The chosen model cannot be reached: {failure}. Choose one with /model or `openchia setup model`.")
        return
    request = ModelTransportRequest(model_type=MODEL_TYPE, messages=({"role": "user", "content": _ASKED},),
                                    timeout=_ANSWER_SECONDS)
    try:
        reply = asyncio.run(asyncio.wait_for(transport(request), _ANSWER_SECONDS))
    except Exception as exc:  # a model that cannot be reached is the finding, whatever the transport raised
        check_fail(label, f"(did not answer: {exc})")
        f.issues.append(f"The model {label} did not answer: {exc}")
        return
    answered = " ".join(reply.text.split())
    check_bool(answered, (f"{label} answers", f"({answered[:60]})"), (f"{label} answered with no text", ""))
    if not answered:
        f.issues.append(f"The model {label} answered with no text.")


@doctor_check()
def _check_terminal_runs(should_fix: bool, f: Finding) -> None:
    """One command run in the working directory, in the run's terminal backend, then its sandbox torn down."""
    from gpal import config as gpal_config
    config = load_config()
    try:
        terminal = gpal_config.terminal_from(setup_gpal.run_environment(config))
    except gpal_config.ConfigError as exc:
        check_warn("Terminal backend not checked", f"({exc})")
        return
    from openchia_cli.config import get_hermes_home
    from function_library.commands.terminal_command import acting_in, command_record

    # The terminal tool's per-command home is bound to this thread only; the process home stays this one.
    os.environ.setdefault("HERMES_HOME", str(get_hermes_home()))
    state_dir = setup_gpal.records_directory(config) / ".doctor"
    try:
        with acting_in(state_dir, terminal) as task_id:
            from tools.terminal_tool import terminal_tool
            done = command_record(_COMMAND, terminal_tool(command=_COMMAND, task_id=task_id, timeout=_ANSWER_SECONDS))
    finally:
        shutil.rmtree(state_dir, ignore_errors=True)
    where = f"{terminal['backend']}, in {terminal['cwd']}"
    if done["exit_code"] == 0:
        check_ok(f"Terminal backend runs ({where})", f"({done['output'].strip()[:80]})")
    else:
        check_fail(f"Terminal backend ({where})", f"(exit {done['exit_code']})")
        for line in done["output"].strip().splitlines()[-5:]:
            check_info(line)
        f.issues.append(f"The {terminal['backend']} terminal backend did not run `{_COMMAND}`; see its output above.")


def _ignored_by_git(path: Path) -> bool | None:
    """Whether git ignores ``path`` in the repository; None when git cannot say."""
    try:
        done = subprocess.run(["git", "check-ignore", "-q", str(path)], cwd=setup_gpal.REPOSITORY,
                              capture_output=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    return {0: True, 1: False}.get(done.returncode)


@doctor_check()
def _check_records(should_fix: bool, f: Finding) -> None:
    """Where run records are kept: inside the repository, untracked; how many runs are there."""
    records = setup_gpal.records_directory(load_config())
    if not records.is_relative_to(setup_gpal.REPOSITORY):
        check_fail(f"Run records: {records}", "(outside the repository)")
        f.issues.append("Run records must be kept inside the repository; `openchia setup records` sets where.")
        return
    ensure_dir(f, should_fix, records, f"Run records: {records}", f"Created {records}", f"Run records: {records}")
    ignored = _ignored_by_git(records)
    if ignored is False:
        check_warn("Run records are not ignored by git", "(add the directory to .gitignore: records stay untracked)")
        f.manual_issues.append(f"Add {records.relative_to(setup_gpal.REPOSITORY)}/ to .gitignore.")
    runs = setup_gpal.run_directories(records)
    finished = sum(1 for run in runs if setup_gpal.ended(run))
    check_info(f"{len(runs)} run(s) kept there, {finished} with a result")


# Ordered (section title, check); the order is what the human sees.
DOCTOR_CHECKS = (
    ("Run Settings", _check_run_settings),
    ("Model", _check_model_answers),
    ("Terminal Backend", _check_terminal_runs),
    ("Run Records", _check_records),
)


def _print_summary(should_fix: bool, total: Finding) -> None:
    print()
    remaining = total.issues + total.manual_issues
    numbered = "".join(f"  {i}. {issue}\n" for i, issue in enumerate(remaining, 1))
    if should_fix and total.fixed > 0:
        print(color(f"  Fixed {total.fixed} issue(s).", Colors.GREEN, Colors.BOLD))
    if remaining:
        print(color("─" * 60, Colors.YELLOW))
        print(color(f"  Found {len(remaining)} issue(s) to address:", Colors.YELLOW, Colors.BOLD))
        print()
        print(numbered)
    else:
        print(color("─" * 60, Colors.GREEN))
        print(color("  A run can start.", Colors.GREEN, Colors.BOLD))
    print()


def run_doctor(args):
    """Run the checks; the exit status is 1 when any issue remains."""
    should_fix = getattr(args, "fix", False)
    print()
    print(color("◆ OpenChia Doctor", Colors.CYAN, Colors.BOLD))
    total = Finding()
    for title, check in DOCTOR_CHECKS:
        _section(title)
        total.merge(check(should_fix))
    _print_summary(should_fix, total)
    return int(bool(total.issues or total.manual_issues))
