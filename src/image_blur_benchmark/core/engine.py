from __future__ import annotations

import logging
import time

from image_blur_benchmark.core.models import AppConfig, ModeConfig, Task
from image_blur_benchmark.core.runners import get

logger = logging.getLogger(__name__)


def _build_tasks(cfg: AppConfig, mode: ModeConfig) -> list[Task]:
    output_dir = cfg.output_dir / mode.runner
    sources = [src for fmt in cfg.formats for src in cfg.source_dir.glob(fmt)]
    return [
        Task(source=src, destination=output_dir / src.name, blur_radius=cfg.blur_radius)
        for src in sources
    ]


def run(cfg: AppConfig) -> dict[str, float]:
    timings: dict[str, float] = {}

    for mode in cfg.modes:
        tasks = _build_tasks(cfg, mode)
        runner = get(mode.runner)

        logger.info("Запуск: %s — %d зображень", mode.label, len(tasks))

        start = time.perf_counter()
        results = runner(tasks)
        elapsed = time.perf_counter() - start

        ok = sum(1 for r in results if r.ok)
        logger.info("Завершено: %s — %d/%d успішно (%.2fs)\n", mode.label, ok, len(results), elapsed)

        timings[mode.label] = elapsed

    return timings
