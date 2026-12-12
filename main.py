#!/usr/bin/env python3
"""Write the instant noodles' one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "One star: my steam fogged his glasses at 2:13 a.m., four seconds where "
    "the blinking cursor couldn't find him — the best four seconds of his "
    "week, and he ate the only witness."
)


def main() -> None:
    assert len(LINE) <= 199, f"line too long: {len(LINE)} chars"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable.
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
