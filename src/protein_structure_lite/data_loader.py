from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from protein_structure_lite.validation import validate_record


@dataclass(frozen=True)
class ProteinRecord:
    sequence: str
    labels: str


def load_dataset(path: Path) -> list[ProteinRecord]:
    records: list[ProteinRecord] = []

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required_columns = {"sequence", "labels"}
        if set(reader.fieldnames or []) != required_columns:
            raise ValueError("CSV must contain exactly: sequence, labels")

        for row_number, row in enumerate(reader, start=2):
            sequence = row["sequence"].strip().upper()
            labels = row["labels"].strip().upper()
            try:
                validate_record(sequence, labels)
            except ValueError as exc:
                raise ValueError(f"Invalid row {row_number}: {exc}") from exc
            records.append(ProteinRecord(sequence=sequence, labels=labels))

    if not records:
        raise ValueError("Dataset must contain at least one record.")

    return records
