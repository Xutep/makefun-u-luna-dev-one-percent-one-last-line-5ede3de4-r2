"""One Percent, One Last Line: the phone's final words at 1% battery."""

import os
from pathlib import Path

LINE = "At 1%, fading after 8,000 lunch photos, I die as I lived: ignored until you need me."
OUTPUT_NAME = "entry.txt"


def validate_line(line):
    if not 1 <= len(line) < 160:
        raise ValueError("LINE must be 1 to 159 characters")


def main():
    validate_line(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
