"""Write one bathroom-mirror note to the output directory.

The note is fixed text: the same single line on every run, with no
network access, no randomness, and nothing read from anywhere else.
It stays within the competition's 140-character limit, newline
included, so the written file is exactly the note plus one newline.

The output directory defaults to ``/output`` and can be overridden
with the ``MAKEFUN_OUTPUT_DIR`` environment variable, which is how
the note is checked locally without touching the real output path.
"""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

NOTE = (
    "Morning, handsome: coffee's on, toothpaste cap's in the sink "
    "again, your hair lost to the pillow \u2014 still my favorite "
    "view. Love you."
)


def main() -> None:
    """Write the fixed note, plus a trailing newline, to entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
