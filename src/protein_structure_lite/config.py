from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG_PATH = PROJECT_ROOT / "config" / "setup.json"


@dataclass(frozen=True)
class AppConfig:
    dataset_path: Path
    window_size: int
    model_output_path: Path
    plot_output_dir: Path
    labels: tuple[str, ...]


def load_config(path: Path | None = None) -> AppConfig:
    config_path = path or DEFAULT_CONFIG_PATH
    with config_path.open(encoding="utf-8") as file:
        raw = json.load(file)

    return AppConfig(
        dataset_path=PROJECT_ROOT / raw["dataset_path"],
        window_size=int(raw["window_size"]),
        model_output_path=PROJECT_ROOT / raw["model_output_path"],
        plot_output_dir=PROJECT_ROOT / raw["plot_output_dir"],
        labels=tuple(raw["labels"]),
    )
