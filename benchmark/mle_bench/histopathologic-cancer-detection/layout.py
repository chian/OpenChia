"""How histopathologic-cancer-detection's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from draw import shown

lay = shown("train_labels.csv", "train", "test")
