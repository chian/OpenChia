"""Windows agent-loop correctness regressions.

Covers the papercut class swept in #84364/#84378's follow-up: silent path
mangling, crashes, and divergent hashing that made day-to-day agent use on
Windows unpleasant. Each test names the issue it pins.
"""


import pytest

from openchia_cli._subprocess_compat import split_command_line


class TestSplitCommandLine:
    """#83934 / #78293 — backslashes in Windows paths must survive splitting."""

    @pytest.mark.platforms("windows")
    def test_windows_path_backslashes_preserved(self):
        argv = split_command_line(r"sessions export C:\Users\me\Desktop\out.jsonl")
        assert argv == ["sessions", "export", r"C:\Users\me\Desktop\out.jsonl"]

    @pytest.mark.platforms("windows")
    def test_quoted_path_with_spaces(self):
        argv = split_command_line(r'run "C:\Program Files\App\tool.exe" --flag')
        assert argv == ["run", r"C:\Program Files\App\tool.exe", "--flag"]

    @pytest.mark.platforms("windows")
    def test_bare_hook_command_path(self):
        argv = split_command_line(r"C:\Users\u\.local\bin\dcg.exe --hook pre")
        assert argv[0] == r"C:\Users\u\.local\bin\dcg.exe"

    @pytest.mark.platforms("linux")
    def test_posix_behavior_unchanged(self):
        assert split_command_line("echo 'a b' c") == ["echo", "a b", "c"]

    def test_unbalanced_quote_raises(self):
        with pytest.raises(ValueError):
            split_command_line('run "unterminated')


class TestAutocompleteDevicePaths:
    """#42016 — a relpath ValueError on a device path must not escape the completer."""

    def test_relpath_valueerror_is_skipped_not_raised(self, tmp_path, monkeypatch):
        import os
        import subprocess

        from openchia_cli import commands_completion as cc

        monkeypatch.chdir(tmp_path)
        cwd = os.getcwd()
        # An absolute path relpath cannot express relative to cwd (Windows: a
        # device path such as \\.\nul, or another drive letter).
        device = os.path.abspath(os.path.join(os.sep, "nul-device"))
        real = os.path.join(cwd, "real.txt")

        monkeypatch.setattr(cc.shutil, "which", lambda name: "/fake/rg" if name == "rg" else None)
        monkeypatch.setattr(
            cc.subprocess, "run",
            lambda cmd, **kw: subprocess.CompletedProcess(cmd, 0, f"{device}\n{real}\n", ""),
        )
        real_relpath = os.path.relpath

        def _relpath(path, start=None):
            # Windows raises ValueError for device paths / paths on another drive.
            if path == device:
                raise ValueError("path is on a different mount than start")
            return real_relpath(path, start)

        monkeypatch.setattr(cc.os.path, "relpath", _relpath)

        files = cc.SlashCommandCompleter()._get_project_files()

        assert files == ["real.txt"]


class TestLineEndingPreservation:
    """Pin LF preservation on Windows write/patch paths.

    A live Windows session saw a repo-LF file (agent/prompt_builder.py)
    come back full-CRLF after an edit, exploding the git diff to every
    line (4699-line churn). The flip is not reproducible through the
    current tool APIs — these tests pin the correct behavior so any
    regression on the Windows write path (bash stdin streaming, temp-file
    rename) is caught immediately rather than corrupting user repos.
    """

    def test_write_file_preserves_lf_on_overwrite(self, tmp_path):
        from tools.file_tools import write_file_tool
        import json

        p = tmp_path / "mod.py"
        p.write_bytes(b"a = 1\nb = 2\n")
        res = json.loads(write_file_tool(path=str(p), content="a = 1\nb = 22\n"))
        assert res.get("success", True)
        assert b"\r\n" not in p.read_bytes()

    def test_patch_preserves_lf_multiline(self, tmp_path):
        from tools.file_tools import patch_tool
        import json

        p = tmp_path / "mod.py"
        p.write_bytes(b"def f():\n    return 1\n\ndef g():\n    return 2\n")
        res = json.loads(patch_tool(
            mode="replace", path=str(p),
            old_string="    return 1", new_string="    return 100",
        ))
        assert res.get("success")
        data = p.read_bytes()
        assert b"\r\n" not in data
        assert b"return 100" in data

    def test_patch_preserves_crlf_file(self, tmp_path):
        from tools.file_tools import patch_tool
        import json

        p = tmp_path / "mod.py"
        p.write_bytes(b"def f():\r\n    return 1\r\n")
        res = json.loads(patch_tool(
            mode="replace", path=str(p),
            old_string="    return 1", new_string="    return 100",
        ))
        assert res.get("success")
        data = p.read_bytes()
        # CRLF file stays CRLF — no mixed endings after an LF-args patch.
        assert b"\r\n" in data
        assert b"return 100\r\n" in data
        assert b"\n\n" not in data.replace(b"\r\n", b"")
