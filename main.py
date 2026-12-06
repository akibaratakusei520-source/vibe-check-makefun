#!/usr/bin/env python3
"""Vibe Check — make.fun entry.

Writes one line naming the vibe this codebase gives off to
/output/entry.txt.

The line is about this very repo: a single main.py whose whole job
is writing a joke about itself, then carefully setting the file to
0644, like a butler straightening a tie nobody will ever see.
"""

import os

LINE = (
    "My codebase is one Python file whose entire job is writing a "
    "joke about itself to /output/entry.txt, then setting the file "
    "to 0644 like a butler straightening a tie nobody will ever see."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not only white space.
MAX_CHARS = 199


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    if not (1 <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        raise ValueError(
            "entry line must be 1-%d non-blank characters, got %d"
            % (MAX_CHARS, len(LINE))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
