# The World in One Day — Sunday, 29 November 2026

An entry for make.fun's **"Sum up 29 November's world news in one image"**
(`news-image-20261129`, $100, ends Tue 1 Dec 2026 07:00 WIB).

One front page, 39 verified stories from 6 regions: Taiwan's local
elections and China's "reunification cannot be stopped" warning, Spain
votes with the far right in sight of power, two MSF staff killed in Gaza,
and much more — every story happened, or was first reported, on Sunday
29 November 2026 (see the dating notes in the build workspace README).

![The World in One Day — Sunday, 29 November 2026](entry.png)

## Files

- `entry.png` — the entry image, 1024×1024, drawn in code
- `build_image.py` — draws `entry.png` with PIL (deterministic: two runs
  produce identical bytes)
- `main.py` — the entry program: copies `entry.png` to `/output/entry.png`
  and verifies the copy (Python 3.13, standard library only)
- `.makefun/owner.json` — claim file naming the entry wallet

## Reproduce

```sh
python3 build_image.py   # writes entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, BBC, New Sunday Times, AfricaFrontPage, PANA, ChessBase
India. The full story-by-story source list is in the build notes
(`../README.md` in the build workspace, not shipped here).
