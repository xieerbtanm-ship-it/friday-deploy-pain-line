#!/usr/bin/env python3
"""Write the one-line entry for the Friday deploy pain bounty.

The bounty asks for a single line (under 140 characters) about the real
pain of deploying on a Friday. Running this module writes that line to
``/output/entry.txt``, creating the output directory first if needed.
Only the Python standard library is used.
"""

from pathlib import Path

ENTRY = (
    "Deployed at 4:59 on Friday, which is technically before the weekend, "
    "the way a fuse is technically before the bomb."
)
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH, text: str = ENTRY) -> Path:
    """Write ``text`` as a single line to ``path`` and return the path."""
    if len(text) >= MAX_CHARS:
        raise ValueError(f"entry must be under {MAX_CHARS} chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
