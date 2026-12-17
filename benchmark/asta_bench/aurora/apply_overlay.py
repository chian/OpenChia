"""Give a checkout of the repository the "harness_sandbox" way of carrying out commands and file steps:
apply_overlay.py REPO

It puts harness_sandbox.py beside the command and file tools and adds the places that ask it, before a step is
carried out, whether the run's environment names a harness's socket (harness_sandbox.chosen); when it names none, every
step is carried out as before. Nothing else of the checkout changes. It refuses a checkout whose files are not as it
expects; one it has already changed (a node runs many problems from one unpacked repository) it leaves as it is.
"""
import shutil
import sys
from pathlib import Path

repo = Path(sys.argv[1])
support = repo / "gpal" / "episodic_workflow" / "episode_support"


def change(path: Path, pairs: list[tuple[str, str]]) -> None:
    text = path.read_text(encoding="utf-8")
    if "harness_sandbox" in text:
        print(f"apply_overlay: {path.name} already holds the change")
        return
    for old, new in pairs:
        if text.count(old) != 1:
            sys.exit(f"apply_overlay: {path.name} is not as expected (found {text.count(old)} of: {old[:60]!r})")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")


IMPORT = "from gpal.episodic_workflow.episode_support import harness_sandbox\n"
change(support / "terminal_command.py", [
    ("from episode_runtime.episode_folder_run import supplied\n", IMPORT + "from episode_runtime.episode_folder_run import supplied\n"),
    ("    state_dir = Path(supplied(\"state_dir\"))\n    return await asyncio.to_thread(_run, command, terminal, state_dir)\n",
     "    sandboxed = harness_sandbox.chosen(terminal)\n"
     "    if sandboxed is not None:\n"
     "        return await asyncio.to_thread(harness_sandbox.run, command, sandboxed)\n"
     "    state_dir = Path(supplied(\"state_dir\"))\n    return await asyncio.to_thread(_run, command, terminal, state_dir)\n"),
])
change(support / "file_tools.py", [
    ("from gpal.episodic_workflow.episode_support.terminal_command import acting_in\n",
     IMPORT + "from gpal.episodic_workflow.episode_support.terminal_command import acting_in\n"),
    ("    state_dir = Path(supplied(\"state_dir\"))\n    return await asyncio.to_thread(_run, tool, arguments, terminal, state_dir)\n",
     "    sandboxed = harness_sandbox.chosen(terminal)\n"
     "    if sandboxed is not None:\n"
     "        return await asyncio.to_thread(harness_sandbox.file_step, tool, arguments, sandboxed)\n"
     "    state_dir = Path(supplied(\"state_dir\"))\n    return await asyncio.to_thread(_run, tool, arguments, terminal, state_dir)\n"),
    ("    state_dir = Path(supplied(\"state_dir\"))\n    answered = await asyncio.to_thread(_read_raw, path, terminal, state_dir)\n",
     "    state_dir = Path(supplied(\"state_dir\"))\n"
     "    sandboxed = harness_sandbox.chosen(terminal)\n"
     "    if sandboxed is not None:\n"
     "        answered = await asyncio.to_thread(harness_sandbox.read_whole, path, sandboxed)\n"
     "    else:\n"
     "        answered = await asyncio.to_thread(_read_raw, path, terminal, state_dir)\n"),
    ("    return await asyncio.to_thread(_test, answered.get(\"resolved_path\"), terminal.get(\"backend\", \"local\"))\n",
     "    terminal = harness_sandbox.chosen(terminal) or terminal\n"
     "    return await asyncio.to_thread(_test, answered.get(\"resolved_path\"), terminal.get(\"backend\", \"local\"))\n"),
    ("    if backend != \"local\":\n",
     "    # A file the harness's sandbox wrote at a path this machine holds too (a folder put into the sandbox at its\n"
     "    # own path) is read here like any other.\n"
     "    if backend != \"local\" and not (backend == harness_sandbox.BACKEND and isinstance(resolved, str) and os.path.isfile(resolved)):\n"),
])
# Last, so a checkout refused above is left without it.
shutil.copyfile(Path(__file__).with_name("harness_sandbox.py"), support / "harness_sandbox.py")
print("apply_overlay: done")
