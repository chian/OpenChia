"""GPAL: one fixed root Episode that stays for a whole benchmark task and builds its own child Episodes as it works.

Every Episode is a folder (``gpal/episodic_workflow/root`` and the folders
written while the run works), run by ``episode_runtime.folder_runner``. What
the run reaches outside itself is supplied to it: a transport to the model,
and the run's terminal (which backend runs commands, and the run's one working
folder), set once when the run starts and used by every single command and
every file tool. This package names
neither a model provider nor a host. A run starts at ``run_task``, or from the
command line as ``python -m episode_runtime --episodes gpal/episodic_workflow/root``, which continues an interrupted run when
started again on the same directory.
"""

__all__ = ["run_task"]


def __getattr__(name: str):
    # run_task is loaded when first asked for, not when the package is imported: the launch command has to
    # point the wrapped tools' process-wide files inside the run's folder before any of that code is imported.
    if name == "run_task":
        from .run import run_task

        return run_task
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
