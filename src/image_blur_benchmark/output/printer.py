import platform

from rich.console import Console
from rich.table import Table

from image_blur_benchmark.utils.hardware import cpu_info, ram_info, disk_info

_console = Console(force_terminal=True)


def print_system_info() -> None:
    table = Table(title="Технічні характеристики системи")
    table.add_column("Параметр")
    table.add_column("Значення")

    table.add_row("ОС", f"{platform.system()} {platform.release()}")
    table.add_row("Python", platform.python_version())
    table.add_row("CPU", cpu_info())
    table.add_row("RAM", ram_info())
    table.add_row("Диск", disk_info())

    _console.print(table)
    _console.print()


def print_mode_to_timing_comparison(timings: dict[str, float]) -> None:
    baseline = next(iter(timings.values()))

    table = Table(title="Порівняльна таблиця результатів")
    table.add_column("Метод")
    table.add_column("Час (сек)", justify="right")
    table.add_column("Прискорення", justify="right")

    for label, elapsed in timings.items():
        speedup = baseline / elapsed if elapsed > 0 else 0
        table.add_row(label, f"{elapsed:.4f}", f"{speedup:.2f}×")

    _console.print(table)
