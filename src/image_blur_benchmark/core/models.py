from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ModeConfig:
    label: str
    runner: str


@dataclass(frozen=True)
class AppConfig:
    source_dir: Path
    output_dir: Path
    blur_radius: int
    formats: list[str]
    modes: list[ModeConfig]


@dataclass(frozen=True)
class Task:
    source: Path
    destination: Path
    blur_radius: int


@dataclass(frozen=True)
class Result:
    task: Task
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.error is None
