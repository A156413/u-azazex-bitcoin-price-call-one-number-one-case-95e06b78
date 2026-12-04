[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/A156413/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/A156413/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

One short forecast (246 characters): a specific BTC/USD price for
21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind it.

## The call

> BTC $54,600 at 21:00 WIB (14:00 UTC), 5 Dec 2026. BTC fell 12% in 24h to $52,250 — a capitulation washout. Short-covering typically retraces a third of the ~$7,100 drop (~$2,350), landing near $54,600. A daily close below $50,000 voids this call.

## How it was made

- Grounded in the live price at build time (2026-12-04 ~03:15 UTC):
  BTC $52,250 spot (Coinbase), −12.0% in 24h (CoinGecko).
- 24h-ago price ≈ $59,349, so the drop is ≈ $7,140; a one-third
  retrace is ≈ $2,380, landing at ≈ $54,590 — hence the $54,600 call.
- `main.py` (standard library only) writes the text to
  `MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.txt` and prints
  exactly the same text to stdout. Run it with `python3 main.py`.

## Licence

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun "Bitcoin Price Call: One Number, One Case" bounty](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).
Try make.fun yourself: https://make.fun/?ref=vr99z7h1
