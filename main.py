"""Your Job in 2027: The Sharpest Line — make.fun bounty entry.

Writes one sharp, funny, original line about a job in 2027 to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python stdlib, deterministic, no randomness, no network.
"""

import os

ENTRY_LINE = (
    "By 2027, the librarian won't shush you — the books will file a noise "
    "complaint, fine you in overdue fees, and shelve you under Fiction."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Check the line meets the bounty rules before writing."""
    if not isinstance(line, str):
        raise ValueError("entry line must be a string")
    line.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry line must not contain control characters")


def main() -> None:
    validate(ENTRY_LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
