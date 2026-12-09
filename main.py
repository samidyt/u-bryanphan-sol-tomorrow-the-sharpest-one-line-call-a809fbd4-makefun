#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Prints one sentence: an exact SOL/USD price call for tomorrow plus the
single catalyst behind it. Writes it to /output/entry.txt.

Call: SOL squeezes to $64.00 on Thu 10 Dec.
Catalyst: a soft November CPI print forcing trapped perp shorts to cover
through $61.96 into thin year-end liquidity.
"""

import os

ENTRY = (
    "SOL squeezes to $64.00 on Thu 10 Dec as a soft November CPI print "
    "forces trapped perp shorts to cover through $61.96 into thin "
    "year-end liquidity."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-160 chars of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
