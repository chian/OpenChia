"""A command that cannot be read is reported with the whole line the reader stopped in, never a cut of it.

The contract: whatever the line holds, before the place and after it, is in what is said.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.episode_folder_checks_commands import cannot_read


def test_a_python_stopped_in_a_long_line_is_said_with_all_of_the_line():
    before = "import json; " + "x = 1; " * 30
    reached = "try: " + "y = 2 " * 30
    said = cannot_read(f'python3 -c "{before}{reached}"')
    assert said is not None
    assert repr(before) in said
    assert repr(reached) in said


def test_a_quote_that_never_closes_is_said_with_all_of_its_line():
    before = "echo " + "a" * 100 + " "
    rest = "b" * 100
    said = cannot_read(f"true\n{before}'{rest}\nfalse")
    assert said is not None
    assert repr(before) in said
    assert repr(rest) in said
    assert "false" not in said
