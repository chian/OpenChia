"""How nomad2018-predict-transparent-conductors's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from pathlib import Path


def lay(given: Path, raw: Path, n: int) -> dict:
    (raw / "train").mkdir()
    (raw / "train" / "train").symlink_to(given / "train")
    (raw / "train.csv").mkdir()
    (raw / "train.csv" / "train.csv").symlink_to(given / "train.csv")
    return {"extract": lambda *_, **__: None}
