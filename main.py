#!/usr/bin/env python3
"""Write the competition artifact: one sentence, one unpopular truth.

Reads the line from entry.txt beside this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt), with no trailing
newline so the file is the sentence and nothing else. Byte-identical on
every run: fixed source, no clock, no randomness, no network.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_entry():
    """Return the single sentence, stripped of any stray edge whitespace."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def main():
    line = load_entry()

    # The gate: UTF-8, 1-200 characters, not only whitespace. One sentence.
    if not line or len(line) > 200:
        sys.exit("entry must be 1-200 characters of non-blank text")
    if "\n" in line:
        sys.exit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()
