"""GPAL runs no agent of anyone else's.

An Episode's go is an iteration the Episode itself governs: a model call on what its own summary kept, with code
doing the steps between. A library tool that started an outside agent inside one go (the removed ``sitting``, which
ran the Hermes agent loop) hid that agent's choices from the Episode's credit, yield estimator and messages, and put
what GPAL can reach in the hands of that agent's own settings. These tests fail if such a thing comes back: importing
all of GPAL, and running a command through its library, must never load the agent loop, and a command must still run
with that loop made unloadable.
"""

import subprocess
import sys
import textwrap

# The module that holds the Hermes agent loop. GPAL may wrap a single tool of that code in its own library
# (``terminal_command`` wraps the terminal tool); it may never load this.
AGENT_LOOP = "run_agent"

# Put in front of a script: any import of the agent loop, by anything, then fails where it is made.
UNLOADABLE = f"""
import importlib.abc, sys


class _NoAgentLoop(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name == "{AGENT_LOOP}" or name.startswith("{AGENT_LOOP}."):
            raise ImportError("the agent loop was imported: " + name)
        return None


sys.meta_path.insert(0, _NoAgentLoop())
"""


def _python(code: str, cwd=None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-B", "-c", UNLOADABLE + textwrap.dedent(code)], capture_output=True, text=True, timeout=300, cwd=cwd
    )


def test_importing_every_module_of_gpal_never_loads_the_agent_loop():
    done = _python(
        """
        import importlib, pkgutil
        import gpal

        for module in pkgutil.walk_packages(gpal.__path__, "gpal."):
            importlib.import_module(module.name)
        print("loaded" if any(name.split(".")[0] == "run_agent" for name in sys.modules) else "never loaded")
        """
    )

    assert done.returncode == 0, done.stderr[-2000:]
    assert done.stdout.strip().splitlines()[-1] == "never loaded"


def test_a_command_runs_through_the_library_with_the_agent_loop_unloadable(tmp_path):
    work, state = tmp_path / "work", tmp_path / "state"
    work.mkdir()
    done = _python(
        f"""
        import asyncio
        from gpal.episodic_workflow.episode_support import terminal_command

        supplies = {{"terminal": {{"backend": "local", "cwd": {str(work)!r}}}, "state_dir": {str(state)!r}}}
        terminal_command.supplied = supplies.__getitem__
        answered = asyncio.run(terminal_command.run_command("echo ran-with-no-agent"))
        print(answered["exit_code"], answered["output"].strip())
        """
    )

    assert done.returncode == 0, done.stderr[-2000:]
    assert done.stdout.strip().splitlines()[-1] == "0 ran-with-no-agent"


def test_the_file_tools_work_through_the_library_with_the_agent_loop_unloadable(tmp_path):
    work, state = tmp_path / "work", tmp_path / "state"
    work.mkdir()
    done = _python(
        f"""
        import asyncio
        from gpal.episodic_workflow.episode_support import file_tools, terminal_command

        supplies = {{"terminal": {{"backend": "local", "cwd": {str(work)!r}}}, "state_dir": {str(state)!r}}}
        file_tools.supplied = terminal_command.supplied = supplies.__getitem__
        asyncio.run(file_tools.write_file("made.txt", "one\\ntwo\\n"))
        asyncio.run(file_tools.patch_file("made.txt", "two", "three"))
        read = asyncio.run(file_tools.read_file("made.txt"))
        found = asyncio.run(file_tools.search_files("three"))
        print(read["text"].replace("\\n", " / "), "|", found["count"])
        """
    )

    assert done.returncode == 0, done.stderr[-2000:]
    assert done.stdout.strip().splitlines()[-1] == "1|one / 2|three | 1"


def test_the_library_holds_no_module_named_for_a_sitting():
    done = _python(
        """
        import pkgutil
        from gpal.episodic_workflow import episode_support

        print(sorted(module.name for module in pkgutil.iter_modules(episode_support.__path__) if "sitting" in module.name))
        """
    )

    assert done.returncode == 0, done.stderr[-2000:]
    assert done.stdout.strip().splitlines()[-1] == "[]"
