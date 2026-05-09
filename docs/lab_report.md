# Lab Report

## Objective

Build a small educational pipeline that predicts per-residue protein secondary
structure labels from amino-acid sequences.

## Background

Protein secondary structure describes local folding patterns in a protein chain.
This mini project uses three labels:

- `H`: helix
- `E`: sheet
- `C`: coil

## Dataset

The project uses a synthetic toy CSV dataset stored at
`data/sample/educational_proteins.csv`.

The dataset contains 100 short protein-like sequences with matching `H`, `E`,
and `C` labels. It is intended for education and software testing only. The
labels are not real biological ground truth.

Each row contains:

- `sequence`: amino-acid sequence
- `labels`: one secondary-structure label per residue

## Feature Extraction

The logistic regression model uses sliding-window features. For each residue,
the model sees a fixed-size window around that residue and encodes amino acids
as one-hot features. Sequence ends are padded with a special padding token.

## Models

Two models are included:

- Majority baseline: predicts the most common training label for every residue.
- Logistic regression: predicts each residue label from sliding-window features.

## Metrics

The evaluation reports:

- Accuracy
- Macro F1
- Confusion matrix

The evaluation command also generates plots in `results/plots/`:

- `class_distribution.png`: residue counts for `H`, `E`, and `C`.
- `logistic_regression_confusion_matrix.png`: prediction errors for logistic
  regression.
- `accuracy_comparison.png`: majority baseline accuracy compared with logistic
  regression accuracy.

Generate results with:

```powershell
uv run python -m protein_structure_lite.main --mode evaluate
```

## Results Placeholder

Run the evaluation command and record the output here:

```powershell
uv run python -m protein_structure_lite.main --mode evaluate
```

## Limitations

- The dataset is synthetic and educational.
- The plots summarize toy data and are not production biology reports.
- Evaluation currently uses the sample data.
- The task is secondary-structure prediction, not full 3D folding.
- The models are simple and intended for learning.

## Future Work

- Add a larger curated dataset.
- Add proper train/test splitting.
- Save trained models.
- Add confusion matrix plots.
- Add a small BiLSTM only after the simple pipeline is stable.
