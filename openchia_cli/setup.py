"""``openchia setup`` (and ``/setup`` in the conversation): what a GPAL run is started with.

Four sections, each runnable alone: the model (through the borrowed provider
picker), the terminal backend (``GPAL_TERMINAL``), the working directory
(``GPAL_WORKING_DIRECTORY``) and where run records are kept. Each writes
``config.yaml`` (``model:`` and the ``gpal:`` section, ``setup_gpal.py``);
secrets a backend needs go to ``.env``. Nothing here starts, stops or changes
an Episode: a run started afterwards is started with these settings.

The prompt primitives and the Escape/Left navigation the curses menus share
live here too; the provider picker uses them. Section bodies live in the
``setup_*`` siblings and resolve these names through this module.
"""

import copy
import json
import logging
import re
import sys
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path
from typing import Callable

from openchia_cli.curses_ui import MenuNavigationEvent, MenuNavigationStart
from openchia_cli.config import get_config_path, load_config, save_config, ensure_hermes_home
# Read by the setup_* siblings through this module (``_setup.<name>``).
from openchia_cli.config import get_env_path, get_env_value, save_env_value, remove_env_value  # noqa: F401
from openchia_cli.colors import Colors, color
from openchia_cli.cli_output import print_error, print_info, print_success, print_warning
from openchia_cli.secret_prompt import masked_secret_prompt
from openchia_cli import setup_gpal

logger = logging.getLogger(__name__)

_BRACKETED_PASTE_PATTERN = re.compile(r"\x1b\[\s*200~|\x1b\[\s*201~")


def print_header(title: str, *, gap: bool = False):
    """Print a section header (``gap`` adds an extra blank line before it)."""
    if gap:
        print()
    print()
    print(color(f"◆ {title}", Colors.CYAN, Colors.BOLD))


def _info(*lines: str | None) -> None:
    """print_info each line in order; ``None`` emits a bare blank ``print()``."""
    for line in lines:
        print() if line is None else print_info(line)


def _sub_dict(parent: dict, key: str) -> dict:
    """``parent[key]`` as a dict, replacing a missing or non-dict value with ``{}``."""
    child = parent.get(key)
    if not isinstance(child, dict):
        child = parent[key] = {}
    return child


def _current_reasoning_effort(config: dict) -> str:
    """The effort the provider picker saved (``agent.reasoning_effort``); the run's model is asked with it."""
    agent_cfg = config.get("agent")
    if not isinstance(agent_cfg, dict):
        return ""
    effort = agent_cfg.get("reasoning_effort")
    if isinstance(effort, dict):  # {enabled, effort} form: the tier name, never str(dict)
        from hermes_constants import parse_reasoning_effort
        parsed = parse_reasoning_effort(effort) or {}
        effort = "none" if parsed.get("enabled") is False else parsed.get("effort")
    return str(effort or "").strip().lower()


def _set_reasoning_effort(config: dict, effort: str) -> None:
    _sub_dict(config, "agent")["reasoning_effort"] = effort


def is_interactive_stdin() -> bool:
    """Return True when stdin looks like a usable interactive TTY."""
    return bool(sys.stdin.isatty())


def is_noninteractive() -> bool:
    """True when no human can answer a prompt (stdin is not a terminal); callers fall back to their default."""
    return not is_interactive_stdin()


def print_noninteractive_setup_guidance(reason: str | None = None) -> None:
    """Say how to give a run its settings without the interactive prompts."""
    print()
    print(color("OpenChia setup: non-interactive", Colors.CYAN, Colors.BOLD))
    print()
    if reason:
        print_info(reason)
    _info("A run reads its settings from these variables (gpal/config.py); set them in the environment,",
          "or save them in config.yaml with `openchia config set`:", None,
          "  GPAL_MODEL_URL, GPAL_MODEL_NAME     model.base_url, model.default",
          "  GPAL_MODEL_EFFORT                   gpal.model_effort",
          "  GPAL_MODEL_TOKEN_COMMAND            gpal.model_token_command (a JSON list)",
          "  GPAL_WORKING_DIRECTORY              gpal.working_directory",
          "  GPAL_TERMINAL                       gpal.terminal (a JSON object, e.g. {\"backend\": \"docker\"})",
          None, "Run `openchia doctor` afterwards to check the model answers and the terminal runs.", None)


def _sanitize_pasted_input(value: str) -> str:
    """Strip terminal bracketed-paste control markers from pasted text."""
    return _BRACKETED_PASTE_PATTERN.sub("", value) if isinstance(value, str) and value else value


def prompt(question: str, default: str = None, password: bool = False) -> str:
    """Prompt for input with optional default."""
    display = color(f"{question} [{default}]: " if default else f"{question}: ", Colors.YELLOW)
    try:
        if password:
            value = masked_secret_prompt(display)
        else:
            from openchia_cli.cli_output import line_input
            value = line_input(display)
        return _sanitize_pasted_input(value).strip() or default or ""
    except (KeyboardInterrupt, EOFError):
        print()
        sys.exit(1)


# ── Setup navigation (Escape cancels, Left arrow goes back): a ContextVar state machine shared
# with the curses menus. ──


class _SetupControlFlow(BaseException):
    """Bypass provider error handlers that intentionally catch ``Exception`` so navigation reaches
    the outer state machine unchanged and it can replay the prior prompt."""


class _SetupCancelled(_SetupControlFlow):
    """Internal control flow for cancelling setup."""


class _SetupGoBack(_SetupControlFlow):
    """Internal control flow for returning to an earlier setup choice."""

    def __init__(self, prompt_index: int):
        super().__init__(prompt_index)
        self.prompt_index = prompt_index


class _SetupNavigationState:
    """Per-invocation navigation state for the synchronous setup prompts."""

    def __init__(self, *, section_index: int = -1, prompt_index: int = 0):
        self.reset(section_index)
        self.prompt_index = prompt_index

    def reset(self, section_index: int = -1, replay: list | None = None) -> None:
        """Rewind per-section counters (entering a section, or leaving setup)."""
        self.section_index = section_index
        self.prompt_index = 0
        self.active_prompt_index = -1
        self.resolved_choices: list[object] = []
        self.replay_choices: list[object] = copy.deepcopy(replay or [])


_SETUP_NAVIGATION: ContextVar[_SetupNavigationState | None] = ContextVar("openchia_setup_navigation", default=None)


def _handle_setup_menu_navigation(event: MenuNavigationEvent, value: object = None) -> MenuNavigationStart | None:
    """Translate shared curses menu events into setup control flow."""
    state = _SETUP_NAVIGATION.get()
    if state is None:
        return None
    if event is MenuNavigationEvent.BEGIN:
        if state.section_index < 0:
            state.active_prompt_index = -1
            return MenuNavigationStart()
        idx = state.active_prompt_index = state.prompt_index
        state.prompt_index += 1
        allow_back = state.section_index > 0 or idx > 0
        if idx < len(state.replay_choices):
            return MenuNavigationStart(allow_back=allow_back, replay_value=copy.deepcopy(state.replay_choices[idx]))
        return MenuNavigationStart(allow_back=allow_back)
    if event is MenuNavigationEvent.RESOLVE:
        prompt_index = state.active_prompt_index
        if prompt_index >= 0:  # replace this answer and drop every later one
            state.resolved_choices[prompt_index:] = [copy.deepcopy(value)]
        return None
    if event is MenuNavigationEvent.CANCEL:
        raise _SetupCancelled()
    if event is MenuNavigationEvent.BACK:
        raise _SetupGoBack(state.active_prompt_index)
    return None


@contextmanager
def _setup_navigation_scope():
    """Install and reliably restore the setup menu navigation context."""
    from openchia_cli.curses_ui import reset_menu_navigation_handler, set_menu_navigation_handler
    token = _SETUP_NAVIGATION.set(_SetupNavigationState())
    menu_token = set_menu_navigation_handler(_handle_setup_menu_navigation)
    try:
        yield
    finally:
        reset_menu_navigation_handler(menu_token)
        _SETUP_NAVIGATION.reset(token)


def _run_setup_steps(steps: list[tuple[str, Callable[[], None]]]) -> None:
    """Run setup sections with left-arrow navigation: at a section's first choice it returns to
    the previous section; from a later choice it replays earlier selections invisibly and reopens
    only the preceding prompt."""
    state = _SETUP_NAVIGATION.get()
    section_index = 0
    answers_by_section: dict[int, list[object]] = {}
    replay_by_section: dict[int, list[object]] = {}

    def _record_answers() -> None:
        if state is not None:
            answers_by_section[section_index] = copy.deepcopy(state.resolved_choices)

    try:
        while section_index < len(steps):
            label, action = steps[section_index]
            if state is not None:
                state.reset(section_index, replay_by_section.pop(section_index, []))
            try:
                action()
            except _SetupGoBack as navigation:
                _record_answers()
                if navigation.prompt_index > 0:
                    previous_index = section_index
                    target_prompt = navigation.prompt_index - 1
                else:
                    previous_index = max(0, section_index - 1)
                    target_prompt = max(0, len(answers_by_section.get(previous_index, [])) - 1)
                replay_by_section[previous_index] = copy.deepcopy(
                    answers_by_section.get(previous_index, [])[:target_prompt])
                print()
                if previous_index == section_index:
                    print_info(f"Returning to the previous choice in {label}...")
                else:
                    print_info(f"Returning to {steps[previous_index][0]}...")
                section_index = previous_index
                continue
            _record_answers()
            section_index += 1
    finally:
        if state is not None:
            state.reset()


def run_setup_action_with_navigation(
    label: str, action: Callable[[], None], *, cancelled_message: str = "Setup cancelled."
) -> None:
    """Run one menu flow with Escape and nested Left navigation, for ``/model`` outside setup."""
    with _setup_navigation_scope():
        try:
            _run_setup_steps([(label, action)])
        except _SetupCancelled:
            _info(None, cancelled_message)


# ── Prompt primitives ──


def _curses_prompt_choice(question: str, choices: list, default: int = 0, description: str | None = None) -> int:
    """Single-select menu using curses. Delegates to curses_radiolist."""
    from openchia_cli.curses_ui import curses_radiolist
    return curses_radiolist(question, choices, selected=default, cancel_returns=-1, description=description)


def prompt_choice(question: str, choices: list, default: int = 0, description: str | None = None) -> int:
    """Prompt for a choice from a list with arrow key navigation. Escape cancels setup; outside
    setup it keeps the default. Ctrl+C exits."""
    idx = _curses_prompt_choice(question, choices, default, description=description)
    if idx < 0:
        return default
    if idx == default:
        _info("  Skipped (keeping current)", None)
        return default
    print()
    return idx


def prompt_yes_no(question: str, default: bool = True) -> bool:
    """Prompt for yes/no. Ctrl+C exits; empty input or a closed stdin returns ``default``."""
    if is_noninteractive():
        return default
    # Inside setup, binary choices go through the curses menu so Escape and Left work there too.
    if _SETUP_NAVIGATION.get() is not None:
        return _curses_prompt_choice(question, ["Yes", "No"], 0 if default else 1) == 0
    default_str = "Y/n" if default else "y/N"
    while True:
        try:
            value = input(color(f"{question} [{default_str}]: ", Colors.YELLOW)).strip().lower()
        except KeyboardInterrupt:
            print()
            sys.exit(1)
        except EOFError:
            print()
            return default
        answer = {"": default, "y": True, "yes": True, "n": False, "no": False}.get(value)
        if answer is not None:
            return answer
        print_error("Please enter 'y' or 'n'")


def prompt_checklist(title: str, items: list, pre_selected: list = None) -> list:
    """Multi-select checklist; returns the sorted indices of selected items. ``pre_selected``
    start checked; Space toggles, Enter confirms, cancel keeps the pre-selection."""
    from openchia_cli.curses_ui import curses_checklist
    pre = set(pre_selected or [])
    return sorted(curses_checklist(title, items, pre, cancel_returns=pre))


def _print_banner(*lines: str) -> None:
    """Print the boxed banner: top border, the given body lines, bottom border."""
    print()
    print(color("┌─────────────────────────────────────────────────────────┐", Colors.MAGENTA))
    for line in lines:
        print(color(line, Colors.MAGENTA))
    print(color("└─────────────────────────────────────────────────────────┘", Colors.MAGENTA))


# =============================================================================
# Section: the model
# =============================================================================


def setup_model_provider(config: dict):
    """Choose the run's model through the borrowed provider picker, then an optional token command.

    The picker saves ``model:`` (and the effort, through ``_set_reasoning_effort``) by its own
    load/save cycle, so ``config`` is re-read from disk afterwards.
    """
    print_header("Model")
    _info("Every Episode of a run asks this model, through one transport. The model is",
          "swappable: changing it changes no Episode.", None)
    from openchia_cli.main_provider_setup import select_provider_and_model
    try:
        select_provider_and_model()
    except (SystemExit, KeyboardInterrupt):
        _info(None, "Model choice skipped.")
    config.clear()
    config.update(load_config())

    resolved, failure = setup_gpal.resolved_model()
    if resolved is None:
        print_warning(f"The chosen model cannot be reached with what is configured: {failure}")
        return
    shown = resolved.shown()
    _info(f"Runs will ask {shown['model']} at {shown['provider'] or shown['base_url']} ({shown['wire']}).")
    if "GPAL_MODEL_URL" not in setup_gpal.model_environment(resolved):
        return  # a provider with its own credential: the run's process resolves it, no token command applies
    settings = setup_gpal.writable_section(config)
    current = settings.get("model_token_command") or []
    _info(None, "This endpoint is asked with no credential of its own. A token command prints a bearer token;",
          "it is run afresh before each model request. Leave it empty when the endpoint needs none",
          "(or sits behind a gateway that holds the credentials).")
    answer = prompt("Token command, as a JSON list", json.dumps(current) if current else "")
    if not answer:
        settings.pop("model_token_command", None)
    else:
        try:
            command = json.loads(answer)
        except ValueError:
            command = None
        if isinstance(command, list) and command and all(isinstance(part, str) and part for part in command):
            settings["model_token_command"] = command
        else:
            print_warning("Not a non-empty JSON list of non-empty strings; the token command is left as it was.")
    save_config(config)


# =============================================================================
# Section: the working directory and the records
# =============================================================================


def setup_working_directory(config: dict):
    """Set ``GPAL_WORKING_DIRECTORY``: where every command and file tool of a run acts."""
    print_header("Working Directory")
    settings = setup_gpal.writable_section(config)
    backend = str((settings.get("terminal") or {}).get("backend") or "local")
    _info("Where every single command and every file tool of a run act.",
          "With the local backend it is a directory on this machine; with another, the directory there",
          "(such as a path inside the container).", None)
    current = str(settings.get("working_directory") or "")
    chosen = prompt("Working directory", current or str(Path.cwd()))
    if backend == "local":
        path = Path(chosen).expanduser().resolve()
        if not path.is_dir():
            if not prompt_yes_no(f"{path} does not exist. Create it?", True):
                print_warning("Working directory left as it was.")
                return
            path.mkdir(parents=True)
        chosen = str(path)
    settings["working_directory"] = chosen
    save_config(config)
    print_success(f"Working directory: {chosen}")


def setup_records(config: dict):
    """Set where the interface puts each new run's directory; it must be inside the repository."""
    print_header("Run Records")
    settings = setup_gpal.writable_section(config)
    _info("Each run keeps its record, log, working files and result in a directory of its own,",
          f"inside the repository ({setup_gpal.REPOSITORY}), untracked.", None)
    current = str(settings.get("records_directory") or setup_gpal.DEFAULT_RECORDS)
    chosen = prompt("Directory for run records (relative to the repository)", current)
    path = Path(chosen).expanduser()
    resolved = (path if path.is_absolute() else setup_gpal.REPOSITORY / path).resolve()
    if not resolved.is_relative_to(setup_gpal.REPOSITORY):
        print_warning(f"{resolved} is outside the repository; run records are kept inside it. Left as it was.")
        return
    settings["records_directory"] = chosen
    save_config(config)
    print_success(f"Run records: {resolved}")


# Extracted sections, re-exported so callers resolve them through openchia_cli.setup. They import
# this module lazily inside bodies, so this is cycle-free.

from openchia_cli.setup_terminal import setup_terminal_backend  # noqa: E402
from openchia_cli.setup_summary import _print_setup_summary  # noqa: E402
from openchia_cli.setup_quick import _run_quick_setup  # noqa: E402


# (key, label, section) in the order a full setup runs them: the backend before the working
# directory, whose meaning depends on it.
SETUP_SECTIONS = [
    ("model", "Model", setup_model_provider),
    ("terminal", "Terminal Backend", setup_terminal_backend),
    ("working_directory", "Working Directory", setup_working_directory),
    ("records", "Run Records", setup_records),
]


def run_setup_wizard(args):
    """Run setup with navigation control scoped to this invocation."""
    with _setup_navigation_scope():
        try:
            return _run_setup_wizard_impl(args)
        except _SetupCancelled:
            _info(None, "Setup cancelled. Remaining sections were not changed.")
            return None


def _run_setup_section(config: dict, section: str) -> None:
    """``openchia setup <section>``: run one SETUP_SECTIONS entry."""
    entry = next(((label, func) for key, label, func in SETUP_SECTIONS if key == section), None)
    if entry is None:
        print_error(f"Unknown setup section: {section}")
        print_info(f"Available sections: {', '.join(k for k, _, _ in SETUP_SECTIONS)}")
        return
    label, func = entry
    _print_banner(f"│     OpenChia Setup: {label:<36s}│")
    _run_setup_steps([(label, lambda: func(config))])
    save_config(config)
    print()
    print_success(f"{label} saved.")


def _run_setup_wizard_impl(args):
    """Full setup, ``--quick`` (only what is missing), or one ``openchia setup <section>``."""
    from openchia_cli.config import is_managed, managed_error
    if is_managed():
        managed_error("run setup")
        return
    ensure_hermes_home()
    config_path = get_config_path()
    from openchia_cli.config_backups import backup_config
    backup_path = backup_config(config_path, "pre-setup")
    config = load_config()

    if getattr(args, "non_interactive", False) or not is_interactive_stdin():
        print_noninteractive_setup_guidance("Running without a terminal to answer prompts.")
        return
    section = getattr(args, "section", None)
    if section:
        _run_setup_section(config, section)
        return
    _print_banner("│                    OpenChia Setup                       │",
                  "├─────────────────────────────────────────────────────────┤",
                  "│  What every GPAL run is started with: the model, the    │",
                  "│  terminal backend, the working directory, the records.  │")
    if getattr(args, "quick", False):
        _run_setup_steps([("Quick Setup", lambda: _run_quick_setup(config))])
        return
    _run_setup_steps([(label, (lambda func=func: func(config))) for _key, label, func in SETUP_SECTIONS])
    save_config(config)
    if backup_path and backup_path.exists():
        _info(f"Previous config backed up to: {backup_path}")
    _print_setup_summary(config)
