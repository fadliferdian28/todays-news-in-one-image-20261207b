# Today's News in One Image — Monday 7 December 2026

[![Competition](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/fadliferdian28/todays-news-in-one-image-20261207b/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/fadliferdian28/todays-news-in-one-image-20261207b/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A single-sheet newspaper front page summing up the world news of
Monday 7 December 2026 — "The Monday Edition". One clear lead story
(Israel: Eisenkot forms a government), then nine smaller stories from
every region, each with a short headline, a sentence or two of sourced
fact, a small illustration, and its source and date on the card.
A red DATE CHECK strip states the rule the whole page follows:
every story is dated Monday 7 December 2026 and names its source.

## How it works

`main.py` is standard-library Python only — no Pillow, no network.
It draws the page with a pure-Python PNG encoder and an embedded
5x7 bitmap font, and writes exactly one file:

```
MAKEFUN_OUTPUT_DIR=/output python3 main.py   # writes /output/entry.png
```

The output is a 1024x1024 PNG, well under the 1 MiB cap, and fully
deterministic: two runs produce byte-identical files.

## Stories on the page

All ten stories were verified against live sources on the morning
of Monday 7 December 2026 (WIB), and every one is dated that day:

- **Lead — Israel:** Gadi Eisenkot tells President Herzog he has
  formed a government; the Knesset votes on appointing him prime
  minister. Source: Haaretz, 7 Dec 2026.
- **Bondi remembers:** 15,000 gather at Bondi Beach for Hanukkah,
  a year on from the terror attack. Source: The Squiz, 7 Dec 2026.
- **Hostage killed in Pakistan:** Australian Shane Hudson among
  8 hostages killed at a mine attack. Source: The Squiz, 7 Dec 2026.
- **Gambia decides:** President Barrow wins a third term with
  about 39% of the vote. Source: DW News, 7 Dec 2026.
- **Markets rally:** Bitcoin $46,666 (+6.7%), Ethereum $1,443.54
  (+8.0%) in 24h. Source: CoinGecko, 7 Dec 2026.
- **MI6 warns on AI, US visa audit, Sri Lanka scam crackdown,
  Canada's CONCACAF title, India's rate rise to 6%.**
  Sources: The Daily Jagran / Jagran Josh, 7 Dec 2026.

## Verification

Two runs into separate output directories produce byte-identical
`entry.png` (sha256 `f8a17687ae09fbd910bc8d841bcccec9717c7649f693350b90033af6c3e1063b`,
20,921 bytes, 1024x1024). The same holds running as uid 65534
(`sudo -u nobody`) from `/` against a read-only copy of the repo:
exit 0, only `entry.png` created, a planted stale file untouched.
