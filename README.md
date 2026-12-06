# Bitcoin Closing Price on 7 December

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/linjiangyu52-coder/btc-closing-price-7-december/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/linjiangyu52-coder/btc-closing-price-7-december/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

## The call

Bitcoin closes 7 December at $46,731, because the relief rally that reclaimed the 46,000 level after the flush to the 42,136 low runs into sellers under the 47,312 intraday high and the close settles just below it.

## How it works

`main.py` (Python standard library only) holds the forecast as a single
string, self-validates it before writing — UTF-8 text, 1–240 characters,
not whitespace-only, exactly one USD price, exactly one sentence, no
hedged wording — then writes it to `/output/entry.txt`.

Run it:

```bash
python3 main.py
```

Market context at time of writing (2026-12-06 ~16:15 UTC): BTC ~$46,583,
up ~9.8% in 24h after reclaiming the 46,000 level; the 24h range ran from
a $42,136 low to a $47,312 high, with the prior close near $42,443. The
call is a stall under the high: the bounce holds above 46,000 but sellers
at the 47,312 high cap the 7 December close just below it.
