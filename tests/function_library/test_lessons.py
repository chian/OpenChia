"""The lessons the library holds of its own functions and example Episodes, in their fixed place.

``function_library/<type>/lessons/<module>/<name>/<topic>.py`` teaches the function or class ``<name>`` of
``<type>/<module>.py``, and ``function_library/episodes/lessons/<folder>/<topic>.py`` an example Episode. The
contracts: every file of the library that is not a tool, and every registered example Episode, is taught, by a lesson
that lives with it or by a lesson that maps it (one lesson may teach many files); every lesson reads, bears on files
of an Episode folder and covers only names its own file defines; and the lines a lesson shows run as it says.
"""

import subprocess

import pytest

from gpal.episodic_workflow.episode_support import lesson_lookup
from gpal.episodic_workflow.episode_support.library_copies import LIBRARY
from episode_runtime.episode_folder import PARTS, PARTS_FOR_CHILDREN


def _lessons():
    return [pytest.param(lesson, id=lesson["path"]) for lesson in lesson_lookup.lessons()]


# The library's tools: the wrappers that run one outside program, and the older modules the copied code still
# imports. They are kept so the examples are whole, and are taught only where a lesson of something else maps them.
TOOLS = ("tools", "gene_annotation_episode")


def test_every_file_that_is_not_a_tool_and_every_example_episode_of_the_library_is_taught():
    untaught = {subject["of"] for subject in lesson_lookup.without_lessons() if subject["of"].split("/")[0] not in TOOLS}
    assert sorted(untaught) == []


@pytest.mark.parametrize("lesson", _lessons())
def test_a_lesson_bears_on_files_of_an_episode_folder_and_covers_names_its_file_defines(lesson):
    assert set(lesson["files"]) <= {*PARTS, *PARTS_FOR_CHILDREN}
    if lesson["kind"] == "function":
        assert set(lesson.get("with", ())) <= set(lesson_lookup._defined(LIBRARY / lesson["of"]))


@pytest.mark.parametrize("lesson", _lessons())
def test_the_lines_a_lesson_shows_run_as_it_says(lesson, tmp_path):
    if lesson.get("runs") == "python":
        exec(compile(lesson["shows"], lesson["path"], "exec"), {"__name__": "lesson"})
    elif lesson.get("runs") == "shell":
        done = subprocess.run(["bash", "-c", lesson["shows"]], cwd=tmp_path, capture_output=True, text=True, timeout=60)
        assert done.returncode == 0 and done.stdout.strip()
