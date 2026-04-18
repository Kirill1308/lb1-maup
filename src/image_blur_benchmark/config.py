from __future__ import annotations

from pathlib import Path

import yaml

from image_blur_benchmark.core.models import AppConfig, ModeConfig


def load(path: Path | None = None) -> AppConfig:
    if path is None:
        path = Path(__file__).resolve().parents[2] / "application.yml"

    root = path.resolve().parent

    with open(path, encoding="utf-8") as f:
        raw = yaml.safe_load(f)

    modes = [
        ModeConfig(label=m["label"], runner=m["runner"])
        for m in raw["modes"]
    ]

    return AppConfig(
        source_dir=root / raw["source_dir"],
        output_dir=root / raw["output_dir"],
        blur_radius=raw["blur_radius"],
        formats=raw.get("formats", ["*.jpg"]),
        modes=modes,
    )
