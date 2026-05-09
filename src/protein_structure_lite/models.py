from __future__ import annotations

from collections import Counter

import numpy as np
from sklearn.linear_model import LogisticRegression


class MajorityBaseline:
    def __init__(self) -> None:
        self.majority_label: str | None = None

    def fit(self, y: np.ndarray) -> MajorityBaseline:
        if len(y) == 0:
            raise ValueError("Cannot fit baseline on empty labels.")
        self.majority_label = Counter(y).most_common(1)[0][0]
        return self

    def predict(self, n_items: int) -> np.ndarray:
        if self.majority_label is None:
            raise ValueError("Baseline has not been fitted.")
        return np.array([self.majority_label] * n_items)


def train_logistic_regression(x: np.ndarray, y: np.ndarray) -> LogisticRegression:
    if len(set(y)) < 2:
        raise ValueError("Logistic regression needs at least two label classes.")

    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(x, y)
    return model
