# P5 report: break the "A is always the expensive option" pattern

## Scope decided by the data

| Book | A costs more (before) | Swapped | A costs more (after) |
|---|---|---|---|
| CEO | 21/30 days | Days 7, 8, 10, 12, 14, 19, 26 | 14/30 |
| Millionaire | 16/30 | none: already mixed | 16/30 |
| President | **30/30** | Days 4, 6, 7, 8, 10, 14, 17, 19, 20, 21, 24, 25, 26, 28, 29, 30 | 14/30 |

Expensive-option letter by day after the swap:
- CEO `AAABABBBABABBBAABBBAAABABBAABB`
- President `AAABABBBABAAABAABABBBAABBBABBB`

Only days **not linked** to another day were swapped, so the link rules in the
model code and the "After Day 3 B…" references stay correct. Out of all valid
non-alternating sets (no run longer than 3), the one chosen leaves the
label-based strategies furthest from winning. For CEO the top-scoring set was
passed over because its first six days alternated A/B.

## Verification
- **Pure relabelling:** for 50,000 random routes per book, playing the new
  book gives exactly the outcome of the old book with the swapped letters
  flipped; the full outcome distribution over all 2^30 routes is identical.
  Win rates, cash-max and trust-max are unchanged.
- **Option references:** no swapped day had an A/B reference in its text. CEO
  Day 10's note said "The first offer earns $900 and the second $1,000"; now
  "The $5 price earns $900 and the $8 price earns $1,000".
- Outcome-guide stars and CEO's worked all-A example are now **computed** from
  the model (they were hand-coded for the old letters).

## Label-based strategies after the swap (all fail both-goal test)

| Route | CEO ($12,600 / 40) | President (95 / 60) |
|---|---|---|
| Always A | $11,160 / 38 | 118 / 54 |
| Always B | $11,345 / 41 | 83 / 64 |
| Alternating (A first) | $11,690 / 42 | 81 / 64 |
| Alternating (B first) | $11,615 / 37 | 120 / 54 |

Margins widened: the closest CEO rule is now $910 short (was 1 trust point);
the closest President rule is 6 voice / 12 credits short (was 1 voice point).

Millionaire's thin margin is unchanged (Alternating A-first misses by 3 units),
because Millionaire wasn't swapped.
