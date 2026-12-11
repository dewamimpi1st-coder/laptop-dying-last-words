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
import sys
from pathlib import Path

LINE = "Save your tears. At 1%, charger at home, you opened tab 48."

# Bounty gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only whitespace, on a single line.
LIMITS = (1, 120)
FORBIDDEN = ("\n", "\r")
CHUNK = 16


def iter_gate_problems(line):
    """Yield one message per gate rule the line breaks, if any."""
    low, high = LIMITS
    rules = [
        (lambda s: low <= len(s) <= high,
         "line is %d characters, gate needs %d-%d" % (len(line), low, high)),
        (lambda s: bool(s.strip()),
         "line must not be only whitespace"),
        (lambda s: all(mark not in s for mark in FORBIDDEN),
         "line must be a single line"),
    ]
    for predicate, message in rules:
        while not predicate(line):
            yield message
            break


def enforce_gate(line):
    problems = [problem for problem in iter_gate_problems(line)]
    if problems:
        raise ValueError("; ".join(problems))
    return line


class EntryWriter:
    """Owns the output directory and writes the entry in fixed chunks."""

    def __init__(self, directory, text):
        self.directory = Path(directory)
        self.payload = text.encode("utf-8")
        self.path = self.directory / "entry.txt"

    def __enter__(self):
        self.directory.mkdir(parents=True, exist_ok=True)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def write(self):
        # No trailing newline: the file is exactly the line, byte for byte.
        offset = 0
        with open(self.path, "wb") as handle:
            while offset < len(self.payload):
                offset += handle.write(self.payload[offset:offset + CHUNK])
        try:
            os.chmod(self.path, 0o644)
        except OSError:
            pass
        return self.path


def resolve_output_dir(environ):
    configured = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return configured if configured.strip() else "/output"


def main(argv=None):
    text = enforce_gate(LINE)
    with EntryWriter(resolve_output_dir(os.environ), text) as writer:
        writer.write()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
