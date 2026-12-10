"""The message a real run of the folder being designed is sent: the one the root's own code will send it.

It is built from what this design was given by ``run_message``, the very
function the check needs_come_back builds its message with, so a try runs the
folder on the message its parent will send and on nothing a model wrote. The
same message is built again on a go made again after a cut, so the runner finds
the run it had started.

A real run of a built Episode is also sent the pieces the root writes under
"given" when it runs it, such as a paper's id or a folder. The root writes in its
request for the design an example of them, real values under the names it would
use (``PASS_IN``), which this design keeps among what it was given; they go under
"given" beside what code adds, and what code adds wins on a name both hold, as
in the root's own message to a built Episode. So the real go of a new version, a
try and the scripted goes all send the same pieces, and the built Episode's
intake of the root's own pieces is tried for real. A design given none sends
what code adds alone.
"""

import copy

from gpal.episodic_workflow.episode_support.episode_folder_checks_needs import run_message
from gpal.episodic_workflow.episode_support.report_reading import PASS_IN


def message_of(given):
    """The message the root's code builds for a run of the folder, from what this design was given."""

    return run_message(
        given["settle"],
        given["needs"],
        given.get("situation") or [],
        list(given.get("measures") or []),
        list(given.get("subject") or []),
        list(given.get("conditions") or []),
    )


def request_of(given):
    """The message a real go, a try or the scripted goes of the folder are sent: ``message_of``, with the pieces of
    ``given[PASS_IN]`` under "given" beside what code adds; what code adds wins on a name both hold. Without PASS_IN,
    or with an empty one, the message the root's code builds, as it is."""

    message = message_of(dict(given))
    passed = given.get(PASS_IN)
    if isinstance(passed, dict) and passed:
        message["given"] = {**copy.deepcopy(passed), **message["given"]}
    return message


def msg_to_child(child, summary, request):
    return request_of(summary["given"])
