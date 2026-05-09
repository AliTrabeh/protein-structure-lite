import numpy as np

from protein_structure_lite.models import MajorityBaseline, train_logistic_regression


def test_majority_baseline_predicts_most_common_label() -> None:
    model = MajorityBaseline().fit(np.array(["C", "C", "H"]))

    assert model.predict(4).tolist() == ["C", "C", "C", "C"]


def test_logistic_regression_trains() -> None:
    x = np.array([[1.0, 0.0], [0.9, 0.1], [0.0, 1.0], [0.1, 0.9]])
    y = np.array(["C", "C", "H", "H"])

    model = train_logistic_regression(x, y)

    assert model.predict(np.array([[1.0, 0.0]])).tolist() == ["C"]
