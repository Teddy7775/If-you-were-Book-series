# P4 report: make CEO trust affect outcomes (add-gates)

## Finding before the fix
CEO was worse than P4 assumed: three pure rules won both goals (Always A,
Alternating A-first, Always generous) and the trust-max route still made a
profit ($10,810 / 56). Trust was not just inert; it was free.

A first search showed that **low gates are decorative**: with thresholds of
15-22 (Day 20) and 30-36 (Day 29), virtually every route with 40 trust passes
both, so the bonus just shifts the target. The gates were set higher so that
some 40-trust routes miss them.

## Rules (in `check.py`: `TARGET`, `GATES`)
- **Day 20:** trust 26 or more after that day's points → school party, **+$800**.
- **Day 29:** trust 38 or more → local sponsor, **+$800**.
- **Money target: $12,600** (was "more than $10,000"). Moved because the
  bonuses add up to $1,600 and pure routes already made a profit.

## Result (exact sweep)

| Route | Before | After |
|---|---|---|
| Always A | **$10,680 / 44 wins** | $12,280 / 44 |
| Always B | $11,825 / 35 | $11,825 / 35 |
| Alternating (A first) | **$11,070 / 40 wins** | $11,070 / 40 (misses Day 20 gate by 1) |
| Alternating (B first) | $11,435 / 39 | $12,235 / 39 |
| Always cheapest | $12,435 / 30 | $12,435 / 30 |
| Always generous | **$10,810 / 56 wins** | $12,410 / 56 |
| Routes winning both | 49.3% | 9.0% |
| Cash-max route | $12,515 / 32 | $13,815 / 39 (builds trust to collect both bonuses) |

- No pure rule wins; cash-max misses trust; trust-max misses money.
- **Every winning route needs at least one bonus:** without gates, the best
  40-trust route reaches only $12,210.

## Text changed
Story page goal, rules items 03 and 05 ("They never turn into cash" removed),
Day 20 and Day 29 stories and outcome notes, ledger formula, route page
(computed), board report pages 38-39 (goal-based headings; the "broke even"
line replaced by a question about the bonuses), KDP description. Teaching
guide pages 3-5 changed only because they reprint the ledger.

## Risks
- **Margins are thin:** Alternating B-first misses trust by 1, Always cheapest
  misses money by $165, Always generous by $190. P5 must re-check.
- **The goal is much harder to state:** "$12,600" replaces "more than you
  started with". Win rate fell from 49% to 9%.
- The "profitability, reputation and leadership interact" claim isn't in the
  shipped CEO listing files; it must be in pitch documents outside this repo.
  It's now true, so it can stay.
