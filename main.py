"""A Sunday postcard, delivered as one line of fiction."""

from pathlib import Path

OPENING = (
    "Every Sunday, retired postman Old Chen delivered one blank postcard "
    "to the house his wife had left in 1987, "
)
REPLY = (
    "until the new tenant wrote back: "
    "'She told me to tell you the soup was never too salty.'"
)


def tiny_story() -> str:
    # Habit first, answer last: the turn sits in the final clause.
    return "".join((OPENING, REPLY))


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(tiny_story(), encoding="utf-8")


if __name__ == "__main__":
    main()
