"""Commands and file steps carried out in the sandbox a benchmark's own harness holds for the run.

Some benchmarks give each problem a container and mean every step an agent takes to be carried out in it. The
container belongs to the harness: the harness starts it, the harness's scorer reads it afterwards, and the files
with the answers stay with the harness, outside it. GPAL then runs beside the harness, and what its model chooses
(a command, a file to read, write, change or search) is handed to the harness over one unix socket and carried out
in that container. Nothing a model chooses is carried out on the machine GPAL itself runs on.

The run's environment selects this, so the one launch command runs unchanged: HARNESS_SANDBOX_SOCKET names the
socket, and HARNESS_SANDBOX_ENVIRONMENT, when set, holds as JSON the variables every command is given there. The
launch command's terminal setting gives the rest: "cwd", its --work, is the working folder in the sandbox, and
"timeout", its --command-seconds, the seconds a command may take. aurora_solver.py sets both variables in the
container the launch command runs in; apply_overlay.py puts this file beside the command and file tools and makes them
ask chosen() before carrying out a step.
The socket takes one JSON line a connection, ``{"exec": COMMAND, "cwd", "timeout", "input", "environment"}``, and
answers one, ``{"exit_code", "output"}``. A file step is the same request: a small program, written out below, is
run in the sandbox by its own ``python3`` and prints what it did as JSON, in the form the wrapped file tools answer
in, so ``file_tools`` reads either the same way.
"""

from __future__ import annotations

import json
import os
import socket

BACKEND = "harness_sandbox"
SOCKET, ENVIRONMENT = "HARNESS_SANDBOX_SOCKET", "HARNESS_SANDBOX_ENVIRONMENT"
# The most characters of a command's output that are kept; the middle of a longer output is left out.
OUTPUT_KEPT = 100_000

# Run inside the sandbox by its python3: reads {"op", ...} on standard input, prints one JSON object.
_FILE_STEP = r'''
import difflib, fnmatch, json, os, re, sys
a = json.load(sys.stdin)
op, path = a["op"], a.get("path") or "."
full = os.path.abspath(path)
def out(**k):
    print(json.dumps(k)); sys.exit(0)
def text_of(p):
    with open(p, encoding="utf-8") as f:
        return f.read()
if op == "read":
    if not os.path.isfile(full):
        out(not_found=True, error="File not found: " + full)
    try:
        lines = text_of(full).splitlines()
    except (OSError, UnicodeDecodeError) as e:
        out(error=type(e).__name__ + ": " + str(e))
    first, most = max(int(a.get("offset") or 1), 1), max(int(a.get("limit") or 400), 1)
    part = lines[first - 1:first - 1 + most]
    out(content="\n".join("%d|%s" % (first + i, line) for i, line in enumerate(part)), total_lines=len(lines),
        truncated=first - 1 + most < len(lines), resolved_path=full)
if op == "write":
    if os.path.isdir(full):
        out(error=path + " is a folder, not a file: nothing was written", resolved_path=full)
    try:
        os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
        data = a.get("content", "").encode("utf-8")
        with open(full, "wb") as f:
            f.write(data)
    except OSError as e:
        out(error=type(e).__name__ + ": " + str(e), resolved_path=full)
    out(bytes_written=len(data), resolved_path=full)
if op == "patch":
    if not os.path.isfile(full):
        out(success=False, error="File not found: " + full)
    try:
        before = text_of(full)
    except (OSError, UnicodeDecodeError) as e:
        out(success=False, error=type(e).__name__ + ": " + str(e))
    old, new = a.get("old_string", ""), a.get("new_string", "")
    count = before.count(old) if old else 0
    if count != 1:
        out(success=False, error=("old_string was not found in " + path) if count == 0 else
            ("old_string stands %d times in %s; it must stand exactly once" % (count, path)))
    after = before.replace(old, new, 1)
    try:
        with open(full, "w", encoding="utf-8") as f:
            f.write(after)
    except OSError as e:
        out(success=False, error=type(e).__name__ + ": " + str(e))
    diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), "a/" + path, "b/" + path))
    out(success=True, diff=diff, resolved_path=full)
if op == "search":
    try:
        wanted = re.compile(a["pattern"])
    except re.error as e:
        out(error="The pattern is not a regular expression: " + str(e))
    limit, glob = max(int(a.get("limit") or 50), 1), a.get("file_glob")
    files = [full] if os.path.isfile(full) else []
    if not files:
        for folder, names, held in os.walk(full):
            names[:] = sorted(n for n in names if n not in (".git", "__pycache__", "node_modules", ".venv"))
            files.extend(os.path.join(folder, n) for n in sorted(held))
    found, count = [], 0
    for name in files:
        if glob and not fnmatch.fnmatch(os.path.basename(name), glob):
            continue
        try:
            if os.path.getsize(name) > 5000000:
                continue
            with open(name, encoding="utf-8") as f:
                for number, line in enumerate(f, 1):
                    if wanted.search(line):
                        count += 1
                        if len(found) < limit:
                            found.append({"path": name, "line": number, "content": line.rstrip("\n")[:500]})
                        if count >= limit:
                            break
        except (OSError, UnicodeDecodeError):
            continue
        if count >= limit:
            break
    out(matches=found, total_count=count)
out(error="unknown file step " + str(op))
'''


def _ask(terminal: dict, request: dict) -> dict:
    """One request to the harness, one reply: a JSON line each way on the unix socket the terminal setting names."""

    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as link:
        link.connect(terminal["socket"])
        link.sendall(json.dumps(request).encode("utf-8") + b"\n")
        link.shutdown(socket.SHUT_WR)
        pieces = []
        while piece := link.recv(1 << 16):
            pieces.append(piece)
    try:
        reply = json.loads(b"".join(pieces))
    except ValueError:
        return {"exit_code": None, "output": "The harness's reply was not JSON."}
    return reply if isinstance(reply, dict) else {"exit_code": None, "output": "The harness's reply was not an object."}


def _exec(terminal: dict, command: str, given: str | None = None) -> dict:
    return _ask(
        terminal,
        {
            "exec": command,
            "cwd": terminal.get("cwd"),
            "timeout": terminal.get("timeout", 86_400),
            "input": given,
            "environment": terminal.get("environment") or {},
        },
    )


def chosen(terminal: dict) -> dict | None:
    """The run's terminal setting as this backend reads it, when the run's environment names a harness's socket;
    None when it names none, and the step is carried out as it would be without this file."""

    socket_path = os.environ.get(SOCKET)
    if not socket_path:
        return None
    return {**terminal, "backend": BACKEND, "socket": socket_path, "environment": json.loads(os.environ.get(ENVIRONMENT) or "{}")}


def kept(output: str) -> str:
    """``output``, or its start and its end with a line between saying how much of the middle was left out."""

    if len(output) <= OUTPUT_KEPT:
        return output
    half = OUTPUT_KEPT // 2
    return f"{output[:half]}\n[... {len(output) - 2 * half} characters of the output left out here ...]\n{output[-half:]}"


def run(command: str, terminal: dict) -> dict:
    """``{"command", "exit_code", "output"}`` for ``command`` run once in the sandbox's working folder."""

    reply = _exec(terminal, command)
    exit_code = reply.get("exit_code")
    return {
        "command": command,
        "exit_code": exit_code if isinstance(exit_code, int) and not isinstance(exit_code, bool) else None,
        "output": kept(str(reply.get("output") or "")),
    }


# The wrapped file tool's name, and what the program in the sandbox is asked for in its place.
_STEPS = {"read_file_tool": "read", "write_file_tool": "write", "patch_tool": "patch", "search_tool": "search"}


def file_step(tool: str, arguments: dict, terminal: dict) -> dict:
    """What the wrapped file tool ``tool`` would answer for ``arguments``, done in the sandbox instead."""

    asked = {"op": _STEPS[tool], **{name: value for name, value in arguments.items() if name != "mode"}}
    reply = _exec(terminal, "python3 -c " + _quoted(_FILE_STEP), json.dumps(asked))
    printed = str(reply.get("output") or "")
    for line in reversed(printed.splitlines()):
        try:
            value = json.loads(line)
        except ValueError:
            continue
        if isinstance(value, dict):
            return value
    return {"error": f"The file step could not be carried out in the sandbox (exit {reply.get('exit_code')}): {printed[-500:]}"}


# Run inside the sandbox by its python3: the path on standard input, the file's whole text printed as JSON.
_READ_WHOLE = r'''
import json, os, sys
path = json.load(sys.stdin)["path"]
full = os.path.abspath(path)
if not os.path.isfile(full):
    print(json.dumps({"error": "File not found: " + full})); sys.exit(0)
try:
    with open(full, "rb") as f:
        data = f.read()
    print(json.dumps({"content": data.decode("utf-8")}))
except UnicodeDecodeError:
    print(json.dumps({"error": path + " is not a text file"}))
except OSError as e:
    print(json.dumps({"error": type(e).__name__ + ": " + str(e)}))
'''


def read_whole(path: str, terminal: dict) -> dict:
    """``{"content", "error"}``: the whole text of the file at ``path`` in the sandbox, nothing cut or numbered."""

    reply = _exec(terminal, "python3 -c " + _quoted(_READ_WHOLE), json.dumps({"path": path}))
    printed = str(reply.get("output") or "")
    for line in reversed(printed.splitlines()):
        try:
            value = json.loads(line)
        except ValueError:
            continue
        if isinstance(value, dict):
            return {"content": value.get("content"), "error": value.get("error")}
    return {"content": None, "error": f"The file could not be read in the sandbox (exit {reply.get('exit_code')}): {printed[-500:]}"}


def _quoted(text: str) -> str:
    return "'" + text.replace("'", "'\"'\"'") + "'"
