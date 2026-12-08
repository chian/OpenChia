"""Whether what a task shows its model, at each ask, holds for each choice of step one answer written out whole that
the task's own check admits.

The model service does not hold a model to the required pieces of the form it is sent: a model follows what it is
shown. An Episode whose instructions named its steps in words ("command" (run one shell command), ...) and never
wrote one answer out had its model answer {"command": "python3 -c ..."}, with no "choice", 67 times of 74 in a real
run; each was refused and the go did nothing. The scripted goes answer from the form itself, so their answers always
hold every piece, and they did not see it.

So each ask the scripted goes stood in for is read for the answers written out in its instructions and its text:
every JSON object written there (a ``{...}`` that parses as one; an example with a placeholder that is not JSON is
none). The answers shown are those of the form's top shape: those that hold the choice of step, when the form
offers one; otherwise those that hold a piece every answer gives, or, when the form names none, those the check
admits. Each answer shown is handed to the ask's own check. A check that admits by raising nothing and one that
returns the value both admit.

A check may refuse for what no instructions could know ahead of the run: a path that must be one the run has
listed, a folder that must be one of the run's own. That is told as the existing scripted tests tell it: the
answer made from the form for that choice, as ``scripted_goes`` makes it, plain and with the optional pieces filled
in, is handed to the same check at the same ask. When the check refuses both, it asks for more than the form says,
which no answer written ahead can give (the run's state), or the form does not ask what the check requires, which
``form_asks_what_check_requires`` says; neither is held against the answer shown, and its choice counts as shown.
When the check admits the made answer and refuses the one written out, what was written out is wrong.
"""

from __future__ import annotations

import copy
import json
from typing import Any, Mapping, Optional

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.scripted_goes import _answer, _choice_of

__all__ = ["answers_shown_written_out", "written_out"]

# How many answers written out one sentence names before it says how many more there are.
_NAMED = 3
# The longest an answer written out is quoted in a sentence.
_QUOTED = 160

_DECODER = json.JSONDecoder()


def written_out(text: Any) -> list[dict]:
    """Every JSON object written in ``text``, nested ones too, in the order they begin; none twice."""
    if not isinstance(text, str):
        return []
    found: dict[str, dict] = {}
    start = text.find("{")
    while start != -1:
        try:
            value, _ = _DECODER.raw_decode(text, start)
        except ValueError:
            value = None
        if isinstance(value, dict):
            found.setdefault(_key(value), value)
        start = text.find("{", start + 1)
    return list(found.values())


def _key(value: Any) -> str:
    return json.dumps(value, sort_keys=True, default=repr)


def _quoted(value: Any) -> str:
    said = json.dumps(value, ensure_ascii=False, default=repr)
    return said if len(said) <= _QUOTED else said[: _QUOTED - 3] + "..."


def _admits(admit: Any, value: Any) -> Optional[str]:
    """None when ``admit`` takes ``value``; otherwise why it was refused, in the check's own words."""
    try:
        admit(copy.deepcopy(value))
    except Rejection as refusal:
        return refusal.detail
    except Exception as exc:  # the folder's own check, which may raise anything
        return str(exc) if isinstance(exc, ValueError) else f"it raised {type(exc).__name__}: {exc}"
    return None


def _made_refused(ask: Mapping[str, Any], choice: Optional[tuple[str, Any]]) -> bool:
    """Whether the check of ``ask`` refuses the answer made from the form for ``choice``, plain and fuller alike."""
    form = ask["form"]
    return all(_admits(ask["admit"], _answer(form, choice, fuller)) is not None for fuller in (False, True))


def _top_pieces(form: Mapping[str, Any], choice: Optional[tuple[str, list]]) -> list[str]:
    if choice is not None:
        return [choice[0]]
    required = form.get("required")
    return [name for name in required if isinstance(name, str)] if isinstance(required, list) else []


def _read_ask(asks: list[Mapping[str, Any]]) -> dict[str, Any]:
    """What the asks of one role and form show: per choice whether an admitted answer is shown, and the answers
    shown that the check refuses, with why."""
    form = asks[0]["form"]
    choice = _choice_of(form)
    top = _top_pieces(form, choice)
    values = list(dict.fromkeys(choice[1])) if choice else []
    shown_for: dict[str, bool] = {_key(value): False for value in values}
    any_admitted = False
    refused: list[tuple[Any, str]] = []
    seen: set[str] = set()
    for ask in asks:
        for value in (*written_out(ask["instructions"]), *written_out(ask["text"])):
            if _key(value) in seen:
                continue
            seen.add(_key(value))
            if top and not any(name in value for name in top):
                continue
            why = _admits(ask["admit"], value)
            if why is not None and not top:
                continue  # with no piece every answer gives, an answer shown is one the check admits
            named = value.get(choice[0]) if choice else None
            named_one = choice is not None and _key(named) in shown_for
            # A choice the form does not offer has no answer made from the form to set beside it.
            if why is not None and ((choice and not named_one) or not _made_refused(ask, (choice[0], named) if named_one else None)):
                refused.append((value, why))
                continue
            any_admitted = True
            if named_one:
                shown_for[_key(named)] = True
    lacking = [value for value in values if not shown_for[_key(value)]]
    return {"role": asks[0]["role"], "choices": values, "lacking": lacking, "refused": refused, "any_admitted": any_admitted}


def answers_shown_written_out(asks: list[Mapping[str, Any]]) -> dict[str, Any]:
    """Read the asks ``scripted_goes`` hands back under ``"shown"`` (each ``{"role", "instructions", "text", "admit",
    "form"}``), the asks of one role and form together, since the instructions are the same and the text grows go by
    go.

    Returns ``{"share", "said", "numbers"}``: the share of what is wanted that is there (for each choice of step, an
    answer of it shown that the check admits; for a form with no choice, one answer shown that it admits; and no
    answer shown that the check refuses, each such answer counting as one more thing wanted), with the sentence that
    says what is missing or refused (None when nothing is), and the counts. ``ValueError`` when there is no ask.
    """
    if not asks:
        raise ValueError("no ask of the model was made")
    groups: dict[str, list[Mapping[str, Any]]] = {}
    for ask in asks:
        groups.setdefault(_key([ask["role"], ask["form"]]), []).append(ask)
    read = [_read_ask(group) for group in groups.values()]
    wanted = met = 0
    said = []
    for each in read:
        role = f"the ask {each['role']!r}"
        if each["choices"]:
            wanted += len(each["choices"])
            met += len(each["choices"]) - len(each["lacking"])
            if each["lacking"]:
                names = ", ".join(_quoted(value) for value in each["lacking"])
                said.append(
                    f"In {role}, the model is shown no answer written out whole, as a JSON object its own check admits, "
                    f"for the choices {names}."
                )
        else:
            wanted += 1
            met += 1 if each["any_admitted"] else 0
            if not each["any_admitted"]:
                said.append(f"In {role}, the model is shown no answer written out whole, as a JSON object its own check admits.")
        wanted += len(each["refused"])
        for value, why in each["refused"][:_NAMED]:
            said.append(f"In {role}, the answer written out {_quoted(value)} is refused by the task's own check: {why}.")
        if len(each["refused"]) > _NAMED:
            said.append(f"And {len(each['refused']) - _NAMED} more answers written out there are refused.")
    if said:
        said.append(
            "The model service does not hold a model to the form, and a model answers as it is shown, so the "
            "instructions show, for each choice, one whole answer the check admits."
        )
    numbers = {
        "asks": len(read),
        "choices": sum(len(each["choices"]) for each in read),
        "choices_without_an_answer_shown": sum(len(each["lacking"]) for each in read),
        "answers_refused": sum(len(each["refused"]) for each in read),
    }
    return {"share": met / wanted, "said": " ".join(said) or None, "numbers": numbers}
