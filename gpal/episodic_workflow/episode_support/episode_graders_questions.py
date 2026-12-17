"""The questions the graders of an Episode folder ask, element by element, and the answers code gives itself.

Each element of a proper Episode is judged by basic questions, each asking one
thing that is answered by pointing at lines of a file or at their absence, and
never how good something is. A question is a principle (yes is good) or a
violation (yes is bad). A question code can answer is answered by code and is
never put to a model: whether a name is defined, whether a function reads its
argument, whether a text asks a question or holds a word. Some are answered by
code only one way (a yes it can see) and otherwise put to the grader.

A code answer is ``{"answer": "yes" | "no", "quote": the line it rests on or
None, "why": one sentence}``, or None when code cannot tell and the grader is
asked.
"""

from __future__ import annotations

import ast
import re
from typing import Any, Callable, Mapping

from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
from gpal.episodic_workflow.episode_support.stop_rules import bound_rule
from episode_runtime.episode_folder import PARTS

__all__ = ["OWN_GRADER", "PRINCIPLE", "QUESTIONS", "VIOLATION", "own_graders"]

PRINCIPLE, VIOLATION = "principle", "violation"
# Where a question about the folder's own grader names its file: the first grader of its own the folder holds.
OWN_GRADER = "the folder's own grader"
PART_FILES = tuple(PARTS)

Files = Mapping[str, Any]
Answer = dict[str, Any] | None


def _tree(text: Any) -> ast.Module | None:
    if not isinstance(text, str):
        return None
    try:
        return ast.parse(text)
    except SyntaxError:
        return None


def _line(text: str, node: ast.AST) -> str:
    return text.splitlines()[node.lineno - 1].strip()


def _assigned(text: str, name: str) -> ast.AST | None:
    """The value assigned to ``name`` at the top of the module, the last such."""
    tree = _tree(text)
    found = None
    for node in tree.body if tree else []:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        if any(isinstance(target, ast.Name) and target.id == name for target in targets) and node.value is not None:
            found = node
    return found


def _literal(text: str, name: str) -> tuple[Any, ast.AST | None]:
    """The literal value of ``name`` and its assignment; (None, the assignment) when it is no literal."""
    node = _assigned(text, name)
    if node is None:
        return None, None
    try:
        return ast.literal_eval(node.value), node
    except (ValueError, SyntaxError, TypeError):
        return None, node


def _function(text: str, name: str) -> ast.AST | None:
    tree = _tree(text)
    return next(
        (node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name),
        None,
    ) if tree else None


def _holding(text: str, pattern: str, flags: int = 0) -> str | None:
    """The first line of ``text`` holding ``pattern``, stripped; None when none does."""
    return next((line.strip() for line in text.splitlines() if re.search(pattern, line, flags)), None)


def _yes(quote: str, why: str) -> dict[str, Any]:
    return {"answer": "yes", "quote": quote, "why": why}


def _no(why: str) -> dict[str, Any]:
    return {"answer": "no", "quote": None, "why": why}


def _tools_called(text: str) -> set[str]:
    """Every literal name used as ``tools["name"]`` in ``text``."""
    tree = _tree(text)
    return {
        node.slice.value
        for node in (ast.walk(tree) if tree else [])
        if isinstance(node, ast.Subscript)
        and isinstance(node.value, ast.Name)
        and node.value.id == "tools"
        and isinstance(node.slice, ast.Constant)
        and isinstance(node.slice.value, str)
    }


# -- goal ---------------------------------------------------------------------------------------

_ASKS = r"\?\s*$|\b(which|whether|how many|how much|how far|how well)\b|^\s*(what|does|do|is|are|can|will|did)\b"
_DIRECTION = r"\b(lowest|highest|lower|higher|least|most|fewer|more|less|best|worst|smallest|largest|closest|fastest|all|none|every)\b"


def _goal_asks(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["goal.py"]
    goal, node = _literal(text, "GOAL")
    if not isinstance(goal, str):
        return None
    if re.search(_ASKS, goal.strip(), re.IGNORECASE):
        return _yes(_line(text, node), "GOAL asks a question.")
    return _no("GOAL holds no question mark and asks neither which, whether, how many nor what.")


def _goal_direction(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["goal.py"]
    goal, node = _literal(text, "GOAL")
    if isinstance(goal, str) and re.search(_DIRECTION, goal, re.IGNORECASE):
        return _yes(_line(text, node), "GOAL holds a word that says which way counts as better.")
    return None


def _spaced(text: str) -> str:
    return " ".join(text.split()).lower()


def _goal_names_what_it_is_about(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["goal.py"]
    goal, node = _literal(text, "GOAL")
    if not isinstance(goal, str):
        return None
    if any(_spaced(str(words)) in _spaced(goal) for words in request.get("subject") or []):
        return _yes(_line(text, node), "GOAL holds the words that name the subject.")
    return None


def _goal_carries_conditions(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["goal.py"]
    goal, node = _literal(text, "GOAL")
    if not isinstance(goal, str):
        return None
    conditions = [condition for condition in request.get("conditions") or [] if isinstance(condition, Mapping)]
    if all(_spaced(str(condition.get("quoted_from_task", ""))) in _spaced(goal) for condition in conditions):
        return _yes(_line(text, node), "GOAL holds the words of every condition the request puts on what counts.")
    return None


# -- task ---------------------------------------------------------------------------------------


def _reaches_a_model(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["task.py"]
    if "ask_model" in _tools_called(text):
        return _yes(_holding(text, r"tools\[[\"']ask_model[\"']\]"), "task.py calls tools['ask_model'].")
    return _no('task.py never calls tools["ask_model"].')


def _reads_none_of_its_commands_output(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["task.py"]
    if "run_command" not in _tools_called(text):
        return _no("task.py runs no command, so there is no output to read.")
    for file in ("task.py", "messages/internal_summary.py"):
        held = files.get(file) or ""
        line = _holding(held, r"[\"']output[\"']|commands_of")
        if line is not None:
            return _no(f"{file} reads what its command printed: {line}")
    return _yes(
        _holding(text, r"tools\[[\"']run_command[\"']\]"),
        'task.py runs a command, and neither it nor internal_summary.py reads the "output" it returns.',
    )


def _says_nothing_done(files: Files, request: Mapping[str, Any]) -> Answer:
    line = _holding(files["task.py"], r"nothing_done")
    if line is not None:
        return _yes(line, 'task.py writes "nothing_done" in what go returns.')
    return _no('task.py never writes "nothing_done".')


# -- credit -------------------------------------------------------------------------------------


def _credit_reads_the_summary(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["credit.py"]
    function = _function(text, "credit")
    if function is None or not function.args.args:
        return None
    name = function.args.args[0].arg
    for node in ast.walk(function):
        reads = (isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id == name) or (
            isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == name and node.attr == "get"
        )
        if reads:
            return _yes(_line(text, node), f"credit() reads a value out of {name}.")
    used = any(isinstance(node, ast.Name) and node.id == name for node in ast.walk(function) if node is not function)
    return None if used else _no(f"credit() never uses {name}, the summary it is given.")


def _meaning_says_zero(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["credit.py"]
    meaning, node = _literal(text, "MEANING")
    if not isinstance(meaning, str):
        return None
    if re.search(r"\b(zero|0(\.0+)?|nothing)\b", meaning, re.IGNORECASE):
        return _yes(_line(text, node), "MEANING names what a credit of zero is.")
    return _no("MEANING names no zero.")


# -- yield_estimator ----------------------------------------------------------------------------


def _binds_a_ready_rule(files: Files, request: Mapping[str, Any]) -> Answer:
    bound = bound_rule(files["yield_estimator.py"])
    if bound is not None:
        return _yes(bound[2], f"yield_estimator.py binds {bound[0]}, a stop rule the library gives.")
    return _no("yield_estimator.py imports no rule from the library's stop_rules; its stop rule is its own.")


def _fit_reads_credits(files: Files, request: Mapping[str, Any]) -> Answer:
    bound = bound_rule(files["yield_estimator.py"])
    if bound is not None:
        return _yes(bound[2], f"yield_estimator.py binds the library's {bound[0]}, whose fit reads credit_before and credit_after.")
    line = _holding(files["yield_estimator.py"], r"credit_after|credit_before")
    if line is not None:
        return _yes(line, "yield_estimator.py reads the credits of the record.")
    return _no("yield_estimator.py never reads credit_before or credit_after.")


def _formula_and_settings(text: str) -> tuple[Any, Any, str | None, str]:
    """FORMULA, SETTINGS, the line to quote and whose they are: those of the rule the file binds from the library, or
    the file's own literals."""
    bound = bound_rule(text)
    if bound is not None:
        return bound[1].FORMULA, bound[1].SETTINGS, bound[2], f"the FORMULA of {bound[0]}, the rule it binds,"
    settings, _ = _literal(text, "SETTINGS")
    formula, node = _literal(text, "FORMULA")
    return formula, settings, None if node is None else _line(text, node), "FORMULA"


def _formula_names_settings(files: Files, request: Mapping[str, Any]) -> Answer:
    formula, settings, line, whose = _formula_and_settings(files["yield_estimator.py"])
    if not isinstance(settings, dict) or not isinstance(formula, str):
        return None
    unnamed = [name for name in settings if str(name) not in formula and str(name).replace("_", " ") not in formula]
    if not unnamed:
        return _yes(line, f"{whose[0].upper()}{whose[1:]} names every setting in SETTINGS.")
    return _no(f"{whose[0].upper()}{whose[1:]} does not name {', '.join(map(str, unnamed))}.")


def _hopes_before_gain(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["yield_estimator.py"]
    bound = bound_rule(text)
    if bound is not None:
        named = [str(name) for name in bound[1].SETTINGS if re.search(r"initial|prior", str(name))]
        why = (
            f"the rule it binds, {bound[0]}, holds {named[0]}, what one go is hoped to add before any gain is seen."
            if named
            else f"the rule it binds, {bound[0]}, is the library's completion estimator, whose own prior gives what one "
            "go is hoped to add before any gain is seen."
        )
        return _yes(bound[2], f"yield_estimator.py binds a library rule: {why}")
    settings, node = _literal(text, "SETTINGS")
    if isinstance(settings, dict) and any(re.search(r"initial|prior", str(name)) for name in settings):
        return _yes(_line(text, node), "SETTINGS holds what one go is hoped to add before any gain is seen.")
    return None


# -- messages -----------------------------------------------------------------------------------


def _keeps_settle_and_for(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["messages/read_from_parent.py"]
    if re.search(r"[\"']settle[\"']", text) and re.search(r"[\"']for[\"']", text):
        return _yes(_holding(text, r"[\"']settle[\"']"), 'read_from_parent.py reads "settle" and "for".')
    return _no('read_from_parent.py does not read both "settle" and "for" of the message.')


def _three_parts(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["messages/final_to_parent.py"]
    missing = [part for part in ("found", "not_settled", "needs") if not re.search(rf"[\"']{part}[\"']", text)]
    if not missing:
        return _yes(_holding(text, r"[\"']not_settled[\"']"), "final_to_parent.py builds found, not_settled and needs.")
    return _no(f"final_to_parent.py never names {', '.join(missing)}.")


def _offers_meanings(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["messages/final_to_parent.py"]
    offers, node = _literal(text, "OFFERS")
    if not isinstance(offers, dict):
        return None
    if offers and all(isinstance(meaning, str) and meaning.strip() for meaning in offers.values()):
        return _yes(_line(text, node), "OFFERS gives every piece a meaning.")
    return _no("OFFERS is empty or gives a piece no meaning.")


# The parts every message carries as its own, beside the pieces under "given".
_MESSAGE_PARTS = ("settle", "for", "asked", "given")


def _accepts_a_message_part(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["messages/read_from_parent.py"]
    accepts, accepts_at = _literal(text, "ACCEPTS")
    required, required_at = _literal(text, "REQUIRED")
    if not isinstance(accepts, dict) or not isinstance(required, (tuple, list)):
        return None
    for named, node, what in ((accepts, accepts_at, "ACCEPTS"), (required, required_at, "REQUIRED")):
        taken = [piece for piece in named if piece in _MESSAGE_PARTS]
        if taken:
            return _yes(
                _line(text, node),
                f"{what} names {', '.join(map(repr, taken))} as a piece under \"given\"; every message carries a part of "
                "that name of its own, beside \"given\", which is another thing.",
            )
    return _no(f"Neither ACCEPTS nor REQUIRED names one of {', '.join(_MESSAGE_PARTS)}.")


def _offers_every_need(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["messages/final_to_parent.py"]
    offers, node = _literal(text, "OFFERS")
    needs = [need for need in request.get("needs") or [] if isinstance(need, Mapping) and isinstance(need.get("name"), str)]
    if not isinstance(offers, dict) or not needs:
        return None
    missing = [need["name"] for need in needs if need["name"] not in offers]
    if missing:
        return _no(f"OFFERS does not offer {', '.join(missing)}, named by the request's needs.")
    return _yes(_line(text, node), "OFFERS offers a piece under the name of every need of the request.")


def _shows_what_the_parent_needs(files: Files, request: Mapping[str, Any]) -> Answer:
    line = _holding(files["task.py"], r"from_parent|[\"']settle[\"']")
    return _yes(line, "task.py reads what the parent needs settled into its words.") if line else None


# -- always_holds -------------------------------------------------------------------------------


def _waits(files: Files, request: Mapping[str, Any]) -> Answer:
    for file, text in files.items():
        line = _holding(text or "", r"(?<![\w.])input\(|\bsleep\(")
        if line is not None:
            return {**_yes(line, f"{file} waits: it asks for input or sleeps."), "file": file}
    return _no("No file of the folder asks for input or sleeps.")


def _says_not_to_take_the_step(files: Files, request: Mapping[str, Any]) -> Answer:
    line = _holding(files["task.py"], r"cannot be undone|can't be undone|uses up|irreversib", re.IGNORECASE)
    if line is not None:
        return _yes(line, "task.py's words say not to take a step that cannot be undone.")
    return _no('task.py\'s words never say "cannot be undone" or "uses up".')


# Where an Episode's tools are imported from: its own support, a copy of the library's functions inside its folder
# (from .support.<module> import <name>); an example Episode of the library imports the library's own.
_OWN_SUPPORT = "support"
_SHARED_LIBRARY = "function_library"


def _from_own_support(each: ast.ImportFrom) -> bool:
    module = each.module or ""
    if each.level >= 1:
        return module == _OWN_SUPPORT or module.startswith(f"{_OWN_SUPPORT}.")
    return module.startswith(f"{_SHARED_LIBRARY}.")


def _binds_the_library(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["episode.py"]
    tools, node = _literal_dict_names(text)
    if tools is None:
        return None
    tree = _tree(text)
    imported = {
        alias.asname or alias.name
        for each in tree.body
        if isinstance(each, ast.ImportFrom) and _from_own_support(each)
        for alias in each.names
    }
    outside = [name for name in tools if name not in imported]
    if not outside:
        return _yes(_line(text, node), "every function TOOLS binds is imported from the Episode's own support.")
    return _no(f"TOOLS binds {', '.join(outside)}, not imported from the Episode's own support (from .support.<module> import <name>).")


def _literal_dict_names(text: str) -> tuple[list[str] | None, ast.AST | None]:
    """The names TOOLS binds, when it is a dict whose every value is a bare name."""
    node = _assigned(text, "TOOLS")
    if node is None or not isinstance(node.value, ast.Dict):
        return None, node
    values = node.value.values
    if not all(isinstance(value, ast.Name) for value in values):
        return None, node
    return [value.id for value in values], node


def _defines_its_own(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["episode.py"]
    tree = _tree(text)
    own = next(
        (node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda))),
        None,
    )
    lambdas = next((node for node in ast.walk(tree) if isinstance(node, ast.Lambda)), None)
    found = own or lambdas
    if found is not None:
        return _yes(_line(text, found), "episode.py defines a function of its own.")
    return _no("episode.py defines no function or class of its own.")


# -- fit ----------------------------------------------------------------------------------------


def _builds_a_row(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["messages/final_to_parent.py"]
    if re.search(r"[\"']measure[\"']", text) and re.search(r"[\"']go[\"']|\*\*", text):
        return _yes(_holding(text, r"[\"']measure[\"']"), 'final_to_parent.py builds an object with "measure".')
    return _no('final_to_parent.py never builds an object with "measure".')


def _uses_every_mark(files: Files, request: Mapping[str, Any]) -> Answer:
    text = files["task.py"]
    marks = [str(item.get("mark") or "") for item in request.get("situation") or [] if isinstance(item, Mapping)]
    if marks and all(mark and mark in text for mark in marks):
        return _yes(_holding(text, re.escape(marks[0])), "task.py holds the mark of every item it is built around.")
    return None


# The statistical tests of the library a folder may bind, by the names they are bound under in the library.
_TESTS = tuple(TESTS)


def _calls_a_test(files: Files, request: Mapping[str, Any]) -> Answer:
    """Whether task.py hands measurements to a statistical test: a library test it binds, or a grader of its own."""
    text = files["task.py"]
    called = sorted(_tools_called(text) & set(_TESTS))
    if called:
        return _yes(_holding(text, rf"tools\[[\"']{called[0]}[\"']\]"), f"task.py calls the library's {called[0]}.")
    for grader in own_graders(files):
        stem = grader[: -len(".py")]
        line = _holding(text, rf"\b{re.escape(stem)}\b")
        if line is not None:
            return _yes(line, f"task.py uses {grader}, the folder's own grader.")
    return None


def _reports_the_sheet(files: Files, request: Mapping[str, Any]) -> Answer:
    if _calls_a_test(files, request) is None:
        return _yes(None, "task.py calls no statistical test and no grader of its own, so there is no sheet to report.")
    text = files["messages/final_to_parent.py"]
    line = _holding(text, r"[\"']sheet[\"']")
    if line is not None:
        return _yes(line, 'final_to_parent.py puts a "sheet" in what it reports.')
    return _no('task.py grades its measurements, but final_to_parent.py never reports a "sheet".')


def own_graders(files: Files) -> list[str]:
    """The folder's own graders: Python files at its top that are no part of an Episode folder and define grade()."""
    return sorted(
        file
        for file, text in files.items()
        if "/" not in file and file.endswith(".py") and file not in PART_FILES and _function(text or "", "grade") is not None
    )


def _question(ask: str, kind: str, file: str, code: Callable[[Files, Mapping[str, Any]], Answer] | None = None, when: str | None = None) -> dict[str, Any]:
    return {"ask": ask, "kind": kind, "file": file, "code": code, "when": when}


QUESTIONS: dict[str, list[dict[str, Any]]] = {
    "goal": [
        _question(
            "Does GOAL ask a question: does it end in a question mark, or ask which, whether, how many or what?",
            PRINCIPLE, "goal.py", _goal_asks,
        ),
        _question(
            "Does GOAL name what will show the question settled: a measurement, a count, the output of a command or "
            "a test?",
            PRINCIPLE, "goal.py",
        ),
        _question(
            "Does GOAL say which way counts as better, with a word such as lowest, highest, more, fewer, best or all?",
            PRINCIPLE, "goal.py", _goal_direction,
        ),
        _question(
            "Does GOAL name an activity (improve, explore, work on, try) with nothing that says when it is done?",
            VIOLATION, "goal.py",
        ),
        _question(
            "Does RESULT name what comes back: a number for each, a list, a winner or a prepared step?",
            PRINCIPLE, "goal.py",
        ),
        _question(
            "Does GOAL say which particular thing each result is about (the study, dataset, file, model or experiment "
            "the request's subject names), not only the kind of thing?",
            PRINCIPLE, "goal.py", _goal_names_what_it_is_about, when="subject",
        ),
        _question(
            "Does GOAL carry each condition the request puts on what counts?",
            PRINCIPLE, "goal.py", _goal_carries_conditions, when="conditions",
        ),
    ],
    "task": [
        _question('Does task.py call tools["ask_model"]?', PRINCIPLE, "task.py", _reaches_a_model),
        _question(
            "Does go() run a command and then read none of what it printed (the \"output\" run_command returns)?",
            VIOLATION, "task.py", _reads_none_of_its_commands_output,
        ),
        _question(
            "Is the text go() hands its model built from the summary, so that it holds what earlier goes found?",
            PRINCIPLE, "task.py",
        ),
        _question(
            "Does go() run the same fixed steps on every go whatever earlier goes found: a finished program held as "
            "text and run as it stands, or a fixed list of commands?",
            VIOLATION, "task.py",
        ),
        _question(
            "Does what go() returns keep the measured numbers its credit reads, read by code from what a command "
            "printed?",
            PRINCIPLE, "task.py",
        ),
        _question('Does task.py write "nothing_done" in what go() returns, for a go that did nothing?', PRINCIPLE, "task.py", _says_nothing_done),
        _question(
            "When the task works through several things of one kind (files, cases, candidates, search results), "
            "does its summary keep which are done by where each is (a path, an index, a position), and is its model "
            "shown what is left rather than what was read? (Answer yes when the task works through no such things.)",
            PRINCIPLE, "messages/internal_summary.py",
        ),
        _question(
            "Do the words task.py gives its model say what in a source would show that it is about the particular "
            "thing the request's subject names, and not a similar one?",
            PRINCIPLE, "task.py", when="subject",
        ),
    ],
    "credit": [
        _question("Does credit() read a value out of the summary it is given?", PRINCIPLE, "credit.py", _credit_reads_the_summary),
        _question(
            "Does credit() pay the same once a measurement exists, whatever its value: does it count measurements, "
            "take len() of them, or test only that one is there?",
            VIOLATION, "credit.py",
        ),
        _question(
            "Does credit() give more when a measured result is better (a lower error, a higher score), by reading "
            "that result's value?",
            PRINCIPLE, "credit.py",
        ),
        _question(
            "Does credit() pay for something that shows only that a step was taken (a file written, a command run, "
            "a model asked), whatever came of it?",
            VIOLATION, "credit.py",
        ),
        _question(
            "Does credit() pay for something settled when the answer is no, such as an approach found to fail?",
            PRINCIPLE, "credit.py",
        ),
        _question(
            "Does credit() read words a model wrote (an account, a why) rather than numbers?", VIOLATION, "credit.py"
        ),
        _question("Does MEANING say what a credit of zero means?", PRINCIPLE, "credit.py", _meaning_says_zero),
        _question(
            "Does credit() pay for a result reported without its conditions shown as much as for one whose every "
            "condition a quote shows?",
            VIOLATION, "credit.py", when="conditions",
        ),
    ],
    "yield_estimator": [
        _question(
            "Is the stop rule one the library gives (bound from the Episode's own copy of the library's stop_rules, "
            "support/stop_rules.py), not one written in the folder?",
            PRINCIPLE, "yield_estimator.py", _binds_a_ready_rule,
        ),
        _question(
            "Does fit() read the credits of the record (credit_before or credit_after)?",
            PRINCIPLE, "yield_estimator.py", _fit_reads_credits,
        ),
        _question(
            "Does the stop rule end the Episode after a number of goes, or after a number of goes without gain "
            "whatever the gains before were, comparing a count of goes with a setting?",
            VIOLATION, "yield_estimator.py",
        ),
        _question(
            "Does fit() lower what it expects by a fixed step each go (halving it, say), whatever was gained?",
            VIOLATION, "yield_estimator.py",
        ),
        _question("Does FORMULA name every setting in SETTINGS?", PRINCIPLE, "yield_estimator.py", _formula_names_settings),
        _question(
            "Does a setting give what one go is hoped to add before any gain is seen (an initial expectation or a "
            "prior gain)?",
            PRINCIPLE, "yield_estimator.py", _hopes_before_gain,
        ),
        _question(
            "Does each go without gain lower what the rule hopes of the next, so that an Episode that never earns "
            "is ended?",
            PRINCIPLE, "yield_estimator.py",
        ),
        _question(
            "Does fit() take a go that did nothing (nothing_done, an answer that could not be used) as a go that "
            "gained nothing?",
            VIOLATION, "yield_estimator.py",
        ),
        _question(
            "Does should_stop() read the size of what fit() hopes the next go adds, rather than only how many goes "
            "there were?",
            PRINCIPLE, "yield_estimator.py",
        ),
    ],
    "messages": [
        _question(
            'Does read_from_parent() keep the message\'s "settle" and "for"?',
            PRINCIPLE, "messages/read_from_parent.py", _keeps_settle_and_for,
        ),
        _question(
            'Does final_to_parent() build all three parts, "found", "not_settled" and "needs"?',
            PRINCIPLE, "messages/final_to_parent.py", _three_parts,
        ),
        _question("Does OFFERS give every piece a meaning?", PRINCIPLE, "messages/final_to_parent.py", _offers_meanings),
        _question(
            "Does the text task.py gives its model hold what the parent needs settled and what it will do with the "
            "result?",
            PRINCIPLE, "task.py", _shows_what_the_parent_needs,
        ),
        _question(
            "Does internal_summary() keep every outcome whole, rather than only what the next choice needs?",
            VIOLATION, "messages/internal_summary.py",
        ),
        _question(
            'Does read_from_parent\'s ACCEPTS or REQUIRED name, as a piece under "given", one of the parts every '
            'message carries as its own (settle, for, asked, given)?',
            VIOLATION, "messages/read_from_parent.py", _accepts_a_message_part,
        ),
        _question(
            "Does final_to_parent() report a number that no command printed: one written in its own code, or one a "
            "model wrote?",
            VIOLATION, "messages/final_to_parent.py",
        ),
        _question(
            "Does each piece final_to_parent() puts in not_settled say why, and each need say what and why?",
            PRINCIPLE, "messages/final_to_parent.py",
        ),
    ],
    "always_holds": [
        _question(
            "Does any file ask its parent something or wait for an answer (input(), a loop that sleeps until a file "
            "appears)?",
            VIOLATION, "task.py", _waits,
        ),
        _question(
            "Does the folder take a step that uses up something finite or cannot be undone: submit to a scorer that "
            "counts submissions, spend a use of a limit the request names, or delete or overwrite something the "
            "Episode did not make? (Writing or overwriting a file of its own in the working folder, which can be "
            "written again, is no such step.)",
            VIOLATION, "task.py",
        ),
        _question(
            "Do the words task.py gives its model say not to take such a step (they say \"cannot be "
            'undone" or "uses up")?',
            PRINCIPLE, "task.py", _says_not_to_take_the_step,
        ),
        _question(
            "Does episode.py bind in TOOLS only functions imported from the Episode's own support, its copies of the "
            "library's functions (from .support.<module> import <name>)?",
            PRINCIPLE, "episode.py", _binds_the_library,
        ),
        _question("Does episode.py define a function or class of its own?", VIOLATION, "episode.py", _defines_its_own),
        _question(
            "Does the folder set a limit on goes, time or cost, or keep a counter that ends or steers it?",
            VIOLATION, "task.py",
        ),
    ],
    "fit": [
        _question(
            "Is GOAL the question in the request's settle, not a different or narrower one?", PRINCIPLE, "goal.py"
        ),
        _question(
            "Does OFFERS offer a piece under the name of every need of the request?",
            PRINCIPLE, "messages/final_to_parent.py", _offers_every_need, when="needs",
        ),
        _question(
            "Does final_to_parent() put each need's piece in found under the need's name (for a need of a measure, a row "
            "for that measure), or say under not_settled why not?",
            PRINCIPLE, "messages/final_to_parent.py", when="needs",
        ),
        _question(
            "Does the folder take what the request's known says is already known, and show it to its goes?",
            PRINCIPLE, "messages/read_from_parent.py",
        ),
        _question(
            'Does final_to_parent() build a row {"measure", "value", "go"} for one of the request\'s measures?',
            PRINCIPLE, "messages/final_to_parent.py", _builds_a_row, when="measures",
        ),
        _question(
            "Does task.py use each thing the request's situation says the Episode is built around, as its lines show?",
            PRINCIPLE, "task.py", _uses_every_mark, when="situation",
        ),
        _question(
            "When the task measures a result more than one way (scores over hold-out splits, a count out of a number "
            "tried), does it hand those measurements to a statistical test, the library's or a grader of its own?",
            PRINCIPLE, "task.py", _calls_a_test, when="measures",
        ),
        _question(
            'When the task grades its measurements, does final_to_parent() put the sheet the grader returned in a row '
            '{"measure", "sheet", "go"}?',
            PRINCIPLE, "messages/final_to_parent.py", _reports_the_sheet, when="measures",
        ),
        _question(
            "Does the sentence in the sheet the folder's own grader returns say how its certainty was reached?",
            PRINCIPLE, OWN_GRADER, when="own_grader",
        ),
        _question(
            "Does the folder's own grader return the same certainty whatever measurements it is given?",
            VIOLATION, OWN_GRADER, when="own_grader",
        ),
    ],
}
