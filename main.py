"""Entry for make.fun: The Worst Sentence in a Code Review.

Writes exactly one line (93 characters) to /output/entry.txt.
Deterministic, no network, no randomness, no time dependence.
"""

import os

LINE = "I marked all your review comments resolved without changing anything, can you approve it now?"


def main():
    # Gate requires 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
