"""What the designing Episode takes from a real run of the folder it designs: the tests' reading of that run.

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

The real go code makes of each new version (real_go_due) is given no bound:
it runs until the folder's own stop rule ends it. A try is a real go with a
failsafe bound the designing Episode set in its choice, a number of goes, of
seconds, or both, and the runner ends it between goes once the bound is
reached unless its own stop rule ended it first. How a run ended is read from
its goes and the bound it was given: its own stop rule ended it when its last
go has ``"stop": true``; otherwise the bound it was given did, its goes when
it made that many, else its seconds.

The same way serves both. For the real go, the version a change saved in this
very go is not yet in the tree this go was handed, so it is found in the store.
Which of the two a run was, and the bound a try was given, are kept beside the
files it is put in place with (``give_source``) and taken with the reading. Beside the reading, the run is
kept as its designer is shown it (``real_go_shown``: a run of one go as it
happened, or a line a go of a longer run), what it came to in a few words, and
the go of this design that made it; they go with the reading into the
version's evidence, so a revision of the folder finds them there.
"""

import json
from pathlib import Path

from gpal.episodic_workflow.episode_support.folder_tests import tests_of_real_run
from gpal.episodic_workflow.episode_support.version_tree import attach, check_out, files_of, identity, read_tree, store_of

from ..real_go_shown import go_words, shown_of
from ..versions import UNDER_TRY, VERSION, VERSIONS, best_version, grown, reading_evidence
from .internal_summary import THIS_GO
from .msg_to_child import request_of


def ended_by(goes, bound=None):
    """How a run that reported ended: "yield_stop" when its own stop rule ended it; otherwise the bound its commission
    gave it did, "goes_given" when it made the goes given and "time_given" else (a run an old record holds, from when a
    try was given only seconds, kept no bound)."""

    if goes and goes[-1].get("stop") is True:
        return "yield_stop"
    given = (bound or {}).get("goes")
    return "goes_given" if given is not None and len(goes) >= given else "time_given"


def under_try(folder):
    """Where the files of the version a try runs are put: inside the folder's store, under the folder's name."""

    return store_of(folder) / UNDER_TRY / Path(folder).name


def _source_place(folder):
    return store_of(folder) / UNDER_TRY / f"{Path(folder).name}.source"


def give_source(folder, source, bound=None):
    """Keep, beside the files a run is put in place with, which run it is (``versions.REAL_GO`` or ``versions.TRY``)
    and the bound its commission gives it (a try's ``{"goes"}``, ``{"seconds"}`` or both; None for the real go). Plain
    code, the same whenever it is done, so a go made again after a cut does it again."""

    place = _source_place(folder)
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(json.dumps({"source": source, "bound": bound}), encoding="utf-8")


def _kept(folder):
    try:
        kept = json.loads(_source_place(folder).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return kept if isinstance(kept, dict) else {}


def source_given(folder):
    """Which run ``give_source`` kept; None when none is kept."""

    return _kept(folder).get("source")


def bound_given(folder):
    """The bound ``give_source`` kept; None when the run was given none."""

    return _kept(folder).get("bound")


def read_from_child(child, report, summary, goes):
    given = summary["given"]
    folder = (Path(given["directory"]) / given["name"]).resolve()
    bound = bound_given(folder)
    ended = ended_by(goes, bound)
    place = under_try(folder)
    ran = place if place.is_dir() else folder
    message = request_of(given)
    reading = tests_of_real_run(str(ran), message, goes, report, ended)
    seconds = sum(go.get("seconds") or 0.0 for go in goes)
    taken = {**reading, "goes": len(goes), "seconds": seconds, "ended_by": ended, "source": source_given(folder), "bound": bound}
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
