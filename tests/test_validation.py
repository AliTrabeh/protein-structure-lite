import pytest

from protein_structure_lite.validation import (
    validate_labels,
    validate_record,
    validate_sequence,
)


def test_validate_record_accepts_valid_pair() -> None:
    validate_record("ACDEFGHIK", "CCCHHHEEC")


def test_validate_sequence_rejects_invalid_amino_acid() -> None:
    with pytest.raises(ValueError, match="Invalid amino acids"):
        validate_sequence("ACDZ")


def test_validate_labels_rejects_invalid_label() -> None:
    with pytest.raises(ValueError, match="Invalid labels"):
        validate_labels("CHX")


def test_validate_record_rejects_length_mismatch() -> None:
    with pytest.raises(ValueError, match="same length"):
        validate_record("ACD", "CC")
