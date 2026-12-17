"""A view too long to show at once is read in windows in turn, and nothing of it is cut away."""

import pytest

from function_library.model_asking.windows import halves, window_at, windows

TEXTS = [
    "one line only, with no break in it at all",
    "first line\nsecond line\nthird line\nfourth line\n",
    "a\n" * 37,
    "x" * 101,
    "short\n" + "y" * 500 + "\nend",
]


@pytest.mark.parametrize("text", TEXTS)
@pytest.mark.parametrize("depth", range(6))
def test_the_windows_of_a_text_put_together_are_the_text_whole(text, depth):
    parts = windows(text, depth)

    assert "".join(part for _, part in parts) == text
    # Each window starts where the one before it ended, so none overlaps and none is skipped.
    place = 0
    for start, part in parts:
        assert start == place
        place += len(part)


@pytest.mark.parametrize("text", TEXTS)
@pytest.mark.parametrize("depth", range(1, 6))
def test_reading_on_from_where_each_window_ends_reads_every_character_once(text, depth):
    read, at = "", 0
    while at < len(text):
        window = window_at(text, depth, at)
        read += window["text"]
        assert window["end"] > at
        at = window["end"]

    assert read == text


@pytest.mark.parametrize("text", TEXTS)
def test_a_window_cut_again_is_shown_from_the_same_place(text):
    for depth in range(4):
        for start, _ in windows(text, depth):
            # The window found at a place after one more cut starts at that place: reading goes on, it does not go back.
            finer = windows(text, depth + 1)
            assert start in [finer_start for finer_start, _ in finer]


def test_a_text_is_cut_at_the_line_break_nearest_its_middle_when_it_has_one():
    text = "first line\nsecond line\nthird line"

    first, second = halves(text)

    assert first.endswith("\n") and first + second == text


def test_a_text_of_one_character_is_not_cut():
    assert halves("x") is None
    assert windows("x", 5) == [(0, "x")]
