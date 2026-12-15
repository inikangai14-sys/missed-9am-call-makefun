"""Write one excuse line for a missed 9 AM call to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, I was punctual for last week's 9 AM call link "
    "and nodded politely at nobody until 9:07."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
