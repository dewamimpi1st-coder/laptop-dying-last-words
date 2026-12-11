#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

make.fun entry (program/v1). Writes one fixed line -- the dying laptop's
last words -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output in the
grader sandbox). The line is fixed, not random, so every run produces
byte-identical output.

Why this line: it is unmistakably a dying laptop speaking (battery at 1%,
charger left at home), the voice is bitter and sarcastic rather than
generic, and the punchline lands last on a concrete, specific detail --
the owner opening tab 48 while the machine dies. No setup, no backstory.
"""

import os
from pathlib import Path

LINE = "Save your tears. At 1%, charger at home, you opened tab 48."

# Bounty gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only whitespace, on a single line.
MIN_CHARS = 1
MAX_CHARS = 120


def check_gate(line: str) -> None:
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    check_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    # No trailing newline: the file is exactly the line.
    out_file.write_text(LINE, encoding="utf-8")
    out_file.chmod(0o644)


if __name__ == "__main__":
    main()
