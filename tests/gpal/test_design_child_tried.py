"""What the designing Episode is shown of what it has tried: one entry for each distinct thing, and what it returned.

Its goes are made as ``test_design_child`` makes them, with the real file tools acting in a working folder of the
test's own and a scripted model service. In a recorded run the Episode was shown each go as one line that said
neither what came back nor that a read had failed, and what a read returned for one go only; it read a path that was
not there six times and searched the same pattern three times. The contracts: a thing tried again raises its count
and adds no entry; a read that found nothing stays said to have found nothing; what a read, a search or a lookup
returned stays shown, the latest try of each, until together they pass RETURNED_SHOWN, after which the ones tried
longest ago give way whole and their entries say so; a search's lines are shown with its count; each kind of step
shows its goes and what they added; a failing test's name stands beside what it said of a file; and the credit and
the stop rule read the record as they did before the list was kept.
"""

from __future__ import annotations

import copy

from tests.gpal.test_design_child import ALL_MET, TINY, design, designing  # noqa: F401

TRIED, KINDS, RETURNED = "WHAT YOU HAVE TRIED", "What each kind of step has added:", "WHAT YOUR READS, SEARCHES AND LOOKUPS RETURNED"
LISTING = {"choice": "read", "file": "notes/listing.txt", "where": "working_folder"}
SEARCH = {"choice": "search", "pattern": "error", "where": "working_folder"}


def _missing(designing):
    return {"choice": "read", "file": str(designing.folder.parent / "nowhere" / "completion.py")}


def _working(designing):
    return designing.folder.parent / "working"


def _entries(shown):
    """The lines of the list of what was tried, one for each thing."""
    part = shown.split(TRIED, 1)[1].split(KINDS, 1)[0].split(RETURNED, 1)[0]
    return [line for line in part.splitlines() if line.startswith("- ")]


def _kinds(shown):
    part = shown.split(KINDS, 1)[1].split(RETURNED, 1)[0]
    return [line for line in part.splitlines() if line.startswith("- ")]


def _returned(shown):
    return shown.split(RETURNED, 1)[1] if RETURNED in shown else ""


def _entry(shown, begins):
    [line] = [line for line in _entries(shown) if line.startswith(f"- {begins}:")]
    return line


def test_the_same_file_read_three_times_is_one_entry_that_says_three_times(designing):
    for answer in (LISTING, SEARCH, LISTING, _missing(designing), LISTING, SEARCH, _missing(designing)):
        designing.go(answer)

    shown = designing.shown()
    reads = [line for line in _entries(shown) if line.startswith("- read notes/listing.txt")]
    assert len(reads) == 1 and "3 times" in reads[0]
    assert "2 times" in _entry(shown, "search 'error' in the working folder")
    # One entry for each thing, and the list grows with things, not goes.
    assert len(_entries(shown)) == 3


def test_a_read_of_a_path_not_there_stays_not_found_goes_later_and_trying_it_again_raises_its_count(designing):
    missing = _missing(designing)
    designing.go(missing)
    for answer in (LISTING, SEARCH, {"choice": "search", "pattern": "measure", "where": "working_folder"}, LISTING, SEARCH):
        designing.go(answer)
    once = _entry(designing.shown(), f"read {missing['file']}")
    designing.go(missing)
    designing.go(LISTING)
    twice = _entry(designing.shown(), f"read {missing['file']}")

    assert "once" in once and "not found" in once
    assert "2 times" in twice and "not found" in twice


def test_what_a_read_of_a_file_outside_the_folder_returned_is_still_shown_goes_later(designing):
    designing.go(LISTING)
    designing.write_all({"goal.py": TINY["goal.py"]}, ALL_MET)
    for answer in (SEARCH, _missing(designing), {"choice": "read", "file": "goal.py"}, SEARCH):
        designing.go(answer, ALL_MET)

    shown = designing.shown()
    assert "1|measure: python3 tok/measure.py NAME\n2|prints: error N" in _returned(shown)
    assert "no longer shown" not in _entry(shown, "read notes/listing.txt in the working folder")
    # A read of the folder's own file keeps no second copy: the file is shown whole above.
    goal = _entry(shown, "read goal.py in the folder")
    assert "shown whole above" in goal and "goal.py" not in _returned(shown)


def test_past_the_set_size_the_ones_tried_longest_ago_are_no_longer_shown_and_no_text_is_shown_cut(designing, monkeypatch):
    texts = {name: "".join(f"{name} line {number}\n" for number in range(1, 41)) for name in ("first", "second", "third", "fourth")}
    for name, text in texts.items():
        (_working(designing) / f"{name}.txt").write_text(text)
        designing.go({"choice": "read", "file": f"{name}.txt", "where": "working_folder"})
    task = designing.design.parts["task"]
    sizes = [len(task._returned_text(entry)) for entry in designing.summary()["tried"]]
    # Room for the two read latest and not for a third.
    monkeypatch.setattr(task, "RETURNED_SHOWN", sizes[-1] + sizes[-2] + sizes[-3] // 2)
    designing.go(_missing(designing))

    shown = designing.shown()
    returned = _returned(shown)
    for name, text in texts.items():
        lines = [f"{number}|{line}" for number, line in enumerate(text.splitlines(), start=1)]
        held = [line in returned for line in lines]
        # Each is shown whole or not at all.
        assert all(held) or not any(held)
        kept = name in ("third", "fourth")
        assert all(held) == kept
        assert ("its text is no longer shown" in _entry(shown, f"read {name}.txt in the working folder")) == (not kept)

    # The latest is shown whole even when it alone passes the set size.
    monkeypatch.setattr(task, "RETURNED_SHOWN", 10)
    designing.go(LISTING)
    returned = _returned(designing.shown())
    assert all(f"{number}|fourth line {number}" in returned for number in range(1, 41)) and "third line" not in returned


def test_a_searchs_lines_are_shown_with_its_count(designing):
    (_working(designing) / "errors.txt").write_text("".join(f"bpe error 0.1{number}\n" for number in range(7)))
    designing.go(SEARCH)
    designing.go(_missing(designing))

    shown = designing.shown()
    assert "8 lines in 2 files" in _entry(shown, "search 'error' in the working folder")
    returned = _returned(shown)
    assert "search 'error' in the working folder, 8 lines:" in returned
    assert all(f"errors.txt:{number + 1}: bpe error 0.1{number}" in returned for number in range(7))
    assert "listing.txt:2: prints: error N" in returned


def test_each_kind_of_step_shows_its_goes_and_what_they_added(designing):
    designing.write_all({"goal.py": TINY["goal.py"], "task.py": TINY["task.py"]}, ALL_MET)
    for answer in (LISTING, SEARCH, LISTING, {"choice": "neither"}, _missing(designing)):
        designing.go(answer, ALL_MET)

    # What the latest go was shown is of the goes before it.
    before = designing.record[:-1]
    written = sum(entry["credit_after"] - entry["credit_before"] for entry in before if entry["outcome"]["did"] == "write")
    kinds = _kinds(designing.shown())
    assert written and f"- write: 2 goes, added {written:.4g}" in kinds
    assert "- read: 2 goes, added nothing" in kinds and "- search: 1 go, added nothing" in kinds
    assert "- did nothing: 1 go, added nothing" in kinds


def test_a_failing_tests_name_stands_beside_what_it_said_of_a_file(designing):
    outcome = designing.write_all({"goal.py": TINY["goal.py"]}, ALL_MET)
    designing.go(LISTING, ALL_MET)

    said = [
        (name, file, sentence)
        for name, entry in outcome["tests"]["results"].items()
        if entry["share"] is not None and entry["share"] < 1.0
        for file, sentence in entry["by_file"].items()
    ]
    found = designing.shown().split("WHAT THE TESTS FOUND", 1)[1].split("\n\n", 1)[0]
    assert said
    for name, file, sentence in said:
        [line] = [line for line in found.splitlines() if line.startswith(f"  {file}") and line.endswith(sentence)]
        assert name in line.removesuffix(sentence)


def test_the_credit_and_the_stop_rule_read_the_record_as_they_did_before_the_list_was_kept(designing):
    designing.write_all({"goal.py": TINY["goal.py"], "task.py": TINY["task.py"]}, ALL_MET)
    for answer in (LISTING, SEARCH, _missing(designing), {"choice": "read", "file": "goal.py"}, LISTING):
        designing.go(answer, ALL_MET)

    # A record from before the list was kept: its reads hold no lines asked for, and nothing a look returned.
    older = copy.deepcopy(designing.record)
    for entry in older:
        outcome = entry["outcome"]
        outcome.pop("lines", None)
        if outcome["did"] == "read":
            outcome["read"]["text"] = ""
        if outcome["did"] == "search":
            outcome["found"]["matches"] = []
    summary_of = designing.design.parts["internal_summary"].internal_summary
    credit = designing.design.parts["credit"].credit
    for count, (now, then) in enumerate(zip(designing.record, older), start=1):
        whole = credit(summary_of(copy.deepcopy(designing.given), [entry["outcome"] for entry in designing.record[:count]]))
        assert whole == now["credit_after"]
        assert credit(summary_of(copy.deepcopy(designing.given), [entry["outcome"] for entry in older[:count]])) == whole
    assert designing.fit(older) == designing.fit()
