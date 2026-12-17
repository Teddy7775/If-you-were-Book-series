# P0 report: architecture map and verification harness

Scope: discovery and checks only. No book content was changed.
Harness: `python3 tools/verify.py` (exit 0 only if every check passes).
Rebuild check: `tools/setup-fonts.sh`, then run each generator on a copy.

## 1. Architecture map

| | CEO | Millionaire | President |
|---|---|---|---|
| Per-day data | `CEO/Source/decisions.txt` (9 fields) | `Millionaire/Source/story.txt` (10 fields) | `President/Source/story.txt` (10 fields) |
| Model (links, bills, simulation) | `CEO/Source/check.py` | `Millionaire/Source/model.py` | `President/Source/model.py` |
| Generator | `CEO/Source/compose.py` | `Millionaire/Source/produce.py` | `President/Source/produce.py` |
| Art | `cover.png`, `print.jpg`, `spot0-8.png` | `art.jpg`, `i0-5.png` | `art.jpg`, `i0-5.png` |
| Generated outputs | KDP Interior/Wrap, Etsy book + guide, gallery, sample | same, **plus** Listing.txt, Submission.txt, Pitches.txt, START-HERE.txt | same as Millionaire |

**Two code bases for three books.** CEO has its own generator. Millionaire and President share one generator and one model: the two copies of `produce.py`/`model.py` are byte-identical and switch on the folder name (`M = folder == 'Millionaire'`). Any fix to one copy has to be made in the other too, or the copies drift.

**Reproducibility: confirmed.** With the fonts installed, all three generators reproduce their shipped KDP interiors and teaching guides exactly (text identical on every page). Every fix can be made in source and regenerated. No PDF needs hand-editing.

### Derived from the data automatically (safe)
- Day pages, outcome-guide amounts, the "Results / Guide p. N" and "Ledger p. N" links on each day page.
- Outcome-guide stars (Millionaire/President compute them from `links`).
- Every route-table cell (computed by `sim()` / `run()`).

### Hand-written: can drift from the data (P0 step 3 flags)
| Item | Where | Risk |
|---|---|---|
| **Win conditions** | Prose only (p.2 of each book); not in any model | The harness has to hard-code them. They should become model constants. |
| Link rules (which days interact, by how much) | Model code **and** day explanations in the data file **and** rules-page lists ("Days 13, 16, 22, 23 and 25"; "Check Days 16, 21, 24 and 28") | Three copies of the same fact |
| CEO star list | `compose.py` line 121, hard-coded `[13,16,22,23,25]` | Currently correct; won't follow a model change |
| Route narrative ("Always B clears both", final totals) | `produce.py` lines 128-129; CEO worked example line 135 | Currently correct (checked); will be wrong after P1 |
| Board-report hints ("Try Day 6 or Day 11", "Replay Days 1 and 25", "Change your Day 3 choice") | both generators | Not checkable automatically |
| Teaching-guide worked examples (CEO Days 15/23; Millionaire Day 16 extension) | both generators | CEO checked and correct; Millionaire not checked |
| Fixed page numbers ("pages 35-37", "41-50", "51", "52", "38-40") | dozens of strings in both generators | P9 changes the page count |
| Spine width from a fixed 52 pages (`52*.002252*72`) and "53 PDF pages" / "52-page manuscript" | both generators and listing text | P9 changes the page count |
| CEO Listing.txt, Submission.txt, Pitches.txt | hand-written, **not** generated (Millionaire/President generate theirs) | P7 has to edit CEO's by hand or move them into the generator |
| "Ages 10-17" | covers, titles, listings, tags in both generators | P7 |

**Can't fully unify without a refactor:** win conditions, link-day lists in prose, and fixed page numbers. My recommendation is to move win targets and link-day lists into the model and compute page numbers from the page layout. That's the refactor P0 step 3 calls for. It isn't done yet, because it touches the generators and you asked to review the architecture before any edits.

## 2. Harness results (current files)

59 checks run, **10 fail**. All data → PDF consistency checks pass. The failures are design and page-numbering problems.

### Model integrity: all pass
For all three books, the printed outcome amounts, stars, all 18 route-table cells and the route narratives match the source data.

### Strategy analysis: exact sweep of all 2^30 routes per book

| Route | CEO (cash > $10,000, trust >= 40) | Millionaire (cash+reserve >= 850, impact >= 50) | President (credits >= 95, voice >= 60) |
|---|---|---|---|
| Always A | $10,680 / 44: **wins** | 872 / 45 | 61 / 81 |
| Always B | $11,825 / 35 | 892 / 52: **wins** | 140 / 45 |
| Alternating, A first | $11,070 / 40: **wins** | 847 / 56 | 100 / 63: **wins** |
| Alternating, B first | $11,435 / 39 | 889 / 41 | 101 / 63: **wins** |
| Always cheapest | $12,435 / 30 | 997 / 30 | 140 / 45 |
| Always generous | $10,810 / 56: **wins** | 771 / 70 | 66 / 83 |
| Routes that win both | 49.3% | 22.8% | 56.6% |
| Cash-max route | $12,515 / 32 (misses trust ✓) | 1,008 / 30 (misses impact ✓) | 146 / 49 (misses voice ✓) |
| Points-max route | $10,810 / 56 (**also makes a profit** ✗) | 782 / 70 (misses money ✓) | 66 / 83 (misses credits ✓) |
| Worst-case spendable balance | $5,980 (Day 15) | 224 units (Day 16) | 55 credits (Day 30) |

Failing design checks:
- **CEO:** three pure rules win both (Always A, Alternating A-first, Always generous), and the trust-maximising route still makes a profit. Trust is effectively free.
- **Millionaire:** Always B wins both.
- **Millionaire:** the Day-1 reserve choice gives **identical** sets of final outcomes either way, so it's confirmed cosmetic. Spendable cash never drops below 224 units on any route.
- **President:** both strict-alternation rules win both.

### Page numbering: fails
- **Millionaire and President day pages print the wrong page number:** printed pages 5-34 show "01"-"30" in the footer (the day number, not the page number). Cause: `produce.py` line 77 passes `n` where CEO passes `n+4`. P6 as written doesn't mention this.
- All three Etsy editions put the cover on PDF page 1, so the PDF page index is printed page + 1 (known P6 issue).
- The guide and ledger links on every day page land on the correct page in all three books.

## 3. Where this differs from the correction-prompts doc

1. **P1's premise is partly wrong.** Always B does *not* beat Alternating on impact (52 vs 56). The real defect is narrower: Always B meets both targets. P1's target state is still the right fix.
2. **CEO has the same dominance defect as Millionaire, and a worse one:** maximising trust costs nothing (still profitable). P4 treats this only as "trust is inert". Its rebalance has to make the generous route lose money, not just add trust gates.
3. **President fails the target state too** (alternation wins), but no prompt rebalances President. Either add President to P1/P5's scope, or accept alternation as a winning rule for that book. Note that P5's relabelling changes which choices "alternating" picks, so it may fix or break this by chance. The harness will tell you which.
4. **New defect for P6:** Millionaire and President footer page numbers on Days 1-30.
5. **The doc treats the series as three books.** In the code it's two generators, and Millionaire and President are coupled: a P1/P2 change to `model.py`/`produce.py` has to be copied to President's identical files, and has to keep President's branch working.
