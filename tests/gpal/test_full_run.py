"""The toy task run end to end: the root names its claim, has a child Episode designed, runs it, and is stopped.

Only the model, the sitting and the single command are scripted (see
conftest.py); every Episode folder, the system that runs them, the checks and
the tracing of printed numbers are the real ones. Each test gives the root more
answers than it takes, so that what ends an Episode is seen to be its own stop
rule and not a script running out.
"""

import json

import pytest

from gpal.episodic_workflow.root.design_child.task import EXAMPLE

pytestmark = pytest.mark.platforms("posix")  # the toy task's commands are run by bash

REPORT = EXAMPLE["messages/final_to_parent.py"]


def _changed(text, old, new):
    """``text`` with ``old`` replaced by ``new``; ``old`` must stand in it, so the change is really made."""

    assert old in text
    return text.replace(old, new)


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


def _copying(toy):
    """A built Episode's sittings: three lines, then the other three, then a line that is not in todo.txt."""

    return [
        {"commands": [f"cd {toy.directory} && head -n 3 todo.txt > done.txt"], "account": "Copied the first three lines."},
        {"commands": [f"cd {toy.directory} && tail -n +4 todo.txt >> done.txt"], "account": "Copied the other three."},
        # Never reached: the built Episode's own stop rule ends it first, so done.txt never holds these.
        *[{"commands": [f"cd {toy.directory} && echo not-a-line >> done.txt"], "account": "Added one more line."}] * 4,
    ]


def _copier_run(toy, copying=None, report=REPORT, asked=None):
    """The root names its claim, has "copier" designed from the example with ``report`` as its final_to_parent,
    runs it, and then chooses end until its own stop rule ends it."""

    kwargs = {} if asked is None else {"asked": asked}
    return toy.run(
        [toy.name_claims(), toy.design("copier"), toy.run_episode("copier", **kwargs), *toy.ends()],
        toy.designing(**kwargs),
        toy.writes_folder("copier", [("messages/final_to_parent.py", report)]),
        _copying(toy) if copying is None else copying,
    )


def test_the_root_has_a_copier_designed_runs_it_inside_one_go_enters_its_count_and_every_episode_stops_itself(toy):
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

    # Its one report gave the count with the go and command that printed it; that is entered as a row for the claim.
    (ran,) = toy.commissioned("run")
    assert ran["child"] == "copier"
    taken = ran["taken"]
    (report,) = toy.events("report", "root/copier")
    assert {part: taken[part] for part in ("found", "not_settled", "needs")} == report["report"]
    reported = taken["found"]["copied_lines"]
    assert reported["value"] == len(toy.lines)
    printed = toy.outcomes("root/copier")[reported["go"]]["commands"][reported["command"]]
    assert str(len(toy.lines)) in printed["output"].split()
    assert taken["rows"] == [
        {
            "claim": toy.claim["name"],
            "value": len(toy.lines),
            "episode": "copier",
            "run": 1,
            "go": reported["go"],
            "command": reported["command"],
            "printed_by": printed["command"],
        }
    ]
    assert all(entry["where"] != "copied_lines.value" for entry in taken["written"])
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after > before

    # The root chose end and went on being asked until its own stop rule ended it, its script not used up.
    assert _stopped_by_its_own_stop_rule(toy, "root")
    assert done.result["ended_by"] == "yield_stop" and done.result["credit"] == after
    assert done.model.left(toy.roles.root) > 0
    assert json.loads((toy.out / "result.json").read_text())["credit"] == done.result["credit"]


def test_the_message_a_built_episode_is_sent_holds_what_its_question_needs_and_not_the_task_statement(toy):
    done = _copier_run(toy)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    (message,) = toy.events("message", "root/copier")
    assert message["message"]["given"] == {"directory": toy.directory, "claim": toy.claim["name"]}
    for child in ("root/design_child", "root/copier"):
        for sent in toy.events("message", child):
            assert toy.task not in json.dumps(sent["message"])
    sittings = _tool_calls(toy, "root/copier", "sitting")
    assert sittings and all(toy.task not in call["arguments"]["text"] for call in sittings)
    # The root's own model was shown the task statement: what the copier was not sent, the root had.
    assert all(toy.task in text for text in done.model.texts(toy.roles.root))


# The example's report with its count given as read from the last sitting's account, at the command of that go
# whose own text holds it.
ONLY_WRITTEN = _changed(
    _changed(REPORT, '"value": found["copied_lines"],', '"value": int([w for w in summary["last_account"].split() if w.isdigit()][-1]),'),
    '"command": measured["command"],',
    '"command": 0,',
)
# The example's report with its true count attributed to the first command of the go, which printed nothing.
WRONG_COMMAND = _changed(REPORT, '"command": measured["command"],', '"command": 0,')


def test_a_number_a_built_episode_only_wrote_holds_nothing(toy):
    claimed = 4817  # printed only by a command whose own text holds it, and standing in the account
    telling = [
        {
            "commands": [f"cd {toy.directory} && cp todo.txt done.txt && echo done.txt now holds {claimed} lines"],
            "account": f"done.txt now holds {claimed} lines.",
        }
    ] * 4
    done = _copier_run(toy, telling, ONLY_WRITTEN)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    assert taken["found"]["copied_lines"]["value"] == claimed
    assert taken["rows"] == []
    assert [entry["value"] for entry in taken["written"] if entry["where"] == "copied_lines.value"] == [claimed]
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after == before
    assert toy.done_lines() == toy.lines  # the lines were copied; the number reported for them was only written
    assert _stopped_by_its_own_stop_rule(toy, "root/copier")
    assert _stopped_by_its_own_stop_rule(toy, "root")


def test_a_number_attributed_to_a_command_that_did_not_print_it_holds_nothing(toy):
    done = _copier_run(toy, report=WRONG_COMMAND)

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    (ran,) = toy.commissioned("run")
    taken = ran["taken"]
    reported = taken["found"]["copied_lines"]
    assert reported["value"] == len(toy.lines) and reported["command"] == 0
    # Another command of the same run did print it; that does not make the number named for command 0 a row.
    goes = toy.outcomes("root/copier")
    assert any(str(len(toy.lines)) in command["output"].split() for command in goes[reported["go"]]["commands"])
    assert taken["rows"] == []
    assert [entry["value"] for entry in taken["written"] if entry["where"] == "copied_lines.value"] == [len(toy.lines)]
    ((before, after),) = _credit_around(toy, "root", "run")
    assert after == before
    assert _stopped_by_its_own_stop_rule(toy, "root")


# The example's report carrying a part that is not part of a report.
ACCOUNTED = _changed(
    REPORT,
    'return {"found": found, "not_settled": not_settled, "needs": _needs(summary)}',
    'return {"found": found, "not_settled": not_settled, "needs": _needs(summary), "account": summary["how"]}',
)


def test_a_built_episode_whose_report_is_refused_is_a_failed_run_the_root_is_shown_and_goes_on_from(toy):
    done = _copier_run(toy, report=ACCOUNTED)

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

    # The root was not ended by it: its next choice was shown the failure, and its own stop rule ended it.
    (run_go,) = _go_numbers(toy, "root", "run")
    shown_next = done.model.texts(toy.roles.root)[run_go]
    assert "root/copier" in shown_next and "not part of a report" in shown_next
    assert len(toy.events("go", "root")) > run_go
    assert _stopped_by_its_own_stop_rule(toy, "root")
    assert {"what": "copier: its last run", "why": ran["failed"]} in done.result["report"]["found"]["unsettled"]


def test_the_roots_own_carry_out_runs_one_command_and_a_number_it_printed_is_entered_and_counts(toy):
    command = f"cd {toy.directory} && cp todo.txt done.txt && awk 'END {{print NR}}' done.txt"
    never_printed = 4817
    done = toy.run([toy.name_claims(), toy.carry_out(command), toy.enter(2, [len(toy.lines), never_printed]), *toy.ends()])

    assert done.model.unscripted == [] and _asks_became_goes(toy, done)
    # The one command ran, once, through the root's own run_command, and what it printed is in the go's outcome.
    assert [call["arguments"]["command"] for call in _tool_calls(toy, "root", "run_command")] == [command]
    (carried,) = toy.outcomes("root", "carry_out")
    assert (carried["command"], carried["exit_code"]) == (command, 0)
    assert carried["output"].split() == [str(len(toy.lines))]
    assert toy.done_lines() == toy.lines

    # The number it printed is a row of the root's own; the number it never printed is only written.
    (entering,) = toy.outcomes("root", "enter")
    assert entering["from_go"] == 2
    assert entering["rows"] == [
        {
            "claim": toy.claim["name"],
            "value": len(toy.lines),
            "episode": "root",
            "run": 1,
            "go": 2,
            "command": 0,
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
    assert refused["rejected"]["why"] in shown_next and "how loud the lines are" in shown_next
    assert named["claims"][0]["quoted_from_task"] == toy.claim["quoted_from_task"]
    # The refused go was a go of the root's record like any other, and the root's own stop rule ended it.
    assert toy.events("credit", "root")[0]["go"] == 1
    assert _stopped_by_its_own_stop_rule(toy, "root")
