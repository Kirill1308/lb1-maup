import logging

from rich.console import Console
from rich.logging import RichHandler

console = Console()


def setup() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(name)s | [%(threadName)s] | [%(processName)s] | %(message)s",
        handlers=[
            RichHandler(
                console=console,
                show_time=True,
                show_path=False,
                markup=False,
            )
        ],
    )
