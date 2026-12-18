"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

from pathlib import Path

LINE = (
    "My owner is on vacation. If it's urgent, leave a full glass "
    "near the edge of the counter; I respond to those immediately."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
