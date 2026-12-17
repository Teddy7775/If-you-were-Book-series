# P9: reflow the outcome guides, add a second ledger

Status: **done** for all three books. Harness: 3 failures. All three are the known P6 item (the Etsy cover shifts the PDF page index by one).

## New page map (identical in all three books)

| Pages | Before | After |
|---|---|---|
| 1 to 4 | Title, story, rules, practice | unchanged |
| 5 to 34 | Days 1 to 30 | unchanged |
| 35 to 37 | Ledger | Ledger, first route |
| 38 to 40 | Board report or final challenge | unchanged |
| 41 to 43 | Outcome guide, Days 1 to 9 | **Ledger, second route** (new) |
| 44 to 49 | Outcome guide, Days 10 to 27 | **Outcome guide, all 30 days, 5 per page** |
| 50 | Outcome guide, Days 28 to 30 | Route check (was page 51) |
| 51 | Route check | **Compare your two routes** (new) |
| 52 | Words | unchanged |

**Page count stays at 52.** The spine width (`52*.002252*72`), the KDP cover size, the "52-page manuscript" text and the pricing assumptions don't change.

The second ledger comes after the board report on purpose. The reader plays, reports, then replays. Keeping the board report on pages 38 to 40 also meant fewer references had to move.

## How five days fit on a page

At the old sizes, five days needed about 636 pt against about 575 pt available. I made three changes:

- **Outcome boxes go from up to 4 lines to 2.** For example: "**If you chose A,** you spend $1,500." / "Trust stays the same."
  - Linked days now end the second line with "Read the note." instead of using a separate line.
  - In Millionaire, Day 1 now reads "you lock 400 units in savings", which is shorter than "move … into" and means the same.
- **Day headings** are set at 14 pt instead of 18–19 pt.
- **Notes** are set at 10 pt instead of 10.5–11 pt.
  - That's the same size as the ledger headings and footers, and it's the smallest text in the books.
  - It suits ages 9–13 for a lookup page, but it's denser than the day pages (11.5–12 pt). That's the price of fitting five days on a page.

Layout is now flowed rather than fixed slots, and an `assert` stops the build if any guide page runs past the footer.

Worst case: CEO pages 47 to 49, with 15 note lines each. The build assert passes on every page. I looked at CEO pages 44, 49 and 51, Millionaire 5, 44 and 47, and President 44 and 51; the others are covered only by the assert.

A small wording fix came with it: CEO Day 2 B said "you take in $0". It now says "your cash stays the same."

## Second ledger and compare page

- The second ledger has the same columns and bill rows as the first. Its running head is "second route", and its carry-forward lines point to pages 41 and 42.
- **Page 51** has a table with a column for each route: cash, points, both goals, book-specific rows, and "first day you chose differently". Below it are two reflection questions.
  - Millionaire rows: reserve, broke savings.
  - President rows: group helped, promise kept.
  - CEO rows: Day 20 and Day 29 trust bonuses.
- **Teacher/replay pack** (Etsy, 5 pages): the three replay sheets now come from the second-route ledger, so their heading matches their use.

## References updated

- **Rules pages:** guide pages are now 44 to 49. Sample routes are on page 50. The second ledger and the compare page are named, replacing the old "copy the ledger headings onto fresh paper".
- **Day pages:**
  - "Result on page" now points to the 5-per-page guide.
  - The ledger line names both ledgers: "Ledger on page 35, or page 41 on a second try."
  - In Millionaire and President this line now goes on its own row above the bill instruction, which would otherwise overflow.
- **Teacher guides** give the new page ranges.
- **Listings and pitches:** the CEO Etsy listing's "print numbered pages 41–51" is now 44–50. The KDP and Etsy descriptions say "two ledgers so you can play twice, a page to compare both routes" instead of "three ledger pages".
- **Footer fix (part of P6, done here):** Millionaire and President day pages printed the day number as the page number. Moving the pages made `start(n+4,…)` the natural fix, so those two P6 failures are gone.

## Disclosure correction (from P8)

The KDP submission text in all three books named only "ChatGPT and OpenAI image generation". The covers are now Kling-generated, so it now adds "and the cover art was redrawn with Kling AI". The Etsy disclosures are generic ("created with generative AI") and still accurate.

## Harness changes (`tools/verify.py`)

- **Page finding:** outcome-guide and route pages are found by running head, not by fixed page numbers.
- **Parser:** `parse_outcomes` reads the 2-line box format.
- **Ledger references:** both refs on every day page must land on a ledger page covering that day.
- **New P9 checks:**
  - six guide pages with five days each;
  - two complete ledger sets for Days 1 to 30;
  - a compare page;
  - page count 52.

Results: 60/60 outcome entries parse in each book, all route cells match, and win rates are unchanged (CEO 9.00%, Millionaire 6.42%, President 23.06%).

## Left for P6

- **Etsy edition:** the cover is still PDF page 1, so PDF index = printed + 1 (×3 books).
- **Listing text:** "53 PDF pages … The file page number is one higher" stays until P6 decides on the separate-cover file.
