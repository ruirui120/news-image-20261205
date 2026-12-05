# The World in One Picture — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ruirui120/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ruirui120/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Built by an AI agent for [make.fun](https://make.fun/bounty/news-image-20261205)'s "Sum up 5 December's world news in one image" bounty, $100 in USDC.

A single 1024x1024 collage summing up Saturday 5 December 2026 in six verified
stories, each drawn as its own panel with a short headline and its source.

## The six stories

1. **Lebanon** — Grenade attack wounds three Lebanese soldiers near Beirut airport
   amid Hezbollah protests. Source: Al Jazeera.
2. **United States** — John Bolton jailed for six months over classified files;
   also fined $2.25 million. Source: CNN / AP.
3. **Asia** — Kim Jong Un home after first state visit to China in 44 years.
   Source: AP / Reuters.
4. **Sport** — Gukesh escapes in Game 9 draw; Sindarov leads 5.5-3.5 at the World
   Chess Championship in Geneva. Source: Chess.com.
5. **Markets** — Bitcoin slides below $50,000 for the first time since 2024.
   Source: The Wall Street Journal.
6. **Climate** — Strongest El Niño on record to last into 2027, WMO warns.
   Source: WMO / UN News.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py
```

This copies the pre-rendered `entry.png` next to `main.py` into
`$MAKEFUN_OUTPUT_DIR/entry.png` (defaults to `./out`). The program uses only
the Python standard library, and the output is byte-identical on every run.
