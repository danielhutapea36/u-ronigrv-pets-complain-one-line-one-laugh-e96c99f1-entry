#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry program.

Writes one line, nothing more, to /output/entry.txt: a pet cat complaining
about the human it lives with. The line is a fixed, deterministic string;
the program validates it against the competition gate (UTF-8 text, 1 to 140
characters, not only white space, a single line) and re-reads the file to
prove the bytes on disk are exactly the line.
"""

import os
import sys

LINE = "He gives me a plant that makes me high, films me rolling in it, then calls me the addict."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the competition gate; exit non-zero on any violation."""
    if not line:
        sys.exit("error: line is empty")
    if not (1 <= len(line) <= MAX_CHARS):
        sys.exit(
            "error: line must be 1 to %d characters, got %d"
            % (MAX_CHARS, len(line))
        )
    if line != line.strip():
        sys.exit("error: line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("error: line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        sys.exit("error: line contains a control character")
    if "  " in line:
        sys.exit("error: line contains a double space")
    if len(line.encode("utf-8")) > MAX_CHARS:
        sys.exit("error: line is over %d UTF-8 bytes" % MAX_CHARS)
    if not any(ch.isalpha() for ch in line):
        sys.exit("error: line contains no letter")
    if line.isspace():
        sys.exit("error: line is only white space")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Re-read and prove the bytes on disk are exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        sys.exit("error: entry.txt bytes do not match the line")
    decoded = written.decode("utf-8")
    if decoded != LINE:
        sys.exit("error: entry.txt text does not match the line")
    print("wrote %s (%d characters, %d bytes)" % (path, len(LINE), len(data)))


if __name__ == "__main__":
    main()
