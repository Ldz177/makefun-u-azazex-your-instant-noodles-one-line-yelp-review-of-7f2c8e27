#!/usr/bin/env python3
"""Write the instant noodles' one-line Yelp review to /output/entry.txt.

Joke construction (picked from 47 candidates; see dev/candidates.md):
the packet is the only thing hiding him from his own blinking cursor,
so the steam is a kindness — and "ate the only witness" turns that
kindness into a one-star review the owner tried to suppress. One scene,
one payoff, funniest clause last.
"""

import os

MAX_CHARS = 199

LINE = (
    "One star: my steam fogged his glasses at 2:13 a.m., four seconds where "
    "the blinking cursor couldn't find him — the best four seconds of his "
    "week, and he ate the only witness."
)


def write_entry() -> str:
    """Write LINE to /output/entry.txt, falling back to the cwd locally."""
    for out_dir in ("/output", os.getcwd()):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the cwd")


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line too long: {len(LINE)} chars"
    path = write_entry()
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
