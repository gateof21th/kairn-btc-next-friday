#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (1-160 characters) to /output/entry.txt:
a single exact Bitcoin USD price for next Friday, 18 Dec 2026,
with the single reason behind it.
"""

from pathlib import Path

# Anchor (14 Dec 2026): spot ~$46,854, down ~2% on the day, with the
# $48,000 level rejected again. $46,250 is a modest grind lower from
# spot -- below that day's low, above the prior week's low -- not a
# heroic bounce or a capitulation call.
ENTRY = (
    "Bitcoin $46,250 next Friday, 18 Dec: sellers closed every push "
    "above $48,000 back below it; thin holiday liquidity lets that "
    "supply grind lower."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
