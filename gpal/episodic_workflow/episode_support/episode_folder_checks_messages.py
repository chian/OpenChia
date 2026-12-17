"""A measured share: how much of what its tools return a folder passes on, and whether what mattered still comes back.

One more check of an Episode folder, in the form every check of
``episode_folder_checks`` returns, ``{"passed", "tried", "seen", "reason"}``,
and like them a fact for a designer, never a gate. Where the others pass or
fail, this one measures: ``passed`` says only that the measurement could be
made, and how well the folder does is a share from 0 to 1 under ``seen``.

``passes_on_what_matters`` makes two trial goes of the folder on the message
the root's code builds for a run of it (``run_message``). In both, the
library's ``run_command`` and ``ask_model`` are stood in for: a command is
answered, in the order the go runs them, with the made-up output the check was
given (output that holds the pieces the parent's needs call for), and an ask
with the made-up answer given for it, passed through the go's own ``admit``.
Nothing runs and no model is asked. The second go differs in one thing: every
made-up output is made longer by lines that bear on nothing, half of them
before it and half after it.

Two shares come of that, and they pull against each other:

- pass-through: how much of the added lines each hand-off of the go carried
  on. The hand-offs are what the go handed its model (everything given to
  ask_model), the outcome the go returned, what internal_summary keeps of it,
  and what final_to_parent reports. Each is sized as the characters of its JSON
  text, in both goes. With ``added`` the growth of what the commands returned,
  a hand-off's share is ``1 - min(its own growth / added, 1)``: 1 when none of
  the added lines went on, 0 when all of them did. A hand-off the go does not
  have (it asked no model) has no share.
- kept: of the needs the parent asks, the share the report of the go with the
  added lines still answers (``report_reading.needs_answered``: its piece is in
  "found", and for a need of a measure holds a row for it), none when the runner's
  ``report_problems`` refuses that report.

A folder that hands everything on keeps everything and passes everything
through; one that hands nothing on passes nothing through and loses what
mattered. So the shares are combined the way the design scoring sheet combines
its columns (``episode_graders.offset_share``): the hand-offs into one
pass-through share, and that with kept into the one share this check gives the
scoring sheet as a measured column (``seen["measured"]``).

A worked example, with the settings as they stand (K = 1). A go runs one
command, and 20,000 characters of lines are added to what it returned. The go
hands its model the whole output (what it hands grows by 20,000: share 0),
returns an outcome of the three lines it read (grows by 0: share 1), and its
summary and its report are made from that outcome (share 1 each). Pass-through
is (1 * 2 * 2 * 2 - 1) / (2 ** 4 - 1) = 0.47. Both of its two needs are still
answered: kept is 1. The share is ((1 + 0.47) * 2 - 1) / 3 = 0.64. Had it
handed its model only the three lines, pass-through would be 1 and the share 1;
had it handed everything on at all four hand-offs, 0 and 1/3; had it handed
nothing on and brought nothing back, pass-through 1, kept 0, and 1/3 again.

Only the folder's own functions are called.
"""

from __future__ import annotations

import contextlib
import copy
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.episode_folder_checks import _not_loaded, _plain, _result, _said
from gpal.episodic_workflow.episode_support.episode_folder_checks_needs import run_message
from gpal.episodic_workflow.episode_support.episode_folder_checks_work import _commands_form, _given, _trial_go
from gpal.episodic_workflow.episode_support.episode_graders import offset_share
from gpal.episodic_workflow.episode_support.report_reading import needs_answered
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, loaded
from episode_runtime.episode_folder_messages import message_problems, report_problems

__all__ = ["COLUMN", "HAND_OFFS", "passes_on_what_matters"]

# The name of the measured column this check gives the scoring sheet.
COLUMN = "passes_on_what_matters"

# How many characters of lines that bear on nothing are added to each made-up output: many times what a made-up
# output holds, so a folder that hands an output on whole is seen to, whatever the output's own length.
LINES_ADDED_CHARS = 20_000

# The hand-offs of one go, in the order what a tool returned travels, with what each is in words.
HAND_OFFS = {
    "model": "what the go hands its model",
    "outcome": "the outcome the go returns",
    "summary": "what internal_summary keeps",
    "report": "what final_to_parent reports",
}

_WHAT_TO_GIVE = (
    'Give "commands", what the commands of one go print, in the order the go runs them, each {"command": text, '
    '"exit_code": a whole number, "output": text}, with output that holds the pieces the needs call for; and '
    '"answers", the answers the go\'s model would give, in the order the go asks.'
)
_HAND_ON_LESS = (
    "Hand on what the next choice turns on, the lines that were read and where the rest is kept, and not what a "
    "command printed whole."
)


def _letters(index: int) -> str:
    word = ""
    while True:
        index, rest = divmod(index, 26)
        word = chr(ord("a") + rest) + word
        if not index:
            return word


def _lines_that_bear_on_nothing(chars: int, start: int) -> str:
    """At least ``chars`` characters of lines, each different, that hold no digit and nothing a need calls for."""
    lines, size, index = [], 0, start
    while size < chars:
        lines.append(f"{_letters(index)}: this line bears on nothing that was asked for")
        size += len(lines[-1]) + 1
        index += 1
    return "\n".join(lines)


def _longer(output: str) -> str:
    """``output`` with the lines added, half before it and half after it."""
    half = LINES_ADDED_CHARS // 2
    before = _lines_that_bear_on_nothing(half, 0)
    after = _lines_that_bear_on_nothing(half, before.count("\n") + 1)
    return f"{before}\n{output}\n{after}"


def _chars(value: Any) -> int:
    return len(json.dumps(value, default=repr, sort_keys=True))


def _handed_on(folder: EpisodeFolder, given: dict[str, Any], asked: list[str], trial: dict[str, Any]) -> dict[str, Any] | str:
    """The summary and the report the folder makes of a trial go's outcome, with the size of every hand-off; or why
    they could not be made."""
    try:
        summary = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), [copy.deepcopy(trial["outcome"])])
    except Exception as exc:  # the Episode's own code: report it to the designer
        return f"{_said(folder, exc, 'messages/internal_summary.py')}, on the trial go's outcome"
    try:
        report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(asked))
    except Exception as exc:  # the Episode's own code: report it to the designer
        return f"{_said(folder, exc, 'messages/final_to_parent.py')}, on the summary after the trial go"
    sizes = {
        "returned": sum(_chars(command["output"]) for command in trial["commands"]),
        "model": sum(_chars(each) for each in trial["shown"]) if trial["shown"] else None,
        "outcome": _chars(trial["outcome"]),
        "summary": _chars(summary),
        "report": _chars(report),
    }
    return {"summary": summary, "report": report, "sizes": sizes}


def _answered(folder: EpisodeFolder, message: dict[str, Any], needs: list[dict[str, Any]], report: Any) -> list[str]:
    """The needs the trial go's report answers; none when it is a report a run refuses."""
    if report_problems(folder, message["asked"], report):
        return []
    return needs_answered(needs, report["found"])


def _unmeasured(tried: Any, seen: dict[str, Any], reason: str) -> dict[str, Any]:
    return _result(False, tried, {**seen, "share": None, "measured": {COLUMN: None}}, f"Nothing was measured: {reason}")


def _a_share(value: float) -> str:
    return f"{value:.2f}"


def _words(added: int, commands: int, passed_on: dict[str, int], pass_through: float, kept: dict[str, Any] | None, share: float) -> str:
    said = [
        f"{added} characters of lines that bear on nothing were added to what the go's "
        f"{commands} command{'' if commands == 1 else 's'} returned."
    ]
    most = max(passed_on, key=lambda each: passed_on[each])
    if passed_on[most] > 0:
        each_one = "; ".join(f"{HAND_OFFS[name]} grew by {grown}" for name, grown in passed_on.items())
        said.append(
            f"Of those, the most went on in {HAND_OFFS[most]}: {passed_on[most]} characters ({each_one}). {_HAND_ON_LESS}"
        )
    else:
        said.append("None of them went on: " + ", ".join(HAND_OFFS[name] for name in passed_on) + " did not grow.")
    if kept is not None:
        lost = kept["not_answered"]
        said.append(
            f"Of the {kept['asked']} need{'' if kept['asked'] == 1 else 's'} asked, {kept['answered']} still came back answered "
            f"with the lines added ({kept['without_the_lines']} without them)" + (": not " + ", ".join(lost) + "." if lost else ".")
        )
    parts = f"pass-through {_a_share(pass_through)}" + ("" if kept is None else f", kept {_a_share(kept['share'])}")
    said.append(
        f"Passing none of the added lines on and keeping every need scores 1; this folder scores {_a_share(share)} ({parts})."
    )
    return " ".join(said)


async def passes_on_what_matters(
    path: str | Path,
    settle: str,
    needs: Sequence[Mapping[str, Any]],
    situation: Sequence[Mapping[str, Any]] = (),
    measures: Sequence[Any] = (),
    commands: list[Any] = (),
    answers: list[Any] = (),
    subject: Sequence[Any] = (),
    conditions: Sequence[Any] = (),
) -> dict[str, Any]:
    """How much of what its commands return the folder passes on, and whether what its parent needs still comes back.

    ``settle``, ``needs`` and ``situation`` are those of the design request and ``measures``, ``subject`` and
    ``conditions`` those it hands the designing Episode, as for ``needs_come_back``. ``commands`` is what the commands of one go print, in the
    order the go runs them, each {"command", "exit_code", "output"} with made-up output that holds the pieces the
    needs call for; a command the go runs beyond them prints nothing. ``answers`` are the made-up answers of the go's
    model, in the order the go asks; an ask beyond them is refused as an answer that cannot be used is.

    ``passed`` is whether the measurement could be made. Seen: the size of every hand-off in the two goes
    ("sizes"), the characters added to what the commands returned ("added"), how many of them each hand-off carried on
    ("passed_on"), each hand-off's share and their combined share ("pass_through": {"hand_offs", "share"}), the needs
    answered by the go with
    the lines added ("kept", None when no need is asked), the one share ("share") and the same share as the measured
    column the scoring sheet takes ("measured", {COLUMN: share}; the share is None when nothing was measured, which
    the scoring sheet leaves out).
    """

    needs = [dict(need) for need in needs]
    message = run_message(settle, needs, situation, measures, subject, conditions)
    tried = {
        "needs": [need["name"] for need in needs],
        "commands": len(commands),
        "answers": len(answers),
        "lines_added_chars": LINES_ADDED_CHARS,
        "how": "two trial goes on the message the root's code builds for a run, each command answered with the made-up "
        "output given for it and each ask with the made-up answer given for it; in the second go every output is made "
        "longer by lines that bear on nothing; the growth of what the go hands its model, of its outcome, of "
        "internal_summary on it and of final_to_parent on that, against the growth of what the commands returned; and "
        "the needs the second go's report answers, by report_reading.needs_answered",
    }

    async def look(folder: EpisodeFolder) -> dict[str, Any]:
        refused = message_problems(folder, copy.deepcopy(message))
        if refused:
            return _unmeasured(
                tried,
                {"message_refused": refused},
                "the message the root's own code builds for a run of this folder is refused, so no go could be made: "
                + " ".join(refused),
            )
        outputs = _commands_form(list(commands))
        if isinstance(outputs, str):
            return _unmeasured(tried, {"commands": outputs}, f"{outputs}, so no command of a trial go returned anything. {_WHAT_TO_GIVE}")
        given = _given(folder, message)
        if isinstance(given, str):
            return _unmeasured(tried, {"given": given}, given)
        try:
            first = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), [])
        except Exception as exc:  # the Episode's own code: report it to the designer
            said = f"{_said(folder, exc, 'messages/internal_summary.py')}, on no outcome"
            return _unmeasured(tried, {"summary": said}, f"{said}.")
        seen: dict[str, Any] = {"sizes": {}}
        goes: dict[str, dict[str, Any]] = {}
        for which, given_outputs in (
            ("without_the_lines", outputs),
            ("with_the_lines", [{**each, "output": _longer(each["output"])} for each in outputs]),
        ):
            trial = await _trial_go(folder, first, given_outputs, list(answers))
            if trial["outcome"] is None:
                return _unmeasured(tried, {"go": which, "wrong": trial["wrong"]}, f"the trial go did not return an outcome: {trial['wrong']}.")
            handed = _handed_on(folder, given, message["asked"], trial)
            if isinstance(handed, str):
                return _unmeasured(tried, {"go": which, "wrong": handed}, f"{handed}.")
            goes[which] = {**trial, **handed}
            seen["sizes"][which] = handed["sizes"]
        short, long = goes["without_the_lines"], goes["with_the_lines"]
        added = long["sizes"]["returned"] - short["sizes"]["returned"]
        if added <= 0:
            return _unmeasured(
                tried,
                seen,
                "no command of the trial go was answered with a made-up output, so nothing a tool returned reached the "
                f"go ({len(long['commands'])} commands were run for the {len(outputs)} outputs given). {_WHAT_TO_GIVE}",
            )
        passed_on = {
            name: max((long["sizes"][name] or 0) - (short["sizes"][name] or 0), 0)
            for name in HAND_OFFS
            if long["sizes"][name] is not None or short["sizes"][name] is not None
        }
        shares = {name: 1.0 - min(grown / added, 1.0) for name, grown in passed_on.items()}
        pass_through = offset_share(shares)
        kept = None
        if needs:
            answered = _answered(folder, message, needs, long["report"])
            kept = {
                "asked": len(needs),
                "answered": len(answered),
                "without_the_lines": len(_answered(folder, message, needs, short["report"])),
                "share": len(answered) / len(needs),
                "not_answered": [need["name"] for need in needs if need["name"] not in answered],
            }
        share = offset_share({"pass_through": pass_through, "kept": None if kept is None else kept["share"]})
        seen |= {
            "added": added,
            "passed_on": passed_on,
            "pass_through": {"hand_offs": shares, "share": pass_through},
            "kept": kept,
            "share": share,
            "measured": {COLUMN: share},
        }
        said = _words(added, len(long["commands"]), passed_on, pass_through, kept, share)
        return _result(True, tried, _plain(seen), said)

    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            # Every return of this check holds the measured column: a folder that does not load is nothing measured.
            not_loaded = _not_loaded(path, error.problems, tried)
            return _unmeasured(tried, not_loaded["seen"], not_loaded["reason"])
        return await look(folder)
