"""Prepare one MLE-bench competition into DATA_DIR with the benchmark's own code.

    prepare.py COMPETITION_ID DATA_DIR

DATA_DIR is the suite's data folder, KEEP/data (places.sh). This is `mlebench prepare -c COMPETITION_ID --data-dir DATA_DIR`, run on the benchmark's own
interpreter, with one step replaced. The benchmark pins kaggle below 1.7, but its interpreter here holds kaggle 2,
which is what reads the account's access_token; and kaggle 2 has no `kaggle.rest`, which the benchmark's
download_dataset imports before it downloads, so the benchmark's own step fails before it asks Kaggle anything.
The step below makes the same request (competition_download_files into data/<id>/, one zip expected) and nothing
else. Everything after it is the benchmark's: the zip's checksum, the extraction, the competition's prepare.py,
description.md, the checksums of the public and private files, and the removal of the raw files.

When Kaggle refuses because the account's owner has not accepted the competition's rules, this says so and stops:
the rules are accepted on Kaggle's website by the owner, and nothing here works around that.
"""

from __future__ import annotations

import sys
from pathlib import Path

def download_dataset(competition_id: str, download_dir: Path, quiet: bool = False, force: bool = False) -> Path:
    from mlebench.utils import authenticate_kaggle_api

    download_dir.mkdir(parents=True, exist_ok=True)
    api = authenticate_kaggle_api()
    try:
        api.competition_download_files(competition=competition_id, path=download_dir, quiet=quiet, force=force)
    except Exception as refused:
        # The words of a refusal name the reason; a token is never in them.
        said = str(refused)
        if "403" in said or "accept" in said.lower() or "rules" in said.lower():
            sys.exit(f"prepare.py: Kaggle refused {competition_id}: the account's owner must accept its rules at "
                     f"https://www.kaggle.com/c/{competition_id}/rules ({type(refused).__name__})")
        raise
    zips = list(download_dir.glob("*.zip"))
    assert len(zips) == 1, f"Expected to download a single zip file, but found {len(zips)} zip files."
    return zips[0]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    import mlebench.data
    from mlebench import cli

    mlebench.data.download_dataset = download_dataset
    sys.argv = ["mlebench", "prepare", "-c", sys.argv[1], "--data-dir", str(Path(sys.argv[2]).resolve())]
    cli.main()
