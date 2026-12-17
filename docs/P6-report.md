# P6: page cross-references and the cover/page offset

Status: **done.** The harness reports **0 failures** across all three books (98 checks).

## 1. Extractor and resolver (`tools/verify.py`: `resolve_refs`)

**What it scans.** Every "page N", "pages N to M", "N, or page M" and "N to M and P to Q" in:
- every interior page;
- the two teaching pages of the Etsy teacher pack;
- every package text file: KDP submission, Etsy listing, pitches and START-HERE.

**How it decides the target.** It reads the words around each reference to work out what the reference should point to: ledger, outcome guide, days, report or pitch, sample routes, the compare page, words, practice, goals, or front matter.
- It reads the clause holding the reference first, then the rest of the sentence, then the earlier part of the sentence.
- It then checks that **every** page in the referenced range has the matching running head.
- A reference it can't classify counts as a failure, so a new kind of reference can't slip through unchecked.

**Day pages get a stricter check.** Each day page must send the reader to the guide page holding that exact day, and to both ledger pages covering that day.

**Result:**

| Book | References | Unresolved |
|---|---|---|
| CEO | 76 | 0 |
| Millionaire | 78 | 0 |
| President | 78 | 0 |

**Checking the checker.** I planted wrong references and every one was flagged:
- an old guide range (41 to 50);
- the report pointed at the second ledger;
- sample routes pointed at the compare page;
- a ledger reference pointed at the guide;
- a reference to nothing in particular.

That test also exposed a bug. A reference in the first sentence of a text lost its first letter, so "Ledger" was read as "edger". It's fixed.

## 2. What was wrong before P6

After P9, every interior reference already resolved, because the page map had been rebuilt from one place. P6 found three remaining problems:

- **The Etsy edition put the colour cover at PDF page 1**, so every printed page N opened as PDF page N+1 in a viewer.
- **The listing text described that offset.** It read "53 PDF pages", "print PDF pages 2–53" and "The file page number is one higher than the printed number".
- **Millionaire teacher guide:** "1 to 4 are practice and 5 to 34 are decisions" didn't name the second range as pages. It now reads "pages 5 to 34 hold the decisions", which is clearer for a reader and checkable.

(The Millionaire/President day-page footer bug was fixed in P9.)

## 3. Etsy edition: cover as a separate file

**Convention:** references use printed page numbers, and the printed page number equals the PDF page index in every edition.

- `Etsy/<title>.pdf` is now the 52-page interior. The harness checks it page by page against the KDP interior.
- `Etsy/<title>-Cover.pdf` is the one-page colour cover.
- The listing now offers **three files**. That's within Etsy's five-file limit for digital listings.
- **Updated:** both listings (what you get, printing notes, seller notes), START-HERE, and Gallery image 6 ("A 52-page book, a color cover and a 5-page teaching pack").
- **Unchanged:** the promotion sample (cover plus the opening pages) still includes the cover. It's a preview, and it contains no references that resolve outside itself.

## 4. Other fixes made on the way

Both START-HERE files described the cover art as the original OpenAI illustration ("1536 × 1024", "1086 pixels wide"). Since P8 that's false. They now say the cover was redrawn with Kling AI at 2496 px and resampled to 2100 px for print.

## Decision for you

**Three files instead of two.** The trade-offs:
- It's slightly more friction for a buyer, and the cover file is optional.
- The alternative is keeping the cover inside the book as an unnumbered page 0. Many PDF viewers can't show a page 0, so the offset would come back.

I'd keep the separate file.
