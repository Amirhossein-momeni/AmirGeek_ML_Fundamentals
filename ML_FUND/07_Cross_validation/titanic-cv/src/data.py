# src/data.py
# Loads the Titanic dataset and returns features and target separately.

from sklearn.datasets import fetch_openml


def load_titanic():
    """Return (X, y) as a DataFrame and a Series."""
    # TODO: call fetch_openml with name "titanic", version=1, as_frame=True
    # TODO: separate the target column ("survived") from the rest
    # TODO: convert the target to int (check its dtype first!)
    ...