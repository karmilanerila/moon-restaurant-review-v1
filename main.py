#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The sentence packs the whole brief into one breath: a verdict
(four stars), a complaint (soup that will not stay in its bowl),
a recommendation (book the window seat, hold your bowl), the
atmosphere (a crater dining room under the Earthrise), and the
bill (forty dollars charged for the very air breathed while
chasing the soup). One concrete mechanism carries the joke: the
waiter bills the diner for the oxygen used chasing lunch.
"""

import os

SCENE = "The waiter seated me in a crater, served soup that floated off the spoon"
BILL = "charged me $40 for the air I breathed chasing it"
VERDICT = "and still earned four stars for the Earthrise"
ADVICE = "book the window seat and hold your bowl"

REVIEW = "%s, %s, %s \u2014 %s." % (SCENE, BILL, VERDICT, ADVICE)

MAX_CHARS = 240


def validate(text):
    """Zero-defect pre-check: one sentence, 1-240 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("review must be 1-240 characters, got %d" % len(text))
    if text.strip() != text or not text:
        raise ValueError("review must not be blank or padded")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("review must be exactly one sentence")
    if "  " in text or "!" in text or "?" in text:
        raise ValueError("review must be one clean declarative sentence")
    if "\u2014" not in text or "$40" not in text or "four stars" not in text:
        raise ValueError("review lost its verdict, bill or turn")
    return text


def main():
    text = validate(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
