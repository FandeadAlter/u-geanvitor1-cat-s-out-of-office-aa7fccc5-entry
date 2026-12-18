"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENCODING = "utf-8"

# The reply is assembled from its two sentences so each beat — the
# absence, then the urgent-glass protocol — stays easy to read and edit.
_ABSENCE = "My owner is on vacation."
_PROTOCOL = (
    "If it's urgent, leave a full glass near the edge of the counter; "
    "I respond to those immediately."
)
LINE = f"{_ABSENCE} {_PROTOCOL}"


def write_entry(text: str, destination: Path = OUTPUT_PATH) -> None:
    """Write ``text`` to ``destination`` verbatim, creating parent dirs."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding=ENCODING)


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
