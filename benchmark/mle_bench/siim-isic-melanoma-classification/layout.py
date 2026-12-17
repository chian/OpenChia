"""How siim-isic-melanoma-classification's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

import random
from pathlib import Path

from draw import shown


def lay(given: Path, raw: Path, n: int) -> dict:
    # The program holds out two named record files of 2071 images; draw N holds out two others, drawn with N.
    shown("train.csv", "train", "jpeg", "tfrecords")(given, raw, n)
    files = sorted(p.name for p in (given / "tfrecords").glob("train*-2071.tfrec"))
    two = sorted(random.Random(n).sample(files, 2))
    return {"words": [('{"train00-2071.tfrec", "train06-2071.tfrec"}', repr(set(two)).replace("{", "{{").replace("}", "}}"))]}
