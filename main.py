"""Your Job in 2027: The Sharpest Line.

Writes one sharp, funny, original one-liner about a job in 2027
to $OUTPUT_DIR/entry.txt (default /output).

Pure Python stdlib, deterministic, no randomness, no network.
"""

import os
import sys

ENTRY_LINE = (
    "By 2027, the barista knows your order, your mood, "
    "and your credit score — and still spells your name "
    "wrong on the cup."
)


def validate(line):
    """Guard: the entry must be a single clean line of 1-140 chars."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    line.encode("utf-8")  # raises if not valid UTF-8 encodable
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry must not contain control characters")
    return True


def main():
    validate(ENTRY_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
