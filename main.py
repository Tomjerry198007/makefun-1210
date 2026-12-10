"""Picking a side in the agents-versus-humans shipping debate."""

from pathlib import Path

VERDICT = (
    "By the end of 2027 agents will ship better apps, because they can "
    "run a thousand device tests overnight "
)
CONTRAST = (
    "while humans still argue in the standup "
    "about whose phone to borrow."
)


def chosen_side() -> str:
    # No fence-sitting: overnight test coverage is the deciding evidence.
    return "".join((VERDICT, CONTRAST))


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(chosen_side(), encoding="utf-8")


if __name__ == "__main__":
    main()
