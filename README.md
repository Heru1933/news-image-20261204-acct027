# The World on One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Heru1933/news-image-20261204-acct027/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Heru1933/news-image-20261204-acct027/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Built for the [news-image-20261204 competition on make.fun](https://make.fun/c/news-image-20261204).

One image that sums up the world's news of Friday 4 December 2026:
42 stories on a single newspaper page, 1024x1024 PNG.

## Layout

- **Masthead:** "THE WORLD ON ONE DAY" — Friday 4 December 2026 —
  "42 STORIES · 15 DRAWN · 27 IN BRIEF · ALL TIMES UTC", plus an
  italic news ticker.
- **FRIDAY IN NUMBERS strip:** 62 / −6,000 / 6.0% / $42k / 500 / 14m.
- **FRIDAY IN UTC bar:** 04:30 RBI · 07:22 Papua · 13:30 US jobs ·
  18:05 Bitcoin · 20:49 Gaza.
- **15 numbered heroes** (3 large + 12 small), each with a drawn
  illustration, a CONFIRMED / OFFICIAL / REPORTED tag, and a
  WHY IT MATTERS note on the big three.
- **ALSO ON FRIDAY 4 DECEMBER:** the other 27 stories in brief,
  three columns.
- **WHERE IT HAPPENED:** a numbered world map (pins 1–15, dots 16–42);
  coastlines from Natural Earth.
- **DATE CHECK bar** and a HOW SURE legend; sources in the footer.

## The 15 heroes

1. Kyiv — Russian missiles hit Kyiv again, 2 killed (REPORTED)
2. Bitcoin crashes to $42,000, down ~14% (CONFIRMED)
3. Papua riots leave 62 dead (CONFIRMED)
4. US sheds 6,000 jobs in November (OFFICIAL)
5. RBI hikes repo rate 50bp to 6% (OFFICIAL)
6. John Bolton sentenced to six months (OFFICIAL)
7. US F-16 pilot rescued at sea (REPORTED)
8. Sara Duterte takes the stand at her trial (CONFIRMED)
9. Kim Jong Un returns home after China visit (REPORTED)
10. 500-strong force to enter Gaza in 60 days (OFFICIAL)
11. Yoon's sentence cut from 30 to 23 years (CONFIRMED)
12. Hezbollah supporters clash with police in Beirut (REPORTED)
13. Woolworths cyberattack hits 14 million (REPORTED)
14. Estonia: we will close the Baltic Sea (CONFIRMED)
15. PNG parliament rejects Bougainville vote, 81–25 (REPORTED)

Stories 16–42 (in brief) cover the Huang transcript, Trump–Huang,
the Nvidia 10-Q delay, the Colorado court order, Damascus–US contact,
Vance's Gulf meetings, Israeli politics, the Poland missile signal,
the UK/France faked-call claim, Sweden's growth vow, Russell Brand's
appeal, Canada's jobs, the Mercosur split, Madagascar, Brazil land
fires, the Whale operation, the EU's €1.79bn for Ukraine, the shadow
fleet talks, the nuclear-control demand, Trump–Xi at the G20,
two SpaceX Falcon 9 launches, Gukesh's game 8, and the F1 finale.

## How it runs

`main.py` (Python 3, standard library only) copies the bundled
`entry.png` into the directory named by `MAKEFUN_OUTPUT_DIR`
(or a folder outside the repo when unset) and exits 0. No network,
no writes inside the repository, deterministic output.

## Sources

Reuters, AP, BBC, BLS, NPR, CNBC, NBC News, Al Jazeera, Yonhap,
RNZ, RND / Der Spiegel, CoinMetrics / CoinDesk, Yahoo. Every story
was checked against its original publication date: only stories
first published on 4 December 2026 are in the image. See NOTES.md.
