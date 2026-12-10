import json
import shlex

from gpal.episodic_workflow.episode_support.model_asking import Rejection, form_and_check
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE

INSTRUCTIONS = (
    "You are finding the lines, in the logs of one folder, that say why the nightly import jobs fail. Only failures "
    "since the March release count: a line about another job, or from before that release, is not what is asked. "
    "Each go you give one pattern "
    'for grep to search those logs for, as "pattern" (words a failure would print, such as Traceback, Error, '
    'Killed or timed out), and code runs that search. You also say, as "lines_shown", how the lines shown to you '
    "came out: found when one of them says why such a job failed and counts, with that line copied as it "
    'stands as "line"; nothing_there when none of them does; not_looked when no lines are shown. What was tried '
    "is listed with how it came out; give a pattern that is not in that list. An answer is one JSON object, such as "
    '{"pattern": "Traceback", "lines_shown": "not_looked"} when no lines are shown, or {"pattern": "Killed", '
    '"lines_shown": "found", "line": "jobs/run2.log:15:ImportError: no module named feeds"} when that line is one of '
    "those shown and says why."
)


def _line_with_found(answer):
    """The rule no kind says: with found, the line."""
    if answer["lines_shown"] == FOUND and "line" not in answer:
        raise Rejection("missing_part", "line", 'with found, give the line as "line"')
    return answer


# One description of an answer makes the form the model is sent and the check of what it gives, so they agree. The
# kind of "lines_shown" is the list of words it is one of, for how the lines shown to the model came out by its
# reading: the form sends the model those words as the literal values it picks from, and the check takes no other.
FORM, admit = form_and_check({"requires": {"pattern": "text", "lines_shown": [FOUND, NOTHING_THERE, NOT_LOOKED]}, "may": {"line": "text"}}, then=_line_with_found)


def _written(value):
    """A piece the parent passed, as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def shown(summary):
    """Where the search stands, for the model: what is asked and what for, what was tried, the lines to read."""
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}"]
    counts = summary["counts_only_if"]
    said += [f"It counts only if it is about: {subject}" for subject in counts["subject"]]
    said += [f"It counts only on this condition: {condition.get('quoted_from_task')}" for condition in counts["conditions"]]
    said += [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    said.append("Tried so far, each search with how it came out:" if summary["tried"] else "Nothing was tried yet.")
    said += [f"- {entry['what']}: {entry['outcome']}" for entry in summary["tried"]]
    if summary["to_read"]:
        said += [f"The lines of {summary['to_read']['what']} still to read:", *summary["to_read"]["lines"]]
    if summary["rejected"]:
        said.append(f"Your last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}")
    return "\n".join(said)


async def _asked(summary, tools):
    """The model's one answer of this go; or None, with what it gave and why that could not be used."""
    try:
        return await tools["ask_model"]("chooses the next search", INSTRUCTIONS, shown(summary), admit, FORM), None
    except Rejection as rejection:
        return None, {"gave": rejection.rejected, "why": rejection.detail}


def _read(unread, answer):
    """How the lines shown came out, by the model's reading of them: the entry for their search and the lines still
    unread; or what it gave and why that cannot be used."""
    lines, said = (unread["lines"] if unread else []), answer["lines_shown"]
    if said == FOUND and answer["line"].strip() in lines:
        line = answer["line"].strip()
        return {"what": unread["what"], "outcome": FOUND, "holds": line}, [other for other in lines if other != line], None
    if said == NOTHING_THERE or (said == NOT_LOOKED and not lines):
        return ({"what": unread["what"], "outcome": NOTHING_THERE} if lines else None), [], None
    return None, lines, {"gave": answer, "why": '"line" is one of the lines shown, copied as it stands; with lines shown, "lines_shown" is found or nothing_there'}


async def _searched(summary, tools, pattern):
    """One search of the folder's logs, and how it came out as far as code can tell from what grep returned."""
    command = f"grep -rnI -e {shlex.quote(pattern)} -- {shlex.quote(summary['folder'])}"
    ran = await tools["run_command"](command)
    lines = [line.strip() for line in ran["output"].splitlines() if line.strip()]
    if ran["exit_code"] == 0 and lines:
        # Lines came back and nobody has read them: whether one says why is for the next go's model.
        return {"what": command, "outcome": NOT_LOOKED, "lines": lines}
    if ran["exit_code"] == 1 and not lines:
        return {"what": command, "outcome": NOTHING_THERE}
    return {"what": command, "outcome": COULD_NOT_LOOK, "holds": "\n".join(lines) or f"exit code {ran['exit_code']}"}


async def go(summary, tools, children):
    started = await tools["now"]()
    answer, rejected = await _asked(summary, tools)
    judged, left = None, []
    if answer is not None:
        judged, left, rejected = _read(summary["to_read"], answer)
    if rejected is not None:
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "rejected": rejected}
    # Lines of the last search still unread are read before another search is made.
    searched = None if left else await _searched(summary, tools, answer["pattern"])
    return {"started": started, "ended": await tools["now"](), "judged": judged, "left_to_read": left, "searched": searched, "nothing_done": False}
