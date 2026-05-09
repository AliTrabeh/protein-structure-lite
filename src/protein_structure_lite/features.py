from __future__ import annotations

import numpy as np

from protein_structure_lite.data_loader import ProteinRecord

AMINO_ACIDS = "ACDEFGHIKLMNPQRSTVWY"
PAD_TOKEN = "-"
TOKENS = PAD_TOKEN + AMINO_ACIDS
TOKEN_TO_INDEX = {token: index for index, token in enumerate(TOKENS)}


def residue_windows(sequence: str, window_size: int) -> list[str]:
    if window_size < 1 or window_size % 2 == 0:
        raise ValueError("window_size must be a positive odd integer.")

    radius = window_size // 2
    padded = PAD_TOKEN * radius + sequence + PAD_TOKEN * radius
    return [padded[index : index + window_size] for index in range(len(sequence))]


def encode_window(window: str) -> np.ndarray:
    encoded = np.zeros((len(window), len(TOKENS)), dtype=float)
    for position, token in enumerate(window):
        encoded[position, TOKEN_TO_INDEX[token]] = 1.0
    return encoded.ravel()


def build_features(
    records: list[ProteinRecord],
    window_size: int,
) -> tuple[np.ndarray, np.ndarray]:
    rows: list[np.ndarray] = []
    labels: list[str] = []

    for record in records:
        for window, label in zip(
            residue_windows(record.sequence, window_size),
            record.labels,
            strict=True,
        ):
            rows.append(encode_window(window))
            labels.append(label)

    return np.vstack(rows), np.array(labels)


def build_sequence_features(sequence: str, window_size: int) -> np.ndarray:
    return np.vstack(
        [encode_window(window) for window in residue_windows(sequence, window_size)]
    )
