"""``openchia status``: what a run would be started with, which version of GPAL's root it would run, and the runs kept.

Read only: nothing here asks the model, runs a command, or reads a run's record
(``openchia doctor`` checks the model and the terminal; ``/record`` reads a run).
"""

from openchia_cli.colors import Colors, color
from openchia_cli.config import get_config_path, load_config
from openchia_cli import setup_gpal

# How many of the most recent runs are listed by name.
_RECENT_RUNS = 5
# (GPAL variable, label) in the order shown.
_SETTINGS_SHOWN = (
    ("GPAL_MODEL_NAME", "Model:"),
    ("GPAL_MODEL_PROVIDER", "Provider:"),
    ("GPAL_MODEL_URL", "Address:"),
    ("GPAL_MODEL_EFFORT", "Effort:"),
    ("GPAL_TERMINAL", "Terminal:"),
    ("GPAL_WORKING_DIRECTORY", "Working dir:"),
)


def _section(title: str) -> None:
    print()
    print(color(f"◆ {title}", Colors.CYAN, Colors.BOLD))


def _kv(label: str, value) -> None:
    print(f"  {label:<14}{value}")


def _render_settings(config: dict) -> None:
    _section("Run Settings")
    found = setup_gpal.run_environment(config)
    for variable, label in _SETTINGS_SHOWN:
        if variable in found:
            _kv(label, found[variable])
    if "GPAL_MODEL_PROVIDER" not in found and "GPAL_MODEL_URL" not in found:
        _, failure = setup_gpal.resolved_model()
        _kv("Model:", color(f"(not usable: {failure})" if failure else "(not set)", Colors.DIM))
    _kv("Config:", get_config_path())


def _render_root() -> None:
    """The root folder a new run starts from, as a version in its tree."""
    from gpal.run import ROOT_FOLDER
    from episode_runtime.version_tree import files_of, identity, read_tree

    _section("Root Episode")
    _kv("Folder:", ROOT_FOLDER)
    versions = read_tree(ROOT_FOLDER)
    current = identity(files_of(ROOT_FOLDER))
    held = next((version for version in versions if version["id"] == current), None)
    if held is not None:
        _kv("Version:", f"{held['number']} of {len(versions)} (by {held.get('by') or '?'})")
    elif versions:
        _kv("Version:", f"changed since version {versions[-1]['number']}; not saved as a version")
    else:
        _kv("Version:", color("(no version tree)", Colors.DIM))


def _render_runs(config: dict) -> None:
    _section("Run Records")
    records = setup_gpal.records_directory(config)
    _kv("Directory:", records)
    runs = setup_gpal.run_directories(records)
    if not runs:
        _kv("Runs:", 0)
        return
    finished = [run for run in runs if setup_gpal.ended(run)]
    _kv("Runs:", f"{len(runs)}, {len(finished)} with a result")
    from episode_runtime.folder_runner import RECORD
    from openchia_cli.timefmt import relative_time

    recent = sorted(runs, key=lambda run: (run / RECORD).stat().st_mtime, reverse=True)[:_RECENT_RUNS]
    for run in recent:
        written = relative_time((run / RECORD).stat().st_mtime)
        state = "result written" if run in finished else "no result yet"
        print(f"    {run.name:<32} {state:<16} {color(f'record written {written}', Colors.DIM)}")


def show_status(args):
    """Show what a run would be started with, the root's version and the runs kept."""
    print()
    print(color("◆ OpenChia Status", Colors.CYAN, Colors.BOLD))
    config = load_config()
    _render_settings(config)
    _render_root()
    _render_runs(config)
    print()
    print(color("  Run 'openchia doctor' to check the model answers and the terminal runs.", Colors.DIM))
    print()
