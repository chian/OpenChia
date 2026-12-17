"""How dogs-vs-cats-redux-kernels-edition's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from draw import unpacked

lay = unpacked(archives={"train.zip": ("train.zip", "train"), "test.zip": ("no test is needed", "test")})
