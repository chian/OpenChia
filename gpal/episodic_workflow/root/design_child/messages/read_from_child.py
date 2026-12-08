"""What the designing Episode takes from a real run of the folder it designs (a try): the tests' reading of that run.

It keeps what ``tests_of_real_run`` read of the run, with how many goes it
made, the seconds they took and how it ended, and never the goes themselves:
what the run did is in its own record, and the model is shown the reading by
file.

The reading is worked out here because what this returns is what the record
keeps of the try. A finished go is never made again, so a continued run takes
the go's outcome, this reading inside it, from the record. A go cut off after
its child's run ended is made again with that run taken as the record holds it
(its goes and its report), and this reads it again from those alone, with no
model, no clock and no command, from the folder this design has not changed
since the try began: the same reading, without the run being made again.

How the run ended is read from its goes: one its own stop rule ended has
``"stop": true`` on its last go, and one given a time that ran out has not.
"""

from pathlib import Path

from gpal.episodic_workflow.episode_support.folder_tests import tests_of_real_run

from .msg_to_child import message_of


def ended_by(goes):
    """How a run that reported ended: "yield_stop" when its own stop rule ended it, "time_given" otherwise."""

    return "yield_stop" if goes and goes[-1].get("stop") is True else "time_given"


def read_from_child(child, report, summary, goes):
    given = summary["given"]
    ended = ended_by(goes)
    folder = (Path(given["directory"]) / given["name"]).resolve()
    reading = tests_of_real_run(str(folder), message_of(given), goes, report, ended)
    seconds = sum(go.get("seconds") or 0.0 for go in goes)
    return {**reading, "goes": len(goes), "seconds": seconds, "ended_by": ended}
