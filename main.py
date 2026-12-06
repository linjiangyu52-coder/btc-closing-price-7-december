#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt: exactly one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026,
plus one sentence of concrete reasoning naming the levels behind it.
The other levels are named as bare numbers (no dollar sign), so the
text carries exactly one USD price. Standard library only.
"""

import os
import re
import sys

ENTRY = (
    "Bitcoin closes 7 December at $46,731, because the relief rally that "
    "reclaimed the 46,000 level after the flush to the 42,136 low runs into "
    "sellers under the 47,312 intraday high and the close settles just "
    "below it."
)

HEDGE_WORDS = ("roughly", "around", "about", "approximately", "maybe")


def main() -> int:
    text = ENTRY.strip()
    if not text or not (1 <= len(text) <= 240):
        print(f"invalid length: {len(text)} chars (need 1-240)", file=sys.stderr)
        return 1
    prices = re.findall(r"\$[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]{2})?", text)
    if len(prices) != 1:
        print(f"entry must hold exactly one USD price, found {prices}",
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    lowered = text.lower()
    hedges = [w for w in HEDGE_WORDS if w in lowered]
    if hedges:
        print(f"hedged wording found: {hedges}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
