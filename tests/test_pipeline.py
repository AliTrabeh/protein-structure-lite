from pathlib import Path

from protein_structure_lite.config import AppConfig
from protein_structure_lite.pipeline import (
    evaluate_models,
    predict_sequence,
    validate_dataset,
)


def test_pipeline_validates_evaluates_and_predicts(tmp_path: Path) -> None:
    dataset = tmp_path / "tiny.csv"
    dataset.write_text(
        "sequence,labels\n"
        "ACDEFGHIK,CCCHHHEEC\n"
        "LMNPQRSTV,CEECCHHHC\n",
        encoding="utf-8",
    )
    metrics_path = tmp_path / "metrics.json"
    plot_dir = tmp_path / "plots"
    config = AppConfig(
        dataset_path=dataset,
        window_size=3,
        model_output_path=metrics_path,
        plot_output_dir=plot_dir,
        labels=("H", "E", "C"),
    )

    records = validate_dataset(config)
    metrics = evaluate_models(config)
    prediction = predict_sequence(config, "ACD")

    assert len(records) == 2
    assert "logistic_regression" in metrics
    assert metrics_path.exists()
    assert (plot_dir / "class_distribution.png").exists()
    assert (plot_dir / "logistic_regression_confusion_matrix.png").exists()
    assert (plot_dir / "accuracy_comparison.png").exists()
    assert len(prediction) == 3
