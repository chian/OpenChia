"""The words the interface says when an Episode turn cannot start, or its run's process ends before the Episode's
stop rule ended it. Each says what happened and what the human can do next; none of them ends an Episode."""

from __future__ import annotations

_TEXT = {
    "no_live_messages": (
        "This checkout cannot yet hand a message to a live run: episode_runtime.folder_runner has no "
        "message_to_run. The Episode goes on as it was asked; your words were not sent."
    ),
    "no_design_entry": (
        "This checkout cannot yet start the designing Episode on an open folder: gpal.run has no run_design. "
        "/run <task-file> starts GPAL's root on a task, and /save keeps your own edits as versions."
    ),
    "no_test_entry": (
        "This checkout cannot yet run the folder tests and graders from the interface: gpal.run has no "
        "test_version. The folder's load check is shown instead; nothing was attached to the version."
    ),
    "cannot_continue": "The run cannot be continued:",
    "process_ended": "The run's process ended before its Episode's stop rule ended it:",
    "root_changed": (
        "This folder is GPAL's root. A run begun with the root as it was cannot be continued once the root "
        "changes; the next run of a task goes in a new run directory."
    ),
}


def turn_failure_text(kind: str, detail: str = "") -> str:
    """The words for ``kind``, followed by ``detail`` when there is one."""

    text = _TEXT[kind]
    return f"{text} {detail}".rstrip() if detail else text
