"""What a failing test of a folder says and saw is kept whole: no sentence is shortened and no line is left out."""

from gpal.episodic_workflow.episode_support import folder_tests


def test_a_failing_tests_entry_keeps_its_sentence_and_every_line_it_saw_whole():
    name = next(iter(folder_tests.TESTS))
    said = "the summary lost what the go returned; " * 40
    lines = [f"go {number}: " + "x" * 600 for number in range(12)]

    entry = folder_tests._entry(name, True, [], share=0.5, by_file={"task.py": f"task.py: {said}"}, seen={"task.py": lines})

    # The sentence is the one given, less only the file's name before it; the lines are the ones given, all of them.
    assert entry["by_file"]["task.py"] == said
    assert entry["seen"]["task.py"] == lines
