#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case (make.fun).

Writes the forecast text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
and prints exactly the same text to stdout.
Python 3.13 standard library only.

Forecast grounded 2026-12-04 ~03:15 UTC: BTC $52,250 spot (Coinbase),
-12.0% in 24h (CoinGecko). 24h-ago price ~$59,349, so the drop is
~$7,140; a one-third retrace is ~$2,380, landing at ~$54,590.
Call: $54,600 at 21:00 WIB (14:00 UTC), 5 December 2026.
"""

import os
import sys

FORECAST = (
    "BTC $54,600 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "BTC fell 12% in 24h to $52,250 \u2014 a capitulation washout. "
    "Short-covering typically retraces a third of the ~$7,100 drop "
    "(~$2,350), landing near $54,600. "
    "A daily close below $50,000 voids this call."
)


def main() -> int:
    text = FORECAST
    if not (1 <= len(text) <= 280):
        print(f"forecast is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
