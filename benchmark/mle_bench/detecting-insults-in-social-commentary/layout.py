"""detecting-insults-in-social-commentary: no training problem is drawn from it yet (draw.py).

Its prepare.py splits nothing (Kaggle released the test labels, and the program copies them as the answers), so a
draw would need a split of the training set written here, as jigsaw-toxic-comment-classification-challenge has; none
has been written or tried."""

from pathlib import Path


def lay(given: Path, raw: Path, n: int) -> dict:
    raise SystemExit("draw.py: detecting-insults-in-social-commentary has no split of its training set (see its layout.py)")
