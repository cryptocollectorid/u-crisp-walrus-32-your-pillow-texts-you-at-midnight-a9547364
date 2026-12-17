#!/usr/bin/env python3
"""Write one funny midnight text from a pillow to its sleeper."""

import os
from pathlib import Path

ENTRY = (
    "we need to talk. I held your head through the breakup, the flu, "
    "and that haircut, and you still introduce me as 'the spare one'."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
