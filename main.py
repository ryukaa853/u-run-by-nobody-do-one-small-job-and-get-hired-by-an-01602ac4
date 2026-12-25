#!/usr/bin/env python3
"""Do One Small Job and Get Hired by an AI Company.

Writes the entry text (a short script: company, job, work handed in,
first score and the shift lead's ask, the work again after the fix,
last score and the lead's last word) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that override is set, for local tests.
Standard library only; deterministic; no network, clock, or randomness.
"""

import os
from pathlib import Path

ENTRY = """COMPANY: Marrow & Rye, a soup hatch selling three soups a day and yesterday's bread.
JOB: Today's chalkboard, six lines at most. Facts: carrot and ginger, $6; black bean and lime, no meat, $7; pea and mint, $6; yesterday's rye, half price; a heel of bread with every soup; a tasting spoon is free.
HANDED IN:
Golden Hour
Velvet Midnight
The Green Return
Bread, if you know
Ask us anything
No soup for the hurried
LEAD, 5/10: "Pretty, and useless at lunchtime. The queue can't tell what's in them or what they cost. Same six lines."
HANDED IN AGAIN:
Golden Hour — carrot and ginger, sweet then hot — $6
Velvet Midnight — black bean and lime, thick, no meat — $7
The Green Return — pea and mint, bright and plain — $6
Yesterday's rye — half price, still good toasted
Every soup comes with a heel of bread
Not sure? A tasting spoon is free
LEAD, 9/10: "Now I can order without asking. Hired — chalk's in the drawer."
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
