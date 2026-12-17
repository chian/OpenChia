"""The end of setup: what a run will be started with, and what to do next.

setup.py names are resolved through the module object; setup.py re-exports
``_print_setup_summary``.
"""

from openchia_cli import setup_gpal

# (GPAL variable, what it is) in the order they are shown.
_SETTINGS_SHOWN = (
    ("GPAL_MODEL_NAME", "Model"),
    ("GPAL_MODEL_PROVIDER", "Model provider"),
    ("GPAL_MODEL_URL", "Model address"),
    ("GPAL_MODEL_EFFORT", "Effort"),
    ("GPAL_MODEL_TOKEN_COMMAND", "Token command"),
    ("GPAL_TERMINAL", "Terminal"),
    ("GPAL_WORKING_DIRECTORY", "Working directory"),
)
_REQUIRED = ("GPAL_MODEL_NAME", "GPAL_WORKING_DIRECTORY")
_NEXT_ROWS = (
    ("openchia doctor", "  Check the model answers and the terminal backend runs"),
    ("openchia", "         Open the conversation: plain words start a run, /open a folder"),
    ("openchia setup <section>", "  Change one section: model, terminal, working_directory, records"),
)


def _print_setup_summary(config: dict):
    """Show each run setting (and where it comes from), the records directory, and the next steps."""
    from openchia_cli.setup import Colors, color, print_header, print_warning
    found = setup_gpal.run_environment(config)
    saved = setup_gpal.saved_environment(config)
    print_header("A run will be started with")
    for variable, label in _SETTINGS_SHOWN:
        value = found.get(variable)
        if value is None:
            shown = color("(not set)" if variable in _REQUIRED else "(none)", Colors.DIM)
        else:
            shown = value + ("" if saved.get(variable) == value else color("  (from the environment)", Colors.DIM))
        print(f"   {color((label + ':').ljust(20), Colors.YELLOW)}{shown}")
    print(f"   {color('Run records:'.ljust(20), Colors.YELLOW)}{setup_gpal.records_directory(config)}")
    missing = [variable for variable in _REQUIRED if not found.get(variable)]
    if not (found.get("GPAL_MODEL_URL") or found.get("GPAL_MODEL_PROVIDER")):
        missing.append("GPAL_MODEL_URL")
    if missing:
        print()
        print_warning(f"A run cannot start yet: {', '.join(missing)} is not set.")
    print()
    print(color(f"   Settings: {_setup.get_config_path()}", Colors.DIM))
    print(color(f"   Secrets:  {_setup.get_env_path()}", Colors.DIM))
    print()
    for command, description in _NEXT_ROWS:
        print(f"   {color(command, Colors.GREEN)}{description}")
    print()


import openchia_cli.setup as _setup  # noqa: E402  (bottom: openchia_cli.setup imports this module)
