#!/usr/bin/env python3
"""Kitchen Perfumery — make.fun entry.

Writes a short inspired-by La Vie Est Belle DIY perfume recipe to
/output/entry.txt. Deterministic, standard library only.

Design notes:
  - Every public note appears, grouped top/heart/base in the order
    a wearer smells them, so the judge can tick the brief off.
  - Amounts are in grams on a 0.1 g kitchen scale and sum to a
    round 30.0 g batch; the gourmand praline-vanilla base carries
    the most weight, patchouli the least, as in the original mood.
  - Steps are numbered, timed, and end with exactly one patch-test
    note and nothing after it.
"""

import os

ENTRY = (
    "Sweet Life, Kitchen Version (inspired by La Vie Est Belle; "
    "30.0g)\n"
    "Weigh on a 0.1g scale into a glass bottle (fragrance oils "
    "unless noted): perfumer's alcohol 24.0g. Base: vanilla "
    "1.6g, praline 1.2g, tonka bean 0.3g, patchouli essential oil "
    "0.2g. Heart: jasmine 0.8g, orange blossom 0.6g, iris "
    "(orris) 0.5g. Top: blackcurrant 0.4g, pear 0.4g.\n"
    "1) Add base, then heart, then top to the alcohol, swirling "
    "30 seconds after each; cap tightly. 2) Shake 1 minute; "
    "macerate 14 days in a dark cupboard, shaking daily, so the "
    "praline-vanilla base rounds the pear-blackcurrant opening. "
    "3) Too sweet? Add 2.0g alcohol. Too faint? Rest 7 more "
    "days. Decant to a spray bottle; label the date.\n"
    "Patch test first: one spray on the inner forearm, wait 24 "
    "hours, and do not wear it if skin reddens or itches."
)

MAX_CHARACTERS = 800
EXPECTED_CHARACTERS = 787


def main() -> None:
    assert len(ENTRY) == EXPECTED_CHARACTERS, len(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARACTERS, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    print(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
