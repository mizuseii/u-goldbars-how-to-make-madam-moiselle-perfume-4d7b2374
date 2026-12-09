#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun program/v1 entry.

Writes one short DIY recipe for making Madam Moiselle perfume at home,
an original 'inspired by' recreation from its public notes, to
/output/entry.txt. Deterministic, no network, no randomness: the same
bytes on every run. The recipe is a single fixed string, so there is no
input to validate and no way for two runs to differ.
"""

import os

LINE = (
    "DIY Madam Moiselle: 20% oils in alcohol \u2014 orange, mandarin, "
    "bergamot, orange blossom; Turkish rose, jasmine, ylang ylang, "
    "mimosa; patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4 wks dark and cool. Patch-test first. Bright citrus, "
    "lush rose, warm vanilla-musk."
)

# All 14 scent notes the recipe must name; the coverage guard in main()
# refuses to write an entry that drops any of them.
NOTES = (
    "orange",
    "mandarin",
    "bergamot",
    "orange blossom",
    "Turkish rose",
    "jasmine",
    "ylang ylang",
    "mimosa",
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line must be 1-280 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    missing = [note for note in NOTES if note not in text]
    assert not missing, f"entry missing scent notes: {missing}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
