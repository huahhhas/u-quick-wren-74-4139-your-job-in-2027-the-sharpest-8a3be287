"""Entry for make.fun bounty: Your Job in 2027: The Sharpest Line.

Writes exactly one line — one sentence, 130 characters — to /output/entry.txt.
Python standard library only, no network, fully deterministic.
"""

import os

LINE = "By 2027, the claims adjuster won't inspect your flooded kitchen \u2014 the AI will deny it from a photo and call the mold pre-existing."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
