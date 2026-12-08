import re
import shlex

# What the command that counts the files holding the word prints: both numbers worked out by the shell.
SHARE = re.compile(r"files holding the word: (\d+) of (\d+)")


async def _share(summary, tools):
    """The files holding the word out of the files given, as a command printed them, through count_out_of."""
    files = " ".join(map(shlex.quote, summary["files"]))
    counted = await tools["run_command"](
        f'echo "files holding the word: $(grep -l -- {shlex.quote(summary["word"])} {files} | wc -l) of '
        f'$(printf \'%s\\n\' {files} | wc -l)"'
    )
    found = SHARE.search(counted["output"])
    if counted["exit_code"] != 0 or found is None:
        return None
    return await tools["count_out_of"](int(found.group(1)), int(found.group(2)))


async def go(summary, tools, children):
    if summary["lines"] is not None:
        return {"nothing_done": True}
    taken = summary["taken"]
    if taken is None or "containing" not in taken["found"]:
        request = {"word": summary["word"], "files": summary["files"]}
        return {"commission": [{"child": "files_with_word", "request": request}]}
    shared = {}
    if summary["measure"] is not None:
        sheet = await _share(summary, tools)
        shared = {"share": sheet} if sheet is not None else {"remark": "the files holding the word could not be counted"}
    containing = taken["found"]["containing"]
    if not containing:
        return {"lines": 0, **shared}
    counted = await tools["run_command"]("cat -- " + " ".join(map(shlex.quote, containing)) + " | wc -l")
    if counted["exit_code"] != 0 or not counted["output"].split():
        return {"remark": f"the lines could not be counted: {counted['output'].strip() or 'wc printed nothing'}", **shared}
    return {"lines": int(counted["output"].split()[0]), **shared}
