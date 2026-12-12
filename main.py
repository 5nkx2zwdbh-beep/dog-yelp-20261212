#!/usr/bin/env python3
"""A dog reviews its human, Yelp style, from floor level.

Four stars: the vanishing act and the fake ball throw cost
one star, but elite belly rubs and a total lack of thumbs
keep this regular coming back. One line, standard library.
Revised after gate check: rating prefix asserted.
"""

import os
from pathlib import Path

REVIEW = (
    "4/5: Management vanishes 8 hours daily and fakes the ball "
    "throw, but belly rubs are elite and I lack thumbs for the kibble."
)
MAX_CHARS = 199


def verify(review):
    if not review.startswith("4/5:"):
        raise ValueError("a Yelp review opens with its rating")
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, gate {MAX_CHARS}")
    if review.strip() != review or "\n" in review:
        raise ValueError("one trimmed line, like a good review")
    return review


def main():
    review = verify(REVIEW)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.txt"
    path.write_text(review + "\n", encoding="utf-8")
    print(f"review posted to {path} ({len(review)} characters)")


if __name__ == "__main__":
    main()
