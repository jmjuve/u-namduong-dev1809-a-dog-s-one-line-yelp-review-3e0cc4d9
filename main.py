#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

A program/v1 entry: writes one short, funny Yelp review, written by a
dog about the mailman, to /output/entry.txt. The review is one line,
1-200 characters, stars included.
"""

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 The mailman visits every day just to play "
    "chase: he runs, I bark, he drops the good-smelling paper. "
    "Five stars, would chase again \u2014 he never lets me catch him, "
    "so clearly I'm winning."
)


def main() -> None:
    """Write the review to /output/entry.txt."""
    import os

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
