# P1 report: remove the dominant strategy (Millionaire + President)

President was added to P1's scope by decision on 17 Dec 2026.

## Method
Points-only edits: no prices, story text or titles changed. On days where the
cheaper option gave as many points as the generous one, the cheaper option now
gives fewer, so cheap-and-good is no longer free.

| Book | Day | Option | Points before → after |
|---|---|---|---|
| Millionaire | 3, 6, 8, 9, 27 | B (cheaper) | 1 → 0 impact |
| President | 4, 7, 8, 14, 17, 21, 24, 29 | B (cheaper) | 2 → 1 voice |

President Day 9 deliberately unchanged: its cheaper West Reef run earning more
voice is the point of that day's story.

Win targets now live in `model.py` (`TARGET`, `final_total`, `wins`). The
page-2 challenge text, the final-report comparison and the route-page
sentences are generated from them, so they can't drift.

## Before → after (final money / points)

| Route | Millionaire before | after | President before | after |
|---|---|---|---|---|
| Always A | 872 / 45 | 872 / 45 | 61 / 81 | 61 / 81 |
| Always B | **892 / 52 wins** | 892 / 47 | 140 / 45 | 140 / 37 |
| Alternating (A first) | 847 / 56 | 847 / 54 | **100 / 63 wins** | 100 / 59 |
| Alternating (B first) | 889 / 41 | 889 / 38 | **101 / 63 wins** | 101 / 59 |
| Always cheapest | 997 / 30 | 997 / 25 | 140 / 45 | 140 / 37 |
| Always generous | 771 / 70 | 773 / 70 | 66 / 83 | 63 / 83 |
| Routes winning both | 22.8% | 10.4% | 56.6% | 23.1% |
| Cash-max route | 1,008 / 30 | 1,008 / 27 | 146 / 49 | 146 / 41 |
| Points-max route | 782 / 70 | 773 / 70 | 66 / 83 | 63 / 83 |

All four P1 target-state checks pass for both books.

**Thin margins.** Millionaire's Alternating route misses the money target by
3 units, and President's alternation routes miss the voice target by 1 point.
P2 and P5 will move these numbers, and the harness re-checks them each time.

Changed pages: outcome-guide entries for the edited days, and route page 51.
Nothing else in the interiors or teaching guides changed.
