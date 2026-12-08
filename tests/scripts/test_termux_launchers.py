"""Run generated launchers with a real interpreter and captured entrypoint."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from scripts.build.launchers import write_launchers


@pytest.mark.platforms("posix")
def test_launchers_forward_arguments_and_export_payload_environment(tmp_path):
    payload = tmp_path / "payload with spaces"
    (payload / "venv/bin").mkdir(parents=True)
    (payload / "venv/bin/python").symlink_to(sys.executable)
    (payload / "app").mkdir()
    (payload / "app/capture_entry.py").write_text(
        "import json, os, sys\n"
        "def main():\n"
        "    print(json.dumps({'argv': sys.argv[1:], 'env': {k: os.environ.get(k) for k in "
        "['HERMES_NODE', 'HERMES_PYTHON', 'HERMES_RUNTIME_DIR', 'PYTHONPATH', 'PYTHONHOME', 'PYTHONPYCACHEPREFIX']}}))\n",
        encoding="utf-8",
    )
    (tmp_path / "json.py").write_text("raise RuntimeError('cwd shadowed stdlib')\n", encoding="utf-8")
    entries = {name: "capture_entry:main" for name in ("hermes", "hermes-agent", "hermes-acp")}
    write_launchers(payload, entries, python="venv/bin/python", repo="app",
                    site="venv/lib/python3.14/site-packages", target="linux-arm64-bionic")
    bin_dir = tmp_path / "prefix/bin"
    bin_dir.mkdir(parents=True)
    for name in entries:
        link = bin_dir / name
        link.symlink_to(os.path.relpath(payload / "bin" / name, bin_dir))
        result = subprocess.run(
            [shutil.which("sh"), str(link), "one two", "$(not-executed)", ""],
            cwd=tmp_path, check=True, capture_output=True, text=True,
            env={**os.environ, "PYTHONHOME": "/does-not-exist", "PYTHONPATH": "/foreign"},
        )
        data = json.loads(result.stdout)
        assert data["argv"] == ["one two", "$(not-executed)", ""]
        env = data["env"]
        assert Path(env["HERMES_PYTHON"]).resolve() == Path(sys.executable).resolve()
        assert Path(env["HERMES_NODE"]) == payload / "tools/node/data/data/com.termux/files/usr/bin/node"
        assert Path(env["HERMES_RUNTIME_DIR"]) == payload / "tools"
        assert env["PYTHONPATH"].split(os.pathsep)[0] == str(payload / "app")
        assert env["PYTHONHOME"] is None
        assert not Path(env["PYTHONPYCACHEPREFIX"]).is_relative_to(payload)
