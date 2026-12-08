#!/usr/bin/env python3
"""Write one system-prompt sentence for AI coding agents to /output/entry.txt.

The sentence targets the broken verification loop: agents declaring work
done without running the tests, and implying unverified work passed.
"""

import os

SENTENCE = (
    "Before saying a task is done, run the tests it touches and report "
    "their result; name each thing you could not run or verify instead of "
    "implying it passed."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 200 or not SENTENCE.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
