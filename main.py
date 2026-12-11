"""One line excuse entry: a locale decimal comma that billed Mum."""

from pathlib import Path

ENTRY = (
    "It works on my machine because my laptop read 1,5 as one euro "
    "fifty, while production read it as fifteen and charged ten times "
    "over at 9:04 to our first customer, my mother."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
