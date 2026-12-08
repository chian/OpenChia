"""Each go asks the model for one command that changes a setting and measures it, runs it and reads what it printed."""

import re

from gpal.episodic_workflow.episode_support.model_asking import Rejection

ERROR = re.compile(r"error (\d+\.\d+)")
FORM = {
    "type": "object",
    "properties": {"command": {"type": "string"}},
    "required": ["command"],
}
INSTRUCTIONS = (
    "Give one command that changes one setting and runs python3 measure.py, which prints \"error\" and the held-out "
    "error. You take no step that uses up something finite or cannot be undone. An answer is one JSON object, such "
    'as {"command": "sed -i s/^rate=.*/rate=0.05/ settings.txt && python3 measure.py"}.'
)
WORDS = """\
WHAT YOUR PARENT NEEDS SETTLED
{settle}

WHAT IT WILL DO WITH THE RESULT
{for_}

The settings are in {folder}. The lowest error so far is {best}."""


def admit(value):
    if not isinstance(value, dict) or not isinstance(value.get("command"), str) or not value["command"].strip():
        raise Rejection("missing_part", "command", '"command" is one command, as text')
    return value


async def go(summary, tools, children):
    parent = summary["from_parent"]
    best = "not measured yet" if summary["best"] is None else f"{summary['best']['value']} (go {summary['best']['go']})"
    text = WORDS.format(settle=parent["settle"], for_=parent["for"], folder=summary["folder"], best=best)
    try:
        chosen = await tools["ask_model"]("chooses the next setting", INSTRUCTIONS, text, admit, FORM)
    except Rejection as rejection:
        return {"nothing_done": True, "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    ran = await tools["run_command"](chosen["command"])
    errors = [float(found) for found in ERROR.findall(ran["output"])]
    return {"command": chosen["command"], "errors": errors, "nothing_done": not errors}
