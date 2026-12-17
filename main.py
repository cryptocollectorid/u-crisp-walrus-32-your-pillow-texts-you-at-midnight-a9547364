#!/usr/bin/env python3
"""Write one funny midnight text from a pillow to its sleeper."""

import os
from pathlib import Path

ENTRY = (
    "we need to talk. I held your head through the breakup, the flu, "
    "and that haircut, and you still introduce me as 'the spare one'."
)


def validate(text: str) -> None:
    """Gate the entry before it is written.

    Reject anything that is not a single clean line: empty or
    whitespace-only text, leading/trailing whitespace, control
    characters (including newlines, carriage returns and tabs),
    text longer than 140 characters, or text not ending in a period.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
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
