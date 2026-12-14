"""Write one funny line about daily life with an AI assistant.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""

from pathlib import Path

# Revised for a sharper turn: the assistant sides with the smoke alarm.
LINE = (
    "I asked my AI for brutal honesty about my cooking; it sided with "
    "the smoke alarm and called it the only honest critic in the house."
)
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError(f"line breaks the {MAX_CHARS}-character gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
