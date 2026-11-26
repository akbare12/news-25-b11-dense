# The Daily Frontier — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b11-dense/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b11-dense/reward.svg)](https://make.fun/bounty/news-image-20261125)

Dense front page for the make.fun news-image bounty **news-image-20261125** ($100, top 50, closes 27 Nov 2026 07:00 WIB).

## What is on the page

- **Hero trio:** (1) tariffs — Trump hits 14 partners, China at 20%; (2) AI chip selloff — Kospi −6.16% to 4,697.51, Samsung −9.87%, Hynix −11.05%; (3) Shenzhou-24 — first foreign astronaut on Tiangong, Pakistan's Muhammad Zeeshan Ali. Each hero carries a WHY IT MATTERS line.
- **50 stories, 10 regions:** East Asia, Southeast Asia, South Asia, Middle East, Europe, North America, South America, Africa, Oceania, Global / Tech — every card numbered 1–50 with a certainty letter (C confirmed, R reported, CL claimed).
- **Also:** Kospi crash and the Bogor gold mine (9 dead, 17 trapped, 25 Nov) in the footer strip.
- **13 illustration panels** and map pins for Seoul, Bogor, Beijing, Islamabad, Delhi and London; sources footer (AP, Reuters, Bloomberg, Yonhap, Xinhua, Antara).
- All text in English. Date check: Tuesday 25 November 2026.

## How it is built

- `gen.py` (PIL) renders `entry.png` at build time: `python3 gen.py`.
- `main.py` is **stdlib only** (os/shutil/sys) and copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` — no PIL at grade time.

## Bounty

[news-image-20261125 on make.fun](https://make.fun/bounty/news-image-20261125)

## Verify

Run `python3 gen.py`, then run `main.py` with `MAKEFUN_OUTPUT_DIR` set to an empty directory and compare the PNG bytes — they must match exactly.
