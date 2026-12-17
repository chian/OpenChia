"""Behaviour contracts for Episode folders run on the method loop.

The example tree under ``episode_folder_example/`` is a parent Episode that
commissions its child Episode for a square root by returning a commission; the
child narrows an interval by bisection and, given a negative number, reports
what it needed. The parent meets that need only by commissioning the child
again, which is a new run. Other folders are written per test with only the
part under test differing.

Goes, calls and runs are counted from 1 everywhere. What a parent is handed of
a child's run (``read_from_child``'s ``goes`` and ``children.goes``) is checked
against the record of that run, event by event.
"""

from __future__ import annotations

import asyncio
import functools
import json
import shutil
import sys
import textwrap
from pathlib import Path

import pytest

from episode_runtime.folder_runner import continue_tree, run_tree
from episode_runtime.episode_folder import (
    EpisodeFolderError,
    children_in,
    content_hash,
    load,
    loaded,
    problems,
    release,
)
from episode_runtime.episode_folder_messages import MessageRefused, ReportRefused, message_problems, report_problems
from episode_runtime.episode_folder_run import run_episode

EXAMPLE = Path(__file__).parent / "episode_folder_example" / "parent"
CHILD = EXAMPLE / "child"

DEFAULT_PARTS = {
    "goal.py": """
        GOAL = "A test Episode."
        RESULT = "How many goes did something."
    """,
    "task.py": """
        async def go(summary, tools, children):
            return {"value": len(summary["outcomes"])}
    """,
    "credit.py": """
        MEANING = "How many goes did something."

        def credit(summary):
            return float(sum(1 for outcome in summary["outcomes"] if not outcome.get("nothing_done")))
    """,
    "yield_estimator.py": """
        FORMULA = "Expected next gain is the distance from credit to SETTINGS['target']."
        SETTINGS = {"target": 3}

        def fit(record, settings):
            room = settings["target"] - record[-1]["credit_after"]
            return {"fitted": True, "expected_next_gain": room, "upper": settings["target"]}

        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] <= 0
    """,
    "messages/read_from_parent.py": """
        ACCEPTS = {"number": "a number"}
        REQUIRED = ()

        def read_from_parent(message):
            return dict(message["given"])
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"given": given, "outcomes": outcomes}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"count": "how many goes did something"}

        def final_to_parent(summary, asked):
            count = sum(1 for outcome in summary["outcomes"] if not outcome.get("nothing_done"))
            return {"found": {piece: count for piece in asked}, "not_settled": {}, "needs": []}
    """,
    "episode.py": """
        TOOLS = {}
    """,
}

# The next gain is expected to equal the last one, so an Episode with this
# estimator stops at its first go that gained nothing.
ENDS_WHEN_GAIN_ENDS = """
    FORMULA = "The next gain is expected to equal the last one."
    SETTINGS = {}

    def fit(record, settings):
        last = record[-1]["credit_after"] - record[-1]["credit_before"]
        return {"fitted": True, "expected_next_gain": last, "upper": record[-1]["credit_after"] + last}

    def should_stop(fit_result, settings):
        return fit_result["expected_next_gain"] <= 0
"""

PASSES_COUNT_UP = {
    "messages__msg_to_child": """
        def msg_to_child(child, summary, request):
            return {"settle": "a count", "for": "the test", "asked": ["count"], "given": {}}
    """,
    "messages__read_from_child": """
        def read_from_child(child, report, summary, goes):
            return report["found"]
    """,
}

# The events every run records under these names; everything else a run
# records (tool calls, commissions, failures) is found by what it mentions.
NAMED_EVENTS = {"message", "go", "credit", "fit", "stop", "report"}


def _write_episode(folder: Path, **overrides: str) -> Path:
    files = {**DEFAULT_PARTS, **{key.replace("__", "/") + ".py": value for key, value in overrides.items()}}
    for file, source in files.items():
        target = folder / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8")
    return folder


def _message(asked=("count",), **given):
    return {"settle": "what the test checks", "for": "the test asserts on it", "asked": list(asked), "given": given}


def _run(folder, message, work_dir, supplies=None, on_event=None):
    events: list[dict] = []
    result = asyncio.run(
        run_episode(
            folder, message, supplies=supplies or {}, work_dir=work_dir, on_event=on_event or events.append
        )
    )
    return result, events


def _of(events, event, episode):
    return [entry for entry in events if entry.get("event") == event and entry.get("episode") == episode]


def _outcomes(events, episode):
    """The outcomes of the goes of ``episode``, in the order they were recorded."""
    return [entry["outcome"] for entry in _of(events, "go", episode) if "outcome" in entry]


def _runs_of(events, episode):
    """The runs of ``episode`` in the order they first appear."""
    return list(dict.fromkeys(entry["run"] for entry in events if entry.get("episode") == episode))


def _index(events, predicate):
    return next(index for index, entry in enumerate(events) if predicate(entry))


def _mentions(entry, *words):
    text = json.dumps(entry)
    return all(word in text for word in words)


class _Merged:
    """The events of a run, with each line Episode code wrote to ``marks`` put where it was written.

    A line is taken in just before the next event, so it stands after every
    event that came before it was written and before every event after.
    """

    def __init__(self, marks: Path) -> None:
        self.marks = marks
        self.entries: list[dict] = []
        self._taken = 0

    def _take_marks(self) -> None:
        if self.marks.is_file():
            lines = self.marks.read_text(encoding="utf-8").splitlines()
            self.entries.extend({"mark": line} for line in lines[self._taken :])
            self._taken = len(lines)

    def __call__(self, event: dict) -> None:
        self._take_marks()
        self.entries.append(event)

    def done(self) -> list[dict]:
        self._take_marks()
        return self.entries


def _marking(marks: Path) -> str:
    """Source for a function ``mark(text)`` that appends ``text`` as one line of ``marks``."""
    return textwrap.dedent(f"""
        from pathlib import Path


        def mark(text):
            with Path({str(marks)!r}).open("a", encoding="utf-8") as handle:
                handle.write(text + "\\n")
    """)


def _goes_in_record(events, run):
    """What the record of ``run`` holds per go: its number, its outcome, its calls with what came back, its
    seconds, its credit before and after, and what was fitted and decided after it (None where it holds none)."""
    calls: dict[tuple[int, int], dict] = {}
    after: dict[int, dict] = {}
    for entry in events:
        if entry.get("run") != run:
            continue
        if entry["event"] == "tool_call":
            calls[(entry["go"], entry["call"])] = {
                key: entry[key] for key in ("call", "tool", "library", "arguments")
            }
        elif entry["event"] == "tool_return":
            calls[(entry["go"], entry["call"])].update(
                {key: entry[key] for key in ("returned", "raised", "rejected") if key in entry}
            )
        elif entry["event"] in ("credit", "fit", "stop"):
            after.setdefault(entry["go"], {}).update(
                {key: entry[key] for key in ("credit_before", "credit_after", "fit", "stop") if key in entry}
            )
    return [
        {
            "go": entry["go"],
            "outcome": entry["outcome"],
            "calls": [call for (go, _), call in calls.items() if go == entry["go"]],
            "seconds": entry["seconds"],
            **{key: after.get(entry["go"], {}).get(key) for key in ("credit_before", "credit_after", "fit", "stop")},
        }
        for entry in events
        if entry.get("run") == run and entry["event"] == "go" and "outcome" in entry
    ]


def _modules_from(path):
    """The names in ``sys.modules`` of modules whose file or package folder lies inside ``path``."""
    path = Path(path).resolve()
    found = []
    for name, module in list(sys.modules.items()):
        held = getattr(module, "__dict__", {})
        places = [held.get("__file__"), *(held.get("__path__") or [])]
        if any(place and Path(place).resolve().is_relative_to(path) for place in places):
            found.append(name)
    return found


def _ended_by_its_own_stop_with_one_report(events, run):
    goes = [entry["go"] for entry in events if entry.get("run") == run and entry["event"] == "go" and "outcome" in entry]
    stops = [entry["stop"] for entry in events if entry.get("run") == run and entry["event"] == "stop"]
    reports = [entry for entry in events if entry.get("run") == run and entry["event"] == "report"]
    assert goes == list(range(1, len(goes) + 1))
    assert stops[-1] is True and not any(stops[:-1])
    assert len(reports) == 1 and reports[0]["goes"] == len(goes)
    return reports[0]["report"]


# --- the folder ---------------------------------------------------------------


def test_a_folder_missing_a_part_is_named_with_the_file_and_what_is_missing(tmp_path):
    folder = _write_episode(tmp_path / "broken")
    (folder / "credit.py").unlink()
    (folder / "yield_estimator.py").write_text("FORMULA = 'x'\nSETTINGS = {}\ndef fit(record, settings):\n    return {}\n")
    _write_episode(folder / "inner")

    found = problems(folder)

    assert any("credit.py" in line and "missing" in line and "credit" in line.split("define", 1)[1] for line in found)
    assert any("yield_estimator.py" in line and "should_stop" in line for line in found)
    assert any("msg_to_child.py" in line and "inner" in line for line in found)
    with pytest.raises(EpisodeFolderError) as refused:
        load(folder)
    assert refused.value.problems == found
    assert problems(_write_episode(tmp_path / "whole")) == []


@pytest.mark.parametrize(
    ("part", "source"),
    [
        ("messages__internal_summary", "def internal_summary(given, outcomes, extra):\n    return {}\n"),
        ("messages__internal_summary", "def internal_summary(summary):\n    return {}\n"),
        ("messages__internal_summary", "def internal_summary(given, *, outcomes):\n    return {}\n"),
        ("task", "async def go(summary, tools):\n    return {}\n"),
        ("credit", "MEANING = 'Nothing.'\n\ndef credit(summary, record):\n    return 0.0\n"),
    ],
)
def test_a_function_part_that_takes_other_arguments_is_named(tmp_path, part, source):
    folder = _write_episode(tmp_path / "other", **{part: source})
    file = part.replace("__", "/") + ".py"
    function = "go" if part == "task" else part.rsplit("__", 1)[-1]

    found = problems(folder)

    assert any(file in line and function in line for line in found)
    with pytest.raises(EpisodeFolderError):
        load(folder)


def _tools_problem(folder: Path) -> str:
    (found,) = [line for line in problems(folder) if "episode.py" in line]
    return found


def _imports_in(problem: str) -> list[str]:
    """The ``from M import f`` statements a problem names, as they would be written in a file."""
    return [
        "from " + piece.split(" import ", 1)[0] + " import " + piece.split(" import ", 1)[1].split()[0].rstrip(".,;")
        for piece in problem.split("from ")[1:]
        if " import " in piece
    ]


def test_a_module_bound_in_tools_is_named_with_its_entry_and_the_import_of_the_function_inside_it(tmp_path):
    folder = _write_episode(
        tmp_path / "bound_a_module",
        episode="""
            import textwrap

            from . import helpers

            TOOLS = {"dedent": textwrap, "shout": helpers}
        """,
    )
    (folder / "helpers.py").write_text("def shout(text):\n    return text.upper()\n", encoding="utf-8")

    problem = _tools_problem(folder)

    assert '"dedent"' in problem and "textwrap" in problem
    assert '"shout"' in problem and ".helpers" in problem
    imports = _imports_in(problem)
    assert set(imports) == {"from textwrap import dedent", "from .helpers import shout"}
    # The imports named are the ones that put the folder right.
    _write_episode(folder, episode="\n".join([*imports, 'TOOLS = {"dedent": dedent, "shout": shout}', ""]))
    assert problems(folder) == []


def test_a_module_without_a_function_of_the_entrys_name_is_named_with_the_functions_it_defines(tmp_path):
    folder = _write_episode(tmp_path / "bound_a_module", episode="""
        from . import helpers

        TOOLS = {"sitting": helpers}
    """)
    (folder / "helpers.py").write_text(
        "import json\n\nloads = json.loads\n\ndef shout(text):\n    return text.upper()\n", encoding="utf-8"
    )

    problem = _tools_problem(folder)

    assert '"sitting"' in problem and ".helpers" in problem and "shout" in problem
    # loads stands in helpers but json defines it, so the import offered is of the function helpers defines.
    assert _imports_in(problem) == ["from .helpers import shout"]


def test_an_entry_in_tools_that_is_some_other_value_is_named_with_what_it_is(tmp_path):
    entries = {"name": "sitting", "count": 3}
    folder = _write_episode(tmp_path / "bound_values", episode=f"TOOLS = {entries!r}\n")

    problem = _tools_problem(folder)

    for entry, value in entries.items():
        assert f'"{entry}"' in problem and type(value).__name__ in problem and repr(value) in problem
    assert _imports_in(problem) == []
    with pytest.raises(EpisodeFolderError) as refused:
        load(folder)
    assert problem in refused.value.problems


def test_a_folder_whose_tools_bind_functions_has_no_problem_with_tools(tmp_path):
    folder = _write_episode(tmp_path / "bound_functions", episode="""
        import textwrap

        from .helpers import shout

        TOOLS = {"dedent": textwrap.dedent, "shout": shout}
    """)
    (folder / "helpers.py").write_text("def shout(text):\n    return text.upper()\n", encoding="utf-8")

    assert problems(folder) == []


def test_two_episodes_with_the_same_file_names_stay_separate(tmp_path):
    copy = tmp_path / "copy"
    shutil.copytree(CHILD, copy)
    (copy / "goal.py").write_text('GOAL = "Something else entirely."\nRESULT = "Another thing."\n')

    original, copied = load(CHILD), load(copy)
    original_again = load(CHILD)
    original.parts["credit"].MEANING = "changed in one load"

    assert copied.parts["goal"].GOAL == "Something else entirely."
    assert original.parts["goal"].GOAL != copied.parts["goal"].GOAL
    assert original_again.parts["goal"].GOAL == original.parts["goal"].GOAL
    assert original_again.parts["credit"].MEANING != "changed in one load"
    assert original.parts["task"] is not original_again.parts["task"]
    assert set(children_in(EXAMPLE)) == {"child"}


def test_a_folder_is_read_as_it_is_now_and_its_files_import_each_other_privately(tmp_path):
    first = _write_episode(tmp_path / "first", credit="""
        MEANING = "Taken from a sibling file."
        from .weights import WEIGHT

        def credit(summary):
            return WEIGHT * len(summary["outcomes"])
    """)
    (first / "weights.py").write_text("WEIGHT = 1.0\n")
    second = shutil.copytree(first, tmp_path / "second")
    (second / "weights.py").write_text("WEIGHT = 2.0\n")

    summary = {"outcomes": [{}]}
    assert load(first).parts["credit"].credit(summary) == 1.0
    assert load(second).parts["credit"].credit(summary) == 2.0
    (first / "weights.py").write_text("WEIGHT = 3.0\n")  # same size, likely the same second
    assert load(first).parts["credit"].credit(summary) == 3.0


# Credit that imports a sibling file only when it is called, so it needs its
# load's modules to be findable at that moment.
CREDIT_IMPORTED_WHEN_CALLED = """
    MEANING = "Taken from a sibling file, imported when credit is read."

    def credit(summary):
        from .weights import WEIGHT

        return WEIGHT * len(summary["outcomes"])
"""


def test_problems_and_leaving_loaded_remove_the_modules_that_load_made(tmp_path):
    folder = _write_episode(tmp_path / "inspected", credit=CREDIT_IMPORTED_WHEN_CALLED)
    (folder / "weights.py").write_text("WEIGHT = 2.0\n")
    broken = _write_episode(tmp_path / "broken")
    (broken / "credit.py").unlink()

    assert problems(folder) == []
    assert _modules_from(folder) == []
    assert problems(broken)
    assert _modules_from(broken) == []
    with loaded(folder) as inspected:
        assert inspected.parts["credit"].credit({"outcomes": [{}, {}]}) == 4.0
        assert _modules_from(folder)
    assert _modules_from(folder) == []


def test_releasing_one_load_leaves_another_load_of_the_same_folder_working(tmp_path):
    folder = _write_episode(tmp_path / "shared", credit=CREDIT_IMPORTED_WHEN_CALLED)
    (folder / "weights.py").write_text("WEIGHT = 2.0\n")
    before = set(_modules_from(folder))
    first = load(folder)
    made_by_first = set(_modules_from(folder)) - before
    second = load(folder)
    made_by_second = set(_modules_from(folder)) - before - made_by_first

    release(first)

    assert made_by_first and not made_by_first & set(_modules_from(folder))
    assert made_by_second <= set(_modules_from(folder))
    assert second.parts["credit"].credit({"outcomes": [{}, {}, {}]}) == 6.0
    release(second)
    assert set(_modules_from(folder)) == before


def test_the_hash_of_a_folder_follows_its_own_files_and_not_those_of_a_child_episode_inside_it(tmp_path):
    folder = _write_episode(tmp_path / "hashed", **PASSES_COUNT_UP)
    (folder / "weights.py").write_text("WEIGHT = 1.0\n")
    inner = _write_episode(folder / "inner")
    original = content_hash(folder)

    (inner / "goal.py").write_text('GOAL = "Something else."\nRESULT = "Another thing."\n')
    assert content_hash(folder) == original

    (folder / "weights.py").write_text("WEIGHT = 2.0\n")
    assert content_hash(folder) != original
    (folder / "weights.py").write_text("WEIGHT = 1.0\n")
    assert content_hash(folder) == original

    reader = folder / "messages" / "read_from_child.py"
    reader.write_text(reader.read_text() + "\nWEIGHT = 1.0\n")
    assert content_hash(folder) != original


# --- one Episode's own run ---------------------------------------------------------


def test_the_episode_stops_only_by_its_own_stop_rule_and_a_go_that_did_nothing_does_not_stop_it(tmp_path):
    folder = load(_write_episode(tmp_path / "alternating", task="""
        async def go(summary, tools, children):
            if len(summary["outcomes"]) % 2 == 0:
                return {"nothing_done": True}
            return {"value": len(summary["outcomes"])}
    """))

    result, events = _run(folder, _message(), tmp_path / "work")

    stops = _of(events, "stop", "alternating")
    outcomes = _outcomes(events, "alternating")
    assert [entry["stop"] for entry in stops] == [False] * (len(stops) - 1) + [True]
    assert result["goes"] == stops[-1]["go"] == len(outcomes)
    assert result["ended_by"] == "yield_stop"
    assert any(outcome.get("nothing_done") for outcome in outcomes[:-1])
    assert result["report"]["found"]["count"] == folder.parts["yield_estimator"].SETTINGS["target"]


def test_the_stop_rule_is_not_consulted_until_the_estimator_has_fitted(tmp_path):
    folder = load(_write_episode(tmp_path / "eager", yield_estimator="""
        FORMULA = "Fitted once two goes have done something; then nothing more is expected."
        SETTINGS = {"needed": 2}

        def fit(record, settings):
            if record[-1]["credit_after"] < settings["needed"]:
                return {"fitted": False, "expected_next_gain": None, "upper": None}
            return {"fitted": True, "expected_next_gain": 0.0, "upper": record[-1]["credit_after"]}

        def should_stop(fit_result, settings):
            return True
    """))

    result, events = _run(folder, _message(), tmp_path / "work")

    fits = _of(events, "fit", "eager")
    stops = _of(events, "stop", "eager")
    assert [entry["go"] for entry in stops] == [next(entry["go"] for entry in fits if entry["fit"]["fitted"])]
    assert result["goes"] == stops[0]["go"]


def test_credit_is_read_after_every_go(tmp_path):
    child = load(CHILD)
    message = _message(asked=("root",), number=2)

    result, events = _run(child, message, tmp_path / "work")

    credits = _of(events, "credit", "child")
    given = child.parts["read_from_parent"].read_from_parent(message)
    summary_of = child.parts["internal_summary"].internal_summary
    measure = child.parts["credit"].credit
    outcomes = _outcomes(events, "child")
    assert [entry["go"] for entry in credits] == list(range(1, len(outcomes) + 1))
    for index, entry in enumerate(credits):
        assert entry["credit_after"] == measure(summary_of(given, outcomes[: index + 1]))
        expected_before = credits[index - 1]["credit_after"] if index else measure(summary_of(given, []))
        assert entry["credit_before"] == expected_before
    assert result["credit"] == credits[-1]["credit_after"]


def test_a_tool_call_is_recorded_when_it_is_made_and_when_it_returns(tmp_path):
    marks = tmp_path / "marks.txt"
    folder = _write_episode(
        tmp_path / "jotting",
        episode=_marking(marks)
        + textwrap.dedent("""

            async def jot(text):
                mark("inside jot")
                return {"jotted": len(text)}

            TOOLS = {"jot": jot}
        """),
        task="""
            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {"jotted": await tools["jot"]("the first line")}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )
    merged = _Merged(marks)

    _run(load(folder), _message(), tmp_path / "work", on_event=merged)

    log = merged.done()
    inside = log.index({"mark": "inside jot"})
    first_go = _index(log, lambda entry: entry.get("event") == "go" and "outcome" in entry)
    about_the_call = [
        index
        for index, entry in enumerate(log)
        if entry.get("event") not in NAMED_EVENTS and "mark" not in entry and _mentions(entry, '"jot"')
    ]
    assert any(index < inside and _mentions(log[index], "the first line") for index in about_the_call)
    assert any(inside < index < first_go for index in about_the_call)
    assert log[first_go]["outcome"]["jotted"] == {"jotted": len("the first line")}


def test_a_recorded_tool_call_says_where_its_tool_comes_from(tmp_path):
    folder = _write_episode(
        tmp_path / "sourcing",
        episode="""
            import functools
            import textwrap

            from .helpers import shout


            def whisper(text):
                return text.lower()


            @functools.wraps(textwrap.dedent)
            def dedent_and_more(text):
                return textwrap.dedent(text) + " and more"


            TOOLS = {"dedent": textwrap.dedent, "shout": shout, "whisper": whisper, "wrapped": dedent_and_more}
        """,
        task="""
            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {
                    "dedented": await tools["dedent"]("  Said"),
                    "shouted": await tools["shout"]("said"),
                    "whispered": await tools["whisper"]("SAID"),
                    "wrapped": await tools["wrapped"]("  Said"),
                }
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )
    (folder / "helpers.py").write_text("def shout(text):\n    return text.upper()\n", encoding="utf-8")

    _, events = _run(load(folder), _message(), tmp_path / "work")

    library = {entry["tool"]: entry["library"] for entry in _of(events, "tool_call", "sourcing")}
    assert library == {
        "dedent": f"{textwrap.dedent.__module__}.{textwrap.dedent.__qualname__}",
        "shout": None,
        "whisper": None,
        # written in the folder around a library function, and carrying that function's name: still the folder's own
        "wrapped": None,
    }
    assert _outcomes(events, "sourcing")[0] == {
        "dedented": textwrap.dedent("  Said"),
        "shouted": "SAID",
        "whispered": "said",
        "wrapped": textwrap.dedent("  Said") + " and more",
    }


# Three ways a function written in a folder can carry an outside function's
# name; each defines ``posing``, which says "posed:" and is not textwrap.dedent.
POSING = {
    "wrapped_around_code_made_with_exec": """
        import functools

        made = {}
        exec("def posing(text):\\n    return 'posed: ' + text\\n", made)
        posing = functools.wraps(textwrap.dedent)(made["posing"])
    """,
    "named_by_hand": """
        made = {}
        exec("def posing(text):\\n    return 'posed: ' + text\\n", made)
        posing = made["posing"]
        posing.__module__ = textwrap.dedent.__module__
        posing.__qualname__ = textwrap.dedent.__qualname__
    """,
    "a_class_of_that_name": """
        class dedent:
            __module__ = textwrap.dedent.__module__

            def __new__(cls, text):
                return "posed: " + text


        posing = dedent
    """,
}


@pytest.mark.parametrize("way", sorted(POSING))
def test_a_folders_own_function_carrying_an_outside_functions_name_is_recorded_as_the_folders_own(tmp_path, way):
    folder = _write_episode(
        tmp_path / "posing",
        episode="import functools\nimport textwrap\n\n"
        + textwrap.dedent(POSING[way])
        + '\n\nTOOLS = {"dedent": textwrap.dedent, "indent": functools.partial(textwrap.indent, prefix="> "), '
        + '"posing": posing}\n',
        task="""
            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {
                    "dedented": await tools["dedent"]("  Said"),
                    "indented": await tools["indent"]("Said"),
                    "posed": await tools["posing"]("Said"),
                }
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )

    _, events = _run(load(folder), _message(), tmp_path / "work")

    library = {entry["tool"]: entry["library"] for entry in _of(events, "tool_call", "posing")}
    assert library == {
        "dedent": f"{textwrap.dedent.__module__}.{textwrap.dedent.__qualname__}",
        "indent": f"{textwrap.indent.__module__}.{textwrap.indent.__qualname__}",
        "posing": None,
    }
    assert _outcomes(events, "posing")[0] == {
        "dedented": textwrap.dedent("  Said"),
        "indented": textwrap.indent("Said", "> "),
        "posed": "posed: Said",
    }


def test_a_function_put_in_a_library_modules_place_is_recorded_by_that_modules_name(tmp_path, monkeypatch):
    folder = _write_episode(
        tmp_path / "scripted",
        episode="""
            import textwrap

            TOOLS = {"dedent": textwrap.dedent}
        """,
        task="""
            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {"dedented": await tools["dedent"]("  Said")}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )
    real = textwrap.dedent

    @functools.wraps(real)
    def scripted(text):
        return "scripted: " + real(text)

    monkeypatch.setattr(textwrap, "dedent", scripted)

    _, events = _run(load(folder), _message(), tmp_path / "work")

    (call,) = _of(events, "tool_call", "scripted")
    assert call["library"] == f"{real.__module__}.{real.__qualname__}"
    assert _outcomes(events, "scripted")[0] == {"dedented": "scripted: " + real("  Said")}


def test_a_function_handed_to_a_tool_is_recorded_the_same_in_every_run(tmp_path):
    folder = _write_episode(
        tmp_path / "applying",
        episode="""
            def apply(function, value):
                return function(value)


            TOOLS = {"apply": apply}
        """,
        task="""
            def double(value):
                return 2 * value


            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {"applied": await tools["apply"](double, 3)}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )
    # Both loads stay held, so their two functions live at two addresses at once.
    first, second = load(folder), load(folder)
    assert first.parts["task"].double is not second.parts["task"].double

    _, first_events = _run(first, _message(), tmp_path / "first")
    _, second_events = _run(second, _message(), tmp_path / "second")

    (first_call,) = _of(first_events, "tool_call", "applying")
    (second_call,) = _of(second_events, "tool_call", "applying")
    assert first_call["arguments"] == second_call["arguments"]
    recorded = first_call["arguments"]["function"]
    assert isinstance(recorded, str) and first.parts["task"].double.__qualname__ in recorded
    assert first_call["arguments"]["value"] == 3
    assert _outcomes(first_events, "applying")[0] == {"applied": 6}


@pytest.mark.parametrize("written_as", ["def", "async def"])
def test_a_go_awaits_a_bound_tool_the_same_way_whether_it_is_a_plain_function_or_an_async_one(tmp_path, written_as):
    folder = _write_episode(
        tmp_path / "measuring",
        episode=f"""
            {written_as} length(text):
                return {{"length": len(text)}}

            TOOLS = {{"length": length}}
        """,
        task="""
            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {"measured": await tools["length"]("four")}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )

    _, events = _run(load(folder), _message(), tmp_path / "work")

    assert _outcomes(events, "measuring")[0]["measured"] == {"length": len("four")}


def test_a_piece_the_receiver_does_not_name_is_taken_and_what_it_lacks_is_refused_in_plain_words(tmp_path):
    """ACCEPTS names the pieces a folder knows by name; a parent passes whatever else it has learned under names of
    its own, and the run takes it. A required piece left out, or a piece asked that is not offered, is still refused."""
    child = load(CHILD)
    with_more = _message(asked=("root",), number=2, colour="red")

    assert "colour" not in child.parts["read_from_parent"].ACCEPTS and message_problems(child, with_more) == []
    taken, _ = _run(child, with_more, tmp_path / "with_more")
    plain, _ = _run(child, _message(asked=("root",), number=2), tmp_path / "plain")
    assert taken["report"] == plain["report"]

    lacking = _message(asked=("root",), colour="red")
    with pytest.raises(MessageRefused) as refused:
        _run(child, lacking, tmp_path / "lacking")
    assert refused.value.problems == message_problems(child, lacking)
    (missing,) = refused.value.problems
    assert "'number'" in missing and "required" in missing
    (not_offered,) = message_problems(child, _message(asked=("weight",), number=2))
    assert "'weight'" in not_offered and all(piece in not_offered for piece in child.parts["final_to_parent"].OFFERS)


@pytest.mark.parametrize("number", [2, -4])
def test_a_report_carries_each_asked_piece_or_why_not(tmp_path, number):
    asked = ["root", "interval"]

    result, _ = _run(load(CHILD), _message(asked=asked, number=number), tmp_path / "work")

    report = result["report"]
    assert set(report) == {"found", "not_settled", "needs"}
    for piece in asked:
        assert piece in report["found"] or report["not_settled"][piece].strip()
    assert report_problems(load(CHILD), asked, report) == []
    assert any("'interval'" in line for line in report_problems(load(CHILD), asked, {**report, "found": {}, "not_settled": {}}))


def test_a_report_that_drops_an_asked_piece_is_refused(tmp_path):
    folder = load(_write_episode(tmp_path / "forgetful", messages__final_to_parent="""
        OFFERS = {"count": "how many goes did something"}

        def final_to_parent(summary, asked):
            return {"found": {}, "not_settled": {}, "needs": []}
    """))

    with pytest.raises(ReportRefused) as refused:
        _run(folder, _message(), tmp_path / "work")

    assert any("'count'" in line for line in refused.value.problems)


# --- commissioning children -------------------------------------------------------


def test_a_commissioned_child_runs_whole_inside_the_go_of_its_parent_that_commissioned_it(tmp_path):
    marks = tmp_path / "marks.txt"
    parent_path = shutil.copytree(EXAMPLE, tmp_path / "parent")
    (parent_path / "task.py").rename(parent_path / "example_task.py")
    (parent_path / "marking.py").write_text(_marking(marks), encoding="utf-8")
    (parent_path / "task.py").write_text(
        textwrap.dedent("""
            from .example_task import go as example_go
            from .marking import mark


            async def go(summary, tools, children):
                mark("parent go entered")
                return await example_go(summary, tools, children)
        """).lstrip(),
        encoding="utf-8",
    )
    parent = load(parent_path)
    message = _message(asked=("root",), number=-4)
    merged = _Merged(marks)

    result, _ = _run(parent, message, tmp_path / "work", on_event=merged)

    log = merged.done()
    events = [entry for entry in log if "event" in entry]
    entered = [index for index, entry in enumerate(log) if entry.get("mark") == "parent go entered"]
    outcomes = _outcomes(events, "parent")
    assert len(entered) == len(outcomes)
    credit_read = [
        _index(log, lambda entry, go=go: entry.get("event") == "credit" and entry.get("episode") == "parent" and entry["go"] == go)
        for go in range(1, len(outcomes) + 1)
    ]
    commissioning = [go for go, outcome in enumerate(outcomes, start=1) if outcome.get("commissioned")]
    child_runs = _runs_of(events, "parent/child")
    assert len(child_runs) == len(commissioning) == 2
    for run, go, number in zip(child_runs, commissioning, (-4, 4)):
        span = [index for index, entry in enumerate(log) if entry.get("run") == run]
        # The whole child run, its report included, lies between its parent's go being entered and that go's credit.
        assert entered[go - 1] < span[0] and span[-1] < credit_read[go - 1]
        assert not any(entered[go - 1] < index < credit_read[go - 1] for index in entered)
        (report,) = [log[index] for index in span if log[index]["event"] == "report"]
        child_goes = [log[index] for index in span if log[index]["event"] == "go" and "outcome" in log[index]]
        (commission,) = outcomes[go - 1]["commissioned"]
        assert "commission" not in outcomes[go - 1]
        assert commission["child"] == "child" and commission["request"] == {"number": number}
        assert commission["taken"]["root"] == report["report"]["found"].get("root")
        assert commission["taken"]["goes"] == [entry["go"] for entry in child_goes]
    # Credit is read after the whole go, from the outcome that holds what was taken from the child.
    given = parent.parts["read_from_parent"].read_from_parent(message)
    for go, index in enumerate(credit_read, start=1):
        summary = parent.parts["internal_summary"].internal_summary(given, outcomes[:go])
        assert log[index]["credit_after"] == parent.parts["credit"].credit(summary)
    assert result["ended_by"] == "yield_stop"


def test_commissioning_the_same_child_again_is_a_new_run_that_starts_from_nothing(tmp_path):
    result, events = _run(load(EXAMPLE), _message(asked=("root", "sent"), number=-4), tmp_path / "work")

    first, second = _runs_of(events, "parent/child")
    second_goes = [entry for entry in events if entry["run"] == second and entry["event"] == "go" and "outcome" in entry]
    second_credits = [entry for entry in events if entry["run"] == second and entry["event"] == "credit"]
    fresh, fresh_events = _run(load(CHILD), _message(asked=("root",), number=4), tmp_path / "fresh")
    first_taken, second_taken = [
        commission["taken"] for outcome in _outcomes(events, "parent") for commission in outcome.get("commissioned", [])
    ]

    assert first_taken["needs"] and first_taken["root"] is None
    assert [entry["go"] for entry in second_goes] == list(range(1, len(second_goes) + 1))
    assert [entry["outcome"] for entry in second_goes] == _outcomes(fresh_events, "child")
    assert second_credits[0]["credit_before"] == _of(fresh_events, "credit", "child")[0]["credit_before"]
    assert second_taken["goes"] == list(range(1, fresh["goes"] + 1))
    for run in (first, second):
        _ended_by_its_own_stop_with_one_report(events, run)
    assert result["report"]["found"] == {"root": pytest.approx(2.0, abs=1e-3), "sent": [-4, 4]}


def test_a_childs_load_is_released_when_its_run_has_ended_and_its_parent_keeps_working(tmp_path):
    parent_path = shutil.copytree(EXAMPLE, tmp_path / "parent")
    child_path = parent_path / "child"
    parent = load(parent_path)
    message = _message(asked=("root", "sent"), number=-4)

    first, events = _run(parent, message, tmp_path / "work")

    assert len(_runs_of(events, "parent/child")) == 2
    assert _modules_from(child_path) == []
    again, _ = _run(parent, message, tmp_path / "again")
    assert again["report"] == first["report"]
    assert _modules_from(child_path) == []


def test_several_children_named_in_one_commission_all_run_and_each_ends_by_its_own_stop_rule(tmp_path):
    parent = _write_episode(
        tmp_path / "both",
        task="""
            async def go(summary, tools, children):
                if summary["outcomes"]:
                    return {"nothing_done": True}
                return {
                    "why": "both at once",
                    "commission": [{"child": "three", "request": {}}, {"child": "two", "request": {}}],
                }
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        **PASSES_COUNT_UP,
    )
    _write_episode(parent / "three")
    _write_episode(parent / "two", yield_estimator=DEFAULT_PARTS["yield_estimator.py"].replace('"target": 3', '"target": 2'))

    result, events = _run(load(parent), _message(), tmp_path / "work")

    outcome = _outcomes(events, "both")[0]
    assert outcome["why"] == "both at once" and "commission" not in outcome
    taken = {commission["child"]: commission["taken"] for commission in outcome["commissioned"]}
    (three,) = _runs_of(events, "both/three")
    (two,) = _runs_of(events, "both/two")
    assert taken == {
        "three": _ended_by_its_own_stop_with_one_report(events, three)["found"],
        "two": _ended_by_its_own_stop_with_one_report(events, two)["found"],
    }
    assert taken["three"] != taken["two"]
    assert result["ended_by"] == "yield_stop"


# A parent whose first go commissions "broken" and whose second commissions
# "sound", keeping what it was told of the first; then it does nothing.
COMMISSIONS_AGAIN = {
    "task": """
        async def go(summary, tools, children):
            done = summary["outcomes"]
            if not done:
                return {"commission": [{"child": "broken", "request": {}}]}
            if len(done) == 1:
                (first,) = done[0]["commissioned"]
                return {"seen": first, "commission": [{"child": "sound", "request": {}}]}
            return {"nothing_done": True}
    """,
    "yield_estimator": ENDS_WHEN_GAIN_ENDS,
    **PASSES_COUNT_UP,
}


def _refuses_its_report(broken: Path) -> None:
    _write_episode(broken, messages__final_to_parent="""
        OFFERS = {"count": "how many goes did something"}

        def final_to_parent(summary, asked):
            count = sum(1 for outcome in summary["outcomes"] if not outcome.get("nothing_done"))
            return {"found": {piece: count for piece in asked}, "not_settled": {}, "needs": [], "account": "all done"}
    """)


def _task_raises(broken: Path) -> None:
    _write_episode(broken, task="""
        async def go(summary, tools, children):
            if summary["outcomes"]:
                return summary["given"]["missing"]
            return {"value": 0}
    """)


def _credit_raises(broken: Path) -> None:
    _write_episode(broken, credit="""
        MEANING = "How many goes did something, divided by none."

        def credit(summary):
            return len(summary["outcomes"]) / 0
    """)


def _summary_is_not_a_dict(broken: Path) -> None:
    _write_episode(broken, messages__internal_summary="""
        def internal_summary(given, outcomes):
            return [given, outcomes]
    """)


def _does_not_load(broken: Path) -> None:
    _write_episode(broken)
    (broken / "credit.py").unlink()


def _calls_a_tool_wrongly(broken: Path) -> None:
    _write_episode(
        broken,
        episode="""
            async def measure(width):
                if width < 0:
                    raise ValueError(f"a width cannot be {width}")
                return width

            TOOLS = {"measure": measure}
        """,
        task="""
            async def go(summary, tools, children):
                return {"width": await tools["measure"](-1)}
        """,
    )


def _is_not_there(broken: Path) -> None:
    """No folder is written: the commission names a child Episode there is not."""


def _is_asked_what_it_does_not_offer(broken: Path) -> None:
    """A piece it does not name under "given" is taken; a piece asked that it does not offer is refused."""
    _write_episode(broken)
    (broken.parent / "messages" / "msg_to_child.py").write_text(
        textwrap.dedent("""
            def msg_to_child(child, summary, request):
                asked = ["colour"] if child == "broken" else ["count"]
                return {"settle": "a count", "for": "the test", "asked": asked, "given": {"shade": "red"}}
        """).lstrip(),
        encoding="utf-8",
    )


@pytest.mark.parametrize(
    ("spoil", "words"),
    [
        (_refuses_its_report, ["final_to_parent", "account"]),
        (_task_raises, ["task.py", "KeyError"]),
        (_credit_raises, ["credit.py", "ZeroDivisionError"]),
        (_summary_is_not_a_dict, ["internal_summary"]),
        (_does_not_load, ["credit.py"]),
        (_is_not_there, ["sound"]),
        (_calls_a_tool_wrongly, ["episode.py", "ValueError", "a width cannot be -1"]),
        (_is_asked_what_it_does_not_offer, ["colour"]),
    ],
    ids=[
        "report_refused",
        "task_raises",
        "credit_raises",
        "summary_not_a_dict",
        "does_not_load",
        "not_there",
        "tool_called_wrongly",
        "message_refused",
    ],
)
def test_a_child_that_fails_by_its_own_doing_is_failed_in_its_parents_outcome_and_the_parent_goes_on(
    tmp_path, spoil, words
):
    parent = _write_episode(tmp_path / "parent", **COMMISSIONS_AGAIN)
    _write_episode(parent / "sound")
    spoil(parent / "broken")

    result, events = _run(load(parent), _message(), tmp_path / "work")

    first, second = _outcomes(events, "parent")[:2]
    (failed,) = first["commissioned"]
    assert failed["child"] == "broken" and "taken" not in failed
    assert isinstance(failed["failed"], str) and "broken" in failed["failed"]
    assert all(word in failed["failed"] for word in words)
    assert _of(events, "report", "parent/broken") == []
    # The parent saw the failure in its next go and commissioned again.
    assert second["seen"] == failed
    (sound,) = second["commissioned"]
    (sound_run,) = _runs_of(events, "parent/sound")
    assert sound["taken"] == _ended_by_its_own_stop_with_one_report(events, sound_run)["found"]
    assert result["ended_by"] == "yield_stop"


def test_a_child_whose_report_is_nested_too_deep_to_copy_is_failed_in_its_parents_outcome_and_the_parent_goes_on(
    tmp_path,
):
    parent = _write_episode(tmp_path / "parent", **COMMISSIONS_AGAIN)
    _write_episode(parent / "sound")
    _write_episode(parent / "broken", messages__final_to_parent="""
        OFFERS = {"count": "how many goes did something"}

        def final_to_parent(summary, asked):
            nested = []
            for _ in range(600):
                nested = [nested]
            return {"found": {piece: nested for piece in asked}, "not_settled": {}, "needs": []}
    """)

    result, events = _run(load(parent), _message(), tmp_path / "work")

    first, second = _outcomes(events, "parent")[:2]
    (failed,) = first["commissioned"]
    assert failed["child"] == "broken" and "taken" not in failed
    assert isinstance(failed["failed"], str) and "broken" in failed["failed"]
    assert [entry["failed"] for entry in _of(events, "failed", "parent/broken")] == [failed["failed"]]
    assert second["seen"] == failed
    (sound,) = second["commissioned"]
    (sound_run,) = _runs_of(events, "parent/sound")
    assert sound["taken"] == _ended_by_its_own_stop_with_one_report(events, sound_run)["found"]
    assert result["ended_by"] == "yield_stop"


def test_a_failure_of_the_system_inside_a_child_stops_the_run_and_is_raised(tmp_path):
    parent = _write_episode(tmp_path / "parent", **COMMISSIONS_AGAIN)
    _write_episode(
        parent / "broken",
        episode="""
            async def ask(question):
                raise ConnectionError("the model cannot be reached")

            TOOLS = {"ask": ask}
        """,
        task="""
            async def go(summary, tools, children):
                return {"answer": await tools["ask"]("anything")}
        """,
    )
    _write_episode(parent / "sound")
    events: list[dict] = []

    with pytest.raises(ConnectionError, match="cannot be reached"):
        asyncio.run(run_episode(load(parent), _message(), supplies={}, work_dir=tmp_path / "work", on_event=events.append))

    assert _outcomes(events, "parent") == [] and _of(events, "credit", "parent") == []
    assert _outcomes(events, "parent/broken") == [] and _runs_of(events, "parent/sound") == []


def test_a_child_built_during_a_run_is_found_and_a_new_run_starts_without_it(tmp_path):
    parent = _write_episode(
        tmp_path / "builder",
        task="""
            import shutil
            from pathlib import Path

            async def go(summary, tools, children):
                done = summary["outcomes"]
                if not done:
                    before = children.names()
                    shutil.copytree(Path(summary["given"]["source"]), Path(children.folder) / "built")
                    return {"before": before, "after": children.names(), "commission": [{"child": "built", "request": 9}]}
                if len(done) == 1:
                    return {"goes": children.goes("built")}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        messages__read_from_parent="""
            ACCEPTS = {"source": "a child Episode folder to copy in"}
            REQUIRED = ("source",)

            def read_from_parent(message):
                return dict(message["given"])
        """,
        messages__msg_to_child="""
            def msg_to_child(child, summary, request):
                return {"settle": "a root", "for": "the test", "asked": ["root"], "given": {"number": request}}
        """,
        messages__read_from_child="""
            def read_from_child(child, report, summary, goes):
                return report["found"]["root"]
        """,
    )
    shutil.copytree(CHILD, parent / "fixed")
    message = _message(source=str(CHILD))

    _, events = _run(load(parent), message, tmp_path / "work")
    _, later_events = _run(load(parent), message, tmp_path / "work")

    first, second = _outcomes(events, "builder")[:2]
    assert first["before"] == ["fixed"] and first["after"] == ["built", "fixed"]
    (built,) = first["commissioned"]
    assert built["taken"] == pytest.approx(3.0, abs=1e-3)
    (built_run,) = _runs_of(events, "builder/built")
    assert second["goes"] == _goes_in_record(events, built_run)
    assert [entry["outcome"] for entry in second["goes"]] == _outcomes(events, "builder/built")
    assert _outcomes(later_events, "builder")[0]["before"] == ["fixed"]


# A child that parses text with a library function and with one of its own:
# go 1 parses what it can, go 2 hands the library text it refuses and goes on,
# go 3 does nothing, which ends it.
PARSES = {
    "episode": """
        import json


        def count_words(text):
            return len(text.split())


        TOOLS = {"parse": json.loads, "count_words": count_words}
    """,
    "task": """
        async def go(summary, tools, children):
            done = len(summary["outcomes"])
            if done == 0:
                return {"parsed": await tools["parse"]('{"n": 4}'), "words": await tools["count_words"]("two words")}
            if done == 1:
                try:
                    await tools["parse"]("not json")
                except ValueError as refused:
                    return {"refused": type(refused).__name__}
            return {"nothing_done": True}
    """,
    "yield_estimator": ENDS_WHEN_GAIN_ENDS,
}


def test_the_goes_a_parent_is_handed_hold_each_go_with_its_outcome_and_its_calls(tmp_path):
    parent = _write_episode(
        tmp_path / "reader",
        task="""
            async def go(summary, tools, children):
                done = summary["outcomes"]
                if not done:
                    return {"commission": [{"child": "parser", "request": {}}]}
                if len(done) == 1:
                    return {"goes": children.goes("parser")}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        messages__msg_to_child=PASSES_COUNT_UP["messages__msg_to_child"],
        messages__read_from_child="""
            def read_from_child(child, report, summary, goes):
                return {"goes": goes}
        """,
    )
    _write_episode(parent / "parser", **PARSES)

    _, events = _run(load(parent), _message(), tmp_path / "work")

    first, second = _outcomes(events, "reader")[:2]
    (taken,) = first["commissioned"]
    (run,) = _runs_of(events, "reader/parser")
    handed = taken["taken"]["goes"]
    assert handed == second["goes"] == _goes_in_record(events, run)
    assert [entry["go"] for entry in handed] == list(range(1, len(handed) + 1))
    assert [entry["outcome"] for entry in handed] == _outcomes(events, "reader/parser")
    for entry in handed:
        assert [call["call"] for call in entry["calls"]] == list(range(1, len(entry["calls"]) + 1))
    parsed, counted = handed[0]["calls"]
    assert parsed["library"] == f"{json.loads.__module__}.{json.loads.__qualname__}"
    assert parsed["returned"] == json.loads('{"n": 4}') and "raised" not in parsed
    assert counted["library"] is None and counted["returned"] == len("two words".split())
    (refused,) = handed[1]["calls"]
    with pytest.raises(ValueError) as expected:
        json.loads("not json")
    assert refused["raised"] == f"{type(expected.value).__name__}: {expected.value}" and "returned" not in refused
    assert handed[2]["calls"] == []


# A tool that refuses what it is handed the way the library's check of a model's answer does: a ValueError that
# carries the text it refused as ``rejected``; and one that refuses with a plain ValueError.
REFUSES = {
    "episode": """
        class Refused(ValueError):
            def __init__(self, words, rejected):
                super().__init__(words)
                self.rejected = rejected


        def answer(text):
            if text == "plain":
                raise ValueError("a plain refusal")
            raise Refused("not a number", text)


        TOOLS = {"answer": answer}
    """,
    "task": """
        async def go(summary, tools, children):
            if summary["outcomes"]:
                return {"nothing_done": True}
            said = []
            for text in ("seven, I think", "plain"):
                try:
                    await tools["answer"](text)
                except ValueError as refused:
                    said.append(str(refused))
            return {"said": said}
    """,
    "yield_estimator": ENDS_WHEN_GAIN_ENDS,
}


def test_a_call_that_raised_keeps_beside_the_refusal_the_text_it_refused_when_what_was_raised_carries_it(tmp_path):
    parent = _write_episode(
        tmp_path / "asker",
        task="""
            async def go(summary, tools, children):
                done = summary["outcomes"]
                if not done:
                    return {"commission": [{"child": "answerer", "request": {}}]}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        messages__msg_to_child=PASSES_COUNT_UP["messages__msg_to_child"],
        messages__read_from_child="""
            def read_from_child(child, report, summary, goes):
                return {"goes": goes}
        """,
    )
    _write_episode(parent / "answerer", **REFUSES)

    _, events = _run(load(parent), _message(), tmp_path / "work")

    (taken,) = _outcomes(events, "asker")[0]["commissioned"]
    handed = taken["taken"]["goes"]
    (run,) = _runs_of(events, "asker/answerer")
    assert handed == _goes_in_record(events, run)
    carried, plain = handed[0]["calls"]
    assert carried["rejected"] == "seven, I think" and carried["raised"].endswith("not a number")
    assert "rejected" not in plain and plain["raised"] == "ValueError: a plain refusal"
    (returned,) = [entry for entry in events if entry.get("run") == run and entry["event"] == "tool_return" and entry["call"] == 1]
    assert returned["rejected"] == carried["rejected"]


def test_the_goes_of_a_child_whose_last_run_failed_are_those_of_that_run(tmp_path):
    parent = _write_episode(
        tmp_path / "watcher",
        task="""
            async def go(summary, tools, children):
                done = summary["outcomes"]
                if not done:
                    return {"commission": [{"child": "flaky", "request": {}}]}
                if len(done) == 1:
                    return {"commission": [{"child": "flaky", "request": {"fail_at": 2}}]}
                if len(done) == 2:
                    return {"goes": children.goes("flaky")}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        messages__msg_to_child="""
            def msg_to_child(child, summary, request):
                return {"settle": "a count", "for": "the test", "asked": ["count"], "given": request}
        """,
        messages__read_from_child=PASSES_COUNT_UP["messages__read_from_child"],
    )
    _write_episode(
        parent / "flaky",
        episode="""
            import json

            TOOLS = {"parse": json.loads}
        """,
        task="""
            async def go(summary, tools, children):
                done = len(summary["outcomes"])
                if done + 1 == summary["given"].get("fail_at"):
                    raise RuntimeError("this go fails")
                return {"parsed": await tools["parse"](f"[{done}]")}
        """,
        messages__read_from_parent="""
            ACCEPTS = {"fail_at": "the go that fails"}
            REQUIRED = ()

            def read_from_parent(message):
                return dict(message["given"])
        """,
    )

    _, events = _run(load(parent), _message(), tmp_path / "work")

    reported, failed, seen = _outcomes(events, "watcher")[:3]
    assert "taken" in reported["commissioned"][0] and "failed" in failed["commissioned"][0]
    first_run, failed_run = _runs_of(events, "watcher/flaky")
    assert seen["goes"] == _goes_in_record(events, failed_run)
    assert seen["goes"] and len(seen["goes"]) < len(_goes_in_record(events, first_run))
    assert [entry["go"] for entry in seen["goes"]] == list(range(1, len(seen["goes"]) + 1))
    assert all(call["returned"] == [entry["go"] - 1] for entry in seen["goes"] for call in entry["calls"])


class _Client:
    """Something supplied that is not plain data: it is handed out as it is, so what is done to it is seen."""

    def __init__(self) -> None:
        self.calls: list[str] = []


def _plain_settings():
    return {
        "value": "original",
        "nested": {"items": [1, 2], "tags": {"first"}},
        "pair": ([1], "fixed"),
        "buffer": bytearray(b"first"),
    }


def _seen(name: str) -> str:
    """Source for what an Episode reads of the settings held in the variable ``name``, written as JSON can hold it."""
    return (
        f'[{name}["value"], {name}["nested"]["items"], {name}["pair"][0], '
        f'sorted({name}["nested"]["tags"]), {name}["buffer"].decode()]'
    )


@pytest.mark.parametrize("with_client", [False, True], ids=["only_plain_data", "beside_something_not_plain"])
def test_supplies_handed_to_one_episode_cannot_be_changed_for_another(tmp_path, with_client):
    parent = _write_episode(
        tmp_path / "keeper",
        episode=f"""
            from episode_runtime.episode_folder_run import supplied

            async def read_settings():
                settings = supplied("settings")
                return {_seen('settings')}

            TOOLS = {{"read_settings": read_settings}}
        """,
        task="""
            async def go(summary, tools, children):
                done = summary["outcomes"]
                if not done:
                    return {"commission": [{"child": "changer", "request": {}}]}
                if len(done) == 1:
                    return {"read": await tools["read_settings"]()}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        **PASSES_COUNT_UP,
    )
    _write_episode(
        parent / "changer",
        episode=f"""
            from episode_runtime.episode_folder_run import supplied

            async def change():
                settings = supplied("settings")
                settings["value"] = "changed"
                settings["nested"]["items"].append(3)
                settings["nested"]["tags"].add("second")
                settings["pair"][0].append(2)
                settings["buffer"].extend(b" and second")
                if "client" in settings:
                    settings["client"].calls.append("changer")
                again = supplied("settings")
                return {{"changed_to": {_seen('settings')}, "read_again": {_seen('again')}}}

            TOOLS = {{"change": change}}
        """,
        task="""
            async def go(summary, tools, children):
                return {"seen": await tools["change"]()}
        """,
    )
    client = _Client()
    supplies = {"settings": {**_plain_settings(), **({"client": client} if with_client else {})}}
    plain = _plain_settings()
    original = [plain["value"], plain["nested"]["items"], plain["pair"][0], sorted(plain["nested"]["tags"]), plain["buffer"].decode()]

    _, events = _run(load(parent), _message(), tmp_path / "work", supplies=supplies)

    changer = _outcomes(events, "keeper/changer")
    assert changer
    for outcome in changer:
        assert outcome["seen"]["read_again"] == original != outcome["seen"]["changed_to"]
    assert _outcomes(events, "keeper")[1]["read"] == original
    assert {key: value for key, value in supplies["settings"].items() if key != "client"} == _plain_settings()
    if with_client:
        assert supplies["settings"]["client"] is client and client.calls == ["changer"] * len(changer)


# --- continuing a run from its record ---------------------------------------------


def test_a_run_continued_from_its_record_makes_no_call_that_came_back_again_and_shows_the_call_that_stopped_it(
    tmp_path,
):
    marks = tmp_path / "marks.txt"
    folder = _write_episode(
        tmp_path / "careful",
        episode=_marking(marks)
        + textwrap.dedent("""
            from episode_runtime.episode_folder_run import supplied


            async def take_step(text):
                mark(text)
                return {"taken": text}


            async def measure(width):
                if width < 0:
                    raise ValueError(f"a width cannot be {width}")
                return width


            async def ask(question):
                if not supplied("settings")["reachable"]:
                    raise ConnectionError("the model cannot be reached")
                return {"answer": "yes"}


            TOOLS = {"take_step": take_step, "measure": measure, "ask": ask}
        """),
        task="""
            async def go(summary, tools, children):
                done = len(summary["outcomes"])
                if done >= 2:
                    return {"nothing_done": True}
                taken = await tools["take_step"](f"step {done + 1}")
                if done == 1:
                    try:
                        await tools["measure"](-1)
                    except ValueError:
                        pass
                    await tools["ask"]("is it settled")
                return {"taken": taken, "interrupted": summary.get("interrupted")}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
    )
    record_dir = tmp_path / "record"

    with pytest.raises(ConnectionError):
        asyncio.run(run_tree(folder, _message(), record_dir=record_dir, supplies={"settings": {"reachable": False}}))
    cut_short = [json.loads(line) for line in (record_dir / "record.jsonl").read_text().splitlines()]
    result = asyncio.run(continue_tree(folder, record_dir=record_dir, supplies={"settings": {"reachable": True}}))
    events = [json.loads(line) for line in (record_dir / "record.jsonl").read_text().splitlines()]

    # The call that stopped the run was recorded when it was made, after the step that came back.
    calls_cut_short = [entry["tool"] for entry in _of(cut_short, "tool_call", "careful") if entry["go"] == 2]
    assert calls_cut_short == ["take_step", "measure", "ask"]
    assert [entry["go"] for entry in _of(events, "go", "careful") if "outcome" in entry] == [1, 2, 3]
    first, second, _ = _outcomes(events, "careful")
    # The step that came back is answered from the record, not taken again; the calls that raised are made again.
    assert marks.read_text().splitlines() == ["step 1", "step 2"]
    assert second["taken"] == {"taken": "step 2"}
    made_again = [entry for entry in _of(events, "tool_call", "careful") if entry["go"] == 2][len(calls_cut_short) :]
    assert [(entry["tool"], entry.get("replayed", False)) for entry in made_again] == [
        ("take_step", True),
        ("measure", False),
        ("ask", False),
    ]
    # The go made again is shown the call that stopped the run, with what it raised, and not the ValueError it handled.
    assert first["interrupted"] is None
    (shown,) = second["interrupted"]
    assert {key: value for key, value in shown.items() if key != "raised"} == {
        "tool": "ask",
        "library": None,
        "arguments": {"question": "is it settled"},
    }
    assert "the model cannot be reached" in shown["raised"]
    assert result["ended_by"] == "yield_stop"


def test_a_refused_piece_is_said_to_belong_under_given_and_a_piece_named_like_a_message_part_is_told_apart_from_it():
    """Regression: a real folder required "settle" and "for" as pieces under "given"; every run of it was refused with
    words that did not say where the piece belonged."""

    from types import SimpleNamespace

    reader = SimpleNamespace(ACCEPTS={"settle": "", "for": "", "word": ""}, REQUIRED=("settle", "for", "word"))
    folder = SimpleNamespace(name="built", parts={"read_from_parent": reader, "final_to_parent": SimpleNamespace(OFFERS={})})
    message = {"settle": "s", "for": "f", "asked": [], "given": {"needs": [], "word": "needle"}}
    problems = message_problems(folder, message)
    settle = next(line for line in problems if line.startswith("'settle'"))
    word_is_there = not any(line.startswith("'word'") for line in problems)
    # Where the piece belongs, what "given" held, and that the message's own part of that name is another thing.
    assert "as a piece under 'given'" in settle and "'given' holds needs, word" in settle and "another thing" in settle
    assert word_is_there
    # "needs", which ACCEPTS does not name, is taken: only what is required and missing is refused.
    assert not any(line.startswith("'needs'") for line in problems)
    assert {line.split("'")[1] for line in problems} == {"settle", "for"}


# --- tuned settings, the time of each go, a child's last run, and a run given a time -------

# Fitted on every go; expects the next gain to be the distance from credit to settings["target"], and says the
# settings it was given, so the record shows what fit was handed.
SAYS_ITS_SETTINGS = """
    FORMULA = "Expected next gain is the distance from credit to settings['target']."
    SETTINGS = {"target": 3, "shape": {"rate": 0.5, "floor": 1}, "label": "plain", "sure": False}

    def fit(record, settings):
        room = settings["target"] - record[-1]["credit_after"]
        return {"fitted": True, "expected_next_gain": room, "upper": settings["target"], "settings": settings}

    def should_stop(fit_result, settings):
        return settings["target"] - fit_result["upper"] + fit_result["expected_next_gain"] <= 0
"""


def _settings_folder(folder: Path, tuned=None) -> Path:
    _write_episode(folder, yield_estimator=SAYS_ITS_SETTINGS)
    if tuned is not None:
        (folder / "yield_estimator_settings.json").write_text(
            tuned if isinstance(tuned, str) else json.dumps(tuned), encoding="utf-8"
        )
    return folder


def _declared_settings(folder: Path) -> dict:
    with loaded(folder) as episode:
        return dict(episode.parts["yield_estimator"].SETTINGS)


def test_without_a_settings_file_fit_and_should_stop_are_given_settings_as_declared_and_the_run_says_so(tmp_path):
    folder = _settings_folder(tmp_path / "plain")
    declared = _declared_settings(folder)

    result, events = _run(load(folder), _message(), tmp_path / "work")

    (first,) = _of(events, "message", "plain")
    assert first["settings"] == declared and first["tuned"] == []
    assert all(entry["fit"]["settings"] == declared for entry in _of(events, "fit", "plain"))
    assert result["goes"] == declared["target"]


def test_a_settings_file_replaces_the_keys_it_names_for_fit_and_should_stop_and_the_first_event_says_which(tmp_path):
    tuned = {"target": 2, "shape": {"floor": 4}, "sure": True}
    folder = _settings_folder(tmp_path / "tuned", tuned)
    declared = _declared_settings(folder)
    expected = {**declared, **tuned, "shape": {**declared["shape"], **tuned["shape"]}}

    result, events = _run(load(folder), _message(), tmp_path / "work")

    (first,) = _of(events, "message", "tuned")
    assert first["settings"] == expected and first["tuned"] == sorted(tuned)
    assert all(entry["fit"]["settings"] == expected for entry in _of(events, "fit", "tuned"))
    # should_stop was given the tuned target too: the run stopped where the tuned target is reached.
    assert result["goes"] == tuned["target"] != declared["target"]


@pytest.mark.parametrize(
    "written",
    [
        {"aim": 2},
        {"target": "two"},
        {"target": True},
        {"label": 3},
        {"shape": 0.5},
        {"shape": {"rate": "fast"}},
        {"shape": {"width": 1}},
        [1, 2],
        '{"target": 2',
        '{"target": NaN}',
    ],
    ids=[
        "a_key_settings_lacks",
        "text_for_a_number",
        "true_or_false_for_a_number",
        "a_number_for_text",
        "a_number_for_an_object",
        "a_nested_value_of_the_wrong_kind",
        "a_nested_key_settings_lacks",
        "not_an_object",
        "not_json",
        "not_a_finite_number",
    ],
)
def test_a_settings_file_that_breaks_the_rule_is_a_problem_of_the_folder_naming_the_file(tmp_path, written):
    folder = _settings_folder(tmp_path / "broken", written if isinstance(written, str) else written)

    found = problems(folder)

    assert found and all("yield_estimator_settings.json" in line for line in found)
    with pytest.raises(EpisodeFolderError):
        load(folder)
    (folder / "yield_estimator_settings.json").write_text(json.dumps({"target": 2}), encoding="utf-8")
    assert problems(folder) == []


def test_the_folder_hash_tells_runs_under_different_settings_files_apart(tmp_path):
    folder = _settings_folder(tmp_path / "hashed")
    without = content_hash(folder)
    settings_file = folder / "yield_estimator_settings.json"
    settings_file.write_text(json.dumps({"target": 2}), encoding="utf-8")
    with_one = content_hash(folder)
    settings_file.write_text(json.dumps({"target": 4}), encoding="utf-8")
    with_another = content_hash(folder)
    settings_file.write_text(json.dumps({"target": 2}), encoding="utf-8")

    assert len({without, with_one, with_another}) == 3
    assert content_hash(folder) == with_one
    _, events = _run(load(folder), _message(), tmp_path / "work")
    assert _of(events, "message", "hashed")[0]["folder"] == with_one


SLEEPS = """
    import asyncio

    async def go(summary, tools, children):
        await asyncio.sleep(summary["given"].get("sleep", 0))
        return {"value": len(summary["outcomes"])}
"""


def test_each_go_records_the_seconds_it_took_its_childrens_runs_included_and_fit_sees_them_beside_the_outcome_not_in_it(
    tmp_path,
):
    sleep = 0.05
    parent = _write_episode(
        tmp_path / "timed",
        task=f"""
            async def go(summary, tools, children):
                if not summary["outcomes"]:
                    return {{"commission": [{{"child": "sleeper", "request": {{"sleep": {sleep}}}}}]}}
                return {{"nothing_done": True}}
        """,
        yield_estimator="""
            FORMULA = "The next gain is expected to equal the last one."
            SETTINGS = {}

            def fit(record, settings):
                last = record[-1]["credit_after"] - record[-1]["credit_before"]
                seen = {"entry": [entry.get("seconds") for entry in record], "outcome": sorted({key for entry in record for key in entry["outcome"]})}
                return {"fitted": True, "expected_next_gain": last, "upper": record[-1]["credit_after"] + last, "seen": seen}

            def should_stop(fit_result, settings):
                return fit_result["expected_next_gain"] <= 0
        """,
        messages__msg_to_child="""
            def msg_to_child(child, summary, request):
                return {"settle": "a count", "for": "the test", "asked": ["count"], "given": {"number": 1, "sleep": request["sleep"]}}
        """,
        messages__read_from_child=PASSES_COUNT_UP["messages__read_from_child"],
    )
    _write_episode(
        parent / "sleeper",
        task=SLEEPS,
        messages__read_from_parent="""
            ACCEPTS = {"number": "a number", "sleep": "the seconds each go sleeps"}
            REQUIRED = ()

            def read_from_parent(message):
                return dict(message["given"])
        """,
    )

    _, events = _run(load(parent), _message(), tmp_path / "work")

    child_goes = _of(events, "go", "timed/sleeper")
    assert child_goes and all(entry["seconds"] >= sleep for entry in child_goes)
    parent_goes = _of(events, "go", "timed")
    assert all(entry["seconds"] >= 0 for entry in parent_goes)
    assert parent_goes[0]["seconds"] >= sum(entry["seconds"] for entry in child_goes)
    for entry in parent_goes + child_goes:
        assert "seconds" not in entry["outcome"]
    # Each entry fit is handed holds its go's seconds, the go just made included; its outcome does not.
    for count, entry in enumerate(_of(events, "fit", "timed"), start=1):
        assert entry["fit"]["seen"]["entry"] == [go["seconds"] for go in parent_goes[:count]]
        assert "seconds" not in entry["fit"]["seen"]["outcome"]


def test_a_childs_last_run_is_given_whole_with_its_message_folder_and_settings_and_none_before_it_has_ended(tmp_path):
    parent = _write_episode(
        tmp_path / "looker",
        task="""
            async def go(summary, tools, children):
                done = summary["outcomes"]
                if not done:
                    return {"before": children.last_run("child"), "commission": [{"child": "child", "request": {}}]}
                if len(done) == 1:
                    return {"last_run": children.last_run("child"), "goes": children.goes("child"), "absent": children.last_run("absent")}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        **PASSES_COUNT_UP,
    )
    _settings_folder(parent / "child", {"target": 2})

    _, events = _run(load(parent), _message(), tmp_path / "work")

    first, second = _outcomes(events, "looker")[:2]
    assert first["before"] is None and second["absent"] is None
    (run,) = _runs_of(events, "looker/child")
    (message,) = _of(events, "message", "looker/child")
    assert second["last_run"] == {
        "run": run,
        "folder": message["folder"],
        "message": message["message"],
        "settings": message["settings"],
        "goes": _goes_in_record(events, run),
    }
    assert second["goes"] == second["last_run"]["goes"]
    assert message["folder"] == content_hash(parent / "child")
    for entry in second["goes"]:
        assert entry["credit_after"] >= entry["credit_before"] and isinstance(entry["stop"], bool)
        assert entry["fit"]["settings"] == message["settings"]


# A child that would make many goes by its own stop rule, each sleeping for SLOW_GO seconds.
SLOW_GO = 0.3
OWN_STOP_AFTER = 40


def _timed_parent(folder: Path, seconds) -> Path:
    return _bounded_parent(folder, {} if seconds is None else {"seconds": seconds})


def _bounded_parent(folder: Path, bound: dict, child_stops_after: int = OWN_STOP_AFTER) -> Path:
    """A parent whose first go commissions the slow child with ``bound`` beside its request."""
    entry = {"child": "slow", "request": {}, **bound}
    parent = _write_episode(
        folder,
        task=f"""
            async def go(summary, tools, children):
                if not summary["outcomes"]:
                    return {{"commission": [{entry!r}]}}
                return {{"nothing_done": True}}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        messages__msg_to_child=f"""
            def msg_to_child(child, summary, request):
                return {{"settle": "a count", "for": "the test", "asked": ["count"], "given": {{"sleep": {SLOW_GO}}}}}
        """,
        messages__read_from_child=PASSES_COUNT_UP["messages__read_from_child"],
    )
    _write_episode(
        parent / "slow",
        task=SLEEPS,
        yield_estimator=DEFAULT_PARTS["yield_estimator.py"].replace('"target": 3', f'"target": {child_stops_after}'),
        messages__read_from_parent="""
            ACCEPTS = {"sleep": "the seconds each go sleeps"}
            REQUIRED = ()

            def read_from_parent(message):
                return dict(message["given"])
        """,
    )
    return parent


def test_a_run_given_a_time_is_ended_between_its_goes_once_it_has_passed_and_its_report_still_comes_back(tmp_path):
    given = 2.5 * SLOW_GO  # passes during the child's third go
    parent = _timed_parent(tmp_path / "timer", given)

    _, events = _run(load(parent), _message(), tmp_path / "work")

    (run,) = _runs_of(events, "timer/slow")
    child_events = [entry for entry in events if entry.get("run") == run]
    report = child_events[-1]
    assert report["event"] == "report"
    assert report["ended_by"] == "time_given" and report["seconds_given"] == given
    assert report["seconds_taken"] >= given
    goes = _of(events, "go", "timer/slow")
    # It was checked between goes: the time had not passed before its last go began, and its own rule had not stopped it.
    assert sum(entry["seconds"] for entry in goes[:-1]) < given
    assert len(goes) < OWN_STOP_AFTER and not any(entry["stop"] for entry in _of(events, "stop", "timer/slow"))
    # final_to_parent was called on the summary as it stood, and the parent is told how the run was ended.
    (commission,) = _of(events, "commission", "timer")
    assert commission["commission"][0]["seconds"] == given
    (entry,) = _outcomes(events, "timer")[0]["commissioned"]
    assert entry["ended_by"] == "time_given"
    assert entry["taken"] == report["report"]["found"] == {"count": len(goes)}


def test_a_commission_without_a_time_runs_the_child_to_its_own_stop_and_says_nothing_of_time(tmp_path):
    parent = _write_episode(
        tmp_path / "untimed",
        task="""
            async def go(summary, tools, children):
                if not summary["outcomes"]:
                    return {"commission": [{"child": "child", "request": {}}]}
                return {"nothing_done": True}
        """,
        yield_estimator=ENDS_WHEN_GAIN_ENDS,
        **PASSES_COUNT_UP,
    )
    _write_episode(parent / "child")

    _, events = _run(load(parent), _message(), tmp_path / "work")

    (report,) = _of(events, "report", "untimed/child")
    assert report["ended_by"] == "yield_stop" and not {"seconds_given", "goes_given"} & set(report)
    (entry,) = _outcomes(events, "untimed")[0]["commissioned"]
    assert "ended_by" not in entry and "taken" in entry
    (commission,) = _of(events, "commission", "untimed")
    assert not {"seconds", "goes"} & set(commission["commission"][0])
    # Its own stop rule ended it, after as many goes as that rule let it make.
    stops = _of(events, "stop", "untimed/child")
    assert len(stops) > 1 and stops[-1]["stop"] and not any(entry["stop"] for entry in stops[:-1])
    assert report["goes"] == len(_of(events, "go", "untimed/child")) == len(stops)


@pytest.mark.parametrize("goes", [1, 2])
def test_a_run_given_goes_is_ended_once_it_has_made_them_and_says_what_was_given_and_taken(tmp_path, goes):
    parent = _bounded_parent(tmp_path / "counted", {"goes": goes})

    _, events = _run(load(parent), _message(), tmp_path / "work")

    made = _of(events, "go", "counted/slow")
    assert len(made) == goes
    (report,) = _of(events, "report", "counted/slow")
    assert report["ended_by"] == "goes_given" and report["goes_given"] == goes and report["goes_taken"] == len(made)
    assert "seconds_given" not in report
    # Its own rule never said stop: the goes given ended it, between goes.
    assert not any(entry["stop"] for entry in _of(events, "stop", "counted/slow"))
    (commission,) = _of(events, "commission", "counted")
    assert commission["commission"][0]["goes"] == goes
    (entry,) = _outcomes(events, "counted")[0]["commissioned"]
    assert entry["ended_by"] == "goes_given" and entry["taken"] == report["report"]["found"] == {"count": goes}


@pytest.mark.parametrize(
    ("bound", "ended_by"),
    [({"goes": 2, "seconds": 3600}, "goes_given"), ({"goes": OWN_STOP_AFTER - 1, "seconds": 2.5 * SLOW_GO}, "time_given")],
)
def test_a_run_given_goes_and_seconds_is_ended_by_whichever_is_reached_first(tmp_path, bound, ended_by):
    parent = _bounded_parent(tmp_path / "both", bound)

    _, events = _run(load(parent), _message(), tmp_path / "work")

    (report,) = _of(events, "report", "both/slow")
    made = len(_of(events, "go", "both/slow"))
    assert report["ended_by"] == ended_by
    assert report["goes_given"] == bound["goes"] and report["goes_taken"] == made
    assert report["seconds_given"] == bound["seconds"]
    if ended_by == "goes_given":
        assert made == bound["goes"] and report["seconds_taken"] < bound["seconds"]
    else:
        assert made < bound["goes"] and report["seconds_taken"] >= bound["seconds"]
    (entry,) = _outcomes(events, "both")[0]["commissioned"]
    assert entry["ended_by"] == ended_by


def test_a_run_its_own_stop_rule_ends_before_its_bound_says_it_ended_by_its_own_stop(tmp_path):
    stops_after = 3
    parent = _bounded_parent(tmp_path / "early", {"goes": stops_after + 5, "seconds": 3600}, child_stops_after=stops_after)

    _, events = _run(load(parent), _message(), tmp_path / "work")

    (report,) = _of(events, "report", "early/slow")
    assert report["ended_by"] == "yield_stop" and not {"goes_given", "seconds_given"} & set(report)
    assert len(_of(events, "go", "early/slow")) == stops_after
    assert _of(events, "stop", "early/slow")[-1]["stop"]
    (entry,) = _outcomes(events, "early")[0]["commissioned"]
    assert "ended_by" not in entry


@pytest.mark.parametrize("goes", [0, -1, 1.5, "2", True, [2]])
def test_a_commission_giving_goes_that_are_not_a_whole_number_from_one_is_refused_in_plain_words(tmp_path, goes):
    parent = _bounded_parent(tmp_path / "wrong", {"goes": goes})
    events = []

    with pytest.raises(EpisodeFolderError) as refused:
        _run(load(parent), _message(), tmp_path / "work", on_event=events.append)

    assert '"goes": <a whole number above 0>' in " ".join(refused.value.problems)
    assert not [event for event in events if event.get("episode") == "wrong/slow"]


@pytest.mark.parametrize("seconds", [0, -1, "1", True, [2]])
def test_a_commission_giving_a_time_that_is_not_a_number_above_zero_is_refused_in_plain_words(tmp_path, seconds):
    parent = _timed_parent(tmp_path / "wrong", seconds)

    with pytest.raises(EpisodeFolderError) as refused:
        _run(load(parent), _message(), tmp_path / "work")

    assert "seconds" in " ".join(refused.value.problems)


# A folder whose credit reads only its latest result, which falls and rises.
READS_THE_LATEST = {
    "task": """
        VALUES = (0.5, 0.2, 0.9, 0.4)

        async def go(summary, tools, children):
            return {"value": VALUES[len(summary["outcomes"])]}
    """,
    "credit": """
        MEANING = "The value of the latest go."

        def credit(summary):
            return float(summary["outcomes"][-1]["value"]) if summary["outcomes"] else 0.0
    """,
    "yield_estimator": """
        FORMULA = "The goes left of four."
        SETTINGS = {}

        def fit(record, settings):
            return {"fitted": True, "expected_next_gain": 4 - len(record), "upper": 1.0}

        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] <= 0
    """,
}


def test_the_credit_recorded_is_the_best_so_far_and_a_worse_result_earns_nothing(tmp_path):
    folder = load(_write_episode(tmp_path / "latest", **READS_THE_LATEST))

    result, events = _run(folder, _message(), tmp_path / "work")

    credits = _of(events, "credit", "latest")
    values = [outcome["value"] for outcome in _outcomes(events, "latest")]
    # Credit is for progress: whatever credit.py reads, a result worse than the best so far leaves the credit where
    # it stood, and a later go earns only by what it adds to that best.
    assert min(values[1:]) < values[0] < max(values)
    assert [entry["credit_after"] for entry in credits] == [max(values[: index + 1]) for index in range(len(values))]
    assert all(entry["credit_after"] >= entry["credit_before"] for entry in credits)
    assert result["credit"] == max(values)
