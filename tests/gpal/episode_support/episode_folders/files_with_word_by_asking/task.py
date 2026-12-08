from gpal.episodic_workflow.episode_support.model_asking import Rejection

PROMPT = (
    "Does the file {file}, in the working folder, hold the word {word!r}? Give one command that looks, and whose "
    "last line printed is only yes or no."
)
INSTRUCTIONS = 'Answer in JSON, such as {"command": "grep -q -w -- cat notes.txt && echo yes || echo no"}.'
FORM = {
    "type": "object",
    "properties": {"command": {"type": "string"}},
    "required": ["command"],
}


def admit(value):
    if not isinstance(value, dict) or not isinstance(value.get("command"), str) or not value["command"].strip():
        raise Rejection("missing_part", "command", '"command" is one command, as text')
    return value


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    file = summary["left"][0]
    try:
        chosen = await tools["ask_model"]("files_with_word", INSTRUCTIONS, PROMPT.format(file=file, word=summary["word"]), admit, FORM)
    except Rejection as refused:
        return {"nothing_done": True, "remark": f"the answer was refused: {refused.detail}"}
    ran = await tools["run_command"](chosen["command"])
    lines = ran["output"].strip().splitlines()
    last = lines[-1].strip().lower() if lines else ""
    if last not in ("yes", "no"):
        return {"file": file, "remark": f"the last line the command printed was not yes or no: {last!r}"}
    return {"file": file, "contains": last == "yes", "remark": f"the command said {last}"}
