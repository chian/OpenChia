"""What the root Episode is shown of its own past work: one entry for each distinct thing tried, and what it printed.

In a recorded run of 82 goes, shown its latest three commands whole and every older go as one line, the root
repeated something already done at 46 goes, 42 of them re-reading what had dropped out of view or been cut: its own
saved outputs, its own scripts, the same question of the machine. These cases drive the real root folder through the
real runner with a scripted model service and the real terminal tool in a working folder of the test's own.

The contracts: the same file read with different commands is one entry that counts every read; the kept output of an
earlier go read again is counted on that output's entry, whichever command read it; a script run again is one entry,
and a different command is its own; a command whose latest try failed says so many goes later; a file a command wrote
says its size on disk and the go that last wrote it; what the latest try of each thing printed stays shown while
other things are done, and past PRINTED_SHOWN the ones tried longest ago give way whole, their entries saying where
the output is kept; a cut output's words say the true number of characters left out and the file that keeps it; an
entry may name any go on which a command was carried out, and what it names is checked against that go's output;
each kind of step shows its goes and what they added; a view brought under a smaller size gives up outputs first;
and nothing the credit or the stop rule reads changes with what the root is shown.
"""

from __future__ import annotations

import asyncio
import copy
import json
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

from episode_runtime.folder_runner import run_tree
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.episode_support import clock
from gpal.episodic_workflow.root import task_tried as root_tried
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import yield_estimator
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.run import ROOT_FOLDER, STATE, root_message, supplies_for
from tests.gpal.test_root_view import MEASURE, NAMING, TASK, TEXT_CHARS, Children, Cut, ScriptedModel, _line, _long_run, _standing

SCRIPT = "cat > train.py <<'EOF'\nimport sys\nprint('accuracy 0.731')\nsys.exit(int(sys.argv[1]) if len(sys.argv) > 1 else 0)\nEOF"
# Longer than all the room the outputs have together, so even as the latest it is shown cut.
LONG = 30_000


def _carry(command):
    return {"choice": "carry_out", "command": command}


def _enter(go, value):
    return {"choice": "enter", "from_go": go, "entries": [{"measure": MEASURE["name"], "value": value}]}


def _made_up_run(saved):
    """A run of twenty goes: a file read with three different commands, a script written and run three times with one
    failure, the kept output of an earlier go read twice, the same question of the machine asked two ways, two
    entries (one not taken), an answer that could not be used, a command that failed, and a long output."""

    return [
        NAMING,  # 1
        _carry("ls"),  # 2
        _carry("cat data/train.csv"),  # 3
        _carry(SCRIPT),  # 4
        _carry("python3 train.py"),  # 5
        _carry("head -3 data/train.csv"),  # 6
        _carry("python3 -c 'import json; print(json.__name__)'"),  # 7
        _carry("python3 train.py 3"),  # 8
        _carry("grep -c , data/train.csv"),  # 9
        _carry(f"grep train {saved / 'go_2_output.txt'}"),  # 10
        _carry("ls nowhere"),  # 11
        _carry("python3 -c 'import importlib.util as u; print(u.find_spec(\"json\") is not None)'"),  # 12
        _enter(5, 0.731),  # 13
        _carry("timeout 60 python3 train.py 2>&1 | tail -5"),  # 14
        _carry(f"tail -2 {saved / 'go_2_output.txt'}"),  # 15
        _enter(14, 0.5),  # 16
        _enter(999, 0.731),  # 17
        _carry("sed -n '1,3p' train.py"),  # 18
        _carry(f"python3 -c 'print(\"x\" * {LONG})'"),  # 19
    ]


def _run(folder, replies_of, files):
    """Runs the real root on the scripted answers ``replies_of(saved)`` in a working folder holding ``files``, until
    the answers run out; what each go was shown, and every outcome."""

    working, out = folder / "working", folder / "run"
    working.mkdir()
    for name, text in files.items():
        (working / name).parent.mkdir(parents=True, exist_ok=True)
        (working / name).write_text(text, encoding="utf-8")
    model = ScriptedModel(replies_of(out.resolve() / STATE / "saved"))
    supplies = supplies_for(transport=model, terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(working)}), out_dir=out, settings=settings_from({}))
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(clock, "time", SimpleNamespace(time=time.time))
        with pytest.raises(Cut):
            asyncio.run(run_tree(ROOT_FOLDER, root_message(TASK), record_dir=out, supplies=supplies))
    lines = (out / "record.jsonl").read_text(encoding="utf-8").splitlines()
    outcomes = [event["outcome"] for event in map(json.loads, lines) if event["event"] == "go" and event["episode"] == ROOT_FOLDER.name]
    return SimpleNamespace(asked=model.asked, outcomes=outcomes, working=working)


@pytest.fixture(scope="module")
def made_up(tmp_path_factory):
    return _run(tmp_path_factory.mktemp("made_up"), _made_up_run, {"data/train.csv": "a,b\n1,2\n3,4\n"})


def _last(run):
    """What the root was shown at the go after the last answer."""

    return _standing(run.asked[-1])


def test_the_same_file_read_with_three_different_commands_is_one_entry_that_says_three_times(made_up):
    shown = _last(made_up)

    assert _line(shown, "read data/train.csv:").startswith("- read data/train.csv: 3 times (goes 3, 6, 9); latest 'grep -c , data/train.csv' at go 9")
    assert len([line for line in shown["tried"] if "data/train.csv" in line]) == 1


def test_the_kept_output_of_an_earlier_go_read_again_is_counted_on_that_output_whichever_command_read_it(made_up):
    shown = _last(made_up)

    assert _line(shown, "read the output of go 2:").startswith("- read the output of go 2: 2 times (goes 10, 15)")


def test_a_script_run_three_times_is_one_entry_and_a_different_command_is_its_own(made_up):
    shown = _last(made_up)
    ran = _line(shown, "ran train.py:")

    assert ran.startswith("- ran train.py: 3 times (goes 5, 8, 14)") and "1 of the 3 tries failed" in ran
    assert "entered from it: error_on_heldout 0.731 (go 5)" in ran
    # The file the script is written to is on disk: its line says its size and the go that last wrote it.
    size = (made_up.working / "train.py").stat().st_size
    assert f"train.py is on disk, {size} bytes, last written at go 4; cat train.py prints it" in ran
    assert _line(shown, "wrote train.py:").startswith("- wrote train.py: once (go 4)")
    # The same question asked two ways is two things: code cannot tell they are one.
    assert len([line for line in shown["tried"] if "python3 -c" in line and "import" in line]) == 2


def test_a_command_that_failed_stays_said_to_have_failed_many_goes_later(made_up):
    shown = _last(made_up)

    assert "the latest exited 2" in _line(shown, "'ls nowhere':") and len(made_up.outcomes) - 11 >= 8


def test_entries_and_an_answer_that_could_not_be_used_each_say_what_came_of_them(made_up):
    shown = _last(made_up)

    assert "error_on_heldout 0.731 taken (single_measurement, calculated" in _line(shown, "enter error_on_heldout from go 5:")
    assert "error_on_heldout not taken: " in _line(shown, "enter error_on_heldout from go 14:")
    assert _line(shown, "answers that could not be used:").startswith('- answers that could not be used: once (go 17); (a enter) at from_go: "from_go" is')


def test_each_kind_of_step_shows_its_goes_and_what_they_added(made_up):
    shown = _last(made_up)
    record = internal_summary({"task": TASK}, made_up.outcomes)["record"]
    added = {go: entry["credit_after"] - entry["credit_before"] for go, entry in enumerate(record, start=1)}

    kinds = {"tried": shown["kinds"]}
    assert _line(kinds, "carry_out, reading:") == "- carry_out, reading: 6 goes: 3, 6, 9-10, 15, 18; added nothing"
    assert _line(kinds, "carry_out, running a script:") == "- carry_out, running a script: 3 goes: 5, 8, 14; added nothing"
    assert _line(kinds, "enter:") == f"- enter: 2 goes: 13, 16; added {added[13] + added[16]:.4g}" and added[13] > 0
    # The answer that could not be used named an enter, and did nothing: it is no enter.
    assert _line(kinds, "nothing done:") == "- nothing done: 1 go: 17; added nothing"


def test_a_cut_output_says_the_true_number_of_characters_left_out_and_the_file_that_keeps_it(made_up):
    shown = _last(made_up)
    [step] = [step for step in shown["carried_out"] if step["go"] == 19]
    whole = made_up.outcomes[18]["output"]

    assert len(whole) >= LONG
    assert f"[... {len(whole) - TEXT_CHARS} characters left out here; the whole output, {len(whole)} characters, is in " in step["output"]
    assert made_up.outcomes[18]["saved"]["path"] in step["output"] and "sed -n" in step["output"]
    assert step["output"].startswith(whole[: TEXT_CHARS // 2]) and step["output"].endswith(whole[-TEXT_CHARS // 2 :])


# -- what the latest tries printed, and entering from a go no longer shown -------------------------------------------

PRINTS_SCORE = "python3 -c 'print(\"score\", 731 / 1000); print(\"z\" * 9000)'"
SHORT = "echo the answer is short"


def _outputs_run(saved):
    """A score printed at go 2 in a big output, a short answer at go 3, then big outputs of different commands until
    go 2's is no longer shown, then entries from go 2: one it printed, one it did not."""

    big = [_carry(f"python3 -c 'print(\"{letter}\" * 9000)'") for letter in "abcdef"]
    return [NAMING, _carry(PRINTS_SCORE), _carry(SHORT), _carry("true"), *big, _enter(2, 0.731), _enter(2, 0.9)]


@pytest.fixture(scope="module")
def outputs(tmp_path_factory):
    return _run(tmp_path_factory.mktemp("outputs"), _outputs_run, {})


def test_what_a_command_printed_stays_shown_while_other_things_are_done_and_past_the_size_gives_way_whole(outputs):
    printed = [[step["go"] for step in _standing(view)["carried_out"]] for view in outputs.asked]

    # Go 2's output is still shown after two other commands and the first big output.
    assert all(2 in goes for goes in printed[2:6])
    # Past the room, an output that no longer fits beside the newer ones gives way whole; the latest always is shown.
    later = _standing(outputs.asked[-1])
    shown = [step["go"] for step in later["carried_out"]]
    assert 2 not in shown and "score 0.731" not in json.dumps(later["carried_out"])
    assert "score 0.731" in outputs.outcomes[1]["output"]
    assert shown[-1] == max(step["go"] for step in internal_summary({"task": TASK}, outputs.outcomes)["carried_out"])
    assert len(json.dumps(later["carried_out"])) <= root_tried.printed_room(TEXT_CHARS)
    # Those shown are whole, never cut shorter: an output longer than the longest piece is among them.
    carried = {step["go"]: step for step in internal_summary({"task": TASK}, outputs.outcomes)["carried_out"]}
    assert all(step == carried[step["go"]] for step in later["carried_out"])
    assert any(len(step["output"]) > TEXT_CHARS for step in later["carried_out"])
    line = _line(later, f"{PRINTS_SCORE!r}:")
    assert "no longer shown" in line and "kept whole in go_2_output.txt" in line
    # A small output tried long ago still fits, and a short one stands in its entry's own line besides.
    assert 3 in shown and "printed: the answer is short" in _line(later, f"{SHORT!r}:")


def test_each_part_of_a_file_read_stays_shown_though_the_parts_are_one_thing_read(tmp_path):
    # A script read in three parts is one thing read three times; a view that kept only the latest part had the root
    # read the other parts again, go after go.
    lines = "".join(f"line {number} of the script\n" for number in range(1, 301))
    parts = ["sed -n '1,100p' long.py", "sed -n '101,200p' long.py", "sed -n '201,300p' long.py"]
    run = _run(tmp_path, lambda saved: [NAMING, *map(_carry, parts), _carry("true")], {"long.py": lines})
    shown = _standing(run.asked[-1])

    assert "3 times" in _line(shown, "read long.py:")
    printed = "".join(step["output"] for step in shown["carried_out"] if step.get("output"))
    assert all(f"line {number} of the script" in printed for number in (1, 100, 101, 200, 201, 300))


def test_an_entry_may_name_a_go_no_longer_shown_and_what_it_names_is_checked_against_that_gos_output(outputs):
    shown_then = _standing(outputs.asked[-3])
    taken, written = outputs.outcomes[-2], outputs.outcomes[-1]

    assert 2 not in [step["go"] for step in shown_then["carried_out"]]
    assert [row["value"] for row in taken["rows"]] == [0.731] and taken["rows"][0]["go"] == 2 and not taken["written"]
    assert written["rows"] == [] and "0.9" in written["written"][0]["why"]


# -- the size of the view, and what credit and the stop read ---------------------------------------------------------


def test_a_view_brought_under_a_smaller_size_gives_up_the_outputs_tried_longest_ago_first(tmp_path):
    summary = internal_summary({"task": TASK}, _long_run(40))
    made = root_view.view(summary, Children(tmp_path), 400.0, TEXT_CHARS, tmp_path / "saved")
    whole_text = made.under(None)
    whole = _standing(whole_text)
    text = made.under(len(whole_text) - 2000)
    shown = _standing(text)

    said = text.split("SHOWN SHORTER\n", 1)[1].split("\n\n", 1)[0]
    assert "things tried longest ago" in said and "are no longer shown" in said and "cut to their first and last lines" not in said
    assert shown["tried"] == whole["tried"] and shown["kinds"] == whole["kinds"]
    kept = [step for step in shown["carried_out"] if isinstance(step, dict)]
    assert kept == whole["carried_out"][-len(kept) :] and len(kept) < len(whole["carried_out"])


def test_what_the_root_is_shown_of_what_it_tried_changes_nothing_the_credit_or_the_stop_rule_reads(tmp_path):
    outcomes = _long_run(24)
    summary = internal_summary({"task": TASK}, outcomes)
    before = copy.deepcopy(summary)
    seconds = {number: 10.0 for number in range(1, len(outcomes) + 1)}
    # The same record seen against a working folder that holds the files its commands name, and against none.
    for name in {step["command"].split()[1] for step in summary["carried_out"]}:
        (tmp_path / name).write_text("print(1)\n", encoding="utf-8")
    views = [
        _standing(root_view.view(summary, Children(tmp_path), 240.0, TEXT_CHARS, tmp_path / "saved", seconds, working).under(None))
        for working in (None, tmp_path)
    ]

    assert summary == before
    assert views[0]["tried"] != views[1]["tried"]
    record = root_view.timed_record(summary, 240.0, seconds)
    fitted = yield_estimator.fit(copy.deepcopy(record), dict(yield_estimator.SETTINGS))
    again = internal_summary({"task": TASK}, copy.deepcopy(outcomes))
    assert again["held"] == summary["held"] and again["record"] == summary["record"]
    assert yield_estimator.fit(root_view.timed_record(again, 240.0, seconds), dict(yield_estimator.SETTINGS)) == fitted
    assert yield_estimator.should_stop(fitted, dict(yield_estimator.SETTINGS)) is False
    for shown in views:
        assert shown["credit"] == summary["held"] and shown["since_credit_rose"] == yield_estimator.since_credit_rose(record)
        assert {way: line["goes"] for way, line in shown["ways"].items()} == {way: line["uses"] for way, line in fitted["ways"].items()}



