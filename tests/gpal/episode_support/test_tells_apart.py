"""Whether an Episode folder's report tells apart the situations its parent must choose between.

Each folder is written into pytest's tmp_path from the files of one small Episode that carries every distinction to
its report, with one file changed where a test needs one distinction lost. The contract under test: the sound folder
meets every pair; a folder that loses exactly one distinction fails exactly that pair and is told the file that lost
it; and the stand-in for the model in scripted goes repeats what its ask showed, so a flow through a model step is
followed.
"""

import asyncio
import math
import shutil
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.episode_graders import CRITERIA, column_weights
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE, OUTCOME_WORDS
from gpal.episodic_workflow.episode_support.scripted_goes import FAILURE_LINE, FILLER_LINES, NOTHING_LINE, scripted_goes
from gpal.episodic_workflow.episode_support.tells_apart import (
    FAILED_PAIR,
    FOUND_PAIR,
    GOES_PAIR,
    NOT_LOOKED_PAIR,
    PAIRS,
    SURROUNDED_PAIR,
    planted_findings,
    tells_apart,
)
from gpal.episodic_workflow.root.design_child.credit import scoring
from episode_runtime.episode_folder import loaded

TASK, SUMMARY, REPORT = "task.py", "messages/internal_summary.py", "messages/final_to_parent.py"

# A task whose model says, on each ask, how what the last command returned came out, and what it holds.
TASK_TEXT = '''\
from gpal.episodic_workflow.episode_support.model_asking import Rejection

FORM = {
    "type": "object",
    "properties": {
        "choice": {"type": "string", "enum": ["run", "probe", "check", "conclude"]},
        "command": {"type": "string"},
        "noted": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"outcome": {"type": "string", "enum": WORDS}, "holds": {"type": "string"}},
                "required": ["outcome"],
            },
        },
    },
    "required": REQUIRED,
}


def admit(value):
    return value


async def go(summary, tools, children):
    shown = SHOWN
    try:
        answer = await tools["ask"]("step", "Say how the last command came out, then choose a step.", shown, admit, FORM)
    except Rejection as refused:
        return {"refused": refused.detail}
    outcome = {"did": answer["choice"], "noted": NOTED}
    if answer["choice"] != "conclude":
        ran = await tools["run"](answer["command"])
        outcome.update(KEPT)
    return outcome
'''


def _task(required='["choice", "command", "noted"]', shown=None, noted='answer["noted"]', kept=None):
    shown = shown or '''f"the last command returned:\\n{summary['last_output']}\\nfound so far: {summary['things']}\\nyour parent also passed: {summary['passed']}"'''
    kept = kept or 'command=ran["command"], exit_code=ran["exit_code"], output=ran["output"]'
    return (
        TASK_TEXT.replace("WORDS", repr(list(OUTCOME_WORDS))).replace("REQUIRED", required).replace("SHOWN", shown)
        .replace("NOTED", noted).replace("KEPT", kept)
    )


SUMMARY_TEXT = '''\
def internal_summary(given, outcomes):
    things, failures, last_output, looked, found_in = [], [], None, False, None
    for outcome in outcomes:
        notes = outcome.get("noted", ())
        if LATEST_ONLY:
            things = []
        for note in notes:
            if note["outcome"] == "found" and note.get("holds") and note["holds"] not in things:
                things.append(note["holds"])
                found_in = (found_in or last_output) if KEEPS_WHERE_FOUND else None
            if note["outcome"] == "could_not_look" and note.get("holds") and note["holds"] not in failures:
                failures.append(note["holds"])
        if "output" in outcome:
            last_output, looked = outcome["output"], True
        elif "exit_code" in outcome:
            looked = True
    return {
        "topic": given["topic"], "things": things, "failures": failures, "last_output": last_output,
        "looked": looked, "found_in": found_in, "goes": len(outcomes),
        # What else the parent passed, under its own names: a sound folder takes it in and shows it to its model.
        "passed": {piece: value for piece, value in given.items() if piece != "topic"},
    }
'''



def _summary(latest_only=False, keeps_where_found=False):
    return SUMMARY_TEXT.replace("LATEST_ONLY", repr(latest_only)).replace("KEEPS_WHERE_FOUND", repr(keeps_where_found))


REPORT_TEXT = '''\
OFFERS = {"answer": "what was found for the question, itself, or how looking for it came out"}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    if summary["things"]:
        found["answer"] = FOUND_AS
    elif FAILED_TOLD and summary["failures"]:
        not_settled["answer"] = "could_not_look: " + "; ".join(summary["failures"])
    elif summary["looked"] or not NOT_LOOKED_TOLD:
        not_settled["answer"] = NOTHING_AS
    else:
        not_settled["answer"] = "not_looked: no command was run"
    return {
        "found": {piece: value for piece, value in found.items() if piece in asked},
        "not_settled": {piece: value for piece, value in not_settled.items() if piece in asked},
        "needs": [],
    }
'''


def _report(found_as='list(summary["things"])', failed_told=True, not_looked_told=True, nothing_as='"nothing_there"'):
    return (
        REPORT_TEXT.replace("FOUND_AS", found_as).replace("FAILED_TOLD", repr(failed_told))
        .replace("NOT_LOOKED_TOLD", repr(not_looked_told)).replace("NOTHING_AS", nothing_as)
    )


FILES = {
    "goal.py": 'GOAL = "Find what the logs say about the question."\nRESULT = "What was found, itself, or how looking came out."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command}
        """
    ),
    TASK: _task(),
    "credit.py": 'MEANING = "How many things were found."\n\n\ndef credit(summary):\n    return float(len(summary["things"]))\n',
    "yield_estimator.py": textwrap.dedent(
        """\
        FORMULA = "The expected gain of the next go is the mean gain of the goes so far, never below the floor."
        SETTINGS = {"worth": 0.01, "floor": 0.5}


        def fit(record, settings):
            if not record:
                return {"fitted": False, "expected_next_gain": None, "upper": None}
            mean = sum(entry["credit_after"] - entry["credit_before"] for entry in record) / len(record)
            return {"fitted": True, "expected_next_gain": max(mean, settings["floor"]), "upper": max(mean, settings["floor"])}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["worth"]
        """
    ),
    "messages/read_from_parent.py": 'ACCEPTS = {"topic": "what is looked for"}\nREQUIRED = ("topic",)\n\n\ndef read_from_parent(message):\n    return dict(message["given"])\n',
    SUMMARY: _summary(),
    REPORT: _report(),
}

MESSAGE = {"settle": "which job timed out in the logs", "for": "a test", "asked": ["answer"], "given": {"topic": "timeouts"}}

# One distinction lost each, by the file that loses it.
COUNT_ONLY = {REPORT: _report(found_as='''f"{len(summary['things'])} found"''')}
FAILED_AS_NOTHING = {REPORT: _report(failed_told=False)}
FAILED_HIDDEN_BY_THE_TASK = {
    TASK: _task(
        noted="[]",
        kept=f'''command=ran["command"], output=ran["output"] if ran["exit_code"] == 0 else {NOTHING_LINE + chr(10)!r}''',
    )
}
NOT_LOOKED_AS_NOTHING = {REPORT: _report(not_looked_told=False)}
# The summary keeps, whole, what the command returned in which something was found, and the report hands it on.
HANDS_ON_WHAT_SURROUNDED = {
    SUMMARY: _summary(keeps_where_found=True),
    REPORT: _report(found_as='{"things": list(summary["things"]), "found_in": summary["found_in"]}'),
}
GROWS_WITH_GOES = {REPORT: _report(nothing_as='''"nothing_there after goes " + ", ".join(str(go) for go in range(1, summary["goes"] + 1))''')}
# What a go noted replaces what the goes before it noted, and the ask shows the last command's output alone.
KEEPS_THE_LATEST_GO_ONLY = {
    SUMMARY: _summary(latest_only=True),
    TASK: _task(shown='''f"the last command returned:\\n{summary['last_output']}"'''),
}
KEEPS_NO_OUTPUT = {TASK: _task(kept='exit_code=ran["exit_code"]')}


def write_folder(tmp_path, changed=None):
    folder = tmp_path / "logs"
    for name, text in {**FILES, **(changed or {})}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def pairs_of(tmp_path, changed=None):
    with loaded(write_folder(tmp_path, changed)) as folder:
        return asyncio.run(tells_apart(folder, MESSAGE))


def met(result):
    return {name: entry["met"] for name, entry in result["pairs"].items()}


# --- the pairs -----------------------------------------------------------------------------------------------------


def test_a_folder_that_carries_every_distinction_to_its_report_meets_every_pair(tmp_path):
    result = pairs_of(tmp_path)

    assert met(result) == dict.fromkeys(PAIRS, True)
    assert result["share"] == 1.0 and result["by_file"] == {}
    # The run of twice as many goes is the one the report must not grow with.
    assert result["goes"]["many"] == 2 * result["goes"]["nothing"]


@pytest.mark.parametrize(
    "changed, pair, where, said",
    [
        (COUNT_ONLY, FOUND_PAIR, REPORT, "reports that something was found and not the thing itself"),
        (KEEPS_THE_LATEST_GO_ONLY, FOUND_PAIR, SUMMARY, "gone from the last one"),
        (KEEPS_NO_OUTPUT, FOUND_PAIR, TASK, "never put in an outcome and never shown to the model"),
        (FAILED_AS_NOTHING, FAILED_PAIR, REPORT, "cannot tell could_not_look from nothing_there"),
        (FAILED_HIDDEN_BY_THE_TASK, FAILED_PAIR, TASK, "returns the same outcome when a step came back failed"),
        (NOT_LOOKED_AS_NOTHING, NOT_LOOKED_PAIR, REPORT, "cannot tell nothing_there from not_looked"),
        (HANDS_ON_WHAT_SURROUNDED, SURROUNDED_PAIR, SUMMARY, "with the lines around the thing found"),
        (GROWS_WITH_GOES, GOES_PAIR, REPORT, "grows with its goes"),
    ],
)
def test_a_folder_that_loses_one_distinction_is_told_the_file_that_lost_it(tmp_path, changed, pair, where, said):
    result = pairs_of(tmp_path, changed)

    entry = result["pairs"][pair]
    assert entry["met"] is False and entry["where"] == where and said in entry["said"]
    assert entry["said"] in result["by_file"][where]
    assert result["share"] < 1.0


@pytest.mark.parametrize(
    "changed, pair",
    [
        (COUNT_ONLY, FOUND_PAIR),
        (KEEPS_THE_LATEST_GO_ONLY, FOUND_PAIR),
        (FAILED_AS_NOTHING, FAILED_PAIR),
        (NOT_LOOKED_AS_NOTHING, NOT_LOOKED_PAIR),
        (HANDS_ON_WHAT_SURROUNDED, SURROUNDED_PAIR),
        (GROWS_WITH_GOES, GOES_PAIR),
    ],
)
def test_a_folder_that_loses_exactly_one_distinction_fails_exactly_that_pair(tmp_path, changed, pair):
    result = pairs_of(tmp_path, changed)

    assert [name for name, entry in result["pairs"].items() if entry["met"] is False] == [pair]


def test_a_report_that_says_how_many_were_found_differs_from_nothing_found_and_still_does_not_hold_what_was_found(tmp_path):
    counted = pairs_of(tmp_path, COUNT_ONLY)["pairs"][FOUND_PAIR]

    # A count tells the two runs apart and is still no use to the parent: the pair asks for the thing itself.
    assert counted["met"] is False
    assert "only by a count or a status word" in counted["said"]


def test_the_pairs_that_ask_for_the_same_report_are_made_only_once_the_report_holds_something(tmp_path):
    nothing_held = pairs_of(tmp_path, COUNT_ONLY)["pairs"][SURROUNDED_PAIR]
    never_told = pairs_of(tmp_path / "other", NOT_LOOKED_AS_NOTHING)["pairs"][GOES_PAIR]

    # A report that holds nothing is the same whatever happens, and that earns nothing.
    assert nothing_held["met"] is None and FOUND_PAIR in nothing_held["why_not"]
    assert never_told["met"] is None and NOT_LOOKED_PAIR in never_told["why_not"]


def test_no_sentence_asks_for_a_list_of_what_each_go_tried_or_holds_a_line_a_tool_returned(tmp_path):
    planted = [line for line, _ in planted_findings(MESSAGE)]
    for changed in (COUNT_ONLY, FAILED_AS_NOTHING, NOT_LOOKED_AS_NOTHING, HANDS_ON_WHAT_SURROUNDED, GROWS_WITH_GOES, KEEPS_NO_OUTPUT):
        result = pairs_of(tmp_path / str(len(str(changed))), changed)
        for sentences in result["by_file"].values():
            for sentence in sentences:
                assert not any(line in sentence for line in (*planted, *FILLER_LINES, NOTHING_LINE))


def test_a_folder_with_no_command_and_no_child_has_nothing_to_plant_in_and_the_found_pair_is_not_made(tmp_path):
    asks_only = {TASK: _task().replace('if answer["choice"] != "conclude":', "if False:")}

    entry = pairs_of(tmp_path, asks_only)["pairs"][FOUND_PAIR]

    assert entry["met"] is None and "nothing came back" in entry["why_not"]


# --- an Episode that looks with a file tool, and a parent whose findings come in its child's report -------------


def _looks_with(tool, kept):
    """The sound folder with ``tool`` of the file tools bound in place of the command, and what a go keeps of it."""
    return {
        "episode.py": textwrap.dedent(
            f"""\
            from gpal.episodic_workflow.episode_support.file_tools import {tool}
            from gpal.episodic_workflow.episode_support.model_asking import ask_model

            TOOLS = {{"ask": ask_model, "run": {tool}}}
            """
        ),
        TASK: _task(kept=kept),
    }


READS_A_FILE = _looks_with("read_file", 'output=ran["text"] or ran["error"], exit_code=0 if ran["found"] else 1')
SEARCHES_FILES = _looks_with(
    "search_files", 'output="\\n".join(match["text"] for match in ran["matches"]) or ran["error"], exit_code=1 if ran["error"] else 0'
)


@pytest.mark.parametrize("looks", [READS_A_FILE, SEARCHES_FILES], ids=["read_file", "search_files"])
def test_an_episode_that_looks_with_a_file_tool_is_followed_and_holds_what_was_found_only_when_it_carries_it(tmp_path, looks):
    carried = pairs_of(tmp_path / "carried", looks)
    # The same Episode with a go that keeps nothing of what the file tool returned.
    dropped = pairs_of(tmp_path / "dropped", {**looks, TASK: _task(kept="exit_code=0")})["pairs"][FOUND_PAIR]

    assert met(carried) == dict.fromkeys(PAIRS, True)
    assert dropped["met"] is False and dropped["where"] == TASK


# A parent with no tool: every go sends its child to look, and it takes the child's report as it came.
PARENT_FILES = {
    "goal.py": FILES["goal.py"],
    "episode.py": "TOOLS = {}\n",
    TASK: textwrap.dedent(
        """\
        async def go(summary, tools, children):
            return {"did": "commission", "commission": [{"child": "logs", "request": {"topic": summary["topic"]}}]}
        """
    ),
    "credit.py": FILES["credit.py"],
    "yield_estimator.py": FILES["yield_estimator.py"],
    "messages/read_from_parent.py": textwrap.dedent(
        """\
        ACCEPTS = {"topic": "what is looked for"}
        REQUIRED = ("topic",)


        def read_from_parent(message):
            return {"settle": message["settle"], **message["given"]}
        """
    ),
    "messages/msg_to_child.py": textwrap.dedent(
        """\
        def msg_to_child(child, summary, request):
            return {"settle": summary["settle"], "for": "the parent's next choice", "asked": ["answer"], "given": request}
        """
    ),
    "messages/read_from_child.py": "def read_from_child(child, report, summary, goes):\n    return {\"report\": report}\n",
    SUMMARY: textwrap.dedent(
        """\
        def internal_summary(given, outcomes):
            entries = [entry for outcome in outcomes for entry in outcome.get("commissioned", ())]
            things = []
            for entry in entries:
                answer = entry.get("taken", {}).get("report", {}).get("found", {}).get("answer")
                if answer and answer not in things:
                    things.append(answer)
            return {
                "settle": given["settle"], "topic": given["topic"], "things": things,
                "failures": [entry["failed"] for entry in entries if "failed" in entry], "looked": bool(entries),
            }
        """
    ),
    REPORT: _report(),
}


def write_parent(tmp_path):
    """The parent in tmp_path, with the sound folder inside it as its child ``logs``."""
    parent = tmp_path / "parent"
    for name, text in PARENT_FILES.items():
        path = parent / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    shutil.copytree(write_folder(tmp_path), parent / "logs")
    return parent


def test_a_parent_that_passes_on_its_childs_report_as_it_came_is_not_failed_for_what_surrounds_a_finding(tmp_path):
    path = write_parent(tmp_path)
    with loaded(path) as folder:
        result = asyncio.run(tells_apart(folder, MESSAGE))

    # What its child found reaches its report, itself; no tool of its own returned anything lines could stand around.
    assert result["pairs"][FOUND_PAIR]["met"] is True
    surrounded = result["pairs"][SURROUNDED_PAIR]
    assert surrounded["met"] is None and "children's reports" in surrounded["why_not"]
    assert result["by_file"] == {} and result["share"] == 1.0
    # As a test of the folder it is not made and takes no part, with why.
    tested = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))
    assert tested["results"][SURROUNDED_PAIR]["share"] is None
    assert "children's reports" in tested["not_made"][SURROUNDED_PAIR][0]


# --- the stand-in for the model: a reader that repeats what it was shown ----------------------------------------


def _answers(made):
    return [ask["answer"] for each in made["scripted"] for ask in each["asks"]]


def _noted(made):
    return [note for answer in _answers(made) for note in answer["noted"]]


def test_the_stand_in_says_found_with_the_line_once_its_ask_shows_a_planted_line_and_nothing_there_before(tmp_path):
    lines = [line for line, _ in planted_findings(MESSAGE)]
    with loaded(write_folder(tmp_path)) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE, planted=lines))

    first, later = _answers(made)[0]["noted"], _answers(made)[1]["noted"]
    # Before any command has run the ask shows no planted line.
    assert [note["outcome"] for note in first] == [NOTHING_THERE]
    # After one has, it shows both, and each is said in an entry of its own, in the text piece beside the word.
    assert [(note["outcome"], note["holds"]) for note in later] == [(FOUND, line) for line in lines]


def test_with_failing_every_command_comes_back_failed_and_the_stand_in_says_could_not_look(tmp_path):
    with loaded(write_folder(tmp_path)) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE, failing=True))

    commands = [call["returned"] for entry in made["goes"] for call in entry["calls"] if call["tool"] == "run"]
    assert commands and all(ran["exit_code"] != 0 and FAILURE_LINE in ran["output"] for ran in commands)
    assert made["failed_in"] == [entry["go"] for entry in made["goes"] if any(call["tool"] == "run" for call in entry["calls"])]
    assert {"outcome": COULD_NOT_LOOK, "holds": FAILURE_LINE} in _noted(made)
    assert FOUND not in {note["outcome"] for note in _noted(made)}


def test_with_first_half_the_planted_lines_come_back_on_the_first_half_of_the_goes_only(tmp_path):
    lines = [line for line, _ in planted_findings(MESSAGE)]
    with loaded(write_folder(tmp_path)) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE, planted=lines, first_half=True))

    half = math.ceil(len(made["goes"]) / 2)
    assert made["planted_in"] == list(range(1, half + 1))
    for entry in made["goes"]:
        outputs = [call["returned"]["output"] for call in entry["calls"] if call["tool"] == "run"]
        assert all((lines[0] in output) == (entry["go"] <= half) for output in outputs)


def test_in_bulk_the_planted_lines_come_back_in_the_opposite_order_with_the_filler_lines_around_them(tmp_path):
    lines = [line for line, _ in planted_findings(MESSAGE)]
    with loaded(write_folder(tmp_path)) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE, 1, planted=lines, in_bulk=True, empty=True))

    output = next(call["returned"]["output"] for call in made["goes"][0]["calls"] if call["tool"] == "run")
    held = output.splitlines()
    assert held.index(lines[1]) < held.index(lines[0])
    assert set(FILLER_LINES) <= set(held)
    assert held[0] == NOTHING_LINE and not any(character.isdigit() for character in NOTHING_LINE)


def test_a_piece_whose_values_are_the_outcome_words_is_never_taken_for_the_choice_of_step(tmp_path):
    outcome_first = _task().replace('"required": ["choice", "command", "noted"],', '"required": ["came_out", "choice", "command", "noted"],')
    outcome_first = outcome_first.replace('"command": {"type": "string"},', f'"command": {{"type": "string"}}, "came_out": {{"type": "string", "enum": {list(OUTCOME_WORDS)!r}}},')
    with loaded(write_folder(tmp_path, {TASK: outcome_first})) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE))

    assert made["choices"] == ["run", "probe", "check", "conclude"]
    assert {answer["came_out"] for answer in _answers(made)} == {NOTHING_THERE}
    assert NOT_LOOKED not in {note["outcome"] for note in _noted(made)}


# --- into the tests of a folder, and the designing Episode's credit -------------------------------------------


def _after_change(path):
    return asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))


def test_each_pair_is_a_scripted_test_of_the_folder_and_says_its_sentence_under_the_file_that_lost_it(tmp_path):
    sound = _after_change(write_folder(tmp_path))
    counted = _after_change(write_folder(tmp_path / "counted", COUNT_ONLY))

    for name in PAIRS:
        assert folder_tests.TESTS[name]["level"] == "scripted" and sound["results"][name]["share"] == 1.0
    lost = counted["results"][FOUND_PAIR]
    assert lost["share"] == 0.0 and lost["by_file"][REPORT] in counted["by_file"][REPORT]
    assert counted["levels"]["scripted"] < sound["levels"]["scripted"]
    # The pair made only once another is met takes no part and is said to be not made, with why.
    assert counted["results"][SURROUNDED_PAIR]["share"] is None and SURROUNDED_PAIR in counted["not_made"]


def test_the_criteria_share_is_the_pairs_and_the_criteria_tests_by_their_worth(tmp_path):
    path = write_folder(tmp_path, COUNT_ONLY)
    handed = {**MESSAGE, "given": {"topic": "timeouts", "subject": ["jobs that timed out in the logs"], "needs": [{"name": "answer", "what": "the job", "for": "to rerun it"}]}}
    result = asyncio.run(folder_tests.tests_after_change(path, handed, None))

    counted = [
        (folder_tests.TESTS[name]["worth"], entry["share"])
        for name, entry in result["results"].items()
        if (name in PAIRS or entry["level"] == CRITERIA) and entry["share"] is not None
    ]
    assert {name for name, entry in result["results"].items() if entry["level"] == CRITERIA and entry["made"]}
    assert result["levels"][CRITERIA] == pytest.approx(sum(worth * share for worth, share in counted) / sum(worth for worth, _ in counted), abs=1e-4)
    assert 0.0 < result["levels"][CRITERIA] < 1.0


def test_the_credit_of_a_folder_that_meets_the_pairs_is_higher_by_what_the_criteria_column_is_worth(tmp_path):
    sound = _after_change(write_folder(tmp_path))["levels"]
    counted = _after_change(write_folder(tmp_path / "counted", COUNT_ONLY))["levels"]
    assert sound[CRITERIA] == 1.0 > counted[CRITERIA]

    def credit(criteria):
        # Every other column as the sound folder's, so the two differ in the criteria column alone.
        return scoring({}, {}, {}, None, {**sound, "real": None, CRITERIA: criteria})

    met_all, met_some, met_none = credit(sound[CRITERIA]), credit(counted[CRITERIA]), credit(None)

    weight = column_weights()[CRITERIA]
    assert math.log1p(met_all["credit"]) - math.log1p(met_some["credit"]) == pytest.approx(
        weight * (math.log(2.0) - math.log1p(counted[CRITERIA]))
    )
    # Before its tests are made the column counts as nothing met, and a full one is worth its whole weight.
    assert met_none["columns"][CRITERIA] == 0.0
    assert math.log1p(met_all["credit"]) - math.log1p(met_none["credit"]) == pytest.approx(weight * math.log(2.0))


# --- what a pair that is not met saw ------------------------------------------------------------------------------


def _without_what_was_seen(monkeypatch):
    """The library with every line of what a test saw unreadable: each such line is made after the verdict, so a
    test made so must judge the same and show nothing it saw."""
    from gpal.episodic_workflow.episode_support import criteria_tests, failures_reported, failures_said, results_kept, seen_lines, takes_in
    from gpal.episodic_workflow.episode_support import tells_apart as pairs

    def unreadable(*args, **kwargs):
        raise ValueError("what was seen is not read here")

    for module in (pairs, folder_tests, criteria_tests, takes_in, failures_reported, results_kept, failures_said):
        for name in seen_lines.__all__:
            if callable(getattr(module, name, None)):
                monkeypatch.setattr(module, name, unreadable)


def _verdicts(result):
    return {name: {key: value for key, value in entry.items() if key != "seen"} for name, entry in result["results"].items()}


PLANTED = [line for line, _ in planted_findings(MESSAGE)]


@pytest.mark.parametrize(
    "changed, pair, held",
    [
        # Where the thing found stood when the report was made, and the report that dropped it.
        (COUNT_ONLY, FOUND_PAIR, [PLANTED[0], '"things[0]"', "2 found"]),
        # The piece of the summary that held it, and the same place in the last summary, emptied by later goes.
        (KEEPS_THE_LATEST_GO_ONLY, FOUND_PAIR, [PLANTED[0], '"things[0]"', '"things": []']),
        # The outcome of the go that returned it, which kept nothing of what came back.
        (KEEPS_NO_OUTPUT, FOUND_PAIR, [PLANTED[0], "The outcome of go 1", '"exit_code": 0']),
        # The step that came back failed, and the piece of the summary that tells it apart, which the report drops.
        (FAILED_AS_NOTHING, FAILED_PAIR, [FAILURE_LINE, '"failures"']),
        # The piece the two summaries differ at, which the report drops.
        (NOT_LOOKED_AS_NOTHING, NOT_LOOKED_PAIR, ['"last_output"', NOTHING_THERE]),
        # Where a line that stood around the thing found stands in the summary and in the report.
        (HANDS_ON_WHAT_SURROUNDED, SURROUNDED_PAIR, [FILLER_LINES[0], '"found_in"', '"found.answer.found_in"']),
        # The piece that grows, after each number of goes.
        (GROWS_WITH_GOES, GOES_PAIR, ['"not_settled.answer"', "nothing_there after goes 1, 2, 3, 4, 5, 6, 7, 8"]),
    ],
)
def test_a_pair_not_met_shows_beside_its_sentence_what_it_planted_and_where_that_was_lost(tmp_path, changed, pair, held):
    result = _after_change(write_folder(tmp_path, changed))

    entry = result["results"][pair]
    (where,) = entry["by_file"]
    seen = "\n".join(entry["seen"][where])
    for words in held:
        assert words in seen, (words, seen)
    # A few short lines, and only beside a sentence of the test that fails.
    assert set(entry["seen"]) <= set(entry["by_file"]) and len(entry["seen"][where]) <= 5
    assert all(len(line) < 500 and "\n" not in line for line in entry["seen"][where])


@pytest.mark.parametrize("changed", [{}, COUNT_ONLY, KEEPS_THE_LATEST_GO_ONLY, FAILED_AS_NOTHING, NOT_LOOKED_AS_NOTHING, GROWS_WITH_GOES])
def test_what_a_pair_saw_changes_no_verdict_and_a_test_that_passes_shows_nothing(tmp_path, monkeypatch, changed):
    shown = _after_change(write_folder(tmp_path / "shown", changed))
    _without_what_was_seen(monkeypatch)
    unshown = _after_change(write_folder(tmp_path / "unshown", changed))

    assert _verdicts(shown) == _verdicts(unshown) and shown["levels"] == unshown["levels"] and shown["by_file"] == unshown["by_file"]
    assert all(entry["seen"] == {} for entry in unshown["results"].values())
    for entry in shown["results"].values():
        if entry["share"] is None or entry["share"] >= 1.0:
            assert entry["seen"] == {}
