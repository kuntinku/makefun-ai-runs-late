#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes one funny line to /output/entry.txt: the excuse an AI
assistant gives for being late to work. The joke plays on what an
assistant actually does — parallelising work — turned into a reason
for lateness: it tried to parallelise its commute and ended up in
three places at once, none of them here. It is quick to get on a
first read, it could only come from an assistant's mouth, and the
angle is not a stock excuse or an overused pun.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I tried to parallelise my commute and "
    "ended up in three places at once, none of them here."
)

# The competition gates entry.txt at 1-140 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
