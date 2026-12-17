"""What a failing test shows of a value: the whole of it, and every piece a summary holds, never a cut by position."""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.episode_support.seen_lines import at_the_place, pieces, shown, trail


def test_a_value_is_shown_whole_however_long():
    value = {"lines": [f"fold {n}: score 0.{n:04d} " + "x" * 40 for n in range(60)], "end": "the-last-word"}
    said = shown(value)
    assert "the-last-word" in said
    for line in value["lines"]:
        assert line in said


def test_every_piece_of_a_summary_is_named():
    summary = {f"piece_{n}": n for n in range(40)}
    said = pieces(summary)
    for key in summary:
        assert key in said.split(", ") or said.endswith(key) or f"{key}," in said
    assert "more" not in said
    assert all(key in at_the_place(summary, ["missing"]) for key in summary)


def test_the_planted_line_and_the_piece_it_stood_in_come_back_whole():
    line = "final score " + "9" * 300
    goes = [{"go": 1, "outcome": {"output": line}, "calls": []}]
    summaries = [{"seen": {"scores": [line]}}]
    said = " ".join(trail("final score", line, goes, summaries, {"report": line}, [1]))
    assert said.count(line) >= 3


@pytest.mark.parametrize("longer", [10, 1000, 100000])
def test_what_was_returned_is_said_by_its_pieces_and_their_sizes_and_is_no_longer_for_a_longer_return(longer):
    from gpal.episodic_workflow.episode_support.seen_lines import measured

    returned = {"did": "run", "output": "a line of what the tool printed\n" * longer, "rows": [{"n": 1}, "two", 3.5], "code": 0}

    said = measured(returned)

    # Every piece is named, none of the tool's own words is carried, and the size said is the size held.
    for piece in returned:
        assert f'"{piece}":' in said
    assert "what the tool printed" not in said
    assert f"{len(returned['output']):,} characters" in said and f"{longer:,} lines" in said
    # A return ten times longer is said in a digit more of each size it has (and the comma that groups digits).
    ten_times = measured({**returned, "output": returned["output"] * 10})
    assert 0 < len(ten_times) - len(said) <= 4
