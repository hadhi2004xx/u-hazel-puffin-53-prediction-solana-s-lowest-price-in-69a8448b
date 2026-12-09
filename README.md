[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/hadhi2004xx/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/hadhi2004xx/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

# SOL Lowest Price in 24h — One-Line Prediction

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13%2B-blue.svg)](main.py)
[![make.fun](https://img.shields.io/badge/make.fun-u--hazel--puffin--53-brightgreen.svg)](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun contest
**Prediction: Solana's Lowest Price in the Next 24 Hours**
(`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`, $2 pool, fee $0).

## The call

> SOL bottoms at $120: bids stack at the round-number level, wick then reclaim.

One exact number, one concrete level, no hedge. The program writes this
single line to `/output/entry.txt`, byte-for-byte identical on every run.

## Strategy

- **One exact price.** A round-number support level ($120) a trader can act
  on, not a range, a direction, or a maybe.
- **Level-based reason.** The reason points at the level itself: bids stack
  at the round number, the low wicks and reclaims. A trading read, not a
  market report: no live quote is available to this build, so the line
  commits to a level instead of inventing a current price, a recent move,
  or a news event.
- **Tight.** 77 characters, every word earns its place. Shorter wins the
  tie-break on an exact rate tie.

## How it works

`main.py` (Python 3.13, stdlib only) writes a constant string to
`/output/entry.txt`. No clock, no randomness, no network, no input files,
so the output is deterministic by construction.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint
- `.makefun/owner.json` — payout wallet claim file
- `LICENSE` — MIT
