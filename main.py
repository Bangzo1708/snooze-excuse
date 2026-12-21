#!/usr/bin/env python3
"""Write one sleepy excuse for hitting snooze.

The whole entry is a single English sentence: a half-awake person
begging their alarm for five more minutes because the dream they
were in the middle of had reached a genuinely important question.
"""

import os
from pathlib import Path


def excuse_line() -> str:
    """Return the one-line excuse, exactly as it should be read."""
    return (
        "Please, five more minutes — the penguins in my dream were "
        "just about to tell me why they needed my passport."
    )


def output_file() -> Path:
    """Pick where entry.txt goes without touching /output itself.

    In the grader, /output already exists and belongs to someone
    else, so it must never be created, removed, or chmodded here.
    Locally (no /output), fall back to an output folder in the cwd.
    """
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path.cwd() / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def write_entry() -> Path:
    """Write the excuse as UTF-8 text with a single trailing newline."""
    target = output_file()
    target.write_text(excuse_line() + "\n", encoding="utf-8")
    # Only the file we just created gets its permissions set.
    os.chmod(target, 0o644)
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
