import os
from pathlib import Path

LINE = "At 1%, fading after 8,000 lunch photos, I die as I lived: ignored until you need me."


def main():
    if not 1 <= len(LINE) < 160:
        raise ValueError("LINE must be 1 to 159 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
