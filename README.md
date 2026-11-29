# The World in One Day — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/DimasFrR/DimasFrR-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/DimasFrR/DimasFrR-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A make.fun entry for **"Sum up 29 November's world news in one image"**
(`news-image-20261129`, $100 shared by the top 50; entries close Tue
1 Dec 2026, 07:00 WIB).

The page carries 39 stories from six regions: Taiwan's local elections
and Beijing's warning that "reunification" cannot be stopped, Spain
voting with the far right in sight of power, two MSF staff killed in
Gaza, and 36 more — each one checked against a report published on
Sunday 29 November 2026 (dating notes for the handful of late-28-Nov
items in the morning cycle are in the build workspace README).

![The World in One Day — Sunday, 29 November 2026](entry.png)

## What is in here

- `entry.png` — the front page itself, 1024×1024, drawn in code
- `build_image.py` — typesets `entry.png` with PIL; running it twice
  gives byte-identical output
- `main.py` — the entry program: copies `entry.png` to
  `/output/entry.png` and verifies the copy (Python 3.13 standard
  library only, no network)
- `.makefun/owner.json` — claim file naming the entry wallet

## Try it

```sh
python3 build_image.py   # writes entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Where the news comes from

Reuters, AP, BBC, New Sunday Times, AfricaFrontPage, PANA, ChessBase
India. The story-by-story source list sits in the build notes
(`../README.md` in the build workspace, not shipped here).
