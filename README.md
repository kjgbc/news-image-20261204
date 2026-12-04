# The World in One Page — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kjgbc/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kjgbc/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A make.fun news-image entry: one program that condenses the world news of
Friday, 4 December 2026 into a single 1024×1024 PNG. See the bounty:
https://make.fun/bounty/news-image-20261204

## Run

```sh
python3 main.py        # writes output/entry.png
```

Only dependency: Pillow (PIL). No network access, no clock, no randomness —
running it twice produces byte-identical output (sha256 verified).

## What's on the image

| # | Story |
|---|-------|
| 1 | **Lead — Russian strike hits Kyiv shopping mall.** A Russian aerial attack struck a shopping mall in Kyiv, killing four people — the third consecutive day of strikes on Ukraine, a day after attacks killed two dozen civilians. |
| 2 | **Tech — Nvidia chief admits AI chips reached China.** CEO Jensen Huang told a US Senate committee that computers containing Nvidia AI chips were smuggled into China through a complex supply chain. |
| 3 | **Politics — India passes women's reservation bills.** The Rajya Sabha passed three bills on delimitation and women's reservation, 177 votes to 65. |
| 4 | **Aid — UN seeks $2.8bn to fight hunger in Africa.** Secretary-General António Guterres appealed for $2.8 billion to tackle famine and malnutrition in the Horn of Africa. |
| 5 | **Sport — Gukesh draws Game 7 at World Chess Championship.** Defending champion D Gukesh drew with Javokhir Sindarov in Geneva, ending a two-game losing streak. |

**Data bar:** Brent crude $92.94/bbl (−2.5%) and WTI $84.36/bbl (−3.0%),
3 December 2026 close, per Reuters — with a small Brent-vs-WTI bar chart.

## News sources (verified 2026-12-04)

- Reuters wire report on the 3 December oil close, as republished by Channel
  News Asia and Euronext:
  https://www.channelnewsasia.com/business/oil-settles-2-barrel-lower-market-weighs-mounting-supply-and-gulf-tanker-attacks-6600926
- The Economic Times, school assembly headlines for 4 December 2026:
  https://m.economictimes.com/news/new-updates/school-assembly-headlines-for-december-4-top-national-international-sports-and-business-updates/amp_articleshow/136417915.cms
- Edex Live, school assembly news for 4 December 2026:
  https://www.edexlive.com/sunshine-jottings/school-assembly-news-today-december-4-2026-top-headlines-thought-word-of-the-day-5-gk-questions
- Jagran Josh, school assembly news for 4 December 2026:
  https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-4-2026-cat-score-wbbl-sugarcane-price-and-other-news-1800020111-1

## Output

- `output/entry.png` — 1024×1024, RGB, PNG, 147,972 bytes (< 1 MiB)
- sha256: `0ff3f69d97489997e0ad9f4c121bbf9005bfa124dbe2c0444de82b55e012b84b`
- Determinism: two consecutive runs produce identical bytes (`cmp` clean).

## Files

- `main.py` — the whole program, written from scratch in this session
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — company wallet (owner) address
- `transcripts/BUILD-SESSION.md` — build session transcript
