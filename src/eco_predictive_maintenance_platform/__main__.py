"""Run a synthetic equipment assessment."""

from . import Reading, assess


def main() -> None:
    print(assess(Reading(vibration_mm_s=6.0, temperature_c=78.0)))


if __name__ == "__main__":
    main()
