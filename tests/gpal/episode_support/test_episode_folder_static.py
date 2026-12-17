"""The static reading of an Episode folder says where a folder is broken, and nothing where it is not.

Each folder is a sound one written into ``tmp_path`` with one file changed, so
what the reading says can only answer that change. A folder the reading finds
clean is one the runner loads, and GPAL's own Episode folders read clean. The
reading of one file, wherever it is, says the same of that file and asks no
contract of it.
"""

import importlib.util
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks import binds_library_tools
from gpal.episodic_workflow.episode_support.episode_folder_static import (
    folder_reads_clean,
    static_reading,
    static_reading_of_file,
)
from episode_runtime.episode_folder import problems as load_problems

GPAL_ROOT = Path(__file__).parents[3] / "gpal" / "episodic_workflow" / "root"

SOUND = {
    "goal.py": 'GOAL = "which files hold the word"\nRESULT = "the files that hold it"\n',
    "task.py": (
        "async def go(summary, tools, children):\n"
        '    printed = await tools["run_command"]("grep -l word *.txt")\n'
        '    return {"printed": printed}\n'
    ),
    "credit.py": (
        'MEANING = "how many files are settled"\n'
        "\n"
        "def credit(summary):\n"
        '    return float(len(summary["outcomes"]))\n'
    ),
    "yield_estimator.py": (
        'FORMULA = "gain per go"\n'
        'SETTINGS = {"least_gain": 0.5}\n'
        "\n"
        "def fit(record, settings):\n"
        '    return {"fitted": bool(record)}\n'
        "\n"
        "def should_stop(fit_result, settings):\n"
        '    return fit_result["fitted"]\n'
    ),
    "episode.py": (
        "from gpal.episodic_workflow.episode_support.terminal_command import run_command\n"
        "\n"
        'TOOLS = {"run_command": run_command}\n'
    ),
    "messages/read_from_parent.py": (
        'ACCEPTS = {"settle": "what to settle"}\n'
        'REQUIRED = ("settle",)\n'
        "\n"
        "def read_from_parent(message):\n"
        "    return dict(message)\n"
    ),
    "messages/internal_summary.py": (
        "def internal_summary(given, outcomes):\n"
        '    return {"given": given, "outcomes": list(outcomes)}\n'
    ),
    "messages/final_to_parent.py": (
        'OFFERS = {"found": "the files"}\n'
        "\n"
        "def final_to_parent(summary, asked):\n"
        '    return {"found": summary["outcomes"]}\n'
    ),
}

# Every way a name is defined or looked up that must not be taken for a name nothing defines.
NO_FALSE_ALARM = """\
import os

try:
    import a_module_that_is_not_installed
except ImportError:
    a_module_that_is_not_installed = None


def uses_a_name_defined_further_down():
    return defined_further_down + len(os.sep)


def arguments(a, b=1, *rest, c, **more):
    return a, b, rest, c, more


squares = [n * n for n in range(3)]
pairs = {k: v for k, v in zip("ab", "cd")}
lazy = (m for m in squares if m)
twice = lambda x: x * 2


def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner


def decorate(function):
    return function


@decorate
class Holder:
    size = 3

    def method(self) -> Holder:
        return self.size + type(self).size


def annotated(value: NotDefinedAnywhere) -> AlsoNotDefined:
    held: StillNotDefined = value
    return held


def removes():
    gone = 1
    del gone


def sets_a_global():
    global made_by_a_function
    made_by_a_function = 1


def reads_that_global():
    return made_by_a_function


if (walrus := 3):
    print(__name__, __file__, walrus)

defined_further_down = 2
"""


def write_folder(where: Path, **changed: str | None) -> Path:
    """The sound folder at ``where``, each file named in ``changed`` replaced, or left out when given None.

    A file is named without ``.py``, with ``__`` for ``/``."""
    files = dict(SOUND)
    for name, text in changed.items():
        files[name.replace("__", "/") + ".py"] = text
    for name, text in files.items():
        if text is not None:
            (where / name).parent.mkdir(parents=True, exist_ok=True)
            (where / name).write_text(text)
    return where


def test_a_sound_folder_reads_clean_and_is_one_the_runner_loads(tmp_path):
    folder = write_folder(tmp_path)

    seen = static_reading(folder)
    check = folder_reads_clean(folder)

    assert seen["problems"] == {}
    assert seen["share_clean"] == 1.0
    assert len(seen["clean"]) == seen["files_read"] == len(SOUND)
    assert check["passed"] is True
    assert check["seen"] == seen
    assert load_problems(folder) == []


def test_a_syntax_error_is_said_at_its_line_with_the_line_s_text(tmp_path):
    folder = write_folder(tmp_path, task="async def go(summary, tools, children):\n    return {\n\n")

    seen = static_reading(folder)

    [problem] = seen["problems"]["task.py"]
    assert problem["line"] == 2
    assert problem["text"] == "return {"
    assert "task.py" in seen["cannot_read"]
    assert "task.py" not in seen["clean"]


def test_a_name_nothing_defines_inside_a_function_is_said_though_the_folder_loads(tmp_path):
    credit = SOUND["credit.py"].replace('len(summary["outcomes"])', 'len(summary["outcomes"]) + bonus')
    folder = write_folder(tmp_path, credit=credit)

    seen = static_reading(folder)
    check = folder_reads_clean(folder)

    [problem] = seen["problems"]["credit.py"]
    assert problem["line"] == 4
    assert "bonus" in problem["what"] and "bonus" in problem["text"]
    assert load_problems(folder) == []
    assert check["passed"] is False
    assert "credit.py line 4" in check["reason"]
    assert seen["share_clean"] == (len(SOUND) - 1) / len(SOUND)


@pytest.mark.parametrize("head", ["", "from __future__ import annotations\n"])
def test_names_defined_or_looked_up_in_every_other_way_are_not_said(tmp_path, head):
    folder = write_folder(tmp_path, helpers=head + NO_FALSE_ALARM)

    seen = static_reading(folder)

    assert seen["problems"] == {}
    assert "helpers.py" in seen["clean"]


def test_an_import_that_cannot_be_found_and_a_library_name_that_does_not_exist_are_each_said(tmp_path):
    episode = (
        "import a_module_nobody_wrote\n"
        "from gpal.episodic_workflow.episode_support.terminal_command import run_command, a_tool_nobody_wrote\n"
        "\n"
        'TOOLS = {"run_command": run_command}\n'
    )
    folder = write_folder(tmp_path, episode=episode)

    found = {problem["line"]: problem for problem in static_reading(folder)["problems"]["episode.py"]}

    assert sorted(found) == [1, 2]
    assert "a_module_nobody_wrote" in found[1]["what"]
    assert "a_tool_nobody_wrote" in found[2]["what"] and "run_command," not in found[2]["what"]


def test_a_relative_import_is_resolved_against_the_folder_s_own_files(tmp_path):
    task = (
        "from .helpers import ready, not_written\n"
        "from .nowhere import anything\n"
        "\n" + SOUND["task.py"]
    )
    folder = write_folder(tmp_path, task=task, helpers="ready = True\n")

    found = {problem["line"]: problem["what"] for problem in static_reading(folder)["problems"]["task.py"]}

    assert sorted(found) == [1, 2]
    assert "asks for not_written" in found[1] and "asks for ready" not in found[1]
    assert "nowhere" in found[2]


def test_a_star_import_makes_names_unknowable_in_that_file_and_nothing_else(tmp_path):
    helpers = "from os.path import *\nimport a_module_nobody_wrote\n\nvalue = join(anything_at_all)\n"
    folder = write_folder(tmp_path, helpers=helpers)

    seen = static_reading(folder)

    [problem] = seen["problems"]["helpers.py"]
    assert problem["line"] == 2
    assert "helpers.py" in seen["cannot_read"]
    assert set(seen["problems"]) == {"helpers.py"}


def test_a_part_that_takes_other_arguments_than_the_runner_passes_is_said_at_its_def(tmp_path):
    credit = SOUND["credit.py"].replace("def credit(summary):", "def credit(summary, extra):")
    task = "def go(summary, tools, children):\n    return {}\n"
    folder = write_folder(tmp_path, credit=credit, task=task)

    seen = static_reading(folder)

    [credit_problem] = seen["problems"]["credit.py"]
    [task_problem] = seen["problems"]["task.py"]
    assert credit_problem["line"] == 3 and "summary" in credit_problem["what"]
    assert task_problem["line"] == 1 and "async" in task_problem["what"]


def test_a_part_missing_a_name_the_runner_needs_is_said(tmp_path):
    folder = write_folder(tmp_path, goal='GOAL = "which files hold the word"\n')

    [problem] = static_reading(folder)["problems"]["goal.py"]

    assert "RESULT" in problem["what"]


def test_a_missing_part_is_said_and_a_part_only_parents_need_is_not(tmp_path):
    folder = write_folder(tmp_path, messages__final_to_parent=None)

    seen = static_reading(folder)

    assert set(seen["problems"]) == {"messages/final_to_parent.py"}
    [problem] = seen["problems"]["messages/final_to_parent.py"]
    assert problem["line"] is None and "missing" in problem["what"]


def test_a_missing_part_counts_against_the_share_read_clean_and_more_missing_count_more(tmp_path):
    one_missing = static_reading(write_folder(tmp_path / "one", messages__final_to_parent=None))
    two_missing = static_reading(write_folder(tmp_path / "two", messages__final_to_parent=None, credit=None))

    assert one_missing["files_read"] == len(SOUND) - 1 == len(one_missing["clean"])
    assert one_missing["share_clean"] < 1.0
    assert two_missing["share_clean"] < one_missing["share_clean"]


def test_a_part_only_parents_need_is_said_missing_when_the_folder_holds_a_child(tmp_path):
    folder = write_folder(tmp_path)
    write_folder(folder / "child")

    seen = static_reading(folder)

    assert set(seen["problems"]) == {"messages/msg_to_child.py", "messages/read_from_child.py"}
    assert not any(file.startswith("child/") for file in seen["clean"])


def test_a_tool_episode_py_does_not_bind_is_said_once_whether_the_folder_loads_or_not(tmp_path):
    task = SOUND["task.py"].replace('tools["run_command"]', 'tools["ask_model"]')
    loads = write_folder(tmp_path / "loads", task=task)
    does_not_load = write_folder(tmp_path / "does_not_load", task=task, goal='GOAL = "which files"\n')

    said_when_loading = static_reading(loads)["problems"]
    said_when_not = static_reading(does_not_load)["problems"]

    assert binds_library_tools(loads)["seen"]["named_but_not_bound"] == ["ask_model"]
    assert "task.py" not in said_when_loading
    assert load_problems(does_not_load) != []
    [problem] = said_when_not["task.py"]
    assert problem["line"] == 2 and "ask_model" in problem["what"]


def test_a_tool_taken_with_get_that_episode_py_does_not_bind_is_said_in_a_folder_that_loads(tmp_path):
    task = SOUND["task.py"].replace('tools["run_command"]', 'tools.get("ask_model")')
    folder = write_folder(tmp_path, task=task)

    [problem] = static_reading(folder)["problems"]["task.py"]

    assert problem["line"] == 2 and "ask_model" in problem["what"]
    assert load_problems(folder) == []


def test_nothing_of_the_folder_is_run(tmp_path):
    goal = SOUND["goal.py"] + "import pathlib\npathlib.Path(__file__).with_name('ran').write_text('ran')\n"
    folder = write_folder(tmp_path, goal=goal, helpers="raise SystemExit('ran')\n")

    seen = static_reading(folder)

    assert seen["problems"] == {}
    assert not (folder / "ran").exists()


def test_an_episode_s_own_test_files_are_not_read_as_parts_of_it(tmp_path):
    folder = write_folder(tmp_path, tests__test_goal="def test_goal(:\n")

    seen = static_reading(folder)

    assert seen["problems"] == {}
    assert seen["files_read"] == len(SOUND)


# --- A folder in another repository ---------------------------------------------------------------------------------


def write_repository(where: Path, packages: dict[str, str], mark: str | None) -> Path:
    """A repository at ``where``: each module of ``packages`` (a path in it, with its text), each directory a package,
    and ``mark`` at its top (a file or a ``.git`` folder) when given."""
    for name, text in packages.items():
        module = where / name
        module.parent.mkdir(parents=True, exist_ok=True)
        module.write_text(text)
        (module.parent / "__init__.py").touch()
    if mark == ".git":
        (where / ".git").mkdir()
    elif mark is not None:
        (where / mark).write_text("")
    return where


@pytest.mark.parametrize(
    ("mark", "folder_is_a_package"),
    [(".git", False), ("pyproject.toml", False), (None, True)],
)
def test_a_folder_importing_its_own_repository_s_package_reads_clean_though_this_python_cannot_import_it(
    tmp_path, mark, folder_is_a_package
):
    repository = write_repository(tmp_path / "other", {"madepkg/measures.py": "def measure(rows):\n    return 1\n"}, mark)
    folder = write_folder(repository / "madepkg" / "episodes" / "counting", helpers="from madepkg.measures import measure\n")
    if folder_is_a_package:
        for package in (folder, folder.parent):
            (package / "__init__.py").touch()

    seen = static_reading(folder)

    assert importlib.util.find_spec("madepkg") is None
    assert seen["problems"] == {}


def test_a_name_the_repository_s_module_does_not_bind_is_said_against_that_module(tmp_path):
    repository = write_repository(tmp_path / "other", {"madepkg/measures.py": "def measure(rows):\n    return 1\n"}, ".git")
    folder = write_folder(repository / "episodes" / "counting", helpers="from madepkg.measures import measure, tally\n")

    [problem] = static_reading(folder)["problems"]["helpers.py"]

    assert problem["line"] == 1
    assert "madepkg.measures does not define tally" in problem["what"] and "define measure" not in problem["what"]


@pytest.mark.parametrize("module", ["json", "episode_runtime.episode_folder"])
def test_a_package_of_the_repository_named_like_one_of_this_python_s_is_the_one_read(tmp_path, module):
    # This Python's json binds dumps, and this repository's episode_runtime.episode_folder binds PARTS; the made ones
    # bind only made_here.
    path = module.replace(".", "/") + ("/__init__.py" if "." not in module else ".py")
    repository = write_repository(tmp_path / "other", {path: "made_here = 1\n"}, "pyproject.toml")
    asked = "dumps" if module == "json" else "PARTS"
    folder = write_folder(repository / "episodes" / "counting", helpers=f"from {module} import made_here, {asked}\n")

    [problem] = static_reading(folder)["problems"]["helpers.py"]

    assert problem["line"] == 1
    assert f"does not define {asked}" in problem["what"] and "made_here" not in problem["what"]


@pytest.mark.parametrize("folder", ["", "design_child"])
def test_gpal_s_own_episode_folders_read_clean(folder):
    seen = static_reading(GPAL_ROOT / folder)

    assert seen["problems"] == {}
    assert seen["files_read"] > 0


# --- One file, wherever it is ----------------------------------------------------------------------------------------

TRAINING_SCRIPT = """\
import json
import os


def train(rows):
    total = sum(len(row) for row in rows)
    return {"total": total, "where": os.getcwd()}


print(json.dumps(train([[1, 2], [3]])))
"""


def write_script(where: Path, text: str, name: str = "train.py") -> Path:
    where.mkdir(parents=True, exist_ok=True)
    (where / name).write_text(text)
    return where / name


def test_a_clean_script_reads_clean(tmp_path):
    seen = static_reading_of_file(write_script(tmp_path / "work", TRAINING_SCRIPT))

    assert seen == {"problems": [], "cannot_read": [], "clean": True}


def test_a_script_with_a_syntax_error_is_said_at_its_line_with_the_line_s_text(tmp_path):
    script = write_script(tmp_path / "work", TRAINING_SCRIPT.replace("total = sum(", "total = sum(("))

    seen = static_reading_of_file(script)

    [problem] = seen["problems"]
    assert problem["line"] == 6 and problem["text"] == "total = sum((len(row) for row in rows)"
    assert "compile" in problem["what"]
    assert seen["clean"] is False and seen["cannot_read"]


def test_a_name_nothing_defines_inside_a_function_of_a_script_is_said_at_its_line(tmp_path):
    script = write_script(tmp_path / "work", TRAINING_SCRIPT.replace("len(row) for", "len(row) * weight for"))

    seen = static_reading_of_file(script)

    [problem] = seen["problems"]
    assert problem["line"] == 6 and "weight" in problem["what"] and "weight" in problem["text"]
    assert seen["clean"] is False


def test_a_module_this_python_does_not_find_is_not_known_and_not_a_problem(tmp_path):
    # It may be installed for the Python the script runs under, as lightgbm is for a task and not for GPAL.
    script = write_script(
        tmp_path / "work",
        "import a_module_nobody_wrote\nfrom another_module_nobody_wrote import fit\n\n" + TRAINING_SCRIPT,
    )

    seen = static_reading_of_file(script)

    assert seen["problems"] == [] and seen["clean"] is True
    for module in ("a_module_nobody_wrote", "another_module_nobody_wrote"):
        [note] = [note for note in seen["cannot_read"] if module in note]
        assert "not known" in note


def test_an_import_that_fails_whichever_python_runs_the_script_is_a_problem(tmp_path):
    work = tmp_path / "work"
    write_script(work, "SCALE = 2\n", name="helpers.py")
    script = write_script(
        work,
        "import helpers\n"
        "from .helpers import SCALE, NOT_THERE\n"
        "from .nowhere import anything\n"
        "from helpers import ALSO_NOT_THERE\n"
        "from gpal.episodic_workflow.episode_support.terminal_command import a_tool_nobody_wrote\n"
        "\n" + TRAINING_SCRIPT,
    )

    seen = static_reading_of_file(script)
    found = {problem["line"]: problem["what"] for problem in seen["problems"]}

    assert sorted(found) == [2, 3, 4, 5]
    assert "NOT_THERE" in found[2] and "asks for SCALE" not in found[2]
    assert "nowhere" in found[3]
    assert "ALSO_NOT_THERE" in found[4]
    assert "a_tool_nobody_wrote" in found[5]
    assert seen["cannot_read"] == []


def test_a_file_named_as_a_part_but_alone_is_asked_for_no_contract_name(tmp_path):
    # task.py of an Episode folder must define an async go(summary, tools, children); this one is no part of any.
    lone = write_script(tmp_path / "work", "def go():\n    return 1\n", name="task.py")

    assert static_reading_of_file(lone)["problems"] == []
    assert static_reading(lone.parent)["problems"]  # the same file read as a folder's part is asked for the contract


def test_reading_a_file_runs_nothing_of_it(tmp_path):
    script = write_script(
        tmp_path / "work",
        "import pathlib\npathlib.Path(__file__).with_name('ran').write_text('ran')\nraise SystemExit('ran')\n",
    )

    seen = static_reading_of_file(script)

    assert seen["clean"] is True
    assert not (script.parent / "ran").exists()


def test_the_reason_names_every_problem_however_many(tmp_path):
    names = [f"missing_{i}" for i in range(8)]
    body = "".join(f"    a{i} = {name}\n" for i, name in enumerate(names))
    repeat = "    import a_module_nobody_wrote\n    import a_module_nobody_wrote\n"
    credit = SOUND["credit.py"].replace("    return", body + repeat + "    return", 1)
    folder = write_folder(tmp_path, credit=credit)

    seen = static_reading(folder)
    reason = folder_reads_clean(folder)["reason"]

    # Nothing is held back: every problem the reading found stands in the reason, with its line.
    for problem in seen["problems"]["credit.py"]:
        assert f"credit.py line {problem['line']}: {problem['what']}" in reason
    for name in names:
        assert name in reason
    assert "more problems" not in reason
