import shlex


async def go(summary, tools, children):
    if summary["lines"] is not None:
        return {"nothing_done": True}
    taken = summary["taken"]
    if taken is None or "containing" not in taken["found"]:
        request = {"word": summary["word"], "files": summary["files"]}
        return {"commission": [{"child": "files_with_word", "request": request}]}
    containing = taken["found"]["containing"]
    if not containing:
        return {"lines": 0}
    counted = await tools["run_command"]("cat -- " + " ".join(map(shlex.quote, containing)) + " | wc -l")
    if counted["exit_code"] != 0 or not counted["output"].split():
        return {"remark": f"the lines could not be counted: {counted['output'].strip() or 'wc printed nothing'}"}
    return {"lines": int(counted["output"].split()[0])}
