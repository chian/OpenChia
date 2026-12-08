"""The message a real run of the folder being designed is sent: the one the root's own code will send it.

It is built from what this design was given by ``run_message``, the very
function the check needs_come_back builds its message with, so a try runs the
folder on the message its parent will send and on nothing a model wrote. The
same message is built again on a go made again after a cut, so the runner finds
the run it had started.
"""

from gpal.episodic_workflow.episode_support.episode_folder_checks_needs import run_message


def message_of(given):
    """The message a run of the folder is sent, from what this design was given."""

    return run_message(
        given["settle"],
        given["needs"],
        given.get("situation") or [],
        list(given.get("measures") or []),
        list(given.get("subject") or []),
        list(given.get("conditions") or []),
    )


def msg_to_child(child, summary, request):
    return message_of(summary["given"])
