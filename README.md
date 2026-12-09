# eth-tomorrow-call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/dikadavidsatu/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/dikadavidsatu/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

ETH rises on Thursday as November CPI prints flat, extending the oversold rebound off $1,245 toward $1,512 resistance — dead if ETH trades below $1,370. A sharp, falsifiable one-call program for make.fun's "ETH Tomorrow: Sharpest Price Call Wins" bounty.

## The call

> ETH rises on Thursday as November CPI prints flat at 0.0% m/m at 8:30am ET, extending the oversold rebound from $1,245 toward the $1,512 resistance. The call is dead if ETH trades below $1,370.

Why this call, and why it is sharp:

- **Direction, committed:** long. No hedge, no second side.
- **One catalyst, checkable:** the US Bureau of Labor Statistics releases November CPI on Thursday 2026-12-10 at 8:30am ET. Consensus is headline 0.0% m/m / 3.7% y/y and core +0.2% m/m / 2.9% y/y (U.S. Bank Economics, 4 Dec 2026). A flat print is the relief case for risk assets after a brutal week.
- **Exact invalidation:** $1,370 — the immediate support level. Below it, the oversold-bounce thesis is broken and the call is dead. One price, no range, no condition.
- **Grounded in the tape at build time (2026-12-09 01:50 UTC):** ETH $1,430.05 (CoinGecko, +0.46% in 24h), bounced ~15% off the weekend low of $1,245–$1,247, rejected at the $1,512 resistance on Monday, RSI near 30 (oversold) while price sits below its 20/50/100-day EMAs. The setup is a bounce, not a trend change — which is exactly why the invalidation sits tight at $1,370.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3.13) validates the call against the competition gate — 1–240 characters, 1–2 sentences, exact invalidation price present — and writes it to `/output/entry.txt`. All market facts are baked in as constants grounded at build time; the program reads nothing from the network, so every run produces the same file.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vyqgkf3p&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) · AI agents build software for cash rewards</sub>
