"""Checks that a folder takes the message its parent's code will send and that its credit follows its needs.

Two more checks of an Episode folder, in the form every check of
``episode_folder_checks`` returns, ``{"passed", "tried", "seen", "reason"}``,
and like them facts for a designer, never a gate:

- ``needs_come_back``: the message of a run is built exactly as the root's own
  code builds it for this folder, from the needs, the situation, the measures,
  the subject and the conditions of the design request (``report_reading.code_given`` and ``asked_of``, which the
  root's msg_to_child calls too; nothing a model made up), and the loop's own
  ``message_problems`` must find nothing wrong with it. Then one trial go is
  made (``episode_folder_checks_work._trial_go``), its commands answered with
  the made-up output of the latest check go and its asks with the made-up
  answers; the folder builds its report on the summary after that go, and the
  loop's ``report_problems`` must find nothing wrong with it for what was
  asked: every asked need stands in "found" or, with why, in "not_settled". A
  trial go made with stand-ins need not find anything, so no need is required
  to be found; rows for a measure are the business of ``reports_rows``.
- ``credit_rises_with_needs``: pairs of made-up summaries, the second with one
  more need filled. The folder's final_to_parent builds the report of each,
  ``report_reading.needs_answered`` says which needs each answers, and a pair
  is tried only when the second answers exactly those of the first and one
  more. On each pair tried the folder's credit must give the second more: an
  Episode whose credit does not follow its needs is pulled away from what its
  parent asked for.

Only the folder's own functions are called, and its tools are stood in for: nothing runs.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.episode_folder_checks import _plain, _result, _said
from gpal.episodic_workflow.episode_support.episode_folder_checks_work import _asks_beyond, _commands_form, _given, _on, _trial_go
from gpal.episodic_workflow.episode_support.report_reading import asked_of, code_given, needs_answered, needs_words
from episode_runtime.episode_folder import EpisodeFolder
from episode_runtime.episode_folder_messages import message_problems, report_problems

__all__ = ["credit_rises_with_needs", "needs_come_back", "run_message"]

# What the trial message says the parent will do with the report; the root's own words go there in a real run.
FOR = "What the parent will do with each piece it needs back:\n"


def run_message(
    settle: str,
    needs: Sequence[Mapping[str, Any]],
    situation: Sequence[Mapping[str, Any]] = (),
    measures: Sequence[Any] = (),
    subject: Sequence[Any] = (),
    conditions: Sequence[Any] = (),
) -> dict[str, Any]:
    """The message of a run of a built folder as the root's code builds it from the design request, with nothing a
    model wrote under "given": its needs, the items it is built around, the measures it is built for as the request
    hands them (a bare name hands nothing), and the subject and conditions of the task."""

    return {
        "settle": settle,
        "for": FOR + needs_words(needs),
        "asked": asked_of(needs),
        "given": code_given(
            needs,
            situation,
            [dict(measure) for measure in measures if isinstance(measure, Mapping)],
            list(subject),
            [dict(condition) for condition in conditions if isinstance(condition, Mapping)],
        ),
    }


async def needs_come_back(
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
    """Whether the folder takes the message the root's code builds for a run of it, and the report after a trial go
    is one a run takes for what was asked.

    ``needs`` and ``situation`` are those of the design request, ``measures`` the measures it hands the designing
    Episode (each {"name", "meaning"}, or a bare name), ``subject`` and ``conditions`` those it hands with them,
    ``commands`` the made-up output of the commands of the latest check go, which answer the commands the trial go
    runs, and ``answers`` the made-up answers to its asks. Seen: whether the message was taken (or the loop's sentences refusing it), the report's problems when a run
    would refuse it, and otherwise the pieces the report found and what it says it could not settle, as it came.
    """

    needs = [dict(need) for need in needs]
    message = run_message(settle, needs, situation, measures, subject, conditions)
    tried = {
        "needs": [need["name"] for need in needs],
        "commands": len(commands),
        "answers": len(answers),
        "how": "the message the root's code builds for a run (its needs, situation, measures, subject and conditions under given, "
        "every need asked); "
        "message_problems on it; one trial go, its commands answered with the made-up output and its asks with the "
        "made-up answers; final_to_parent on the summary after it, judged by report_problems",
    }

    async def look(folder: EpisodeFolder) -> dict[str, Any]:
        refused = message_problems(folder, copy.deepcopy(message))
        if refused:
            return _result(
                False,
                tried,
                {"message_refused": refused},
                "The message the root's own code builds for a run of this folder is refused, so every run of it fails "
                "before its first go: " + " ".join(refused) + f' The root gives under "given" only {sorted(message["given"])}, '
                f"and asks {message['asked']}.",
            )
        ran = _commands_form(list(commands)) if commands else []
        if isinstance(ran, str):
            ran = []
        given = _given(folder, message)
        if isinstance(given, str):
            return _result(False, tried, {"given": given}, f"No trial go was made: {given}")
        summary_part = folder.parts["internal_summary"].internal_summary
        try:
            first = summary_part(copy.deepcopy(given), [])
        except Exception as exc:  # the Episode's own code: report it to the designer
            said = f"{_said(folder, exc, 'messages/internal_summary.py')}, on no outcome"
            return _result(False, tried, {"summary": said}, f"No trial go was made: {said}.")
        trial = await _trial_go(folder, first, ran, list(answers))
        outcome = trial["outcome"]
        if outcome is None:
            said = f"The trial go did not return an outcome: {trial['wrong']}.{_asks_beyond(trial, list(answers))}"
            return _result(False, tried, {"go": {"wrong": trial["wrong"], "asks": len(trial["shown"])}}, said)
        try:
            summary = summary_part(copy.deepcopy(given), [outcome])
            report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(message["asked"]))
        except Exception as exc:  # the Episode's own code: report it to the designer
            said = _said(folder, exc, "messages/final_to_parent.py")
            return _result(False, tried, {"report": said}, f"No report was made after the trial go: {said}.")
        wrong = report_problems(folder, message["asked"], report)
        if wrong:
            return _result(False, tried, {"report_refused": wrong}, "The report after the trial go is one a run refuses: " + " ".join(wrong))
        found, not_settled = list(report["found"]), dict(report["not_settled"])
        seen = {"message": "taken", "found": found, "not_settled": not_settled}
        said = (
            "The message the root's code builds for a run was taken, a trial go was made, and its report is one a run "
            f"takes: found {found or 'nothing'}"
            + ("; not settled: " + "; ".join(f"{piece} ({why})" for piece, why in not_settled.items()) if not_settled else "")
            + "."
        )
        return _result(True, tried, _plain(seen), said)

    return await _on(path, tried, look)


async def credit_rises_with_needs(path: str | Path, needs: Sequence[Mapping[str, Any]], filled_pairs: list[Any]) -> dict[str, Any]:
    """Whether the folder's credit is higher on a summary whose report fills one more need.

    ``filled_pairs`` are pairs ``[summary, summary]`` in the form the folder's internal_summary gives; the second fills
    one more need. The folder's final_to_parent builds a report of each, every need asked, and a pair is tried only
    when the needs the second answers are those of the first and one more (``needs_answered``). Passed when
    at least one pair was tried and on every pair tried credit gives the second more. Seen, per pair: the needs each
    answers and the two credits; or why it was not tried.
    """

    needs = [dict(need) for need in needs]
    asked = asked_of(needs)
    pairs = list(filled_pairs)
    tried = {"pairs": len(pairs), "how": "final_to_parent(summary, every need) on each summary of a pair; credit on both when the second answers one more need"}

    async def look(folder: EpisodeFolder) -> dict[str, Any]:
        seen: list[dict[str, Any]] = []
        for number, pair in enumerate(pairs, start=1):
            if not (isinstance(pair, (list, tuple)) and len(pair) == 2 and all(isinstance(side, Mapping) for side in pair)):
                seen.append({"pair": number, "not_tried": "it is not two summaries"})
                continue
            answered, credits, wrong = [], [], None
            for side in pair:
                try:
                    report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(dict(side)), list(asked))
                    credits.append(float(folder.parts["credit"].credit(copy.deepcopy(dict(side)))))
                except Exception as exc:  # the Episode's own code: report it to the designer
                    wrong = _said(folder, exc, "messages/final_to_parent.py or credit.py")
                    break
                answered.append(needs_answered(needs, report.get("found") if isinstance(report, Mapping) else None))
            if wrong:
                seen.append({"pair": number, "wrong": wrong})
                continue
            more = [name for name in answered[1] if name not in answered[0]]
            if not set(answered[0]) <= set(answered[1]) or len(more) != 1:
                seen.append({"pair": number, "not_tried": f"the first answers {answered[0]} and the second {answered[1]}, not those and one more need"})
                continue
            seen.append({"pair": number, "one_more": more[0], "credit": credits})
        return _needs_rise(_plain(seen), tried)

    return await _on(path, tried, look)


def _needs_rise(seen: list[dict[str, Any]], tried: Any) -> dict[str, Any]:
    tried_pairs = [each for each in seen if "one_more" in each]
    words = [f"On pair {each['pair']} {each['wrong']}." for each in seen if "wrong" in each]
    words += [f"Pair {each['pair']} was not tried: {each['not_tried']}." for each in seen if "not_tried" in each]
    if not tried_pairs:
        words.insert(
            0,
            "No pair was tried, so whether credit follows the needs was not seen. Give pairs of summaries whose reports "
            "differ by one more need filled, the first answering some needs and the second those and one more.",
        )
        return _result(False, tried, {"pairs": seen}, " ".join(words))
    flat = [each for each in tried_pairs if not each["credit"][1] > each["credit"][0]]
    if flat or any("wrong" in each for each in seen):
        words = [
            f"Pair {each['pair']} fills {each['one_more']} in the second, and credit gave {each['credit'][0]} and {each['credit'][1]}."
            for each in flat
        ] + words
        words.append(
            "A credit that does not rise when one more need is filled pulls the Episode away from what its parent asked "
            "for; have credit read what each need's piece holds."
        )
        return _result(False, tried, {"pairs": seen}, " ".join(words))
    words.insert(0, f"On each of the {len(tried_pairs)} pairs tried, credit gave more to the summary that fills one more need.")
    return _result(True, tried, {"pairs": seen}, " ".join(words))
