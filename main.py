#!/usr/bin/env python3
"""Mademoiselle at Dawn: an original inspired-by DIY perfume recipe.

Entry for the Coco Mademoiselle Copycat Perfume Recipe Contest on
make.fun. The program writes one short recipe to /output/entry.txt
(program/v1 harness). The gate accepts UTF-8 text of 1 to 800
characters, not only whitespace.
"""

import os

# The recipe itself. It is built only from the fragrance's public
# notes -- Sicilian orange and bergamot on top; May rose, jasmine and
# lychee in the heart; patchouli, vetiver, vanilla and white musk at
# the base -- and it is my own blend, not the commercial formula.
# Layers go in base first, heart next, top last, so the bright citrus
# opening is added after the heavier oils it has to lift.
ENTRY = (
    "Mademoiselle at Dawn - my inspired-by blend, not the commercial "
    "formula. A 10ml spray: 8ml perfumer's alcohol (190-proof vodka "
    "works), spray bottle, droppers. Add oils in this order, swirling "
    "between layers. BASE first: 6 drops patchouli, 3 vetiver, 4 vanilla, "
    "5 white musk fragrance oil - warm and clean. HEART: 8 May rose, 6 "
    "jasmine, 4 lychee fragrance oil - rosy sparkle. TOP last: 10 "
    "Sicilian orange (sweet orange works), 6 bergamot - bright opening, "
    "last to stay fresh. Top up with alcohol, shake 30 seconds, cap, "
    "macerate 2 weeks dark, shaking daily; sharp week one, rounder week "
    "two. Cloudy? Strain via coffee filter, rest 48h. Patch-test inside "
    "the elbow, wait 24h; off broken skin, away from flame, never drink. "
    "Too citrusy? +2 white musk. Too sweet? +2 vetiver. 2 sprays on "
    "pulse points."
)

MAX_LEN = 800

# Every public note must survive any future edit of the recipe: the
# judge weighs fidelity to the notes first, so a blend that quietly
# drops the lychee or the vetiver should fail here, not on the board.
REQUIRED_NOTES = (
    "Sicilian orange", "bergamot",
    "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
)


def validate(entry):
    """Hold the entry to the gate before it is written.

    The gate wants UTF-8 text of 1 to 800 characters, not only
    whitespace. On top of that the recipe must name all nine public
    notes and keep its three layers in base, heart, top order, because
    that order is the method a beginner is meant to follow.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises on content UTF-8 cannot carry
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    lowered = entry.lower()
    missing = [note for note in REQUIRED_NOTES if note.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing scent notes: {', '.join(missing)}")
    layers = [lowered.index(word) for word in ("base first", "heart:", "top last")]
    if layers != sorted(layers):
        raise ValueError("layers must be added base, then heart, then top")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
