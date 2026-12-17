"""A message that names a line of a file says the line with it, whole, however long the line is."""

from gpal.episodic_workflow.episode_support.file_tools import line_said


def test_a_long_line_is_said_whole(tmp_path):
    line = "value = " + " + ".join(f"term_{number}" for number in range(60))
    file = tmp_path / "long.py"
    file.write_text("first = 1\n    " + line + "\nlast = 3\n")

    said = line_said(file, 2)

    # The whole line stands in what is said of it, to its last character.
    assert said.endswith(line + ")")
