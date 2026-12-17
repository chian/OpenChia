"""How denoising-dirty-documents's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from draw import unpacked

lay = unpacked(archives={"train.zip": ("train", "train"), "train_cleaned.zip": ("train_cleaned", "train_cleaned")})
