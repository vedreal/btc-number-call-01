#!/usr/bin/env python3
"""Call the Bitcoin number: write one price call to /output/entry.txt.

Chosen call (see candidates.md, C1, scored 24/25 against the judge rubric):
Bitcoin $41,500 at 00:00 UTC 8 December 2026, because $1.25B of ETF
outflows in two days plus Metaplanet freeing 15% of its holdings for sale
leaves no buyer to absorb post-capitulation supply, so price grinds $1,800
lower from $43,300. Deterministic, no network, no input data.
"""

import os

ENTRY = (
    "Bitcoin $41,500 at 00:00 UTC 8 December 2026: after $1.25B of ETF "
    "outflows in two days and Metaplanet freeing 15% of its holdings for "
    "sale, no buyer steps in to absorb the post-capitulation supply, so "
    "price grinds $1,800 lower from $43,300."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-280 chars.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
