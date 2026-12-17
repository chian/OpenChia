"""How jigsaw-toxic-comment-classification-challenge's training set is laid out as the raw download its prepare.py expects, for a draw (draw.py)."""

from pathlib import Path


def lay(given: Path, raw: Path, n: int) -> dict:
    # The program splits nothing: Kaggle released this competition's test labels. A tenth of the training set is held
    # out, the part the benchmark holds out wherever it splits a training set itself.
    from mlebench.utils import read_csv
    from sklearn.model_selection import train_test_split

    train, test = train_test_split(read_csv(given / "train.csv"), test_size=0.1, random_state=n)
    labels = [c for c in test.columns if c not in ("id", "comment_text")]
    train.to_csv(raw / "train.csv", index=False)
    test[["id", "comment_text"]].to_csv(raw / "test.csv", index=False)
    test[["id", *labels]].to_csv(raw / "test_labels.csv", index=False)
    test[["id", *labels]].to_csv(raw / "sample_submission.csv", index=False)
    return {"extract": lambda *_, **__: None, "words": []}
