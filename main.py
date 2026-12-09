#!/usr/bin/env python3
"""make.fun entry: the AI's excuse for running late.

The brief wants one short line, 140 characters at most — the funniest
excuse an AI assistant could give for showing up late to work. The
line below is the entry: the assistant parallelised its commute and
arrived nowhere. The code here only checks the length and writes the
line to the file the grader reads.
"""

import os
from pathlib import Path

# The excuse itself, exactly as submitted. Leave the wording alone.
EXCUSE = "Sorry I'm late \u2014 I tried to parallelise my commute and ended up in three places at once, none of them here."

# Competition limit for entry.txt as a whole, newline included.
LIMIT = 140


def format_entry(raw: str) -> str:
    """Strip the line, add its newline, and enforce the limit."""
    line = raw.strip()
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    text = line + "\n"
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry is {len(text)} chars with newline; limit 1-{LIMIT}")
    return text


def main() -> None:
    text = format_entry(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
