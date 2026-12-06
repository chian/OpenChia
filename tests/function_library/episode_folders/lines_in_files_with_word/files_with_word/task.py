import shlex


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    file = summary["left"][0]
    ran = await tools["run_command"](f"grep -c -- {shlex.quote(summary['word'])} {shlex.quote(file)}")
    if ran["exit_code"] not in (0, 1):
        return {"file": file, "remark": f"grep could not read it: {ran['output'].strip()}"}
    return {"file": file, "contains": ran["exit_code"] == 0, "remark": f"grep counted {ran['output'].strip()}"}
