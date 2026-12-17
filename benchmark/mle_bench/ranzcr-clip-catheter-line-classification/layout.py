"""How ranzcr-clip-catheter-line-classification's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from draw import shown

lay = shown("train.csv", "train_annotations.csv", "train")
