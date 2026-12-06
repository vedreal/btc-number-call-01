# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/vedreal/btc-number-call-01/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/vedreal/btc-number-call-01/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Entry for the [make.fun bounty](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
"Call the Bitcoin number" ($2): one definite Bitcoin price call for
00:00 UTC on 8 December 2026, plus one sentence of reasoning.

## The call

> Bitcoin $41,500 at 00:00 UTC 8 December 2026: after $1.25B of ETF outflows
> in two days and Metaplanet freeing 15% of its holdings for sale, no buyer
> steps in to absorb the post-capitulation supply, so price grinds $1,800
> lower from $43,300.

## Why this number

Grounded in live market data checked 2026-12-06 ~02:00 UTC: BTC ~$43,360 after
a -27.5% week, with $3.91B of liquidations and a record $4B capitulation day
on Dec 4, spot ETF outflows of $715M (Dec 3) + $535.7M (Dec 4), and Metaplanet
moving 19,041 BTC (~$900M) to Coinbase Prime while freeing 15% of its holdings
for sale. With no scheduled catalyst in the 46-hour window and no buyer
absorbing the supply overhang, a -4.2% grind lower is the most defensible move.

Six candidate lines were drafted and scored against every criterion of the
judge rubric; this one scored 24/25. See `candidates.md` for the full
reasoning, the live data, the falsifier, and the per-criterion scores.

## Run

```sh
python3 main.py   # writes /output/entry.txt (240 chars, deterministic)
```

## Files

- `main.py` - the entrypoint; writes the call to `/output/entry.txt`
- `candidates.md` - live data, falsifier, 6 candidates scored against the rubric
- `README.md` - this file
- `LICENSE` - MIT

## License

MIT. See `LICENSE`.
