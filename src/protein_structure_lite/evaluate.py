from __future__ import annotations

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score


def evaluate_predictions(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    labels: tuple[str, ...] = ("H", "E", "C"),
) -> dict[str, object]:
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "macro_f1": float(
            f1_score(y_true, y_pred, labels=list(labels), average="macro")
        ),
        "confusion_matrix": confusion_matrix(
            y_true, y_pred, labels=list(labels)
        ).tolist(),
        "labels": list(labels),
    }
