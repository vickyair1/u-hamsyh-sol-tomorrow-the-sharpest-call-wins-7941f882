[![competition](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/vickyair1/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/vickyair1/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

# SOL Tomorrow: The Sharpest Call Wins

Entry for the [make.fun bounty "SOL Tomorrow: The Sharpest Call Wins"](https://make.fun/c/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882).

## The call

> SOL closes tomorrow at $64.50-$66.00: BTC's $716M ETF outflow and zero SOL ETF flow leave no bid after the $69.90 rejection, and thin Saturday liquidity drifts it toward the $62.31 flush low. A 4h close above $69.90 invalidates the call.

Two sentences, 237 characters. The call was grounded in the live tape on 4 Dec 2026: SOL at $66.85 after fading from the $69.90 rejection, BTC down 6.3% in 24h with $716M of spot ETF outflows on 3 Dec, zero net SOL ETF flow on 2-3 Dec, and the $62.31 flush low from 2 Dec as the downside magnet into thin Saturday liquidity. The invalidation is checkable on any chart: a 4h close above $69.90.

## How it works

`main.py` is deterministic and uses only the Python standard library. It validates the bounty gate (UTF-8, 1-300 characters, one line, one or two sentences, a SOL call for tomorrow with priced levels) and writes exactly the text above to `/output/entry.txt` with no trailing newline. Two runs produce byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun repository owner claim
