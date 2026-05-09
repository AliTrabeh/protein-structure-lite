# Protein Structure Lite

Protein Structure Lite is a small educational Python project for predicting
protein secondary structure from amino-acid sequences.

Input:

```text
ACDEFGHIK
```

Output:

```text
CCCHHHEEC
```

Each output character is a per-residue secondary-structure label:

- `H` = helix
- `E` = sheet
- `C` = coil

## What Secondary Structure Means

Proteins are chains of amino acids that fold into shapes. Secondary structure is
a simplified description of local folding patterns. This project uses three
common classes: helix, sheet, and coil.

This project does not predict full 3D protein structure. It is intentionally
small and CPU-friendly.

## Dataset

The main included dataset is:

```text
data/sample/educational_proteins.csv
```

It contains 100 short protein-like sequences with matching `H`, `E`, and `C`
labels.

Important: this is a synthetic toy educational dataset. The sequences and labels
are designed to make the code runnable and easy to understand. They are not real
biological ground truth and should not be used for scientific conclusions.

A tiny legacy example is also kept at:

```text
data/sample/tiny_proteins.csv
```

CSV format:

```csv
sequence,labels
ACDEFGHIK,CCCHHHEEC
```

Rules:

- `sequence` and `labels` must have the same length.
- Sequences may contain only valid amino-acid one-letter codes.
- Labels may contain only `H`, `E`, and `C`.

## Installation With uv

From the project root:

```powershell
uv sync
```

## How To Run

Validate the sample dataset:

```powershell
uv run python -m protein_structure_lite.main --mode validate
```

Train the baseline and logistic regression models:

```powershell
uv run python -m protein_structure_lite.main --mode train
```

Evaluate the models:

```powershell
uv run python -m protein_structure_lite.main --mode evaluate
```

This writes metrics to:

```text
results/metrics/latest_metrics.json
```

It also creates three plots:

```text
results/plots/class_distribution.png
results/plots/logistic_regression_confusion_matrix.png
results/plots/accuracy_comparison.png
```

Predict labels for a sequence:

```powershell
uv run python -m protein_structure_lite.main --mode predict --sequence ACDEFGHIK
```

## How To Test

```powershell
uv run pytest
uv run ruff check .
```

## Generated Plots

The evaluation command creates simple visualizations for understanding the toy
dataset and model behavior:

- `class_distribution.png`: counts how many residues are labeled `H`, `E`, and
  `C` in the educational sample dataset.
- `logistic_regression_confusion_matrix.png`: shows where logistic regression
  predicts the right or wrong label.
- `accuracy_comparison.png`: compares majority baseline accuracy with logistic
  regression accuracy.

These plots are learning aids. Because the dataset is synthetic and the
evaluation uses the same sample data for training and testing, the plots do not
measure real biological performance.

## Project Structure

```text
protein-structure-lite/
|-- README.md
|-- pyproject.toml
|-- config/
|   `-- setup.json
|-- data/
|   `-- sample/
|       |-- educational_proteins.csv
|       `-- tiny_proteins.csv
|-- docs/
|   `-- lab_report.md
|-- results/
|   |-- metrics/
|   `-- plots/
|-- src/
|   `-- protein_structure_lite/
|       |-- __init__.py
|       |-- main.py
|       |-- config.py
|       |-- data_loader.py
|       |-- validation.py
|       |-- features.py
|       |-- models.py
|       |-- evaluate.py
|       `-- pipeline.py
`-- tests/
```

## Limitations

- Uses a toy educational dataset, not real biological annotations.
- Trains and evaluates on the same sample data.
- Generated plots are educational diagnostics, not production model reports.
- Predicts only secondary structure, not 3D coordinates.
- Uses simple models instead of large protein language models.
- Results are for learning the pipeline, not biological accuracy.

## Future Improvements

- Add a real curated secondary-structure dataset.
- Split data into train and test sets.
- Add cross-validation.
- Add plots for confusion matrices.
- Add a small neural sequence model after the simple version is stable.

## GitHub-Ready Description

A tiny educational Python project for protein secondary-structure prediction
using sliding-window features, a majority baseline, logistic regression,
pytest tests, and a simple CLI. Built to run locally on Windows CPU with uv.
