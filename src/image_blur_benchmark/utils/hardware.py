import platform

from psutil import virtual_memory, disk_usage, cpu_count, cpu_freq

GB = 1024 ** 3


def cpu_info() -> str:
    brand = platform.processor() or platform.machine()
    physical = cpu_count(logical=False)
    logical = cpu_count(logical=True)
    freq = cpu_freq()
    freq_str = f"{freq.max:.0f} МГц" if freq else "Н/Д"
    return f"{brand} ({physical} ядер, {logical} потоків, {freq_str})"


def ram_info() -> str:
    ram = virtual_memory()
    return f"Всього: {ram.total / GB:.1f} ГБ, Доступно: {ram.available / GB:.1f} ГБ"


def disk_info() -> str:
    disk = disk_usage("/")
    return f"Всього: {disk.total / GB:.1f} ГБ, Вільно: {disk.free / GB:.1f} ГБ"
