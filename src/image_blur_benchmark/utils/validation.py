from image_blur_benchmark.config import AppConfig


def validate(cfg: AppConfig) -> None:
    if not cfg.source_dir.exists():
        raise FileNotFoundError(f"Source directory not found: {cfg.source_dir}")

    if not cfg.source_dir.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {cfg.source_dir}")

    if not cfg.formats:
        raise ValueError("No image formats specified in config")

    if cfg.blur_radius <= 0:
        raise ValueError(f"Blur radius must be positive, got: {cfg.blur_radius}")

    if not cfg.modes:
        raise ValueError("No modes specified in config")

    sources = [src for fmt in cfg.formats for src in cfg.source_dir.glob(fmt)]
    if not sources:
        raise FileNotFoundError(
            f"No images found in {cfg.source_dir} "
            f"matching formats: {', '.join(cfg.formats)}"
        )
   