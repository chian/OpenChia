"""How h-and-m-personalized-fashion-recommendations's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from pathlib import Path

from draw import shown


def lay(given: Path, raw: Path, n: int) -> dict:
    # The program holds out the last week of the purchases. Draw N ends the purchases 8 x (N - 1) days earlier, so each
    # draw holds out a week of its own (the program's last week is 8 dates long).
    import pandas as pd
    from mlebench.utils import read_csv

    shown("articles.csv", "customers.csv", "images", "sample_submission.csv")(given, raw, n)
    sold = read_csv(given / "transactions_train.csv")
    day = pd.to_datetime(sold["t_dat"])
    sold[day <= day.max() - pd.Timedelta(days=8 * (n - 1))].to_csv(raw / "transactions_train.csv", index=False)
    return {"words": []}
