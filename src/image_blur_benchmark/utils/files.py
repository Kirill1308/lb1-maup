from pathlib import Path


def count_images(directory: Path, formats: list[str]) -> int:
    return sum(1 for fmt in formats for _ in directory.glob(fmt))


def total_size(directory: Path, formats: list[str]) -> int:
    """Total size in bytes of all matching images."""
    return sum(
        src.stat().st_size
        for fmt in formats
        for src in directory.glob(fmt)
    )


def format_size(size_bytes: int) -> str:
    """Human-readable file size."""
    for unit in ("Б", "КБ", "МБ", "ГБ"):
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} ТБ"
