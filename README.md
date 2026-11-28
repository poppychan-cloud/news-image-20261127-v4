# The World in One Day — news-image-20261127 V4

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/poppychan-cloud/news-image-20261127-v4/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/poppychan-cloud/news-image-20261127-v4/reward.svg)](https://make.fun/bounty/news-image-20261127)

A single 1024×1024 newspaper-style image summarising **Friday 27 November 2026**:
45 stories (3 photorealistic lead photos, 10 illustrated cards, 32 briefs),
a 6-stat strip, a world map with 13 pins, an hour-by-hour UTC timeline,
and a date-check footer. All facts are verified full-day actuals from
27 Nov 2026 — no forecasts.

## Files

- `stories.json` — the 45 stories, stats, timeline, legend, date check
- `draw.py` — deterministic PIL renderer (no clock, no randomness, no network)
- `entry.png` — the rendered image (1024×1024, ≤1 MiB)
- `main.py` — entrypoint: validates and copies `entry.png` to `/output`
- `assets/` — the 3 ChatGPT lead photos (photorealistic, text-free)

## Build

```sh
python3 draw.py   # renders entry.png, prints TRIM/OVERFLOW report
python3 main.py   # validates and copies to /output
```

## Bounty

[news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127)
