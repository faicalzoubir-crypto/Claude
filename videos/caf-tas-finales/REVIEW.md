# REVIEW — draft without voice, with photo placeholders (26 Nov 2026)

## State
- All 8 slots hold the user's photos (source/, originals in source/originals/):
  img1 IMG_7434 (Wydad) · img2 IMG_7435 (Espérance) · img3 IMG_7437 (TV frame of the walk-off, the user's
  "Img 3") · img4 bottom panel of the IMG_7438 collage (Mané) · img5 top panel of the IMG_7439 collage (Mané)
  · img6 the penalty (Díaz / Mendy; the user labelled it "Img 5") · img7 IMG_5965 (CAS) · img8 IMG_7441.
- 27 Nov: scene s2b added (19–26 s, the Wydad president's statement, img9 IMG_7449), film now 98 s.
  Guillemets «» left out of the on-screen quote: they render mirrored in RTL; «رئيس الوداد:» introduces it.
- img1 (470 px), img4 (399 px), img5 (495 px) and img2 (770 px) are small web copies: upscaled with Lanczos +
  light sharpening, still soft. Because img1 is too small for a half-screen, s1 is two rounded cards.
- No voice yet: captions and beats run on ESTIMATED word times. Voice → `assets/voice/`, align the words
  (→ `assets/voice/words.json`), `python3 tools/build.py`, re-render.

## Creative calls
- Hook: split screen as two rounded cards (img1 over img3) on their blurred copies, red and green
  labels on the cards. Frame 0 already shows both photos, both labels and «جوج نهائيات.» (the thumbnail).
- Every on-screen beat lands on the word that says it (script.json anchors). In s4 this means the photo
  changes follow the voice (≈ 7 s on img3, then ≈ 1.5–3 s per photo) rather than a strict 4 s cadence.
- s6: rows arrive on «واش», «والحكم», «السنغال», «والحكم» (2nd); rows 3–4 are not spoken, so they arrive
  with the second half.
- s7: the two lines of the dark box appear together on «ولكن» (on «ثياو» the second line would hold
  only 1.4 s before the cut).
- Progress bar fills right → left (Arabic reading direction).
- No music and no sound effects (the brief allows none; serious tone).

## Measured / looked at
- `check`: 0 errors. Warnings kept on purpose:
  - `outside_safe_zone` (33): the tool's zone starts at 288 px; the brief's starts at 250 px. Labels sit at
    262–322 px. Below 840 px all text stays left of x 875 (right-hand action rail).
  - `contrast_aa_failure` (2): white on the brief's green #26B070 is 2.79:1 (3:1 wanted) for the 32 px
    bold labels. Readable on a phone; fixable with dark text on the green if wanted.
  - `film_silent`: voice pending.
  - `timeline_track_too_dense`: all 52 caption groups live on one captions track, by design.
- Looked at 15 beat frames (contact sheet): fixed an overflowing table cell and the off-centre frame-0 line.
- Not checked: how the real photos crop in the 900 × 540 / 900 × 420 cards, sync with the real voice,
  any sound (nothing to hear yet).

## Weakest shot
- s4 beats «حوالي ربع ساعة» and «ماني كيرجّع صحابو» hold about 1.5 s each on the estimate: check them
  against the real voice first.

## Facts
- Every name, date and number on screen comes from the brief, as given. Nothing was added or checked
  against outside sources.
