#!/usr/bin/env python3
"""Write the one unsent line to /output/entry.txt, enforcing the sealed gate."""
import os
import sys
from pathlib import Path

LINE = "You said there was no budget for my raise; 3 weeks later you spent $4,000 on a pink neon logo for reception. I walk past my raise every morning now — it glows."


def validate(text: str) -> str:
    """Guard: exactly one line, 1-200 characters, not blank, no trailing newline."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text, not only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline characters")
    if text != text.rstrip("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    return text


def main() -> int:
    out = Path(os.environ.get("OUTPUT_PATH") or (sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(validate(LINE).encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
