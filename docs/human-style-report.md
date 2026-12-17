# Human-style pass: report

Runs after P5, before P7. Scope: symbols and layout plus wording, in all three
interiors and teaching guides. The game data (amounts, points, links, targets)
is unchanged. Win rates are identical to P5: CEO 9.00%, Millionaire 6.42%,
President 23.06%.

## What changed

**Layout and symbols, in all three generators**
- Running heads: title on the left, section label on the right, no spaced
  slashes and no all-caps. Footers carry the setting's name and the page number.
- Day pages: "Day 21: Delivering" (CEO) or "Day 21 of 30" (Millionaire and
  President), "My choice: A or B (circle one)", "Result on page 47",
  "Ledger on page 37. Update your cash and trust."
- Outcome guide: each option is a short boxed sentence ("If you chose A, you
  spend $80. You gain 1 trust point."). The `*` and its footnote are replaced
  by "Check the note below first." on exactly the options an earlier choice
  changes. Bill-day reminders are a sentence under the note.
- Ledgers: the "A / B" column is now "Choice", "Change" is now "In or out"
  ("Spent" for President, where money only goes out), and the formulas are
  plain sentences ("Take away what you spent, add what you took in...").
- Rules pages are numbered "1." to "5.", use the approved voice, and explain
  links in words instead of "stars" and "signed changes".
- Practice pages and teaching guides: no ×, −, = or + in sentences. Ranges
  read "pages 35 to 37". Rubric headings read "Arithmetic (2 points)".
- Route table cells read "$11,160, 38 trust" or "208, 12 voice".
- Etsy gallery panels: sentence-case captions, no slashes.

**Wording.** All 90 outcome notes were rewritten in the approved voice and
checked against the pre-rewrite text (commit 4b8767d):
- no note adds a number, and none loses one;
- every cross-reference ("Day 3 B" or "B on Day 3") is kept;
- the CEO trust-gate sentences and the Millionaire savings rules are kept;
- apostrophes and quotes are typographic, to match the rest of the book.

## Harness changes (tools/verify.py)

- The outcome-guide, route-table and page-reference parsers read the new
  wording. They still parse 60/60 outcomes and 18/18 route cells per book.
- New check: no machine-style symbols in any interior. It covers spaced
  slashes, checkboxes, minus, star, ×, =, en and em dashes, and semicolons.
  On the pre-pass CEO interior it finds 308 slashes, 33 minus signs and 17
  stars. "Ages 10–17" is exempt until P7 changes the age band.
- New check: running heads aren't in all caps.
- New check: no rewritten note contains a number that its day didn't have
  before the rewrite.

Result: 5 failures, the same known P6 items as before (the Etsy cover offset
for each book, and the Millionaire/President day-page footer bug).

## Judgement calls to review

1. **Notes the drafting agents flagged as adding interpretation:**
   - CEO Day 13 labels $980 "sturdy" and $880 "light".
   - CEO Day 23 opens with "Without a trained backup, A needs rush help."
   - Millionaire Day 6 opens with "Buying only beats renting if you can sell
     the equipment later."
   - Millionaire Day 27 adds "B gets gentler when fewer people come."
   - President Day 11 ends "Sometimes the cheap choice catches up with you."
   - President Day 28 calls a "90% done" banner misleading.
   All of these are accurate, but they're editorial additions.
2. **Units vs dollars.** In Millionaire, the boxes say "you spend 160 units"
   while the notes talk in dollars ("$50,000 more"). The original did the
   same. The rules explain that 1 unit is $1,000, but a 9-year-old may trip
   over it.
3. **Listings not reworded.** Etsy bullets, "8.5 × 11 inches" and KDP's
   category paths ("Juvenile Nonfiction / Business") are standard retail
   formats, not machine style. Seller-only notes are internal. The ages and
   page numbers in listings are changed in P7 and P6.
4. **Outcome guide length.** Entries still sit three to a page on a fixed
   grid. The worded boxes take three or four lines where the old format took
   one, which makes four days per page the realistic target for P9's reflow,
   not five or six (not yet measured).
