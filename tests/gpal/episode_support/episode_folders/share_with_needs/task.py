import re

from gpal.episodic_workflow.episode_support.model_asking import Rejection

INSTRUCTIONS = (
    "Give one command that counts which text files in the working folder hold the word, and prints a line "
    "'files holding the word: N of M', then 'share: S', and a line 'lines in FILE: L' for each file, its lines "
    "counted as wc -l counts them. Take no step that uses up something finite or cannot be undone. An answer is one "
    'JSON object, such as {"command": "grep -c -w -- word *.txt"}.'
)
WORDS = "WHAT YOUR PARENT NEEDS SETTLED\n{settle}\n\nWHAT IT WILL DO WITH THE RESULT\n{used}\n\nThe word: {word!r}."
FORM = {
    "type": "object",
    "properties": {"command": {"type": "string"}},
    "required": ["command"],
}
COUNT = re.compile(r"files holding the word: (\d+) of (\d+)")
SHARE = re.compile(r"share: ([0-9.]+)")
LINES = re.compile(r"lines in (\S+): (\d+)")


def admit(value):
    if not isinstance(value, dict) or not isinstance(value.get("command"), str) or not value["command"].strip():
        raise Rejection("missing_part", "command", '"command" is one command, as text')
    return value


async def go(summary, tools, children):
    if summary["share"] is not None:
        return {"nothing_done": True}
    parent = summary["from_parent"]
    text = WORDS.format(settle=parent["settle"], used=parent["for"], word=summary["word"])
    try:
        chosen = await tools["ask_model"]("writes the counting command", INSTRUCTIONS, text, admit, FORM)
    except Rejection as rejection:
        return {"nothing_done": True, "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    ran = await tools["run_command"](chosen["command"])
    if ran["exit_code"] != 0:
        # A command that could not be done is kept with what it printed, so the report carries it.
        return {"command": chosen["command"], "failed": ran["output"].strip() or f"exit code {ran['exit_code']}", "nothing_done": True}
    # The whole output is kept in a file; the outcome keeps where it is and what was read from it.
    kept = f"share_with_needs_go_{summary['go']}.txt"
    await tools["write_file"](kept, ran["output"])
    outcome = {"command": chosen["command"], "output_in": kept}
    counted, share = COUNT.search(ran["output"]), SHARE.search(ran["output"])
    if counted is not None:
        held, looked = int(counted.group(1)), int(counted.group(2))
        outcome["sheet"] = await tools["count_out_of"](held, looked)
        outcome["counted"] = f"{held} of the {looked} files hold the word {summary['word']}"
    if share is not None:
        outcome["share"] = float(share.group(1))
    if counted is not None:
        # What shows the share: the command and the lines it printed holding the count and the share.
        outcome["shown_by"] = {"command": ran["command"], "line": [match.group(0) for match in (counted, share) if match is not None]}
    lines = {file: int(count) for file, count in LINES.findall(ran["output"])}
    if lines:
        outcome["lines_per_file"] = lines
    if "sheet" not in outcome:
        return {**outcome, "nothing_done": True, "remark": "no command printed the count"}
    return outcome
