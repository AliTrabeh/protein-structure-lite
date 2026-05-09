from __future__ import annotations

import argparse
import json

from protein_structure_lite.config import load_config
from protein_structure_lite.pipeline import (
    evaluate_models,
    predict_sequence,
    train_models,
    validate_dataset,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Protein secondary-structure mini project"
    )
    parser.add_argument(
        "--mode",
        choices=["validate", "train", "evaluate", "predict"],
        required=True,
        help="Action to run.",
    )
    parser.add_argument("--sequence", help="Amino-acid sequence for predict mode.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = load_config()

    if args.mode == "validate":
        records = validate_dataset(config)
        print(f"Dataset is valid: {len(records)} records")
    elif args.mode == "train":
        train_models(config)
        print("Trained majority baseline and logistic regression models")
    elif args.mode == "evaluate":
        metrics = evaluate_models(config)
        print(json.dumps(metrics, indent=2))
    elif args.mode == "predict":
        if not args.sequence:
            raise SystemExit("--sequence is required for predict mode")
        labels = predict_sequence(config, args.sequence)
        print(labels)


if __name__ == "__main__":
    main()
