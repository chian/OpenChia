"""How mlsp-2013-birds's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from pathlib import Path

from draw import SEED


def lay(given: Path, raw: Path, n: int) -> dict:
    # The program holds out a fifth of the recordings and checks that they are 64; 64 are held out here too.
    (raw / "mlsp_contest_dataset").symlink_to(given)
    return {"extract": lambda *_, **__: None, "words": [*SEED, ("frac=0.2", "n=64")]}
