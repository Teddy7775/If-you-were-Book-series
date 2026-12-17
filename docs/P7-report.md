# P7: age band moved to 9–13

## Where the band changed

Generated from source (rebuilt):
- `CEO/Source/compose.py`: cover ("for Ages 9–13"), title page, and the first Etsy gallery panel ("for ages 9 to 13").
- `Millionaire/Source/produce.py` and its identical copy `President/Source/produce.py`:
  - cover and title-page subtitle;
  - KDP "Intended ages" and subtitle;
  - Etsy title;
  - library pitch subject line;
  - Etsy tags: "teen budgeting" became "kids budgeting", and "life skills teens" became "life skills for kids";
  - KDP keywords: "real world math for teens" became "real world math for kids", "financial literacy for middle school" became "financial literacy for ages 9 to 13", and "leadership activities for teens" became "leadership activities for kids".
- The regenerated outputs: the Interior, Wrap, Etsy PDF, gallery, cover images, previews, `KDP/Submission.txt`, `Etsy/Listing.txt` and `Promotion/Pitches.txt` for Millionaire and President.

Hand-written (CEO), edited directly:
- `CEO/Amazon-KDP/Submission.txt`:
  - subtitle;
  - audience ("Set the reading age range to 9 to 13");
  - description ("For ages 9–13.");
  - keyword "teen financial literacy activities" became "financial literacy activities for kids";
  - category "Young Adult Nonfiction / Business & Economics" became "Juvenile Nonfiction / Activity Books". Young Adult is a 12–18 shelf and doesn't fit.
- `CEO/Etsy/Listing.txt`: title, plus the tags "kids money skills" and "life skills for kids".
- `CEO/Promotion/Pitches.txt`: subject line ("for ages 9 to 13"), "Designed for ages 9–13", and "a kids’ business workshop".

Kept on purpose: "middle school math" (CEO Etsy tag) and "civics for middle school students" (President keyword). Ages 11 to 13 are middle school, and it's a real search term. The series branding and slogans are unchanged.

## New harness check

The check finds every "ages X to Y" or "ages X–Y" in the Etsy PDF (cover plus interior), the KDP wrap, and each package's listing and pitch text. It fails on any band other than 9–13, and on any "teen" or "young adult" wording. All three books pass, with 9, 8 and 7 mentions. "Ages 9–13" is the only en dash the human-style check allows.

The harness result is still 5 failures, the same known P6 items.

## Difficulty spot-check (flagged, not rewritten)

**Reading level.** This is an approximate Flesch-Kincaid grade, using my own syllable heuristic; the standard tool couldn't load its dictionary here.

| Book | Story | Options | Questions | Notes | Hardest day |
|---|---|---|---|---|---|
| CEO | 4.8 | 3.4 | 4.4 | 4.2 | Day 26 (7.5) |
| Millionaire | 5.1 | 2.6 | 4.1 | 3.8 | Day 28 (6.0) |
| President | 6.5 | 6.0 | 5.0 | 4.7 | Day 24 (6.9) |

Ages 9 to 13 are roughly US grades 4 to 8, so the prose fits. President reads hardest.

**Hardest math, by US Common Core grade.**

| Book | Day | Task | Grade | Verdict |
|---|---|---|---|---|
| Millionaire | 27 | What ticket sales make 25% equal a $24,000 fee? (find the whole from a part and a percent) | 6 to 7 | **Too hard for 9 and 10** |
| Millionaire | 8 | At what sales do 25% and a $12,000 fee tie? | 6 to 7 | **Too hard for 9 and 10** |
| Millionaire | 9 | 25% off $40,000 then add $4,000, compared with $8,000 off | 7 (multi-step percent) | **Too hard for 9 and 10** |
| President | 16 | Does a 40% chance of rain mean rain on 40% of the islands? | 7 (probability, conceptual) | Borderline. It can be discussed without calculating. |
| President | 26 | Split 50 boxes 60:30:10 proportionally | 6 (ratios) | OK. Halving works, so it's reachable at 9 or 10. |
| President | 28 | 6 of 10 as a percentage, and 9 of 10 | 6 | OK with tenths |
| CEO | 26 | Average cost per table ($180 across 6) | 5 | OK |
| CEO | 9 | Cost per copy ($40 for 80 copies is 50 cents) | 5 | OK |
| CEO | 2 | Simplify 9/12 | 4 | OK |
| Teacher guides | | "Two thirds of 21" and "112 vs 113 visitors" | 5 to 6 | OK. Labelled for older learners. |

**Most advanced vocabulary.**
- **President:** unanimous, compulsory, proportionally, itemized, abstention, charter, oversight, conflict of interest. The glossary defines charter, Assembly, abstention, oversight and conflict of interest. **It doesn't define unanimous, compulsory, proportionally or itemized.** Unanimous matters most, because Day 29 hinges on it.
- **Millionaire:** opportunity cost, obligation, arrangement, accessories. The key terms are in the glossary.
- **CEO:** contribution per unit, opportunity cost, break-even, variable cost. All are in the glossary.

**Too easy?** At 13, the CEO math (whole dollars, simple fractions) is easy. The challenge there is in the linked days and the trust gates, not the arithmetic. The teacher guide's "Older players" item is the only stretch task.

### Options for the flags

1. **Millionaire percent days (8, 9 and 27).** Add a one-line hint to each question, such as "25% is one quarter, so the fee is a quarter of sales." The decision stays the same and the math becomes reachable at 9 or 10. Each is a single sentence in the question field, with no change to values.
2. **President vocabulary.** Add "Unanimous" to the glossary page in place of a weaker entry. The page holds five entries, so it would be a swap, not an addition. Or gloss the words inline on Days 24, 26 and 29.
3. **CEO top end.** Leave it. The book is honest about being arithmetic-light, and the band now tops out at 13, not 17.

## Follow-up fixes (approved 17 Dec 2026)

- Millionaire Days 8, 9 and 27: each first question now ends with a one-line hint. For example: "Hint: 25% is one quarter, so ask what number $12,000 is a quarter of." Day 9's hint reads "25% off means you pay three quarters of the price." Values and decisions are unchanged.
- President: each hard word is explained where the reader first meets it, instead of in the glossary.
  - Day 14: "compulsory, meaning the court says you must do it"
  - Day 26: "proportionally, so each island gets the same share of what it ordered"
  - Day 28: "an itemized bulletin that lists every promise one by one"
  - Day 29: "calls it unanimous, as if every delegate had voted yes"
