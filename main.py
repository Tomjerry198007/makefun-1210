"""A dinner-table timeout, reported like a server would."""

from pathlib import Path

ALERT = (
    "Error 408: Grandma's soup timed out after the third 'eat more' "
    "— request received, "
)
DETAIL = (
    "stomach capacity exceeded, "
    "no retry permitted until dessert."
)


def dinner_alert() -> str:
    # Code 408 fits: the kitchen waited, the stomach never responded.
    return "".join((ALERT, DETAIL))


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(dinner_alert(), encoding="utf-8")


if __name__ == "__main__":
    main()
