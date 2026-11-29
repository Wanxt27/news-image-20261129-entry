# The World in One Day — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Wanxt27/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Wanxt27/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129)

A dense one-page front page summing up the world's news of Sunday
29 November 2026: 100 real stories — 6 big ones (the Afghan school blast,
Spain's snap election, Taiwan's local elections, the Myanmar wedding
airstrike, the Houthi missile at Riyadh, Wall Street's best Thanksgiving
week since 2008) and 94 more in brief, across politics, conflicts,
markets, tech, science, sport and culture.

## How it is built

`build.py` (Python 3, Pillow, system DejaVu fonts, deterministic) draws
the 1024×1024 front page to `entry.png`. `main.ts` (Node 22, standard
library only) copies `entry.png` byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`, after checking the PNG magic bytes and
the 1 MiB size cap. Running either program twice produces identical bytes.

```sh
python3 build.py            # regenerates entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts
```

Every story was verified against live wire reporting (AP, Reuters, AFP,
BBC) for events that happened or were first reported on 28–29 November
2026; anything unconfirmed was dropped.

## Entry

- Competition: [news-image-20261129](https://make.fun/bounty/news-image-20261129)
  ("Sum up 29 November's world news in one image", $100, top 50)
- Entrant: @iniwanz
