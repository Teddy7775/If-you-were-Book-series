# P8: cover and interior art (ART_STYLE = match-interior)

Status: **done.** All three covers now use pen-and-ink art with colour on the
characters, matching the engraving-style interior. Final wraps are in
`docs/P8-final-covers.png`. The original paintings are kept in
`docs/P8-originals/` so the change can be undone.

## What I tried: restyle in code (`tools/inkstyle.py`, needs `opencv-python-headless`)

The tool restyles the existing cover art, so composition and characters stay exactly the same. I tried three treatments:

1. **Ink only** (outlines plus hatching on white). Closest to the interior, but **rejected**. Dropping colour turned the Black lead characters (the CEO girl, the Millionaire boy, the President) white-skinned, which breaks P8's "keep character identity".
2. **Ink over a pale wash.** **Rejected.** The 45% lightening visibly lightened skin tones.
3. **Bold ink over flattened, full-strength colour** (shown on the contact sheet).
   - It keeps skin tones true.
   - It adds outlines and hand-wobbled hatching, and up close it reads as an inked illustration.
   - **But at cover size it's hard to tell from the original.** The painted cartoon look survives, so the style mismatch is only slightly reduced.

Conclusion: code can change line treatment but can't redraw forms. A real
match to the engraving interior needs the cover art redrawn.

## Options

A. **Use treatment 3.** Free, safe for identity, and done in minutes, but it barely fixes the defect.
B. **Redraw the three covers with an image model.** Use image-to-image with the current art as reference, prompted for pen-and-ink cross-hatching with flat colour. Keep composition, skin tones, hair and clothing. This is the only option that actually fixes the style mismatch.
   - Costs: generation credits on a connected service (Kling, Adobe Firefly or Canva), probably several attempts per cover.
   - Risk: identity drift, which needs review and maybe a retry.
   - AI disclosure is already in both listings and stays as it is.
C. **Leave the covers and accept the mismatch.** Many KDP activity books pair a colour cover with line-art interiors. The doc calls this a defect, though, and it's yours to overrule.

## AI redraw (approved 17 Dec 2026), Kling image-to-image, model kling-image-o1

12 credits spent so far, out of about 17,900.

**Round 1: full redraw** (current art for content, interior spot art for style; 2 variants each).
- The style matched the interior.
- **Every variant lightened the Black characters' skin**, even though each prompt named their skin tone. All 6 were rejected. See `P8-ai-round1.png`.

**Round 2: colour the round-1 line art** (the chosen line art plus the original as colour reference).
- **CEO, variant 2: accepted as a candidate.**
  - Ink engraving with colour on the characters and the marble run; the background stays as ink on white.
  - The girl's skin, curls and expression match the original.
  - The boy's skin is left as paper white, while his hair, glasses and shirt match.
  - Saved as `P8-candidates/ceo-ink-spot-colour.jpg` (2496x1664, about 365 dpi in the cover slot). Mock-up: `P8-ceo-cover-mock.png`.
- **Millionaire and President: both variants failed.** The model copied the original painting instead of colouring the line art, so the style change was lost.

**Round 3: colour the round-1 line art, with a face guide and the CEO result as style reference** (4 credits; 16 spent in total).
- **Millionaire and President: both variants passed.** The model coloured the line art instead of copying the painting.
  - Skin tones match the originals (sampled on the Millionaire leads: boy 128/63/32 vs original 133/61/27; girl 167/94/53 vs 176/89/40).
  - Hair, clothing, props and composition are unchanged.
- **Variant 2 chosen for both.** It's closer to the original skin tones than variant 1, whose Millionaire girl came out lighter.

**CEO fix, done in code with no credits.** The accepted CEO candidate still had the boy's face, ear, neck and forearm in paper white. Once the other two covers had fully coloured characters, that would have been the only uncoloured lead in the series.
- I tinted those areas with a multiply blend, using seeded white regions plus a hand-placed mask for the hatched neck.
- His glasses lenses are left white on purpose.
- Weakness: the tint is flat, while the girl has the model's shading. It reads fine at cover size; up close the difference shows.

## Wired in

- `CEO/Source/print.jpg`, `Millionaire/Source/art.jpg` and `President/Source/art.jpg` are replaced. Each is resized to the original 2100x1400 (3:2), so the slot geometry is unchanged.
- I rebuilt all three books: interior, wrap, Etsy edition, gallery and promotion front.
- Millionaire and President also use `art.jpg` on one interior page (`produce.py` line 192), so that page now shows the new art as well. This is consistent, not a regression.
- Harness: unchanged. The only failures are the 5 known P6 ones (Etsy cover offset ×3, footer numbers ×2).

## Disclosure

All three covers are now AI-generated art. The AI-content disclosure in both the KDP and Etsy listings stays as it is, and is now more clearly required.
