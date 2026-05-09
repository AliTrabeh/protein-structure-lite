from __future__ import annotations

from collections import Counter
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def plot_class_distribution(
    y_true: np.ndarray,
    labels: tuple[str, ...],
    output_path: Path,
) -> None:
    counts = Counter(y_true)
    values = [counts[label] for label in labels]

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(labels, values, color=["#4c78a8", "#f58518", "#54a24b"])
    ax.set_title("Class Distribution")
    ax.set_xlabel("Secondary-structure label")
    ax.set_ylabel("Residue count")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_confusion_matrix(
    matrix: list[list[int]],
    labels: tuple[str, ...],
    output_path: Path,
) -> None:
    values = np.array(matrix)

    fig, ax = plt.subplots(figsize=(5, 4))
    image = ax.imshow(values, cmap="Blues")
    ax.set_title("Logistic Regression Confusion Matrix")
    ax.set_xlabel("Predicted label")
    ax.set_ylabel("True label")
    ax.set_xticks(range(len(labels)), labels)
    ax.set_yticks(range(len(labels)), labels)

    for row_index in range(values.shape[0]):
        for col_index in range(values.shape[1]):
            ax.text(
                col_index,
                row_index,
                str(values[row_index, col_index]),
                ha="center",
                va="center",
                color="black",
            )

    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_accuracy_comparison(
    baseline_accuracy: float,
    logreg_accuracy: float,
    output_path: Path,
) -> None:
    names = ["Majority baseline", "Logistic regression"]
    values = [baseline_accuracy, logreg_accuracy]

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(names, values, color=["#9ecae9", "#59a14f"])
    ax.set_title("Accuracy Comparison")
    ax.set_ylabel("Accuracy")
    ax.set_ylim(0, 1)
    ax.grid(axis="y", alpha=0.25)

    for index, value in enumerate(values):
        ax.text(index, value + 0.02, f"{value:.2f}", ha="center")

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
