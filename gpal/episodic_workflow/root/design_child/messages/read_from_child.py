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
model, no clock and no command, from the same files: the same reading, without
the run being made again.

The files read are those of the version the try ran. The folder itself is left
at the best-judged version at the end of every go, so the try puts the files of
the version it runs in a place of their own inside the folder's store
(``versions.UNDER_TRY``), and the reading is made there. That version is named
by the identity of those files and kept with the reading, and what the run
showed is added to that version's evidence in the store, the same evidence the
summary adds from this reading (adding it again adds nothing). The run may make
that version the best, so the folder is then left at the best again.

How the run ended is read from its goes: one its own stop rule ended has
``"stop": true`` on its last go, and one given a time that ran out has not.

The same way serves the real go code makes of each new version (real_go_due):
the version a change saved in this very go is not yet in the tree this go was
handed, so it is found in the store. Beside the reading, the run is kept as its
designer is shown it (``real_go_shown``: the one go as it happened, or a line a
go of a longer run), what it came to in a few words, and the go of this design
that made it; they go with the reading into the version's evidence, so a
revision of the folder finds them there.
"""

from pathlib import Path

from gpal.episodic_workflow.episode_support.folder_tests import tests_of_real_run
from gpal.episodic_workflow.episode_support.version_tree import attach, check_out, files_of, identity, read_tree, store_of

from ..real_go_shown import go_words, shown_of
from ..versions import UNDER_TRY, VERSION, VERSIONS, best_version, grown, reading_evidence, source_of
from .internal_summary import THIS_GO
from .msg_to_child import request_of


def ended_by(goes):
    """How a run that reported ended: "yield_stop" when its own stop rule ended it, "time_given" otherwise."""

    return "yield_stop" if goes and goes[-1].get("stop") is True else "time_given"


def under_try(folder):
    """Where the files of the version a try runs are put: inside the folder's store, under the folder's name."""

    return store_of(folder) / UNDER_TRY / Path(folder).name


def _seconds_place(folder):
    return store_of(folder) / UNDER_TRY / f"{Path(folder).name}.seconds"


def give_seconds(folder, seconds):
    """Keep, beside the files a run is put in place with, the seconds its commission gives it, which say who made it
    (``versions.source_of``). Plain code, the same whenever it is done, so a go made again after a cut does it again."""

    place = _seconds_place(folder)
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(repr(float(seconds)), encoding="utf-8")


def seconds_given(folder):
    """The seconds kept by ``give_seconds``; None when none are kept."""

    place = _seconds_place(folder)
    try:
        return float(place.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def read_from_child(child, report, summary, goes):
    given = summary["given"]
    ended = ended_by(goes)
    folder = (Path(given["directory"]) / given["name"]).resolve()
    place = under_try(folder)
    ran = place if place.is_dir() else folder
    message = request_of(given)
    reading = tests_of_real_run(str(ran), message, goes, report, ended)
    seconds = sum(go.get("seconds") or 0.0 for go in goes)
    taken = {**reading, "goes": len(goes), "seconds": seconds, "ended_by": ended, "source": source_of(seconds_given(folder))}
    nodes = summary.get(VERSIONS) or []
    held = identity(files_of(ran))
    number = next((node["number"] for node in nodes if node["id"] == held), None)
    if number is None:
        # A version this go's change saved: the store holds it.
        nodes = read_tree(folder)
        number = next((node["number"] for node in nodes if node["id"] == held), None)
    taken |= {"shown": shown_of(ran, message, goes, report, number, ended), "words": go_words(goes, ended), "go": summary.get(THIS_GO)}
    if number is None:
        return taken
    # Kept in the store at once: the run may be the last thing the design does.
    attach(folder, number, reading_evidence(taken))
    tree = grown(nodes, {"did": "try", "on_version": number, "commissioned": [{"taken": taken}]}, None)
    best = best_version(tree, given, made_up=summary.get("made_up"))
    if best is not None:
        check_out(folder, best)
    return {**taken, VERSION: number}
