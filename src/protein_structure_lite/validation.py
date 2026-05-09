from __future__ import annotations

VALID_AMINO_ACIDS = set("ACDEFGHIKLMNPQRSTVWY")
VALID_LABELS = set("HEC")


def validate_sequence(sequence: str) -> None:
    if not sequence:
        raise ValueError("Sequence must not be empty.")

    invalid = sorted(set(sequence) - VALID_AMINO_ACIDS)
    if invalid:
        raise ValueError(f"Invalid amino acids: {', '.join(invalid)}")


def validate_labels(labels: str) -> None:
    if not labels:
        raise ValueError("Labels must not be empty.")

    invalid = sorted(set(labels) - VALID_LABELS)
    if invalid:
        raise ValueError(f"Invalid labels: {', '.join(invalid)}")


def validate_record(sequence: str, labels: str) -> None:
    validate_sequence(sequence)
    validate_labels(labels)

    if len(sequence) != len(labels):
        raise ValueError(
            "Sequence and labels must have the same length: "
            f"{len(sequence)} != {len(labels)}"
        )
