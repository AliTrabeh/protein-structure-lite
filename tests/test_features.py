from protein_structure_lite.data_loader import ProteinRecord
from protein_structure_lite.features import TOKENS, build_features, residue_windows


def test_residue_windows_pads_sequence_ends() -> None:
    assert residue_windows("ACD", 3) == ["-AC", "ACD", "CD-"]


def test_build_features_shape() -> None:
    records = [ProteinRecord(sequence="ACD", labels="CHE")]

    x, y = build_features(records, window_size=3)

    assert x.shape == (3, 3 * len(TOKENS))
    assert y.tolist() == ["C", "H", "E"]
