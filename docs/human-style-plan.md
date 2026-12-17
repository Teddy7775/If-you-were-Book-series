# Human-style pass: plan and voice samples (for approval)

Scope (decided 17 Dec 2026): **symbols/layout and wording**, all three books
and their listings. Runs as a new step **after P5** (numbers final) and
**before P9/P6** (page layout), so text length changes are absorbed by the
reflow. Nothing in this file has been applied yet.

AI-content disclosure on KDP and Etsy stays as it is. This pass improves
readability; it doesn't change what the books must disclose.

## 1. What's there now (per book interior)

| Pattern | CEO | Millionaire | President |
|---|---|---|---|
| Spaced slash separators `    /    ` | 305 | 305 | 305 |
| ALL-CAPS label lines | 215 | 230 | 230 |
| Checkboxes `[    ]` | 60 | 60 | 60 |
| Minus signs `−` in results | 33 | 36 | 61 |
| `*` link markers | 17 | 17 | 18 |
| Numbered rules `01    /` | 23 | 23 | 23 |
| Stock phrases ("Record…", "The difference is…", "Keep this choice for Day…") | ~6 | ~33 | ~38 |

## 2. Symbols and layout: replace with words, keep the function

Some symbols carry game instructions (minus signs, stars, checkboxes). These
get **redesigned as words**, not deleted.

| Now | Proposed |
|---|---|
| `IF YOU WERE THE CEO     /     TEDDY NANA` | *If You Were the CEO* left, *Teddy Nana* right, no separator |
| `DAY 01   /   OPEN` | **Day 1: Opening the shop** |
| `01    /    Open your books` | **1. Open your books** |
| `MY CALL     [    ]  A       [    ]  B` | **My choice: A or B** (circle one) |
| `RESULTS    /    p. 41` | Turn to page 41 to see what happened. |
| `Ledger p. 35    /    Update both cash and trust.` | Write today in your ledger on page 35. |
| `A     −$1,500     /     +0 trust` | **If you chose A:** you spend $1,500. Trust stays the same. |
| `B     +$60     /     +1 impact` | **If you chose B:** you take in $60,000 and gain 1 impact point. |
| `*` + footnote "Apply the earlier choice…" | A sentence on that entry: "Did you pick the sturdy board on Day 3? Then …" |
| `CHECK THE NUMBERS` / `YOUR DECISION` | Check the numbers / Your decision (sentence case) |
| Footer `THE CARDBOARD ARCADE     /     30-DAY CHALLENGE     05` | The Cardboard Arcade ……… 5 |

The ledger keeps its columns. Its instruction becomes "Subtract what you
spend, add what you take in", which teaches what the minus sign was doing.

## 3. Wording: voice samples

House rules: talk to the reader as "you"; mix short and long sentences; use
contractions; let characters speak; explain *why* before *what*; no stacked
one-line commands; no formula openers ("The difference is…"); no em dashes;
reading level for ages 9-13.

**Millionaire, Day 2 explanation**
- Now: *The second room costs another $50,000. It lets two groups meet at once. Save this choice for Day 21.*
- Proposed: *The second room costs $50,000 more. In return, two groups can use the cinema at the same time. Remember which one you picked, because it comes back on Day 21.*

**President, Day 2 explanation**
- Now: *A difference of 6 would erase the saving. Ask how often service has stopped and what a replacement usually costs. Keep this choice for Day 11.*
- Proposed: *If one missed crossing ever cost more than 6 credits, the cheap call list would stop being cheap. So before deciding, ask how often the boat has really broken down, and what it cost last time. Hold on to your answer. Day 11 brings it back.*

**CEO, Day 2 explanation**
- Now: *Nine twelfths simplifies to three quarters. A racing club is useful for race fans but may miss builders. Ask what visitors would actually do first.*
- Proposed: *If nine out of twelve families pick building, that's three quarters of them. Asking the racing club would only have told you what racers like. Next time, watch what visitors actually do first.*

**Rules page (Millionaire/President)**
- Now: *Commit to one option. Write your reasoning and try the number or evidence question before checking the guide. … Use the outcome only once.*
- Proposed: *Pick A or B before you look anything up. Jot down why, and have a go at the questions. Then check the guide. Once a result is in your ledger, leave it there. No going back for a better one.*

## 4. Conflicts and costs

- **P9 conflict.** P9 compresses the outcome guides to 5-6 days per page.
  Word-based results are longer. Realistic target: 4 days per page. P9's
  numbers need revising, or the pages saved for a second ledger shrink.
- **Fit checks.** The generators assert that text fits its box, so overflow
  fails the build instead of printing badly. Good, but expect several
  rounds of trimming.
- **Harness.** The outcome-guide parser reads the current `A −$1,500 / +0`
  format; it'll be updated to read the new wording.
- **CEO listings** are hand-written (not generated), so they're rewritten by
  hand.
- **Amounts in text.** About 90 explanations repeat numbers. After rewriting,
  the harness needs a check that every number in the text matches the data.
