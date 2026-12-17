# P10: final verification, regeneration and consistency sweep

**Result: every automated check passes** (123 checks, 0 failures):

| Book | Checks passed | Failed |
|---|---|---|
| CEO | 39 | 0 |
| Millionaire | 43 | 0 |
| President | 41 | 0 |

**Every deliverable was regenerated from source in this run:**
- KDP: interior and wrap.
- Etsy: book, separate cover, teacher pack and gallery.
- Promotion: front and reading sample.
- Listing text.

Run the harness yourself with `python3 tools/verify.py`.

**Publishable?** The files are ready to submit. I'm not calling any book *published-ready* until the human-only steps at the end of this report are done, especially the physical proof.

## Model integrity

| P10 check | Result |
|---|---|
| Every route-table cell recomputed from source deltas | PASS, 18 of 18 cells in each book |
| Full linked-decision sweep | PASS, exact over all 2^30 routes per book |
| No pure strategy wins both (all-A, all-B, alternating, always cheapest, always generous) | PASS in all three books |
| At least one mixed route wins | PASS. Win rates: CEO 9.00%, Millionaire 6.42%, President 23.06% |
| Cash-max route misses the points target, and points-max misses the money target | PASS in all three books (the prompt asks this of CEO and Millionaire) |
| Day-1 reserve choice changes reachable outcomes (Millionaire) | PASS. Both choices can win, and the trade-off depends on the route |
| Trust gates fire as specified (CEO) | PASS. Without the gates no route wins. Day 20 needs 26 trust and Day 29 needs 38, each for +$800, and both thresholds and bonuses are printed on their days (new check) |
| Arithmetic on every day | PASS, as follows |

**How the arithmetic was checked:**
- **Outcome values.** All 60 outcome values per book equal the source data (machine check).
- **Linked days.** Every linked day's note states the model's adjustment (new check).
- **The notes themselves.** I also read all 90 explanation notes against their options and checked every sum, product, percentage and tie point by hand. They're all correct.
- **One prose defect found and fixed:** CEO Day 17 read "That makes sending the parts is the cheaper fix."

## Consistency

| P10 check | Result |
|---|---|
| Every internal page reference resolves, in both editions | PASS: 76, 78 and 78 references, 0 wrong. Each Etsy book PDF matches its print interior page for page. |
| Day-to-day references | PASS (new check). Every "comes back on Day N" in the notes is exactly the model's linked pairs, in both directions. Other sentences that tie two days together, such as in the board report and teacher guides, name real linked pairs. |
| Every glossary term is used by a mechanic, and every mechanic is defined | PASS after fixes (new check; details below) |
| Age band identical everywhere | PASS: 9–13 in the book, cover, wrap, KDP, Etsy and pitches |
| Cover and interior art are one coherent style | PASS by review, not by machine. See P8 and `docs/P8-final-covers.png`. |
| AI-content disclosure present and current | PASS. KDP names AI text and images and says the cover was redrawn with Kling AI. Etsy states generative AI was used. |

**Glossary and mechanics fixes.** Nine glossary terms were defined but never named in the book, even though each concept was in use. I named each one where it already happens, adding no new numbers:

| Book | Where | Term named |
|---|---|---|
| CEO | Practice page (ingredients) | variable cost |
| CEO | Practice page (the table) | fixed cost |
| CEO | Practice page ($2 per cup) | contribution per unit |
| CEO | Rules, step 2 ("The offer you turn down…") | opportunity cost |
| Millionaire | Day 4 question | opportunity cost |
| Millionaire | Day 13 note | break-even point |
| Millionaire | Day 19 note | cash flow |
| President | Day 8 question | conflict of interest |
| President | Day 24 note | oversight |

The Millionaire rules page also never called the recurring payment a "bill", though the ledger column says "Bill". It now reads "pay a 10-unit bill for staff and utilities".

## Page count and margins

All three books: **52 pages**, 8.5 × 11 in, black ink. The Etsy book PDF is also 52 pages, plus a separate one-page cover.

**KDP paperback at the listed $14.99.** These are estimates. I couldn't reach KDP's calculator from here, so I used KDP's published 2023 rate table for large-trim black ink, 24–108 pages: $2.84 printing.

| Channel | Royalty rate | Royalty per copy |
|---|---|---|
| Amazon.com | 60% | 0.60 × 14.99 − 2.84 ≈ **$6.15** |
| Expanded distribution | 40% | 0.40 × 14.99 − 2.84 ≈ **$3.16** |

**Etsy digital at the listed $9.99.** Fees: $0.20 listing, 6.5% transaction ($0.65), and US payment processing of 3% + $0.25 ($0.55). That leaves **≈ $8.59 per sale**, before Offsite Ads, taxes or currency conversion.

## Still needs a human decision or action

1. **Order a KDP physical proof** before publishing. Check:
   - The AI cover colours in print.
   - The CEO boy's flat skin tint (P8).
   - The 10 pt outcome-guide notes (P9), read by an actual 9-year-old.
2. **Confirm the royalty in KDP's live calculator.** The figures above are estimates.
3. **Platform declarations only you can make:**
   - KDP: AI editing level, ISBN choice, categories, rights and territories.
   - Etsy: maker and AI fields, and whether the product meets Etsy's creativity standards for your role.
4. **Etsy ships three files** (book, cover, teacher pack). Keep this, or accept the page offset again (P6).
5. **No `main` branch exists.** All work is on `claude/dazzling-maxwell-rp12sq`, the repository's default, so no pull request could be opened. Say if you want a `main` branch and a PR for review.
6. **Two open items from the correction-prompts doc:**
   - Item 3: a stop condition for this product line.
   - Item 4: whether it jumps the queue ahead of the other two projects.
