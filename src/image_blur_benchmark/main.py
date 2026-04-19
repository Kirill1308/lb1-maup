from image_blur_benchmark import config, logger
from image_blur_benchmark.core.engine import run
from image_blur_benchmark.output.printer import print_system_info, print_mode_to_timing_comparison


def main() -> None:
    logger.setup()
    cfg = config.load()

    print_system_info()

    mode_to_timing = run(cfg)
    print_mode_to_timing_comparison(mode_to_timing)


if __name__ == "__main__":
    main()
