"""``openchia setup --quick``: run only the setup sections whose settings a run still lacks.

A run cannot start without a model and a working directory (``gpal/config.py``
refuses it); the terminal backend and the records directory have defaults. Names from setup.py are imported lazily so this module can be
imported by it.
"""

from openchia_cli import setup_gpal


def missing_sections(config: dict, env=None) -> list[str]:
    """The keys of the setup sections a run started now would still lack, in setup order."""
    found = setup_gpal.run_environment(config, env)
    missing = []
    if not (found.get("GPAL_MODEL_NAME") and (found.get("GPAL_MODEL_URL") or found.get("GPAL_MODEL_PROVIDER"))):
        missing.append("model")
    if not found.get("GPAL_WORKING_DIRECTORY"):
        missing.append("working_directory")
    return missing


def _run_quick_setup(config: dict):
    """Ask only for what is missing, then show what a run will be started with."""
    from openchia_cli.setup import SETUP_SECTIONS, _info, _print_setup_summary, print_header, print_success, save_config
    print_header("Quick Setup: missing settings only", gap=True)
    missing = missing_sections(config)
    if not missing:
        print_success("A run has everything it needs to start.")
        _info(None, "Run 'openchia setup' to change any setting, or 'openchia setup <section>' for one.")
    for key, _label, section in SETUP_SECTIONS:
        if key in missing:
            section(config)
    save_config(config)
    _print_setup_summary(config)
