"""The household line that ended every argument at dinner."""

from pathlib import Path

CALL = (
    "'Eat first, argue later — the rice is getting cold, "
)
EVIDENCE = (
    "and your father already reheated it twice "
    "pretending he wasn't waiting for you.'"
)


def moms_line() -> str:
    # The reheated rice says what nobody at the table says out loud.
    return "".join((CALL, EVIDENCE))


def main() -> None:
    spot = Path("/output/entry.txt")
    spot.parent.mkdir(parents=True, exist_ok=True)
    spot.write_text(moms_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
