# P2 report: make the reserve matter (Millionaire)

Mechanic chosen 17 Dec 2026: **crunch plus return** (combines the two P2
branches; overrides `MILLIONAIRE_RESERVE_FIX = liquidity-crunch`). Reason: a
crunch alone can only punish the larger reserve, so B would have been at least
as good on every route.

## Rules added (all in `model.py`, shared constants)
- Day 1 reserve (400 A / 300 B) sits in **locked savings paying 10%** at the
  end: +40 for A, +30 for B.
- **Day 20:** a refundable **350-unit safety deposit** leaves spendable cash.
  It comes back on **Day 30**.
- **If spendable cash ever drops below zero**, the savings break once: the
  whole reserve returns to spendable cash, a **20-unit fee** is paid, and the
  return is lost.
- **Money target moved from 850 to 890 units ($890,000).** The return adds
  30-40 units to every total; without the move, Alternating would win both
  goals again (887 / 54) and break P1.

## Result (exact sweep, all 2^30 routes)

| Check | Before P2 | After P2 |
|---|---|---|
| Day-1 choice changes reachable outcomes | no (identical) | yes |
| Savings break, Day-1 A routes | - | 40.5% |
| Savings break, Day-1 B routes | - | 0.1% |
| A ends ahead of B (same Days 2-30) | never differs | 59.5% of routes |
| B ends ahead of A | never differs | 40.4% of routes |
| Win rate, Day-1 A / B routes | 10.4% overall | 5.6% / 7.2% (6.4% overall) |
| Pure rules winning both | none | none |

| Route | Final (money / impact) | Note |
|---|---|---|
| Always A | 852 / 45 | breaks its savings on Day 20 |
| Always B | 922 / 47 | |
| Alternating (A first) | 887 / 54 | 3 units short of 890 |
| Alternating (B first) | 919 / 38 | |
| Always cheapest | 1,027 / 25 | |
| Always generous | 803 / 70 | |

Lesson as taught on Day 20's outcome note: *Savings pay more, but only if you
never need them early.*

## Text changed (Millionaire only; President rebuilt with no changes)
Story page ("Inside the story": no more "leaves out interest"), challenge
target, rules items 01 and 04, Day 1 and Day 30 outcome notes, Day 20 story
and outcome note, day-page footers for Days 20 and 30, ledger instruction and
the Day 20 bill cell ("10 + 350"), final report, glossary "Reserve", and the
route page (computed from the model).

## Risks to watch
- **Harder game:** the overall win rate fell from 10.4% to 6.4%. Lowering the
  target to 880 breaks P1 (Alternating wins); making it easier means re-tuning
  other numbers.
- **Thin margin again:** Alternating A-first misses by 3 units. P5 must
  re-check.
- **The deposit is announced on the rules page**, so careful readers can plan
  for it. That's deliberate (the lesson is planning cash), but it's less of a
  surprise.
