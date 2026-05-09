from __future__ import annotations

import json
from dataclasses import dataclass

from protein_structure_lite.config import AppConfig
from protein_structure_lite.data_loader import ProteinRecord, load_dataset
from protein_structure_lite.evaluate import evaluate_predictions
from protein_structure_lite.features import build_features, build_sequence_features
from protein_structure_lite.models import MajorityBaseline, train_logistic_regression
from protein_structure_lite.plots import (
    plot_accuracy_comparison,
    plot_class_distribution,
    plot_confusion_matrix,
)
from protein_structure_lite.validation import validate_sequence


@dataclass(frozen=True)
class TrainedModels:
    records: list[ProteinRecord]
    majority: MajorityBaseline
    logistic_regression: object


def validate_dataset(config: AppConfig) -> list[ProteinRecord]:
    return load_dataset(config.dataset_path)


def train_models(config: AppConfig) -> TrainedModels:
    records = load_dataset(config.dataset_path)
    x, y = build_features(records, config.window_size)

    majority = MajorityBaseline().fit(y)
    logistic_regression = train_logistic_regression(x, y)

    return TrainedModels(
        records=records,
        majority=majority,
        logistic_regression=logistic_regression,
    )


def evaluate_models(config: AppConfig) -> dict[str, object]:
    trained = train_models(config)
    x, y = build_features(trained.records, config.window_size)

    baseline_pred = trained.majority.predict(len(y))
    logreg_pred = trained.logistic_regression.predict(x)

    metrics = {
        "majority_baseline": evaluate_predictions(y, baseline_pred, config.labels),
        "logistic_regression": evaluate_predictions(y, logreg_pred, config.labels),
    }

    config.model_output_path.parent.mkdir(parents=True, exist_ok=True)
    with config.model_output_path.open("w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2)

    config.plot_output_dir.mkdir(parents=True, exist_ok=True)
    plot_class_distribution(
        y,
        config.labels,
        config.plot_output_dir / "class_distribution.png",
    )
    plot_confusion_matrix(
        metrics["logistic_regression"]["confusion_matrix"],
        config.labels,
        config.plot_output_dir / "logistic_regression_confusion_matrix.png",
    )
    plot_accuracy_comparison(
        metrics["majority_baseline"]["accuracy"],
        metrics["logistic_regression"]["accuracy"],
        config.plot_output_dir / "accuracy_comparison.png",
    )

    return metrics


def predict_sequence(config: AppConfig, sequence: str) -> str:
    sequence = sequence.strip().upper()
    validate_sequence(sequence)

    trained = train_models(config)
    x = build_sequence_features(sequence, config.window_size)
    return "".join(trained.logistic_regression.predict(x))
