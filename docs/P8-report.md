# P8: cover and interior art (ART_STYLE = match-interior), awaiting decision

Status: **not finalized.** The covers are unchanged. P8 asks for a contact
sheet before anything is finalized; it's in `docs/P8-contact-sheet.png`.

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
