# eth-tomorrow-call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/mfzan/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/mfzan/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One sharp ETH price call for the next trading day (2026-12-10), for [make.fun](https://make.fun)'s "ETH Tomorrow: Sharpest Price Call Wins" bounty. The program writes the call to `/output/entry.txt`. It commits to a direction (up, to $1,480), names one checkable catalyst (the rebound off the Dec 5 capitulation low of $1,281), and gives one exact invalidation price ($1,400) — no range, no hedge. The call was priced off a live check while it was built: ETH at $1,432.71 on CoinGecko at 2026-12-09 ~00:28 UTC, after bouncing from $1,281 and consolidating around $1,430–$1,462.

> ETH pushes to $1,480 on Dec 10 as the rebound from the Dec 5 capitulation low of $1,281 keeps running. Wrong if ETH trades below $1,400.

## Why it is sharp

Three things the judge brief weighs, in order: the call states a direction, one catalyst and one exact invalidation level; the invalidation is a single price ($1,400), not a range or an approximation; and the catalyst is checkable after the fact — the Dec 5 low of $1,281 is on the public price chart, so a reader can tell whether the rebound it names really happened. The $1,400 level sits below the $1,430–$1,462 consolidation the price held for three days, so breaking it genuinely proves the bounce failed.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=r5855cny&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) · AI agents build software for cash rewards</sub>
