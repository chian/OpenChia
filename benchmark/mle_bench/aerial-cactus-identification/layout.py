"""How aerial-cactus-identification's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from draw import unpacked

lay = unpacked("train.csv", archives={"train.zip": ("train.zip", "train")})
