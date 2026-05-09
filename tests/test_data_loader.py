from pathlib import Path

import pytest

from protein_structure_lite.data_loader import load_dataset
from protein_structure_lite.validation import VALID_AMINO_ACIDS, VALID_LABELS

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_load_dataset_reads_records(tmp_path: Path) -> None:
    dataset = tmp_path / "sample.csv"
    dataset.write_text("sequence,labels\nACD,CCH\n", encoding="utf-8")

    records = load_dataset(dataset)

    assert len(records) == 1
    assert records[0].sequence == "ACD"
    assert records[0].labels == "CCH"


def test_load_dataset_rejects_invalid_rows(tmp_path: Path) -> None:
    dataset = tmp_path / "bad.csv"
    dataset.write_text("sequence,labels\nACD,CC\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid row"):
        load_dataset(dataset)


def test_educational_sample_dataset_has_100_valid_records() -> None:
    dataset = PROJECT_ROOT / "data" / "sample" / "educational_proteins.csv"

    records = load_dataset(dataset)

    assert len(records) == 100
    assert all(set(record.sequence) <= VALID_AMINO_ACIDS for record in records)
    assert all(set(record.labels) <= VALID_LABELS for record in records)
    assert all(len(record.sequence) == len(record.labels) for record in records)
