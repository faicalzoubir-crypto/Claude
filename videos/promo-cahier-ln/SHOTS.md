# Promo « erreur ln » — prompts for the live-action intro

Source promo: `Promo_erreur_ln_cahier.mp4` (50 s, 1080×1920). It runs:

| Time | Content |
|---|---|
| 0–4.4 s | Notebook photo: (ln x)² = 2 ln x, « FAUX ! » |
| 4.5–11.6 s | « On vérifie dans le cahier » on the tablet, to page 137 |
| 11.6–15.5 s | « La bonne règle » |
| 15.5–50 s | Book ad (title, cover, contents, chapters, solved exercises, call to action) |

The new intro (about 22 s) replaces 0–11.6 s. After the white flash, the cut goes
to « La bonne règle » (11.6 s), then the ad runs as it is. That makes about 60 s in total.

## Why the prompt changes

- **Video generators garble handwritten maths and screen text.** A wrong formula
  on screen ruins a maths promo. So no readable text is generated. The real
  notebook and the real PDF pages go in during editing.
- **The tablet screen is generated pure green** so the real scroll to page 137
  can be keyed onto it, including under the finger.
- **No white flash is generated.** It's added in the edit, timed to the cut.
- **Generate each shot as its own clip** (about 8 s; trimmed in the edit) from the same
  reference image, so the girl and the room stay the same.

## Step 0: reference image (generate first, reuse in every shot)

```
Photorealistic portrait, vertical 9:16. A Moroccan high-school student in her Bac year, natural look, no makeup, dark hair tied back, simple grey knit sweater, sitting at a wooden desk in her small bedroom at night. Warm desk lamp on the left, math notebook with squared paper, pencil, calculator, printed exam sheet, a tablet lying face up. Cinematic, shallow depth of field, soft warm tungsten light, cool dark background. No logos, no text.
```

Use it as the start frame or character reference (Veo "ingredients", Kling "elements", or Runway/Luma image reference) for all shots.

## Shared block (paste at the start of every shot)

```
Same girl and room as the reference image: Moroccan high-school student, dark hair tied back, grey knit sweater, wooden desk, warm desk lamp at night, squared-paper math notebook, pencil, calculator, printed exam sheet, tablet. Photorealistic, cinematic, shallow depth of field, warm tungsten light, vertical 9:16, natural skin and hands, natural room sound only, no music, no logos, no watermark, no subtitles, no on-screen text.
```

## Shots

**Shot 1 (4 s)**
```
Medium shot, slow push-in. She studies at the desk, focused, writing in her notebook under the lamp. The notebook writing is soft and out of focus. Quiet night, faint pencil scratching.
```

**Shot 2a (2 s): hand insert**
```
Extreme close-up, top-down, of her hand writing quickly and confidently with a pencil on squared paper. Focus on the pencil tip; the handwriting is blurred and not readable. Pencil scratching sound.
```
In the edit, 2a cuts to **shot 2b**: the real notebook from the promo (two lines, red circle, warm grade). That one has the correct maths.

**Shot 3 (3 s)**
```
Close-up on her face lit by the lamp. She stops writing, looks from her notebook to the printed sheet beside it, frowns, unsure. Her pencil taps the notebook twice. Slight tension. Paper out of focus.
```

**Shot 4 (6 s): green screen**
```
Over-the-shoulder shot. She picks up a tablet. The tablet screen is a flat, evenly lit pure chroma-green (#00FF00) with no interface, no reflections, no glare. Her index finger swipes up quickly several times, then slows and stops. She then spreads two fingers on the screen to zoom. Fingers clearly in front of the green screen. Tablet held fairly steady, all four screen corners visible.
```

**Shot 5 (3 s)**
```
Close-up. Her face lights up with a small smile of understanding. She crosses out a line in her notebook with one firm stroke, writes a short line under it, then nods, relieved. Notebook seen at an angle, handwriting out of focus.
```

**Shot 6 (3 s): green screen**
```
The camera pushes slowly toward the tablet in her hands until the flat pure chroma-green (#00FF00) screen fills the whole frame. Screen evenly lit, no reflections, no interface.
```

## Delivery

- 9:16 MP4, 1080×1920 if possible (720×1280 is fine; I'll upscale), 24 or 30 fps
- Names: `shot1.mp4`, `shot2a.mp4`, `shot3.mp4`, `shot4.mp4`, `shot5.mp4`, `shot6.mp4`
- Keep the generated room sound.

## Edit plan once the clips are in

1. Trim and grade every shot to one warm look; put the real notebook insert in as 2b.
2. Shots 4 and 6: key the green and corner-track the screen, then put in the real
   scroll from the promo (4.5–11.6 s) ending on page 137, « Propriété »,
   ln(aʳ) = r·ln(a), with the zoom.
3. White flash at about 22 s, then « La bonne règle » and the ad from the promo.
4. Room sound under the intro, the promo's music from the flash on, mastered to −14 LUFS.
