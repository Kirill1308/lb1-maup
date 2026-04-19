from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from typing import Callable

from image_blur_benchmark.core.models import Task, Result
from image_blur_benchmark.core.blur import apply_blur

Runner = Callable[[list[Task]], list[Result]]

_REGISTRY: dict[str, Runner] = {}


def register(name: str):
    def decorator(fn: Runner) -> Runner:
        _REGISTRY[name] = fn
        return fn

    return decorator


def get(name: str) -> Runner:
    if name not in _REGISTRY:
        available = ", ".join(_REGISTRY)
        raise KeyError(f"Unknown runner '{name}'. Available: {available}")
    return _REGISTRY[name]


@register("sequential")
def _sequential(tasks: list[Task]) -> list[Result]:
    return [apply_blur(t) for t in tasks]


@register("threads")
def _threads(tasks: list[Task]) -> list[Result]:
    with ThreadPoolExecutor() as pool:
        return list(pool.map(apply_blur, tasks))


@register("processes")
def _processes(tasks: list[Task]) -> list[Result]:
    with ProcessPoolExecutor() as pool:
        return list(pool.map(apply_blur, tasks))
