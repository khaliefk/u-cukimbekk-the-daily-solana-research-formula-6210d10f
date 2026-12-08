# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/khaliefk/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/khaliefk/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Bounty: https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## Formula

A six-step daily Solana research loop:

1. At 06:50 UTC the loop pulls whale and holder data from Helius, price and slippage from Jupiter, OHLCV and liquidity from Birdeye, new pairs from DexScreener, and mentions from X.
2. At 07:00 the data lands in Postgres. Tokens are dropped when liquidity is under $50k, age is under 2 hours, the top 10 holders own over 60%, mint/freeze authority is still on, or LP is neither locked nor burned. Missing safety data drops the token (fail-closed); a missing signal scores 0.
3. A 100-point score rewards 24h volume at least 3x the 7-day median (30), whale net buying of at least $25k (25), a move of at least +8% with slippage under 2% (20), 24h mentions up 150% versus the 7-day median (15), and liquidity up 20% versus 24h ago (10). Action starts at 70.
4. Claude Sonnet writes thesis, risk, invalidation, and source links only for tokens that pass. A 07:15 digest follows, with rescans at 13:00 and 19:00 and watchlist removal below 50. Each alert logs its T+24h PnL and outcome label so cutoffs get retuned from results.
5. Telegram and Discord alerts fire at score 70 or on whale net buying of at least $100k. Token-plus-signal dedupe runs for 6 hours, alerts cap at 12 per day, and 23:00-06:00 stays muted except for scores of 90 or more.
6. Rate limits cap Helius at 10, Birdeye at 5, and X at 1 request per second. HTTP 429/5xx responses retry three times with backoff following the 429 headers, last-good data caches for 15 minutes, data stale over 30 minutes raises a DATA-GAP alert, and daily cost caps at $5 with cost logging.

## Run

```sh
python3 main.py
```

The program writes the entry to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is unavailable.

## Output

- File: `/output/entry.txt`
- Encoding: UTF-8
- Characters: 596
- Gate: 1 to 600 characters
