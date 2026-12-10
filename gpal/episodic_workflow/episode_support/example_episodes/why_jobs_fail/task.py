import json

from gpal.episodic_workflow.episode_support.model_asking import Rejection, form_and_check

from .credit import credit_after

INSTRUCTIONS = (
    "You are finding the cause of the failures of the nightly import jobs: the log lines that say why they fail, "
    "from their logs, which are in several folders. Only failures since the March release count. Each go you "
    "choose one folder, and a child Episode "
    "searches the logs of that folder and comes back with the lines that say why, or "
    "with one word: nothing_there (it searched and no line says why), not_looked (its run ended before it had "
    "read what it found) or could_not_look (the folder could not be searched, with what the failure said). What "
    "was done is listed, each run with how it came out and the credit it added. Choose where a run can still add "
    "something: a folder not looked in yet before one that came out nothing_there, and not one that could not be "
    "looked in unless something has changed."
)


def _written(value):
    """A piece the parent passed, as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def shown(summary):
    """Where the search stands, for the model: what is asked and what for, and one line for each run so far."""
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}"]
    said += [f"It counts only if it is about: {subject}" for subject in summary["counts_only_if"]["subject"]]
    said += [f"It counts only on this condition: {condition.get('quoted_from_task')}" for condition in summary["counts_only_if"]["conditions"]]
    said += [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    said.append("What was done, each run of the child as it was sent:" if summary["history"] else "No folder was looked in yet.")
    for number, line in enumerate(summary["history"], start=1):
        added = credit_after(summary["folders"], summary["history"][:number]) - credit_after(summary["folders"], summary["history"][: number - 1])
        said.append(f"- the logs of {line['what']}: {line['outcome']}" + (f" ({line['holds']})" if line.get("holds") else "") + f", credit +{added:g}")
    # The choices are this run's own folders, so the answers are written out here, one for each, as the check takes them.
    said.append("Your answer is one of: " + ", ".join(json.dumps({"folder": folder}) for folder in summary["folders"]))
    if summary["rejected"]:
        said.append(f"Your last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}")
    return "\n".join(said)


async def go(summary, tools, children):
    started = await tools["now"]()
    # The folders are the literal values the answer picks from, so the form is made for this run's own folders.
    form, admit = form_and_check({"choice": "folder", "choices": {folder: {} for folder in summary["folders"]}})
    try:
        answer = await tools["ask_model"]("chooses the folder to look in next", INSTRUCTIONS, shown(summary), admit, form)
    except Rejection as rejection:
        rejected = {"gave": rejection.rejected, "why": rejection.detail}
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "rejected": rejected}
    request = {"folder": answer["folder"], **{piece: held for piece, held in summary["counts_only_if"].items() if held}}
    return {"started": started, "ended": await tools["now"](), "commission": [{"child": "failure_in_logs", "request": request}]}
