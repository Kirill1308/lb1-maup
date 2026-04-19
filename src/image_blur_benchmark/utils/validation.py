from __future__ import annotations

from pathlib import Path

from image_blur_benchmark.core.models import AppConfig


def validate_raw(raw: dict, path: Path) -> None:
    if not raw:
        raise ValueError(f"Config file is empty: {path}")

    for key in ("source_dir", "output_dir", "blur_radius", "modes"):
        if key not in raw:
            raise ValueError(f"Missing required config key: '{key}'")

    if not raw["modes"]:
        raise ValueError("'modes' must be a non-empty list")


def validate(cfg: AppConfig) -> None:
    if not cfg.source_dir.exists():
        raise FileNotFoundError(f"Source directory not found: {cfg.source_dir}")

    if not cfg.source_dir.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {cfg.source_dir}")

    if not cfg.formats:
        raise ValueError("No image formats specified in config")

    if cfg.blur_radius <= 0:
        raise ValueError(f"Blur radius must be positive, got: {cfg.blur_radius}")

    sources = [src for fmt in cfg.formats for src in cfg.source_dir.glob(fmt)]
    if not sources:
        raise FileNotFoundError(
            f"No images found in {cfg.source_dir} "
            f"matching formats: {', '.join(cfg.formats)}"
        )
