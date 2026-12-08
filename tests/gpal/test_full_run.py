"""One whole GPAL run, from the real entry through the real loop, with a child designed, run, and the record continued.

The run goes through ``gpal.run.run_task`` on the real root folder. What is
scripted is only what would reach outside the process: the model transport,
which answers each ask by its role (the root's choices, read_task's question,
the designing Episode's choices, the built Episode's ask for its counting
command and each grader's ask), every answer checked against the form the ask
carries: the designing Episode writes, one file a go, the example folder
``share_with_needs`` of the checks' own tests with a read_from_parent that
requires "settle" and "for" as pieces under "given" (the fault a real run's
folder had), and after its check go writes that file as it is; the built
Episode runs one real command in the working folder; and the clock, which
reads the times the table gives at the root's goes, one second a reading at the
designing Episode's (which reads it when each go begins and when its step has
finished), and the time each go takes as the runner measures it, one second a
go, the same in every process. The file tools are the library's own. A grader answers every question
its ask carries: a principle yes, quoting a real line of a file it was shown, a
violation no, and each principle about the goal no, with a sentence saying what
is wrong. Every command is real and runs in a temporary working folder.

The run, as the table below has it: the root names one measure, the subject, a
limit in uses, a limit in seconds and one truth; reads the task; lists the working folder;
susses out two things the task provides, one quoted from the statement and one
seen in what the listing printed; susses out the first of them again; uses it
in a command; has design_child build the folder around it with a list of needs
(a write for each file, a check go on made-up inputs holding an unmistakable
number, a write that fixes one file, a try that makes one real go of the folder,
which runs its one real command, then reads until its own stop rule ends it); runs the folder, which counts the
files holding the word with one real command and reports the share as the
sheet of the library's count_out_of beside the same share as one number, and
the lines of each file, which no need names; has refine_child tune that
folder's stop rule on that run, weighing what a run keeps and saves evenly, its
model trying settings until its own stop rule ends it; carries out a calculation and
enters it through scores_over_splits; carries out a step that asks the truth
and enters what it printed; reads the saved output of its listing with a
command; and ends by its own stop rule once the seconds the task allows are
spent.

The contracts, each stated again where it is asserted: the root's credit rises
when it susses out an item and at the first use of one, and the same name again
adds nothing; the item the design is built around reaches design_child under
given -> situation with the time, every ask of its model, and the built
Episode's message at its run; the needs reach design_child under given -> needs,
every ask of its model shows them, and the built Episode's run message holds them, every need
asked; the binding check needs_come_back tries the folder on the message the
root's own code builds and judges its trial report as a run judges one:
it fails while the folder requires a piece the root's code does not give, and
passes once that is fixed; the record holds the designing Episode's run with
code checks and a sheet for every element, and its credit is the scoring
sheet's; the design's report, as the root's summary and every view hold it,
carries no made-up value from the check go and no quoted line, and shows the
Episode as never run until it runs; the root's summary and view hold, for the
run, what it found and could not settle as they came, and the file the whole
report is kept in; the single measurement the report gives beside
the sheet of the same share is taken once; the root's summary shows the
design's sheets, the child's run and what came of it, the limits with what is
left after the truth step, task scores in the right columns, the gap when both
exist, and what the yield estimator expects of each way that has been used,
the "design" line marked as the root's own estimate until the design and the
"refine" line naming the Episode between its run and its refine and nothing
after; the refine go commissions refine_child with the Episode, its folder, the
message its run was sent, that run whole and the root's weights, takes its
report as it stands with the credit it ended with, records it under the Episode
and not as a run, and shows how the run ended and what the refine produced; the
design go raises the root's credit, and the refine go does when the refine
earned anything; at
no go is any way's cost above what is left to earn at that go; no number of a
child reaches the root's sheet as observed; every carried-out command's output
is in the file its outcome names, which a later command of the run reads, and
no choice look_back exists; the root's credit after each go is credit.credit
of the summary at that go, and the stop decision recorded is should_stop of the
fit of the record up to that go; a run cut in the middle of a go and continued
gives the same result, makes no command or ask twice and replays the clock;
and the final report holds every piece the root offers.
"""

from __future__ import annotations

import asyncio
import copy
import itertools
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from collections.abc import Mapping
from pathlib import Path
from types import SimpleNamespace

import jsonschema
import pytest

from episode_runtime import folder_runner
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.episode_support import clock
from gpal.episodic_workflow.episode_support import episode_folder_checks_needs as needs_check
from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS
from gpal.episodic_workflow.episode_support.episode_graders_questions import PRINCIPLE, QUESTIONS
from gpal.episodic_workflow.episode_support.statistical_tests import count_out_of
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root import task_tried as root_tried
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root import yield_estimator
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child.credit import checks_of
from gpal.episodic_workflow.root.messages.final_to_parent import OFFERS
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_ASKED, DESIGN_CHILD, REFINE_CHILD, SITUATION, SITUATION_PARTS
from gpal.episodic_workflow.episode_support.settings_replay import recorded_run
from gpal.episodic_workflow.root.messages.read_from_child import design_held, read_from_child
from gpal.episodic_workflow.root.task_admit import ADMIT
from gpal.episodic_workflow.root.yield_estimator import FIRST_USE_OF
from gpal.run import ROOT_FOLDER, run_task
from llm_call_library import ModelTransportResponse
from method_loop import episode_folder_run
from method_loop.episode_folder import loaded
from tests.gpal.episode_support.test_episode_folder_checks import RECORDS
from tests.gpal.test_root_planner import ENTRIES, MEASURE, NAMED, PRINTS, PRINTS_SCORES, SCORER, TASK, TIME, _standing

# -- the scripted run, in one table ------------------------------------------------------------------------------

# The statement of the planner's tests, with a sentence offering the tool the built Episode is built around.
OFFERED = "You can count the lines of files with wc -l."
STATEMENT = f"{TASK} {OFFERED}"
FIXED = Path(__file__).parent / "episode_support" / "episode_folders" / "share_with_needs"
NAME = FIXED.name  # the folder the root has built
START = 1000.0
# A step that prints nothing: the last goes, which only let time pass.
NOTHING_PRINTED = {"choice": "carry_out", "command": "true"}
LOOK_GO, NOTE_GO, NOTED_AGAIN, FIRST_USE, DESIGN_GO, RUN_GO, REFINE_GO, TRUTH_STEP, READ_AGAIN = 3, 4, 5, 6, 7, 8, 9, 12, 14
# Two things the task provides: one quoted from the statement, one seen in what the listing of go 3 printed.
COUNTER = {
    "name": "line_counter",
    "kind": "tool",
    "what": "counts the lines of files",
    "how": "cat <files> | wc -l",
    "mark": "wc -l",
    "quoted_from_task": OFFERED,
    "seen_in": None,
    "spends": None,
    # What it can show for the measure, and what it covers, in the statement's words.
    "can_show": [{"measure": MEASURE["name"], "shows": "neither", "quoted": "count the lines of files"}],
    "covers": ["the lines of files"],
}
# What the Episode built around the counter is handed of it.
HANDED = [{part: COUNTER[part] for part in (*SITUATION_PARTS, "can_show", "covers")}]
TEXTS = {
    "name": "texts",
    "kind": "data",
    "what": "the text files the word is looked for in",
    "how": "a.txt",
    "mark": "a.txt",
    "quoted_from_task": None,
    "seen_in": {"go": LOOK_GO, "text": "a.txt"},
    "spends": None,
}
# What the root needs back from the Episode it has built: the share for its measure, and a line of words.
NEEDS = [
    {"name": "share", "what": "the share of the text files that hold the word", "for": "to weigh it on the measure", "measure": MEASURE["name"]},
    {"name": "counted", "what": "how many files hold the word, in words", "for": "to read beside the share"},
]
DESIGN = {
    "choice": "design",
    "name": NAME,
    "settle": "What share of the text files in the working folder hold the word needle.",
    "needs": NEEDS,
    "known": "the files are a.txt and b.txt in the working folder",
    "built_around": [COUNTER["name"]],
}
# The root's model leaves "asked" out, and gives nothing under "given": code adds the needs and the situation.
RUN = {
    "choice": "run",
    "runs": [{"episode": NAME, "settle": "what share of the files hold the word", "for": "weighing", "given": {}}],
}
# The root has the built Episode's stop rule tuned for its next run, weighing what a run keeps and saves evenly.
REFINE = {"choice": "refine", "episode": NAME, "refine_for": {"kept": 0.5, "time_saved": 0.5}}
# The refining Episode's tries, each a setting of the built Episode's stop rule, until its own stop rule ends it.
REFINE_TRIES = [
    {"choice": "try", "why": "stop sooner after the credit stops coming", "settings": {"worth": worth}}
    for worth in (0.3, 0.5, 0.8, 1.2, 2.0, 3.0, 5.0, 8.0, 0.25, 0.22, 0.21, 0.4)
]
# The role refine_child asks its model under.
REFINING = "refine_child"


def _root_goes(saved: Path) -> list:
    """The root's goes, each with the seconds from the start of its first go at which it starts. ``saved`` is where
    the run keeps the root's outputs, which a later command reads."""

    return [
        (NAMED, 0.0),  # 1: one measure, the subject, a limit in uses, a limit in seconds, one truth
        ({"choice": "read_task"}, 10.0),  # 2
        ({"choice": "carry_out", "command": "ls"}, 20.0),  # 3: prints a.txt and b.txt
        ({"choice": "note", "items": [COUNTER, TEXTS]}, 30.0),  # 4
        ({"choice": "note", "items": [{**COUNTER, "what": "counts lines"}]}, 40.0),  # 5: the same name
        ({"choice": "carry_out", "command": "cat b.txt | wc -l"}, 50.0),  # 6: its first use
        (DESIGN, 60.0),  # 7: design_child builds the folder around the counter, for the needs
        (RUN, 70.0),  # 8: the folder runs
        (REFINE, 75.0),  # 9: refine_child tunes the folder's stop rule on that run
        ({"choice": "carry_out", "command": PRINTS_SCORES}, 80.0),  # 10: a calculation
        ({"choice": "enter", "from_go": 10, "entries": ENTRIES[:1]}, 90.0),  # 11: calculated
        ({"choice": "carry_out", "command": PRINTS, "truth": SCORER["name"]}, 100.0),  # 12
        ({"choice": "enter", "from_go": 12, "entries": [{"measure": MEASURE["name"], "value": 0.23}]}, 110.0),
        # 14: the listing of go 3 is no longer shown; its saved output is read again by a command.
        ({"choice": "carry_out", "command": f"grep -n 'txt' {saved / f'go_{LOOK_GO}_output.txt'}"}, 120.0),
        (NOTHING_PRINTED, 130.0),  # 15
        (NOTHING_PRINTED, TIME["amount"] + 100.0),  # 16: the seconds the task allows are spent, so the stop rule ends the root
    ]


ROOT_GOES = _root_goes(Path("saved"))
# read_task's answer: what the naming says, in read_task's form.
READ_TASK_ANSWER = {
    root_words.JUDGED_ON: [{"quantity": MEASURE["meaning"], "sentence": MEASURE["quoted_from_task"]}],
    root_words.LIMITS: [
        {"what": limit["what"], "unit": limit["unit"], "amount": limit["amount"], "sentence": limit["quoted_from_task"]}
        for limit in (NAMED["limits"])
    ],
    root_words.TRUTHS: [
        {"what": SCORER["what"], "about": MEASURE["meaning"], "uses_up": "one submission", "sentence": SCORER["quoted_from_task"]}
    ],
}
# design_child's goes after its writes and its check go: a try, then reads, to its stop.
TRY = {"choice": "try", "why": "see what one real go of the folder does"}
AGAIN = {"choice": "read", "why": "look again", "file": "task.py"}
MOST_DESIGN_GOES = 40
# The role the built Episode asks its model for the counting command under.
COUNTING = "writes the counting command"
# A number nothing but the check go's made-up outcomes holds.
MADE_UP = 918273645
# The files the built Episode counts: 1 of the 2 holds the word.
FILES = {"a.txt": "hay needle hay\nmore hay\nneedle again\n", "b.txt": "hay hay\n"}
SHARE = count_out_of(1, len(FILES))
# The one real command the built Episode runs: it works out and prints the count, the share and the lines of the
# files of one-letter names, so the output a run keeps beside them is never counted.
COUNTS = (
    "python3 -c \"import glob; f = sorted(glob.glob('?.txt')); h = [x for x in f if 'needle' in open(x).read()]; "
    "print('files holding the word:', len(h), 'of', len(f)); print('share:', len(h) / len(f)); "
    "[print('lines in', x + ':', len(open(x).read().splitlines())) for x in f]\""
)
# What a check go makes up: what the command of a go of the folder prints, and what its model answers.
MADE_UP_COMMANDS = [
    {"command": "python3 count.py", "exit_code": 0, "output": "files holding the word: 1 of 2\nshare: 0.5\nlines in a.txt: 3\nlines in b.txt: 1\n"}
]
# The read_from_parent of the folder as it is first written: "settle" and "for" required under "given".
UNFIXED_READ = (FIXED / "messages" / "read_from_parent.py").read_text(encoding="utf-8").replace(
    "REQUIRED = ()", 'REQUIRED = ("settle", "for")'
).replace('ACCEPTS = {', 'ACCEPTS = {\n    "settle": "what to settle",\n    "for": "what the parent does with it",')
# The folder the root has built reports each task score with what shows it, the command and the printed line that
# holds the number: the example's task keeps those lines, its summary carries them, and its report gives them.
SHOWN_BY = {
    "task.py": [
        (
            """        outcome["counted"] = f"{held} of the {looked} files hold the word {summary['word']}"\n""",
            """        outcome["counted"] = f"{held} of the {looked} files hold the word {summary['word']}"\n        outcome["counted_line"] = counted.group(0)\n""",
        ),
        (
            """        outcome["share"] = float(share.group(1))\n""",
            """        outcome["share"] = float(share.group(1))\n        outcome["share_line"] = share.group(0)\n""",
        ),
    ],
    "messages/internal_summary.py": [
        (
            """            share = {"sheet": outcome["sheet"], "value": outcome.get("share"), "go": go}\n""",
            """            share = {"sheet": outcome["sheet"], "value": outcome.get("share"), "go": go}\n"""
            """            share.update({part: outcome.get(part) for part in ("command", "counted_line", "share_line")})\n""",
        ),
    ],
    "messages/final_to_parent.py": [
        (
            """                {"measure": measure, "sheet": share["sheet"], "go": share["go"]},\n""",
            """                {"measure": measure, "sheet": share["sheet"], "go": share["go"], "shown_by": {"command": share.get("command"), "line": share.get("counted_line")}},\n""",
        ),
        (
            """                {"measure": measure, "value": share["value"], "go": share["go"]},\n""",
            """                {"measure": measure, "value": share["value"], "go": share["go"], "shown_by": {"command": share.get("command"), "line": share.get("share_line")}},\n""",
        ),
    ],
}


def _reporting_what_shows_it(files: dict[str, str]) -> dict[str, str]:
    """The example's files with each task score of its report given with what shows it."""

    files = dict(files)
    for file, changes in SHOWN_BY.items():
        for old, new in changes:
            assert files[file].count(old) == 1, (file, old)
            files[file] = files[file].replace(old, new)
    return files


# What a grader says of a principle about the goal: it answers no, and says what is wrong.
WRONG = "goal.py names no command whose output settles it"

ROOT, DESIGN_PATH, CHILD_PATH = ROOT_FOLDER.name, f"{ROOT_FOLDER.name}/{DESIGN_CHILD}", f"{ROOT_FOLDER.name}/{NAME}"
REFINE_PATH = f"{ROOT}/{REFINE_CHILD}"
GRADER = "episode_graders."
TEXT_CHARS = settings_from({})["shown_text_chars"]


def _check():
    message = {"settle": "s", "for": "f", "asked": [need["name"] for need in NEEDS], "given": {"needs": NEEDS}}
    made_up = [{"sheet": SHARE, "share": 0.5, "counted": "1 of the 2 files hold the word", "lines_per_file": {"a.txt": MADE_UP}}]
    with loaded(FIXED) as folder:
        given = folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
        summary = folder.parts["internal_summary"].internal_summary
        more_established = [summary(copy.deepcopy(given), []), summary(copy.deepcopy(given), copy.deepcopy(made_up))]
        counted_only = summary(copy.deepcopy(given), [{"counted": "1 of the 2 files hold the word"}])
    return {
        "choice": "check",
        "why": "try the folder's parts",
        "asked": message["asked"],
        "given": message["given"],
        "outcomes": made_up,
        "more_established": more_established,
        "unrelated_pairs": [],
        "records": RECORDS,
        "commands": MADE_UP_COMMANDS,
        "answers": [{"command": "python3 count.py", "why": "it counts the files"}],
        "filled_pairs": [[counted_only, more_established[1]]],
    }


def _design_goes() -> list[dict]:
    """design_child's goes: a write for each file of the folder, read_from_parent with the fault; a check go; a write
    of read_from_parent as it is; a try; then reads to its stop."""

    files = _reporting_what_shows_it({path.relative_to(FIXED).as_posix(): path.read_text(encoding="utf-8") for path in sorted(FIXED.rglob("*.py"))})
    files["messages/read_from_parent.py"] = UNFIXED_READ
    writes = [{"choice": "write", "why": f"{file} is to be written", "file": file, "text": text} for file, text in files.items()]
    fixed = (FIXED / "messages" / "read_from_parent.py").read_text(encoding="utf-8")
    fix = {"choice": "write", "why": "the message the root builds is refused", "file": "messages/read_from_parent.py", "text": fixed}
    return [*writes, _check(), fix, TRY] + [AGAIN] * MOST_DESIGN_GOES


def _answered(request) -> dict:
    """Every question the grader's ask carries, answered: a principle yes, quoting the first line of the first file it
    was shown that the folder holds, but a principle about the goal no; a violation no."""

    element = request.call_role[len(GRADER) :]
    text = request.messages[-1]["content"]
    files, questions = text.split("\nFILES\n", 1)[1].rsplit("\n\nQUESTIONS\n", 1)
    shown = re.split(r"(?m)^=== (.+) ===\n", files)[1:]
    file, held = next((file, held) for file, held in zip(shown[::2], shown[1::2]) if not held.startswith("(this folder has no"))
    quote = next(line for line in held.splitlines() if line.strip())
    kinds = {question["ask"]: question["kind"] for question in QUESTIONS[element]}
    answers = []
    for number, ask in re.findall(r"(?m)^(\d+)\. (.*)$", questions):
        if kinds[ask] == PRINCIPLE and element != "goal":
            answers.append({"question": int(number), "answer": "yes", "file": file, "quote": quote, "why": f"{file} says so"})
        else:
            why = WRONG if kinds[ask] == PRINCIPLE else "nothing in the files does that"
            answers.append({"question": int(number), "answer": "no", "file": None, "quote": None, "why": why})
    return {"answers": answers}


def _thawed(value):
    """A form as the transport is handed it, read-only views and tuples within, as plain JSON."""

    if isinstance(value, Mapping):
        return {key: _thawed(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_thawed(item) for item in value]
    return value


# The designing Episode's task, whose goes read the clock on a timeline of their own.
DESIGN_TASK = Path(design_task.__file__).resolve()


def _designing() -> bool:
    """Whether the clock is being read by a go of the designing Episode."""

    frame = sys._getframe(1)
    while frame is not None:
        if Path(frame.f_code.co_filename).resolve() == DESIGN_TASK:
            return True
        frame = frame.f_back
    return False


class ScriptEnded(BaseException):
    """The table has no answer left: the run went on past where the table ends."""


class Cut(BaseException):
    """Ends the process right after one event is written, as a process that is cut off ends."""


class World:
    """Everything outside the process, scripted: the model and the clock.

    A run and its continuation share one World, as a process cut off and the one that continues it share the
    world outside them.
    """

    def __init__(self, base: Path):
        self.base = base
        self.working = base / "working"
        self.working.mkdir(parents=True)
        for file, text in FILES.items():
            (self.working / file).write_text(text, encoding="utf-8")
        self.out = base / "run"
        self.saved = self.out.resolve() / "state" / "saved"
        self.table = _root_goes(self.saved)
        self.root_goes = [choice for choice, _ in self.table]
        self.readings = [START + at for _, at in self.table]
        self.design_goes = _design_goes()
        self.refine_goes = list(REFINE_TRIES)
        self.asked: list = []
        # The time each go takes, as the runner measures it: one second a go, the same in every process.
        self.ticks = itertools.count()
        # The designing Episode's readings: one second apart, after the table's last reading.
        self.design_readings = itertools.count(START + self.table[-1][1] + 1)

    async def transport(self, request):
        role = request.call_role or ""
        if role.startswith(GRADER):
            answer = _answered(request)
        elif role == root_words.READ_TASK_ROLE:
            answer = READ_TASK_ANSWER
        elif role == COUNTING:
            answer = {"command": COUNTS, "why": "it counts the files and prints the share"}
        else:
            script = {root_task.ROLE: self.root_goes, design_task.ROLE: self.design_goes, REFINING: self.refine_goes}[role]
            if not script:
                raise ScriptEnded(role)
            answer = script.pop(0)
        jsonschema.validate(answer, _thawed(request.answer_schema))
        self.asked.append((role, request))
        return ModelTransportResponse(text=json.dumps(answer), route={"model": "scripted"})

    def now(self) -> float:
        if _designing():
            return float(next(self.design_readings))
        if not self.readings:
            raise ScriptEnded("clock")
        return self.readings.pop(0)

    def design_views(self) -> list[str]:
        """What the designing Episode's model was shown at each of its asks."""

        return [request.messages[-1]["content"] for role, request in self.asked if role == design_task.ROLE]

    def counting_asks(self) -> int:
        return sum(1 for role, _ in self.asked if role == COUNTING)

    def run(self, cut=None) -> dict:
        with pytest.MonkeyPatch.context() as patch:
            patch.setattr(clock, "time", SimpleNamespace(time=self.now))
            patch.setattr(episode_folder_run, "time", SimpleNamespace(monotonic=lambda: float(next(self.ticks))))
            if cut is not None:
                written = folder_runner._Recorder.__call__

                def record(recorder, event):
                    written(recorder, event)
                    if cut(event):
                        raise Cut()

                patch.setattr(folder_runner._Recorder, "__call__", record)
            return asyncio.run(
                run_task(
                    STATEMENT,
                    transport=self.transport,
                    terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(self.working)}),
                    out_dir=self.out,
                    settings=settings_from({}),
                )
            )

    def events(self, kind: str | None = None, episode: str | None = None) -> list[dict]:
        lines = (self.out / folder_runner.RECORD).read_text(encoding="utf-8").splitlines()
        return [
            event
            for event in map(json.loads, lines)
            if (kind is None or event["event"] == kind) and (episode is None or event["episode"] == episode)
        ]

    def outcomes(self) -> list[dict]:
        return [event["outcome"] for event in self.events("go", ROOT)]

    def summary(self, count: int | None = None) -> dict:
        outcomes = self.outcomes()
        return internal_summary({"task": STATEMENT}, outcomes if count is None else outcomes[:count])

    def views(self) -> dict[int, str]:
        """The whole text the root was shown at each go, by go number."""

        asks = [request for role, request in self.asked if role == root_task.ROLE]
        return {go: request.messages[-1]["content"] for go, request in enumerate(asks, start=1)}

    def shown(self) -> dict[int, dict]:
        """What the root was shown of where it stands at each go, by go number."""

        asks = [request for role, request in self.asked if role == root_task.ROLE]
        return {go: _standing(request) for go, request in enumerate(asks, start=1)}


@pytest.fixture(scope="module")
def whole(tmp_path_factory):
    """The run made whole, with no cut: its result and the world it ran in."""

    world = World(tmp_path_factory.mktemp("whole"))
    world.result = world.run()
    return world


# -- the run went as the table says ---------------------------------------------------------------------------------


def test_the_run_makes_the_tables_goes_and_ends_by_its_own_stop_rule(whole):
    outcomes = whole.outcomes()
    assert [outcome.get("choice") for outcome in outcomes] == [
        None if go == NOTED_AGAIN else choice["choice"] for go, (choice, _) in enumerate(ROOT_GOES, start=1)
    ]
    assert [outcome["at"] for outcome in outcomes] == [at for _, at in ROOT_GOES]
    # Only sussing out a name already in the situation was refused.
    assert [go for go, outcome in enumerate(outcomes, start=1) if outcome.get("rejected")] == [NOTED_AGAIN]
    stops = whole.events("stop", ROOT)
    assert [event["stop"] for event in stops][-1] is True and not any(event["stop"] for event in stops[:-1])
    assert whole.result["ended_by"] == "yield_stop" and whole.result["goes"] == len(ROOT_GOES)
    # The built Episode ran its one real command once in the design's try and once in the root's run, and the run's
    # report holds the share it printed.
    assert whole.counting_asks() == 2
    assert whole.events("report", CHILD_PATH)[0]["report"]["found"]["share"][0]["sheet"] == SHARE


# -- what the task provides, sussed out and used -----------------------------------------------------------------------------


def test_the_credit_rises_when_an_item_is_sussed_out_and_at_a_first_use_and_the_same_name_again_adds_nothing(whole):
    credits = {event["go"]: event for event in whole.events("credit", ROOT)}
    outcomes = whole.outcomes()
    noted = whole.summary()[SITUATION]

    # The two items, one quoted from the statement and one seen in what the listing printed, each as sussed out.
    assert [item["name"] for item in noted] == [COUNTER["name"], TEXTS["name"]]
    seen = noted[1]["seen_in"]
    assert noted[0]["quoted_from_task"] == OFFERED and {part: seen[part] for part in TEXTS["seen_in"]} == TEXTS["seen_in"]
    # Code adds the command carried out at that go and the file that keeps its whole output.
    assert seen["command"] == outcomes[LOOK_GO - 1]["command"] and Path(seen["file"]).read_text(encoding="utf-8") == outcomes[LOOK_GO - 1]["output"]
    assert TEXTS["seen_in"]["text"] in outcomes[LOOK_GO - 1]["output"]
    assert credits[NOTE_GO]["credit_after"] > credits[NOTE_GO]["credit_before"]
    # The same name again is refused and adds nothing; the item stays as first sussed out.
    assert "already in your situation" in outcomes[NOTED_AGAIN - 1]["rejected"]["why"]
    assert credits[NOTED_AGAIN]["credit_after"] == credits[NOTED_AGAIN]["credit_before"]
    assert noted[0]["what"] == COUNTER["what"]
    # The first command that held the counter's mark and exited 0 is its first use, and the credit rose again.
    assert outcomes[FIRST_USE - 1][FIRST_USE_OF] == [COUNTER["name"]] and outcomes[FIRST_USE - 1]["exit_code"] == 0
    assert credits[FIRST_USE]["credit_after"] > credits[FIRST_USE]["credit_before"]
    assert noted[0]["tried"] == [FIRST_USE] and noted[1]["tried"] == []


def _design_checks(whole):
    """The checks the designing Episode made of the folder as it last stood: its own record, which its report leaves out."""

    return next(go["outcome"]["checks"] for go in reversed(whole.events("go", DESIGN_PATH)) if "checks" in go["outcome"])


def test_what_the_design_is_built_around_reaches_design_child_its_model_and_the_built_episode_at_its_run(whole):
    handed = HANDED
    given = whole.events("message", DESIGN_PATH)[0]["message"]["given"]

    assert given[SITUATION] == handed
    assert given["time"] == {"allowed": TIME["amount"], "elapsed": ROOT_GOES[DESIGN_GO - 1][1]}
    assert whole.design_views()
    for text in whole.design_views():
        assert "WHAT THE EPISODE IS TO BE BUILT AROUND" in text and "THE TIME" in text
        assert all(COUNTER[part] in text for part in ("name", "what", "how", "mark"))
        assert COUNTER["can_show"][0]["quoted"] in text and COUNTER["covers"][0] in text
    # The built Episode is handed it again in the message of its run, whatever the root's model wrote there.
    assert whole.events("message", CHILD_PATH)[0]["message"]["given"][SITUATION] == handed
    assert SITUATION not in RUN["runs"][0]["given"]
    # It was built around it, as the summary and the checks of its design say.
    assert whole.summary()["episodes"][NAME]["built_around"] == [COUNTER["name"]]
    assert _design_checks(whole)["built_around_used"]["passed"] is True


def test_the_needs_reach_design_child_every_ask_of_its_model_and_the_built_episodes_run_message(whole):
    given = whole.events("message", DESIGN_PATH)[0]["message"]["given"]
    assert given["needs"] == NEEDS
    for text in whole.design_views():
        assert "WHAT ITS PARENT NEEDS BACK, NEED BY NEED" in text
        assert all(need["name"] in text and need["what"] in text for need in NEEDS)
    # The run message: code adds the needs under "given", and every need is asked, since the root's request names none.
    message = whole.events("message", CHILD_PATH)[0]["message"]
    assert message["given"]["needs"] == NEEDS and "needs" not in RUN["runs"][0]["given"]
    assert message["asked"] == [need["name"] for need in NEEDS] and "asked" not in RUN["runs"][0]
    # The measure it was built for reaches design_child, its model and the run; so do the subject and the conditions,
    # each a piece of its own, handed whenever the root holds any.
    measure = {part: MEASURE[part] for part in ("name", "meaning")}
    assert given["measures"] == [measure] and message["given"]["measures"] == [measure] and "measures" not in RUN["runs"][0]["given"]
    for piece in ("subject", "conditions"):
        held = NAMED[piece] or None
        assert given.get(piece) == held and message["given"].get(piece) == held and piece not in RUN["runs"][0]["given"]
    assert all(f"It is about: {'; '.join(NAMED['subject'])}." in text for text in whole.design_views())


def test_the_binding_check_tries_the_roots_own_message_and_reader_failing_while_a_piece_is_required_the_root_never_gives(whole):
    goes = [go["outcome"] for go in whole.events("go", DESIGN_PATH)]
    bound = [go["checks"]["needs_come_back"] for go in goes if "checks" in go]
    # read_from_parent was written requiring "settle" and "for" as pieces under "given": once the folder loads, the
    # message the root's code builds gives neither there, so it is refused, and the reason says where each belongs.
    refusing = next(found for found in bound if "message_refused" in found["seen"])
    assert not refusing["passed"]
    refused = " ".join(refusing["seen"]["message_refused"])
    assert "'settle' is required by" in refused and "as a piece under 'given'" in refused and "another thing" in refused
    # Once a write gave it as it is, the message is taken and the trial report is one a run takes.
    fixed = next(index for index, found in enumerate(bound) if found["passed"])
    assert all(found["passed"] for found in bound[fixed:])
    seen = bound[fixed]["seen"]
    assert {need["name"] for need in NEEDS} <= set(seen["found"]) | set(seen["not_settled"])
    # The message it was tried on gives under "given" exactly what the root's code gave the real run there.
    real = whole.events("message", CHILD_PATH)[0]["message"]
    trial = needs_check.run_message(
        DESIGN["settle"], NEEDS, HANDED, real["given"]["measures"], real["given"].get("subject") or [], real["given"].get("conditions") or []
    )
    assert trial["given"] == {piece: real["given"][piece] for piece in trial["given"]} and trial["asked"] == real["asked"]
    assert _design_checks(whole)["needs_come_back"]["passed"] is True
    assert _design_checks(whole)["credit_rises_with_needs"]["passed"] is True


def test_a_run_is_read_back_from_where_the_record_is_kept_as_its_parent_was_handed_it(whole):
    # The refining Episode is told where a run is kept, never handed it: this is the read it then makes, on a record
    # the real runner wrote.
    record = whole.out / folder_runner.RECORD
    run = whole.events("message", CHILD_PATH)[0]["run"]
    read = recorded_run(str(record), run)

    credits = {event["go"]: event for event in whole.events("credit", CHILD_PATH)}
    assert read["goes"] and [go["go"] for go in read["goes"]] == sorted(credits)
    assert all(go["credit_after"] == credits[go["go"]]["credit_after"] and "outcome" in go for go in read["goes"])
    assert read["settings"] == whole.events("message", CHILD_PATH)[0]["settings"]
    with pytest.raises(LookupError):
        recorded_run(str(record), "no-such-run")
    with pytest.raises(OSError):
        recorded_run(str(whole.out / "nowhere" / folder_runner.RECORD), run)


# -- the designing Episode in the record ------------------------------------------------------------------------------


def test_the_record_holds_the_design_run_with_code_checks_and_a_sheet_for_every_element_and_its_credit_is_the_scoring_sheets(whole):
    every_go = whole.events("go", DESIGN_PATH)
    credits = whole.events("credit", DESIGN_PATH)
    given = whole.events("message", DESIGN_PATH)[0]["message"]["given"]
    assert len(every_go) == len(credits) > 2
    assert {go["outcome"]["did"] for go in every_go} == {"write", "check", "read", "try"}
    # A read or a try changed nothing and was not checked; every write and check go was.
    goes, credits = zip(*((go, credit) for go, credit in zip(every_go, credits) if go["outcome"]["did"] not in ("read", "try")))
    for go, credit in zip(goes, credits):
        outcome = go["outcome"]
        assert outcome["checks"] and all(isinstance(found["passed"], bool) for found in outcome["checks"].values())
        assert set(outcome["sheets"]) == set(ELEMENTS) and all(sheet["failed"] is None for sheet in outcome["sheets"].values())
        # Every yes a grader gave quoted lines the folder holds, and code found every one.
        assert all(
            each["quote_found"]
            for sheet in outcome["sheets"].values()
            for each in sheet["questions"]
            if each["by"] == "grader" and each["answer"] == "yes"
        )
        assert credit["credit_after"] == outcome["scoring"]["credit"]
    # The check go made every check this design has, and every write after it made them all again.
    first_check = next(index for index, go in enumerate(goes) if go["outcome"]["did"] == "check")
    assert all(set(go["outcome"]["checks"]) == set(checks_of(given)) for go in goes[first_check:])
    # It ended by its own stop rule, and its report is of the folder as the last go left it.
    assert whole.events("stop", DESIGN_PATH)[-1]["stop"] is True
    report = whole.events("report", DESIGN_PATH)[0]
    # What goes up is what came of the whole design: the asked pieces, and none of the checks or the sheets.
    assert set(report["report"]["found"]) | set(report["report"]["not_settled"]) == set(DESIGN_ASKED)
    assert report["credit"] == whole.events("credit", DESIGN_PATH)[-1]["credit_after"]
    # Once the check go gave made-up commands, what passes_on_what_matters measured is a column of the credit.
    scored = next(go["outcome"] for go in reversed(goes) if "scoring" in go["outcome"])
    assert scored["measured"]["seen"]["share"] == scored["scoring"]["columns"]["passes_on_what_matters"]


def test_the_designs_report_carries_nothing_made_up_and_shows_the_episode_never_run_until_it_runs(whole):
    # The check go's made-up outcomes held the number, and the designing Episode's own record keeps them ...
    check = next(go["outcome"] for go in whole.events("go", DESIGN_PATH) if go["outcome"]["did"] == "check")
    assert str(MADE_UP) in json.dumps(check["made_up"])
    # ... and nothing of them is in its report, in the root's summary, or in anything the root was shown.
    assert str(MADE_UP) not in json.dumps(whole.events("report", DESIGN_PATH)[0]["report"])
    assert str(MADE_UP) not in json.dumps(whole.summary())
    assert not any(str(MADE_UP) in text for text in whole.views().values())
    # Until the run go is made the Episode is shown as never run; after it, as run once.
    for go, standing in whole.shown().items():
        if go > DESIGN_GO:
            ran = go > RUN_GO
            assert standing["episodes"][NAME]["never_run"] is (not ran) and standing["episodes"][NAME]["runs"] == int(ran), go
            assert whole.summary(go - 1)["episodes"][NAME]["never_run"] is (not ran)


def test_the_root_is_shown_of_a_design_its_levels_and_whether_it_is_ready_and_no_quoted_line(whole):
    design = whole.summary()["episodes"][NAME]["design"]
    shown = whole.shown()[DESIGN_GO + 1]
    entry = shown["episodes"][NAME]
    last = entry["design"]
    # The design is shown once, under "episodes"; the last go says where it stands.
    assert shown["last"]["commissioned"][0]["design"] == root_view.DESIGN_STANDS.format(name=NAME)
    # Whether the folder is ready, whole as its report said it, beside the share of each level of its tests.
    said = "ready" if "ready" in design else "not_ready"
    assert last[said] == design[said] and set(last) == {"levels", said}
    assert all(level in last["levels"] for level in design["levels"])
    # What it was built around and that it has not run stand beside it.
    assert entry["built_around"] == [COUNTER["name"]] and entry["never_run"] is True
    # No line a grader or code quoted from the folder is shown at any go.
    sheets = next(go["outcome"]["sheets"] for go in reversed(whole.events("go", DESIGN_PATH)) if "sheets" in go["outcome"])
    quotes = {each["quote"] for sheet in sheets.values() for each in sheet["questions"] if each["quote"]}
    assert quotes and not any(quote in text for quote in quotes for text in whole.views().values())


def test_the_designs_try_makes_one_real_go_whose_reading_raises_its_credit_and_reaches_the_roots_view(whole):
    every_go = whole.events("go", DESIGN_PATH)
    credits = {event["go"]: event for event in whole.events("credit", DESIGN_PATH)}
    [tried] = [go for go in every_go if go["outcome"]["did"] == "try"]
    # The first try is given one second, which the runner turns into exactly one real go of the folder as it stood.
    assert tried["outcome"]["seconds"] == design_task.FIRST_TRY_SECONDS
    [entry] = tried["outcome"]["commissioned"]
    tried_path = f"{DESIGN_PATH}/{NAME}"
    assert len(whole.events("go", tried_path)) == 1 and entry["ended_by"] == "time_given"
    # It was sent what the root's own code gives a run of it: the same pieces under "given", every need asked.
    sent, real = (whole.events("message", path)[0]["message"] for path in (tried_path, CHILD_PATH))
    assert sent["given"] == real["given"] and sent["asked"] == real["asked"]
    # What was kept of it is the tests' reading, never its goes; its share is a column of the design's credit.
    taken = entry["taken"]
    assert taken["goes"] == 1 and taken["levels"]["real"] is not None and "calls" not in json.dumps(taken)
    assert credits[tried["go"]]["credit_after"] > credits[tried["go"]]["credit_before"]
    found = whole.events("report", DESIGN_PATH)[0]["report"]["found"]
    assert found["levels"]["real"] == taken["levels"]["real"]
    # The root sees the shares and whether the folder is ready before it runs the Episode.
    design = whole.shown()[DESIGN_GO + 1]["episodes"][NAME]["design"]
    assert design["levels"].startswith("static ") and "real" in design["levels"]
    assert ("ready" in design) != ("not_ready" in design)


# -- what the root's summary shows -------------------------------------------------------------------------------------


def test_the_summary_shows_what_came_of_the_design_and_the_childs_run_and_what_came_of_it(whole):
    summary = whole.summary()
    built = summary["episodes"][NAME]
    assert built["design"] == design_held(whole.events("report", DESIGN_PATH)[0]["report"])
    ran = whole.events("report", CHILD_PATH)
    assert built["runs"] == len(ran) == 1
    # The request is the message the root's choice wrote for it.
    assert built["last_run"]["request"] == {part: value for part, value in RUN["runs"][0].items() if part != "episode"}
    assert {part: built["last_run"][part] for part in ("found", "not_settled", "needs")} == {
        part: ran[0]["report"][part] for part in ("found", "not_settled", "needs")
    }


def test_the_summary_and_view_hold_what_the_run_found_whole_as_it_came_and_no_report_is_kept_as_a_file(whole):
    report = whole.events("report", CHILD_PATH)[0]["report"]
    last = whole.summary(RUN_GO)["episodes"][NAME]["last_run"]
    assert (last["found"], last["not_settled"]) == (report["found"], report["not_settled"])
    # The view shows every piece found, the lines of each file that no need names among them.
    shown = whole.shown()[RUN_GO + 1]["episodes"][NAME]["last_run"]
    assert list(shown["found"]) == list(report["found"]) and "lines_per_file" in shown["found"]
    # Every asked piece stands whole in the view, as it came, so no report is kept as a file for a command to search.
    assert shown["found"] == report["found"] and shown.get("not_settled", {}) == report["not_settled"]
    saved = Path(whole.shown()[RUN_GO + 1]["saved_in"])
    assert saved.is_dir() and not [place.name for place in saved.iterdir() if "report" in place.name]


def test_the_summary_shows_the_limits_with_what_is_left_after_the_truth_step(whole):
    before, after = whole.summary(TRUTH_STEP - 1), whole.summary(TRUTH_STEP)
    step = next(step for step in after["carried_out"] if step["go"] == TRUTH_STEP)
    assert step["truth"] == SCORER["name"] and step["exit_code"] == 0
    # The step spent one use of its truth's limit, since its command's exit code was 0.
    assert step["spends"] == {"limit": SCORER["limit"], "amount": 1} and step["spent"] == 1
    for limit_before, limit_after in zip(before["limits"], after["limits"]):
        assert limit_after["left"] == max(limit_after["amount"] - limit_after["spent"], 0)
        if limit_after["unit"] == root_words.USES:
            # The limit the truth spends falls by what the step spent, and no other limit of uses falls.
            fell = step["spent"] if limit_after["name"] == SCORER["limit"] else 0
            assert limit_after["spent"] - limit_before["spent"] == fell
        else:
            assert limit_after["spent"] == after["elapsed"]


def test_the_summary_puts_each_entry_in_its_ways_column_and_the_gap_once_both_exist(whole):
    outcomes = whole.outcomes()
    sheets = [whole.summary(count)["sheets"][MEASURE["name"]] for count in range(1, len(outcomes) + 1)]
    for go, outcome in enumerate(outcomes[1:], start=2):
        before, after = sheets[go - 2], sheets[go - 1]
        gained = {way: after["columns"][way]["pieces"] - before["columns"][way]["pieces"] for way in after["columns"]}
        if outcome.get("choice") == "enter":
            # A step that asked the truth is observed; any other is the way the enter named, calculated when none.
            asked_truth = outcomes[outcome["from_go"] - 1].get("truth") is not None
            assert outcome["way"] == (root_words.OBSERVED if asked_truth else root_words.CALCULATED)
            assert gained == {way: len(outcome["rows"]) if way == outcome["way"] else 0 for way in gained}
        elif outcome.get("choice") == "run":
            # A run brings the rows its report gave, each in the way the reader took it by.
            taken = Counter(row["way"] for entry in outcome["commissioned"] for row in entry["taken"]["rows"])
            assert gained == {way: taken[way] for way in gained} and sum(gained.values()) == 1
        else:
            assert set(gained.values()) == {0}, go
        observed, worked_out = after["columns"][root_words.OBSERVED]["latest"], after["columns"][root_words.CALCULATED]["latest"]
        if observed and worked_out:
            assert after["gap"] == pytest.approx(observed["value"] - worked_out["value"])
        else:
            assert after["gap"] is None
    assert sheets[-1]["gap"] is not None


def test_the_root_is_shown_what_its_yield_estimator_expects_of_each_way_it_has_used(whole):
    shown, fits = whole.shown(), {event["go"]: event["fit"] for event in whole.events("fit", ROOT)}
    forecast_for_every_used_way = []
    for go, standing in shown.items():
        if not fits.get(go - 1, {}).get("fitted"):
            continue
        ways = standing["ways"]
        used = {way for way, so_far in ways.items() if so_far["goes"]}
        opened = {way for way, so_far in ways.items() if "one_more" in so_far}
        cannot = {way for way, so_far in ways.items() if "cannot_yet" in so_far}
        forecast = {way for way in opened if ways[way]["one_more"]["expected_gain"] is not None}
        # Every open way has an expectation; one never used says it has not been tried, beside the starting value,
        # which is the same for every such way; a closed way says why and has none.
        assert forecast == opened, go
        start = yield_estimator.SETTINGS["first_share"] * fits[go - 1]["left_to_earn"]
        for way in opened - used:
            assert ways[way]["one_more"]["not_tried"] == root_view.NOT_TRIED, (go, way)
            assert ways[way]["one_more"]["expected_gain"] == pytest.approx(start), (go, way)
        assert all("not_tried" not in ways[way]["one_more"] for way in opened & used), go
        assert all(ways[way]["closed"] for way in set(ways) - opened - cannot), go
        # Running a built Episode cannot be chosen until one is built, nor refining one until a built one has run.
        assert (root_words.CHILD in cannot) == (go <= DESIGN_GO), go
        assert (root_words.REFINE in cannot) == (go <= RUN_GO), go
        assert all("one_more" not in ways[way] for way in cannot), go
        forecast_for_every_used_way.append(used <= forecast)
    assert any(forecast_for_every_used_way)
    # After the refine, the refine way has one go, and one more is expected to add what its own go shows.
    after = shown[REFINE_GO + 1]["ways"][root_words.REFINE]
    assert after["goes"] == 1 and after["one_more"]["expected_gain"] is not None
    # The ways used are noting and first using, the design, the child's run, the refine, the calculation and the truth.
    assert {way for way, so_far in whole.summary()["ways"].items() if so_far["uses"]} == {
        root_words.SITUATION, root_words.DESIGN, root_words.CHILD, root_words.REFINE, root_words.CALCULATED, root_words.OBSERVED,
    }


def test_the_refine_go_commissions_refine_child_with_where_the_built_episodes_last_run_is_kept_and_its_report_is_recorded_under_it(whole):
    outcome = whole.outcomes()[REFINE_GO - 1]
    [entry] = outcome["commissioned"]
    assert entry["child"] == REFINE_CHILD and outcome["episode"] == NAME and outcome["refine_for"] == REFINE["refine_for"]
    # Its message gives the Episode, its folder, the message its run was sent, where that run is kept (never the
    # run itself), and the root's weights.
    message = whole.events("message", REFINE_PATH)[0]["message"]
    given = message["given"]
    assert given["episode"] == NAME and Path(given["folder"]).name == NAME and (Path(given["folder"]) / "task.py").is_file()
    assert given["message"] == whole.events("message", CHILD_PATH)[0]["message"]
    assert given["run"] == {"record": str((whole.out / folder_runner.RECORD).resolve()), "run": whole.events("message", CHILD_PATH)[0]["run"]}
    assert given["refine_for"] == REFINE["refine_for"] and "why" not in given
    assert set(message["asked"]) == {"settings", "about_the_episode"}
    # What is taken is the report as it stands and the credit the refining Episode ended with. The refining Episode
    # read the run from the record itself: nothing in its report says it could not look.
    report = whole.events("report", REFINE_PATH)[0]["report"]
    assert set(report["found"]) | set(report["not_settled"]) == set(message["asked"]) and "could_not_look" not in json.dumps(report)
    assert {part: entry["taken"][part] for part in report} == report
    assert entry["taken"]["credit"] == whole.events("credit", REFINE_PATH)[-1]["credit_after"]
    # It stands under the Episode it named, and is no run of an Episode of its own.
    episodes = whole.summary()["episodes"]
    assert REFINE_CHILD not in episodes and episodes[NAME]["runs"] == 1 and [each["go"] for each in episodes[NAME]["refines"]] == [REFINE_GO]
    shown = whole.shown()[REFINE_GO + 1]["episodes"][NAME]
    assert shown["refined"]["refine_for"] == REFINE["refine_for"] and shown["refined"]["credit"] == entry["taken"]["credit"]
    assert shown["last_run_ended"]["by"] == "its own stop" and set(shown["last_run_ended"]) == {"by", "seconds", "after_last_gain"}
    # The design go and the refine go each raise the root's credit by what the Episode built is worth to it.
    credits = {event["go"]: event for event in whole.events("credit", ROOT)}
    assert credits[DESIGN_GO]["credit_after"] > credits[DESIGN_GO]["credit_before"]
    assert (credits[REFINE_GO]["credit_after"] > credits[REFINE_GO]["credit_before"]) == (entry["taken"]["credit"] > 0)


def test_no_way_ever_costs_more_than_what_is_left_to_earn(whole):
    costs_shown = 0
    for go, standing in whole.shown().items():
        left_to_earn = standing["most"] - standing["held"]
        for way, so_far in standing["ways"].items():
            one_more = so_far.get("one_more")
            if one_more is not None and one_more["cost"] is not None:
                costs_shown += 1
                assert one_more["cost"] <= left_to_earn + 1e-12, (go, way)
    assert costs_shown


# -- the child's numbers ---------------------------------------------------------------------------------------------


def test_the_childs_sheet_row_reaches_the_roots_sheet_with_its_tests_certainty_and_a_sheet_altered_by_hand_does_not(whole):
    taken = whole.outcomes()[RUN_GO - 1]["commissioned"][0]["taken"]
    # The report gave the share twice, as the sheet and as one number from the same command: it is taken once, as
    # the more certain sheet, and the single number is listed as not taken, with that reason.
    [row] = taken["rows"]
    [once] = [each for each in taken["written"] if each.get("counted_once")]
    assert once["value"] == SHARE["value"] and "counted once" in once["why"]
    stated = root_credit.certainty_for(MEASURE, SHARE)
    assert row["sheet"] == SHARE and row["test"] == "count_out_of" and row["value"] == SHARE["value"]
    assert {part: row[part] for part in stated} == stated and "graded_by" not in row
    assert row["way"] == root_words.CALCULATED and row["episode"] == NAME and row["truth"] is None
    # It stands on the root's sheet as the latest calculated piece, with that certainty.
    column = whole.summary(RUN_GO)["sheets"][MEASURE["name"]]["columns"][root_words.CALCULATED]
    assert column["pieces"] == 1 and column["latest"]["test"] == "count_out_of"
    assert column["latest"]["certainty"] == stated["certainty"]
    # Read again from the record, the report gives the same row; with its sheet altered by hand it gives none.
    report = whole.events("report", CHILD_PATH)[0]["report"]
    goes = next(run for run in folder_runner.recorded_runs(whole.out / folder_runner.RECORD) if run.path == CHILD_PATH).goes
    before = whole.summary(RUN_GO - 1)
    assert read_from_child(NAME, report, before, list(goes))["rows"] == taken["rows"]
    altered = copy.deepcopy(report)
    altered["found"]["share"][0]["sheet"]["value"] = 0.4
    read = read_from_child(NAME, altered, before, list(goes))
    assert [each["test"] for each in read["rows"]] == ["single_measurement"]
    assert any("sheet" in each and "library" in each["why"] for each in read["written"])


def test_no_number_of_a_child_reaches_the_roots_sheet_as_observed(whole):
    # The example reports the lines of each file plainly, not in row form, so they reach the root as written.
    taken = whole.outcomes()[RUN_GO - 1]["commissioned"][0]["taken"]
    assert sorted(each["where"] for each in taken["written"] if not each.get("counted_once")) == ["lines_per_file.a.txt", "lines_per_file.b.txt"]
    rows = whole.summary()["rows"]
    assert all(row["way"] != root_words.OBSERVED for row in rows if row["episode"] != root_words.ROOT)
    observed = whole.summary()["sheets"][MEASURE["name"]]["columns"][root_words.OBSERVED]["pieces"]
    assert observed == len([row for row in rows if row["way"] == root_words.OBSERVED and row["go"] == TRUTH_STEP])


# -- what the root is shown, go by go ----------------------------------------------------------------------------------


def test_every_output_is_kept_where_its_outcome_says_a_later_command_reads_it_and_the_last_view_holds_each_thing_tried_as_one_line(whole):
    shown, views = whole.shown(), whole.views()
    outcomes = whole.outcomes()
    # Every carried-out command's whole output is in the file its outcome names, of the size it gives.
    carried = [outcome for outcome in outcomes if outcome.get("choice") == "carry_out"]
    assert carried and all(Path(each["saved"]["path"]).read_text(encoding="utf-8") == each["output"] for each in carried)
    assert all(each["saved"]["chars"] == len(each["output"]) for each in carried)
    # At go 14 the line of the listing of go 3 holds what it printed, a short output; the command of go 14 read the
    # file that keeps it.
    [listing] = [line for line in shown[READ_AGAIN]["tried"] if line.startswith("- 'ls':")]
    assert "printed: a.txt" in listing
    assert "a.txt" in outcomes[READ_AGAIN - 1]["output"] and outcomes[READ_AGAIN - 1]["exit_code"] == 0
    # No choice looks back: there is none.
    assert "look_back" not in ADMIT and "look_back" not in root_words.INSTRUCTIONS
    assert not any(outcome.get("choice") == "look_back" for outcome in outcomes)
    # The bound: at its last go the root is shown the parts code works out (fixed by the measures, limits, truths,
    # items of its situation and ways, not by the number of goes), the last go, one line for each distinct thing tried
    # and for each kind of step, and what the latest try of each thing printed while it fits. So a go that tries
    # something new adds at most one line of LINE characters with what it printed; every go of this run tried
    # something different.
    last = max(shown)
    standing = shown[last]
    assert len(standing["tried"]) == last - 1
    assert [line for line in standing["tried"] if len(line) > LINE] == []
    # The read of go 3's kept output is a thing of its own, by that output, whatever command read it.
    assert any(line.startswith(f"- read the output of go {LOOK_GO}: once (go {READ_AGAIN})") for line in standing["tried"])
    printed = [step["go"] for step in standing["carried_out"]]
    assert printed[-1] == max(step["go"] for step in whole.summary(last - 1)["carried_out"])
    assert len(views[last]) - len(views[last - 1]) <= LINE
    # And it is small beside the record it is worked out from: the whole outcomes of every go, the design's sheets
    # and the child's report among them.
    assert len(views[last]) < len(json.dumps(whole.summary(last - 1)["outcomes"]))


# The most one thing tried takes in the view: its words, the start of its latest command, what it spent and printed (a
# short output whole, else its size and the file that keeps it), and what was entered from it.
LINE = root_tried.COMMAND_START + root_tried.INLINE_PRINTED + 180


# -- credit and the stop rule, go by go --------------------------------------------------------------------------------


def test_the_roots_credit_after_each_go_is_its_credit_of_the_summary_and_each_stop_is_its_estimators(whole):
    outcomes = whole.outcomes()
    credits = whole.events("credit", ROOT)
    assert [event["go"] for event in credits] == list(range(1, len(outcomes) + 1))
    record = []
    fits = {event["go"]: event["fit"] for event in whole.events("fit", ROOT)}
    stops = {event["go"]: event["stop"] for event in whole.events("stop", ROOT)}
    seconds = {event["go"]: event["seconds"] for event in whole.events("go", ROOT)}
    for go, event in enumerate(credits, start=1):
        assert event["credit_before"] == root_credit.credit(whole.summary(go - 1))
        assert event["credit_after"] == root_credit.credit(whole.summary(go))
        # Each entry with the seconds its go took, as the runner hands them to the stop rule.
        record.append({"go": go, "credit_before": event["credit_before"], "credit_after": event["credit_after"], "outcome": outcomes[go - 1], "seconds": seconds[go]})
        fitted = yield_estimator.fit(copy.deepcopy(record), copy.deepcopy(yield_estimator.SETTINGS))
        assert fits[go] == json.loads(json.dumps(fitted)), go
        if fitted["fitted"]:
            assert stops[go] == yield_estimator.should_stop(fitted, copy.deepcopy(yield_estimator.SETTINGS)), go
        else:
            assert go not in stops
    assert whole.result["credit"] == credits[-1]["credit_after"]


# -- the final report ----------------------------------------------------------------------------------------------


def test_the_final_report_holds_every_piece_the_root_offers(whole):
    report = whole.result["report"]
    assert set(report["found"]) == set(OFFERS) and report["not_settled"] == {}
    written = json.loads((whole.out / "result.json").read_text(encoding="utf-8"))
    assert written == whole.result


# -- a cut in the middle of a go, and continuing --------------------------------------------------------------------


def _same_run(world: World, text: str) -> str:
    """The text with what tells two runs apart, their directories and run names, taken out."""

    for path in sorted({str(world.base), str(world.base.resolve())}, key=len, reverse=True):
        text = text.replace(path, "<base>")
    return re.sub(r"\b[0-9a-f]{32}\b", "<run>", text)


def _commands(world: World) -> Counter:
    """Every command made live, not answered from the record: by Episode, go and command."""

    calls = world.events("tool_call")
    return Counter(
        (event["episode"], event["go"], _same_run(world, event["arguments"]["command"]))
        for event in calls
        if event["tool"] == root_words.RUN_COMMAND and not event.get("replayed")
    )


CUTS = {
    # After the built Episode's first call came back, inside the root's run go and before the built Episode's go was recorded.
    "inside the child's run": lambda event: event["event"] == "tool_return" and event["episode"] == CHILD_PATH,
    # After the truth step's command came back, before the root's go was recorded.
    "after the truth step's command": lambda event: (
        event["event"] == "tool_return" and event["episode"] == ROOT and event["tool"] == root_words.RUN_COMMAND
        and event["go"] == TRUTH_STEP
    ),
}


@pytest.mark.parametrize("where", sorted(CUTS))
def test_a_run_cut_in_the_middle_of_a_go_and_continued_gives_the_same_result_makes_no_command_twice_and_replays_the_clock(
    whole, tmp_path, where
):
    world = World(tmp_path / "cut")
    with pytest.raises(Cut):
        world.run(cut=CUTS[where])
    made_before = len(world.outcomes())
    result = world.run()

    assert _same_run(world, json.dumps(result, sort_keys=True)) == _same_run(whole, json.dumps(whole.result, sort_keys=True))
    # Every command was made live exactly as often as in the run made whole: none twice.
    assert _commands(world) == _commands(whole)
    # The go cut off read the clock once, and the continuing answered that reading from the record.
    clock_reads = world.events("tool_call", ROOT)
    replayed = [event["go"] for event in clock_reads if event["tool"] == root_words.CLOCK and event.get("replayed")]
    assert replayed == [made_before + 1]
    assert [outcome["at"] for outcome in world.outcomes()] == [outcome["at"] for outcome in whole.outcomes()]
    assert world.readings == whole.readings == []
    # Nothing that came back was asked again: the model and the clock were each asked as often as whole.
    assert Counter(role for role, _ in world.asked) == Counter(role for role, _ in whole.asked)
    assert world.counting_asks() == whole.counting_asks() == 2
