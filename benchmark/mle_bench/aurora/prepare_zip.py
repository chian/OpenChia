"""Prepare one competition from its archive, already downloaded: prepare_zip.py COMPETITION ARCHIVE DATA_DIR
This is `mlebench prepare -c COMPETITION --data-dir DATA_DIR` with its download step answered by ARCHIVE; everything
after it, the checksums included, is the benchmark's."""
import sys
from pathlib import Path

import mlebench.data
from mlebench import cli

name, archive, data = sys.argv[1], Path(sys.argv[2]), sys.argv[3]


def given(competition_id, download_dir, quiet=False, force=False):
    Path(download_dir).mkdir(parents=True, exist_ok=True)
    here = Path(download_dir) / f"{competition_id}.zip"
    if not here.exists():
        here.symlink_to(archive)
    return here


mlebench.data.download_dataset = given
sys.argv = ["mlebench", "prepare", "-c", name, "--data-dir", data]
cli.main()
