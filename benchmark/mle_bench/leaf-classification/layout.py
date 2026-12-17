"""How leaf-classification's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from draw import unpacked

lay = unpacked("train.csv", "images", archives={"train.csv.zip": None, "images.zip": None})
