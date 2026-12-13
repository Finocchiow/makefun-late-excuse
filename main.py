#!/usr/bin/env python3
"""Entry for: One Line: The Funniest Excuse for Being Late.

The excuse works by status reversal, not by a list of mishaps: a stopped
elevator is ordinary, but being detained by an impromptu election is not.
The specific 7:48 time makes it sound like a report, and the final clause
turns the delay into an unwanted promotion. No second punchline:
the speech request already closes the joke.
"""

import os
from pathlib import Path

LINE = (
    "The 7:48 elevator stopped between floors, and I could not leave "
    "until the other three passengers finished electing me mayor and "
    "asking for a speech."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"gate is 1-200 characters, got {len(LINE)}"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"entry.txt written ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
