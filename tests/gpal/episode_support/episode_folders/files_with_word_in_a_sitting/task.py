PROMPT = (
    "Find out whether the file {file}, in the working folder, holds the word {word!r}: look with the terminal. "
    "End your account with a last line that is only yes or no."
)


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    file = summary["left"][0]
    sat = await tools["sitting"](PROMPT.format(file=file, word=summary["word"]), ["terminal"])
    if sat["failure"] is not None:
        return {"file": file, "remark": f"the sitting did not finish: {sat['failure']}"}
    lines = sat["account"].strip().splitlines()
    last = lines[-1].strip().lower() if lines else ""
    if last not in ("yes", "no"):
        return {"file": file, "remark": f"the account did not end with yes or no; it ran {len(sat['commands'])} commands"}
    return {"file": file, "contains": last == "yes", "remark": f"the sitting said {last}"}
