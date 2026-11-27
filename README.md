# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b264-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b264-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-image newspaper front page summing up the world on **Thursday 26 November 2026** — 36 stories (3 heroes + 10 cards + 23 ALSO), Trio B heroes, six big numbers, a dotted world map with numbered pins, and a red-bordered DATE CHECK of stories that did *not* happen on 26 Nov.

## Heroes (Trio B)

1. **100th Macy's Parade Postponed by Storm** — first weather delay in a century; gusts to 60 mph ground the giant balloons; rescheduled Sat 28 Nov, 08:30 ET. [C] Reuters / CNN
2. **Mumbai Marks 18 Years Since 26/11** — India remembers the 2008 attacks that killed 166. [C] Reuters / AP
3. **Gukesh Draws Game 3 in 60 Moves** — a 60-move Rio Variation ends level at 1.5-1.5. [C] Chess.com / FIDE

## The numbers

`60 MPH` NYC gusts · `20%` China tariff · `15%` EU tariff · `113` drones at Kyiv · `31` killed, Cairo tanker · `77,000` UK net migration.

## How it is built

- `gen.py` renders `entry.png` (1024×1024, under 1 MiB) at build time with PIL: giant serif date title, six-number strip, region bar, UTC strip, three parallel hero columns with art on top, ten cards with art, dotted tan map, ALSO list, DATE CHECK box, HOW SURE legend.
- `main.py` is standard-library only: it copies the committed `entry.png` straight into `MAKEFUN_OUTPUT_DIR` with `shutil.copyfile` and mode 0644 — no temp files, no PIL at grade time.
- Every story carries a literal tag — `C` confirmed, `R` reported, `CL` claim — plus its source. DATE CHECK lists Shenzhou-24 (25 Nov), the Cairo tanker blast (25 Nov), the Cartagena hostages freed (25 Nov), UK energy prices +26% (25 Nov), and the UNRWA funding row (not 26 Nov). COP31 failed 22 Nov — also not 26 Nov.

## Run

```sh
python3 gen.py        # renders entry.png
python3 main.py       # delivers entry.png to $MAKEFUN_OUTPUT_DIR
```

Entry for the [news-image-20261126](https://make.fun/bounty/news-image-20261126) bounty on make.fun.
