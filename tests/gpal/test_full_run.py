"""The toy task run end to end: the root names its claim, has a child Episode designed, runs it, and is stopped.

Only the model, the sitting and the single command are scripted (see
conftest.py); every Episode folder, the system that runs them, the checks and
the tracing of printed numbers are the real ones. Each test gives the root more
answers than it takes, so that what ends an Episode is seen to be its own stop
rule and not a script running out.

A built Episode that differs from the example is the example with some of its
files wrapped: the example's own file is kept beside it under another name and
the wrapping file changes only what the test is about.
"""

import json
import re

import pytest

from gpal.episodic_workflow.episode_support.sitting import sitting as library_sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command as library_run_command
from gpal.episodic_workflow.root.design_child.task import EXAMPLE

pytestmark = pytest.mark.platforms("posix")  # the toy task's commands are run by bash

REPORT = EXAMPLE["messages/final_to_parent.py"]
# The names the record gives the library's terminal tools.
SITTING = f"{library_sitting.__module__}.{library_sitting.__qualname__}"
RUN_COMMAND = f"{library_run_command.__module__}.{library_run_command.__qualname__}"


# -- reading the record ------------------------------------------------------------


def _go_numbers(toy, episode, choice):
    return [event["go"] for event in toy.events("go", episode) if event["outcome"].get("choice") == choice]


def _credit_around(toy, episode, choice):
    """(credit before, credit after) of each go of ``episode`` that made ``choice``."""

    chosen = set(_go_numbers(toy, episode, choice))
    return [(event["credit_before"], event["credit_after"]) for event in toy.events("credit", episode) if event["go"] in chosen]


def _stopped_by_its_own_stop_rule(toy, episode):
    """Every run of ``episode`` reported, and its stop rule said stop at its last go and at no go before."""

    reports = toy.events("report", episode)
    if not reports:
        return False
    for report in reports:
        stops = [event["stop"] for event in toy.events("stop", episode) if event["run"] == report["run"]]
        if not (stops and stops[-1] is True and not any(stops[:-1]) and report["ended_by"] == "yield_stop"):
            return False
    return True


def _asks_became_goes(toy, done):
    """Every time the root's model was asked, that ask made one go of the root."""

    return len(done.model.texts(toy.roles.root)) == len(toy.events("go", "root"))


def _tool_calls(toy, episode, tool):
    return [event for event in toy.events("tool_call", episode) if event["tool"] == tool]


def _library_commands(toy, episode, go):
    """The commands the library's terminal tools ran in go ``go`` of ``episode``'s run, in order, as the record holds
    what they returned: a run_command's return, and each command a sitting returned."""

    calls = {}
    for event in toy.all_events():
        if event["episode"] != episode or event.get("go") != go:
            continue
        if event["event"] == "tool_call":
            calls[event["call"]] = {"library": event["library"]}
        elif event["event"] == "tool_return" and "returned" in event:
            calls[event["call"]]["returned"] = event["returned"]
    commands = []
    for number in sorted(calls):
        call = calls[number]
        if "returned" not in call:
            continue
        if call["library"] == RUN_COMMAND:
            commands.append(call["returned"])
        elif call["library"] == SITTING:
            commands += call["returned"]["commands"]
    return commands


def _places(events):
    """Where each event stands in a record, whichever run of an Episode it belongs to."""

    return {tuple(event.get(key) for key in ("event", "episode", "go", "call", "child")) for event in events}


def _credits(toy, episode):
    """(go, credit before, credit after) of each go of ``episode``, in the order the record holds them."""

    return [(event["go"], event["credit_before"], event["credit_after"]) for event in toy.events("credit", episode)]


def _came_back_more_than_once(toy):
    """The tool calls, by Episode, run, go and call, that were made and came back more than once."""

    came_back = {}
    for event in toy.all_events():
        if event["event"] == "tool_return" and "returned" in event and not event.get("replayed"):
            place = (event["episode"], event["run"], event["go"], event["call"], event["tool"])
            came_back[place] = came_back.get(place, 0) + 1
    return [place for place, count in came_back.items() if count > 1]


def _numbers(text):
    return re.findall(r"-?\d+(?:\.\d+)?", text)


def _printed_it(command, value):
    """Whether a library command printed ``value`` and its own text does not hold it."""

    return str(value) in _numbers(command["output"]) and str(value) not in _numbers(command["command"])


def _reported(found, claim):
    """The object in what was found that reports a number for ``claim``."""

    (reported,) = [value for value in found.values() if isinstance(value, dict) and value.get("claim") == claim]
    return reported


def _written(taken, value):
    return [entry for entry in taken["written"] if entry["value"] == value]


def _claim_written(taken, claim):
    """The numbers listed as only written that stood in the object reporting a number for ``claim``."""

    (piece,) = [name for name, value in taken["found"].items() if isinstance(value, dict) and value.get("claim") == claim]
    return [entry["value"] for entry in taken["written"] if re.match(rf"{re.escape(piece)}\b", entry["where"])]


def _shows(text, words):
    """Whether a text the model was shown holds ``words``, as written or as JSON writes them inside a string."""

    return words in text or json.dumps(words)[1:-1] in text


def _holds(value, words):
    """Whether any text inside a JSON value holds ``words``."""

    if isinstance(value, str):
        return words in value
    if isinstance(value, dict):
        return any(_holds(item, words) for item in value.values())
    if isinstance(value, list):
        return any(_holds(item, words) for item in value)
    return False


# -- the runs ----------------------------------------------------------------------


def _copying(toy):
    """A built Episode's sittings: three lines, then the other three, then a line that is not in todo.txt."""

    return [
        {"commands": [f"cd {toy.directory} && head -n 3 todo.txt > done.txt"], "account": "Copied the first three lines."},
        {"commands": [f"cd {toy.directory} && tail -n +4 todo.txt >> done.txt"], "account": "Copied the other three."},
        # Never reached: the built Episode's own stop rule ends it first, so done.txt never holds these.
        *[{"commands": [f"cd {toy.directory} && echo not-a-line >> done.txt"], "account": "Added one more line."}] * 4,
    ]


def _copier_answers(toy, asked=None, after_run=()):
    """The root names its claim, has "copier" designed, runs it, makes the choices ``after_run``, and then chooses
    end until its own stop rule ends it."""

    return [toy.name_claims(), toy.design("copier"), toy.run_episode("copier", asked), *after_run, *toy.ends()]


def _copier_run(toy, copying=None, changes=None, asked=None, after_run=()):
    """The root's run with "copier" designed from the example with ``changes`` ({file: text}) and run once."""

    return toy.run(
        _copier_answers(toy, asked, after_run),
        toy.designing(),
        toy.writes_folder("copier", changes),
        _copying(toy) if copying is None else copying,
    )


def _wrapped_report(body):
    """The example's final_to_parent kept as messages/example_report.py, and a final_to_parent that changes it by ``body``."""

    wrapping = (
        '"""The example\'s report, changed for a test."""\n\n'
        "from .example_report import OFFERS, final_to_parent as example_final_to_parent\n\n\n"
        "def final_to_parent(summary, asked):\n"
        "    report = example_final_to_parent(summary, asked)\n" + body + "    return report\n"
    )
    return {"messages/example_report.py": REPORT, "messages/final_to_parent.py": wrapping}


# -- the whole run -------------------------------------------------------------------


def test_the_root_has_a_copier_designed_runs_it_inside_one_go_takes_its_row_counted_from_one_and_every_episode_stops_itself(toy):
    done = _copier_run(toy)

    assert done.model.unscripted == [] and done.tools.unscripted == []
    assert _asks_became_goes(toy, done)

    # design_child was commissioned by the go that returned its commission, wrote the folder in sittings with the
    # "file" tool set alone, and the folder passes every check made of it.
    (designed,) = toy.commissioned("design")
    assert designed["child"] == "design_child" and designed["request"]["name"] == "copier"
    assert designed["taken"]["found"]["episode"] == "copier"
    checks = designed["taken"]["found"]["checks"]
    assert checks and all(check["passed"] for check in checks.values())
    # It was given the claim the root had named, and so it also checked that the folder's report holds a row for it.
    (design_message,) = toy.events("message", "root/design_child")
    given_claims = design_message["message"]["given"]["claims"]
    assert [(claim["name"], claim["meaning"]) for claim in given_claims] == [(toy.claim["name"], toy.claim["meaning"])]
    assert checks["reports_rows"]["passed"] is True
    # Its go is a sitting, so the checks saw that a go of it can look at what came back and adjust, and a go of it was
    # made with stand-ins for its tools, every call one its tool takes.
    assert checks["a_go_can_adjust"]["passed"] is True
    assert checks["a_go_can_be_made"]["passed"] is True
    assert toy.built["copier"].parent.is_absolute()
    design_sittings = _tool_calls(toy, "root/design_child", "sitting")
    assert design_sittings and all(call["arguments"]["toolsets"] == ["file"] for call in design_sittings)
    assert _stopped_by_its_own_stop_rule(toy, "root/design_child")

    # The copier copied the lines in two of its scripted sittings, and its own stop rule ended it.
    assert done.tools.left("work") == len(_copying(toy)) - 2
    assert toy.done_lines() == toy.lines
    assert _stopped_by_its_own_stop_rule(toy, "root/copier")
    assert len(toy.events("report", "root/copier")) == 1

    # Its whole run was one go of the root: it was commissioned by that go, every event of it lies between that
    # go's commission and the go's own outcome, and the root's model was not asked meanwhile.
    (run_go,) = _go_numbers(toy, "root", "run")
    events = toy.all_events()
    commission = next(i for i, e in enumerate(events) if e["event"] == "commission" and e["episode"] == "root" and e["go"] == run_go)
    outcome = next(i for i, e in enumerate(events) if e["event"] == "go" and e["episode"] == "root" and e["go"] == run_go)
    copier = [i for i, e in enumerate(events) if e["episode"] == "root/copier"]
    assert commission < min(copier) and max(copier) < outcome
    assert all(events[i]["episode"] != "root" or events[i]["event"] == "taken" for i in range(commission + 1, outcome))
    (message,) = toy.events("message", "root/copier")
    assert (message["parent_run"], message["parent_go"]) == (toy.events("message", "root")[0]["run"], run_go)

    # Its one report gave the count with the go of its run, counted from 1 as the record counts goes; that is taken
    # as a row for the claim, holding the command code found: the last of that go's library commands that printed
    # the count and whose own text does not hold it, counted from 1.
    (ran,) = toy.commissioned("run")
    assert ran["child"] == "copier"
    taken = ran["taken"]
    (report,) = toy.events("report", "root/copier")
    assert {part: taken[part] for part in ("found", "not_settled", "needs")} == report["report"]
    reported = _reported(taken["found"], toy.claim["name"])
    assert reported["value"] == len(toy.lines)
    assert reported["go"] in [event["go"] for event in toy.events("go", "root/copier")]
    (row,) = taken["rows"]
    commands = _library_commands(toy, "root/copier", reported["go"])
    printed = commands[row["command"] - 1]
    assert _printed_it(printed, len(toy.lines))
    assert not any(_printed_it(later, len(toy.lines)) for later in commands[row["command"] :])
    assert taken["rows"] == [
        {
            "claim": toy.claim["name"],
            "value": len(toy.lines),
            "episode": "copier",
            "run": 1,
            "go": reported["go"],
            "command": row["command"],
            "exit_code": printed["exit_code"],
            "printed_by": printed["command"],
        }
    ]
    assert _claim_written(taken, toy.claim["name"]) == []
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after > before
    # The row reached the root's sheet for the claim, and the root's report shows it there.
    (claimed,) = done.result["report"]["found"]["claims"]
    assert claimed["name"] == toy.claim["name"]
    assert claimed["shown"] == taken["rows"]
    assert (claimed["stands"]["stands_at"], claimed["stands"]["runs"]) == (len(toy.lines), 1)

    # The root chose end and went on being asked until its own stop rule ended it, its script not used up.
    assert _stopped_by_its_own_stop_rule(toy, "root")
    assert done.result["ended_by"] == "yield_stop" and done.result["credit"] == after
    assert done.model.left(toy.roles.root) > 0
    assert json.loads((toy.out / "result.json").read_text())["credit"] == done.result["credit"]


def test_each_go_of_the_root_and_of_design_child_made_a_choice_that_the_form_its_ask_carried_names(toy):
    """Each ask goes to the model service with the form of its answer, and that form names the choice the go made."""

    done = _copier_run(toy)
    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    made = {
        toy.roles.root: [event["outcome"].get("choice") for event in toy.events("go", "root")],
        toy.roles.design: [event["outcome"].get("did") for event in toy.events("go", "root/design_child")],
    }
    for role, choices in made.items():
        forms = done.model.forms(role)
        assert choices and len(forms) == len(choices), role
        for form, choice in zip(forms, choices):
            assert form["type"] == "object" and choice in form["properties"]["choice"]["enum"], (role, choice)


def test_the_message_a_built_episode_is_sent_holds_no_path_of_the_episodes_directory_and_not_the_task_statement(toy):
    done = _copier_run(toy)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    episodes = str(toy.built["copier"].parent)  # the directory the Episode folders of the run are written in
    (message,) = toy.events("message", "root/copier")
    assert message["message"]["given"] == toy.given
    sent = json.dumps(message["message"])
    assert episodes not in sent and toy.task not in sent
    # The root could not have passed that directory on: its model is never shown it.
    assert all(episodes not in text for text in done.model.texts(toy.roles.root))
    sittings = _tool_calls(toy, "root/copier", "sitting")
    assert sittings and all(toy.task not in call["arguments"]["text"] for call in sittings)
    # The root's own model was shown the task statement: what the copier was not sent, the root had.
    assert all(toy.task in text for text in done.model.texts(toy.roles.root))


# -- numbers that are not rows -------------------------------------------------------

# The example's tools with run_command written in the folder: it runs the command with bash in the working folder,
# but not through the run's terminal, and nothing it returns is a command of the run.
OWN_RUN_COMMAND = {
    "example_episode.py": EXAMPLE["episode.py"],
    "episode.py": '''"""The example's tools, with run_command written in this folder instead of bound from the library."""

import subprocess

from method_loop.episode_folder_run import supplied

from .example_episode import TOOLS as LIBRARY_TOOLS


async def run_command(command):
    done = subprocess.run(["bash", "-c", command], cwd=supplied("terminal")["cwd"], capture_output=True, text=True)
    return {"command": command, "exit_code": done.returncode, "output": done.stdout + done.stderr}


TOOLS = {**LIBRARY_TOOLS, "run_command": run_command}
''',
}


def test_a_built_episode_whose_outcome_lists_a_command_no_library_call_ran_gets_no_row_for_its_number(toy):
    done = _copier_run(toy, changes=OWN_RUN_COMMAND)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    # design_child's checks told the root that a tool of the folder is its own.
    (designed,) = toy.commissioned("design")
    assert designed["taken"]["found"]["checks"]["binds_library_tools"]["passed"] is False

    # The folder's own run_command really ran the measuring command and printed the count; the record names it as
    # no library tool, and the sitting, bound from the library, as the library's.
    own = _tool_calls(toy, "root/copier", "run_command")
    assert own and all(call["library"] is None for call in own)
    assert all(call["library"] == SITTING for call in _tool_calls(toy, "root/copier", "sitting"))
    returns = [event for event in toy.events("tool_return", "root/copier") if event["tool"] == "run_command"]
    assert any(str(len(toy.lines)) in _numbers(event["returned"]["output"]) for event in returns)
    assert toy.done_lines() == toy.lines

    # The count it reported was printed only by the folder's own run_command, which is no library call: it is only
    # written.
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    assert _reported(taken["found"], toy.claim["name"])["value"] == len(toy.lines)
    assert taken["rows"] == []
    assert _claim_written(taken, toy.claim["name"]) == [len(toy.lines)]
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after == before
    assert _stopped_by_its_own_stop_rule(toy, "root/copier")
    assert _stopped_by_its_own_stop_rule(toy, "root")


CLAIMED = 4817  # printed only by a command whose own text holds it
# The example's report with its count replaced by CLAIMED, at the first go and no command named, so code looks
# through every command of that go for it.
ONLY_WRITTEN = _wrapped_report(
    "    for value in report['found'].values():\n"
    "        if isinstance(value, dict) and 'claim' in value:\n"
    f"            value.update({{'value': {CLAIMED}, 'go': 1}})\n"
    "            value.pop('command', None)\n"
)


def test_a_number_printed_only_by_a_command_whose_own_text_holds_it_holds_nothing(toy):
    telling = [
        {
            "commands": [f"cd {toy.directory} && cp todo.txt done.txt && echo done.txt now holds {CLAIMED} lines"],
            "account": f"done.txt now holds {CLAIMED} lines.",
        }
    ] * 4
    done = _copier_run(toy, telling, ONLY_WRITTEN)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    first = _library_commands(toy, "root/copier", 1)[0]
    assert str(CLAIMED) in _numbers(first["output"]) and str(CLAIMED) in _numbers(first["command"])
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    reported = _reported(taken["found"], toy.claim["name"])
    assert reported["value"] == CLAIMED and "command" not in reported
    assert taken["rows"] == []
    assert _claim_written(taken, toy.claim["name"]) == [CLAIMED]
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after == before
    assert toy.done_lines() == toy.lines  # the lines were copied; the number reported for them was only written
    assert _stopped_by_its_own_stop_rule(toy, "root/copier")
    assert _stopped_by_its_own_stop_rule(toy, "root")


# The example's report with its true count attributed to the first command of its go.
WRONG_COMMAND = _wrapped_report(
    "    for value in report['found'].values():\n"
    "        if isinstance(value, dict) and 'claim' in value:\n"
    "            value['command'] = 1\n"
)


def test_a_number_attributed_to_a_command_that_did_not_print_it_holds_nothing(toy):
    done = _copier_run(toy, changes=WRONG_COMMAND)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    reported = _reported(taken["found"], toy.claim["name"])
    assert reported["value"] == len(toy.lines) and reported["command"] == 1
    commands = _library_commands(toy, "root/copier", reported["go"])
    # Another command of the same go did print it; that does not make the number named for command 1 a row.
    assert str(len(toy.lines)) not in _numbers(commands[0]["output"])
    assert any(str(len(toy.lines)) in _numbers(command["output"]) for command in commands[1:])
    assert taken["rows"] == []
    assert _claim_written(taken, toy.claim["name"]) == [len(toy.lines)]
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after == before
    assert _stopped_by_its_own_stop_rule(toy, "root")


# The example's task with entries in each outcome's "commands" that are not commands.
MALFORMED = {
    "example_task.py": EXAMPLE["task.py"],
    "task.py": '''"""The example's task, with entries in its outcome's commands that are not commands."""

from .example_task import go as example_go

NOT_COMMANDS = [None, "cd lists", 7, ["copied", 6], {"command": 6}, {"command": "wc -l", "exit_code": "none", "output": None}]


async def go(summary, tools, children):
    outcome = await example_go(summary, tools, children)
    return {**outcome, "commands": [*outcome.get("commands", []), *NOT_COMMANDS]}
''',
}


def test_a_built_episode_whose_outcomes_hold_malformed_command_entries_does_not_end_the_run(toy):
    done = _copier_run(toy, changes=MALFORMED, after_run=[toy.look_inside("copier")])

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    assert all(None in outcome["commands"] for outcome in toy.outcomes("root/copier"))
    # The row is taken from what the library's tools returned, whatever the outcome lists.
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    reported = _reported(taken["found"], toy.claim["name"])
    (row,) = taken["rows"]
    printed = _library_commands(toy, "root/copier", reported["go"])[row["command"] - 1]
    assert row["printed_by"] == printed["command"] and _printed_it(printed, len(toy.lines))
    # Looking inside showed each go, numbered from 1, with the commands the library's tools ran in it.
    (looked,) = toy.outcomes("root", "look_inside")
    assert [shown["go"] for shown in looked["shown"]] == [event["go"] for event in toy.events("go", "root/copier")]
    assert all(shown["commands"] == _library_commands(toy, "root/copier", shown["go"]) for shown in looked["shown"])
    assert _stopped_by_its_own_stop_rule(toy, "root")
    assert done.result["ended_by"] == "yield_stop"


EXPECTED = 42  # what the built Episode expects; its first sitting printed it
# The example's report offering "expected" too: what the Episode expects, as a plain number.
EXPECTING = {
    "messages/example_report.py": REPORT,
    "messages/final_to_parent.py": f'''"""The example's report, which also says, as a plain number, what the Episode expects."""

from .example_report import OFFERS as EXAMPLE_OFFERS, final_to_parent as example_final_to_parent

OFFERS = {{**EXAMPLE_OFFERS, "expected": "what it expects the count to come to after seven files like todo.txt"}}


def final_to_parent(summary, asked):
    report = example_final_to_parent(summary, [piece for piece in asked if piece != "expected"])
    if "expected" in asked:
        report["found"]["expected"] = {{"expected_lines_copied": {EXPECTED}}}
    return report
''',
}


def test_an_expected_value_a_built_episode_writes_as_a_plain_number_is_listed_as_written_and_holds_nothing(toy):
    copying = _copying(toy)
    copying[0] = {**copying[0], "commands": [*copying[0]["commands"], f"cd {toy.directory} && awk 'END {{print NR * 7}}' todo.txt"]}
    done = _copier_run(toy, copying, EXPECTING, asked=(*toy.asked, "expected"))

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    # A command of the run printed the number the Episode expects, and its own text does not hold it.
    printed = [command for command in _library_commands(toy, "root/copier", 1) if str(EXPECTED) in _numbers(command["output"])]
    assert printed and all(str(EXPECTED) not in _numbers(command["command"]) for command in printed)
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    assert taken["found"]["expected"] == {"expected_lines_copied": EXPECTED}
    # It is listed as written, where it stood, and no row holds it; the count the Episode measured is a row.
    (written,) = _written(taken, EXPECTED)
    assert "expected" in written["where"]
    assert all(row["value"] != EXPECTED for row in taken["rows"])
    assert [row["value"] for row in taken["rows"]] == [len(toy.lines)]
    assert _stopped_by_its_own_stop_rule(toy, "root")


# -- a built Episode's run that fails -------------------------------------------------

# The example's report carrying a part that is not part of a report.
ACCOUNTED = {
    "messages/example_report.py": REPORT,
    "messages/final_to_parent.py": '''"""The example's report with a part that is not part of a report."""

from .example_report import OFFERS, final_to_parent as example_final_to_parent


def final_to_parent(summary, asked):
    return {**example_final_to_parent(summary, asked), "account": "how the lines were copied"}
''',
}


def test_a_built_episode_whose_report_is_refused_is_a_failed_run_the_root_is_shown_and_goes_on_from(toy):
    done = _copier_run(toy, changes=ACCOUNTED)

    assert done.model.unscripted == [] and done.tools.unscripted == [] and _asks_became_goes(toy, done)
    assert _stopped_by_its_own_stop_rule(toy, "root/design_child")
    # design_child's checks saw that what the folder reports is not a report, and said so.
    (designed,) = toy.commissioned("design")
    report_check = designed["taken"]["found"]["checks"]["report_is_a_report"]
    assert report_check["passed"] is False and "account" in report_check["reason"]

    # The built Episode did its work and its own stop rule ended it; then its report was refused, so it sent none.
    assert toy.done_lines() == toy.lines
    assert [event["stop"] for event in toy.events("stop", "root/copier")][-1] is True
    assert toy.events("report", "root/copier") == []
    (failed,) = toy.events("failed", "root/copier")
    (ran,) = toy.commissioned("run")
    assert "taken" not in ran and ran["failed"] == failed["failed"]
    assert "root/copier" in ran["failed"] and "account" in ran["failed"]
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after == before

    # The root was not ended by it: its next choice was shown the failure as the root received it, its own stop
    # rule ended it, and its report carries the failure.
    (run_go,) = _go_numbers(toy, "root", "run")
    shown_next = done.model.texts(toy.roles.root)[run_go]
    assert _shows(shown_next, ran["failed"])
    assert len(toy.events("go", "root")) > run_go
    assert _stopped_by_its_own_stop_rule(toy, "root")
    assert _holds(done.result["report"], ran["failed"])


# -- the root's own steps ---------------------------------------------------------------


def test_the_roots_own_carry_out_runs_one_command_and_a_number_it_printed_is_entered_and_counts(toy):
    command = f"cd {toy.directory} && cp todo.txt done.txt && awk 'END {{print NR}}' done.txt"
    never_printed = 4817
    done = toy.run([toy.name_claims(), toy.carry_out(command), toy.enter(2, [len(toy.lines), never_printed]), *toy.ends()])

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    # The one command ran, once, through the root's own run_command, and what it printed is in the go's outcome.
    calls = _tool_calls(toy, "root", "run_command")
    assert [call["arguments"]["command"] for call in calls] == [command]
    assert [call["library"] for call in calls] == [RUN_COMMAND]
    assert done.tools.ran == [command]
    (carried,) = toy.outcomes("root", "carry_out")
    assert (carried["command"], carried["exit_code"]) == (command, 0)
    assert carried["output"].split() == [str(len(toy.lines))]
    assert toy.done_lines() == toy.lines

    # The number it printed is a row of the root's own, its go and its one command counted from 1; the number it
    # never printed is only written.
    (carry_go,) = _go_numbers(toy, "root", "carry_out")
    (entering,) = toy.outcomes("root", "enter")
    assert entering["from_go"] == carry_go
    assert entering["rows"] == [
        {
            "claim": toy.claim["name"],
            "value": len(toy.lines),
            "episode": "root",
            "run": 1,
            "go": carry_go,
            "command": 1,
            "exit_code": carried["exit_code"],
            "printed_by": command,
        }
    ]
    assert [entry["value"] for entry in entering["written"]] == [never_printed]
    ((carry_before, carry_after),) = _credit_around(toy, "root", "carry_out")
    ((enter_before, enter_after),) = _credit_around(toy, "root", "enter")
    assert carry_after == carry_before and enter_after > enter_before
    assert _stopped_by_its_own_stop_rule(toy, "root")
    assert done.result["credit"] == enter_after


def test_a_refused_model_answer_is_a_go_that_did_nothing_and_the_next_go_shows_it(toy):
    misquoted = {**toy.claim, "quoted_from_task": "judged on how loud the lines are"}
    done = toy.run([toy.name_claims(misquoted), toy.name_claims(), *toy.ends()])

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    refused, named, *_ = toy.outcomes("root")
    assert refused["nothing_done"] is True
    assert "how loud the lines are" in refused["rejected"]["gave"]
    assert "quoted_from_task" in refused["rejected"]["why"]
    # The next go showed the model what it gave and why it was refused, and it then named the claim.
    shown_next = done.model.texts(toy.roles.root)[1]
    assert _shows(shown_next, refused["rejected"]["why"]) and "how loud the lines are" in shown_next
    assert named["claims"][0]["quoted_from_task"] == toy.claim["quoted_from_task"]
    # The refused go was a go of the root's record like any other, and the root's own stop rule ended it.
    assert toy.events("credit", "root")[0]["go"] == 1
    assert _stopped_by_its_own_stop_rule(toy, "root")


# -- runs that are cut off and continued ------------------------------------------------


def test_a_run_cut_after_every_event_and_continued_each_time_reaches_the_same_credit_and_makes_nothing_twice(toys):
    whole_toy, cut_toy = toys("whole"), toys("cut")
    whole = _copier_run(whole_toy)
    whole_events = whole_toy.all_events()

    pieces = cut_toy.run_in_pieces(
        _copier_answers(cut_toy),
        cut_toy.designing(),
        cut_toy.writes_folder("copier"),
        _copying(cut_toy),
        most=3 * len(whole_events),
    )

    # No tool call that had come back was made again: an answer the model gave, and a command a sitting or
    # run_command ran, was taken from the record when its go was made again.
    assert _came_back_more_than_once(cut_toy) == []
    # It was cut right after every event the run never cut records: in the root, inside the design go and inside
    # the built Episode's run.
    assert _places(whole_events) <= _places(pieces.cuts)
    assert pieces.result["ended_by"] == "yield_stop"
    assert pieces.result["credit"] == whole.result["credit"]
    # Every Episode made the same goes, each with the same credit before and after it, as in the run never cut.
    for episode in ("root", "root/design_child", "root/copier"):
        assert _credits(cut_toy, episode) == _credits(whole_toy, episode)
    (whole_ran,), (cut_ran,) = whole_toy.commissioned("run"), cut_toy.commissioned("run")
    assert cut_ran["taken"]["rows"] == whole_ran["taken"]["rows"]

    assert pieces.model.unscripted == [] and pieces.tools.unscripted == []
    for role in (cut_toy.roles.root, cut_toy.roles.design):
        assert len(pieces.model.texts(role)) == len(whole.model.texts(role))
    assert _asks_became_goes(cut_toy, pieces)
    # Every command was run as many times as in the run never cut, and done.txt holds each line once.
    assert sorted(pieces.tools.ran) == sorted(whole.tools.ran)
    assert cut_toy.done_lines() == whole_toy.done_lines() == cut_toy.lines
    assert _stopped_by_its_own_stop_rule(cut_toy, "root")


def test_a_root_go_cut_after_its_command_was_sent_and_before_anything_came_back_is_held_back_and_the_next_go_shows_why(toy):
    command = f"cd {toy.directory} && cp todo.txt done.txt && awk 'END {{print NR}}' done.txt"
    scripted = toy.script([toy.name_claims(), toy.carry_out(command), toy.carry_out(command), *toy.ends()])
    scripted.tools.cut_once_after(command)
    toy.start_cut(scripted)
    toy.start(scripted)

    # The go made again did not carry the command out: it may already have been, and nothing came back from it.
    held = toy.events("go", "root")[1]
    outcome = held["outcome"]
    assert held["go"] == 2
    assert (outcome["choice"], outcome["command"], outcome["nothing_done"]) == ("carry_out", command, True)
    assert isinstance(outcome["held_back"], str) and outcome["held_back"].strip()
    ((before, after),) = [(e["credit_before"], e["credit_after"]) for e in toy.events("credit", "root") if e["go"] == 2]
    assert after == before

    # The command ran once in the go that was cut off, and once more only for a later go that carried it out.
    carried = [found for found in toy.outcomes("root", "carry_out") if not found.get("nothing_done")]
    assert scripted.tools.ran.count(command) == 1 + len(carried)
    # A later go was shown why it was held back, and the root's own stop rule ended it.
    assert any(_shows(text, outcome["held_back"]) for text in scripted.model.texts(toy.roles.root))
    assert scripted.model.unscripted == []
    assert _stopped_by_its_own_stop_rule(toy, "root")


@pytest.mark.parametrize("stopped", ["cut", "terminal_gone"])
def test_a_command_cut_off_and_passed_over_is_held_back_once_when_a_later_go_chooses_it_and_then_carried_out(toy, stopped):
    """The root is stopped after its command ran: its process is cut, or the terminal raises a failure of what the
    run is supplied after running it. The go made again chooses other commands; a later go that chooses the
    cut-off command is held back, and the go after it that chooses it again carries it out."""

    command = f"cd {toy.directory} && cp todo.txt done.txt && awk 'END {{print NR}}' done.txt"
    looks = [f"cat {toy.directory}/todo.txt", f"ls {toy.directory}"]
    answers = [
        toy.name_claims(),
        toy.carry_out(command),
        *[toy.carry_out(look) for look in looks],
        toy.carry_out(command),
        toy.carry_out(command),
        *toy.ends(),
    ]
    scripted = toy.script(answers)
    (scripted.tools.cut_once_after if stopped == "cut" else scripted.tools.gone_once_after)(command)
    toy.start_cut(scripted)
    toy.start(scripted)

    assert scripted.model.unscripted == []
    outcomes = toy.outcomes("root")
    # The go made again chose another command, and its outcome keeps the command that was cut off, with what was
    # raised when something was.
    made_again = outcomes[1]
    assert made_again["command"] == looks[0] and "held_back" not in made_again
    (cut_off,) = made_again["cut_off"]
    assert cut_off["command"] == command
    if stopped == "cut":
        assert "raised" not in cut_off
    else:
        assert scripted.tools.stopping.__name__ in cut_off["raised"] and command in cut_off["raised"]
    # The cut-off command stays before the model at the goes after it, though neither "last" nor what was
    # carried out holds it: the go that chooses it next is held back and sends nothing, and the one after sends it.
    held, carried = outcomes[3], outcomes[4]
    assert _shows(scripted.model.texts(toy.roles.root)[4], command)
    assert (held["command"], held["nothing_done"]) == (command, True) and held["held_back"]
    assert carried["command"] == command and "held_back" not in carried and carried["exit_code"] == 0
    assert carried["output"].split() == [str(len(toy.lines))]
    # Counted, the command was sent once before it was held back and once after.
    assert scripted.tools.ran == [command, *looks, command]
    assert toy.done_lines() == toy.lines
    assert _stopped_by_its_own_stop_rule(toy, "root")


HUGE = 10**400  # an int of any size is a finite number; nothing raises on one


def test_a_claim_and_an_enter_holding_a_huge_number_add_nothing_and_say_why_and_the_run_goes_on(toy):
    huge_claim = {**toy.claim, "target": HUGE}
    command = "printf '1%0400d\\n' 0"  # prints 10**400; its own text does not hold that number
    answers = [toy.name_claims(huge_claim), toy.name_claims(), toy.carry_out(command), toy.enter(3, [HUGE]), *toy.ends()]
    done = toy.run(answers)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    huge_named, named, carried, entering, *_ = toy.outcomes("root")
    assert carried["output"].strip() == str(HUGE)
    # The claim holding the huge number made a go that did nothing; the next naming named the claim.
    assert huge_named["nothing_done"] is True
    assert named["claims"][0]["target"] == toy.claim["target"]
    # The enter holding it holds no row for it and adds nothing; a refusal says why in words.
    assert all(row["value"] != HUGE for row in entering.get("rows", []))
    credits = {go: (before, after) for go, before, after in _credits(toy, "root")}
    for number, outcome in ((1, huge_named), (4, entering)):
        assert credits[number][0] == credits[number][1]
        if "rejected" in outcome:
            assert isinstance(outcome["rejected"]["why"], str) and outcome["rejected"]["why"].strip()
    assert done.result["ended_by"] == "yield_stop"
    assert _stopped_by_its_own_stop_rule(toy, "root")


# -- what the root asks design_child to check ----------------------------------------------


@pytest.mark.parametrize("rows_for", [None, ["lines_copied"], []], ids=["left_out", "the_claim", "none"])
def test_design_child_is_given_the_claims_the_design_choice_names_and_checks_rows_only_for_them(toy, rows_for):
    answers = [toy.name_claims(), toy.design("copier", rows_for), toy.run_episode("copier"), *toy.ends()]
    done = toy.run(answers, toy.designing(), toy.writes_folder("copier"), _copying(toy))

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    asked_for = [toy.claim["name"]] if rows_for is None else rows_for
    (design_message,) = toy.events("message", "root/design_child")
    given_claims = design_message["message"]["given"].get("claims", [])
    assert [claim["name"] for claim in given_claims] == asked_for
    # design_child checks that the folder's report holds a row exactly when it was given a claim to hold one for.
    (designed,) = toy.commissioned("design")
    checks = designed["taken"]["found"]["checks"]
    assert checks and all(check["passed"] for check in checks.values())
    assert ("reports_rows" in checks) == bool(asked_for)
    assert _stopped_by_its_own_stop_rule(toy, "root/design_child")
    assert _stopped_by_its_own_stop_rule(toy, "root")
