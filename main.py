"""Last Cookie Excuse: A One-Line Comedy Bout entry.

An excuse for eating the last Christmas cookie, family-friendly,
with the backup tin arriving right on cue.
"""

import os

LINE = (
    "I took the last cookie hostage so the family would finally "
    "negotiate; Grandma immediately produced the backup tin."
)

LIMIT = 120


def check(line):
    # Gate is 1-120 UTF-8 characters, one line, not only whitespace.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("excuse must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
