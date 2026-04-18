from image_blur_benchmark import config, logger
from image_blur_benchmark.core.engine import run
from image_blur_benchmark.output.printer import print_system_info, print_timings


def main() -> None:
    logger.setup()

    print_system_info()

    cfg = config.load()

    timings = run(cfg)

    print_timings(timings)


if __name__ == "__main__":
    main()
