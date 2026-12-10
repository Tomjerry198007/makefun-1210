"""Why the office printer now has editorial standards."""

from pathlib import Path

CAUSE = (
    "It printed my resignation letter once, "
    "got attached to the drama, "
)
EFFECT = (
    "and now refuses anything less emotional "
    "than a payslip."
)


def printer_excuse() -> str:
    # Not a jam, not toner: the machine simply developed taste.
    return "".join((CAUSE, EFFECT))


def main() -> None:
    place = Path("/output/entry.txt")
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(printer_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
