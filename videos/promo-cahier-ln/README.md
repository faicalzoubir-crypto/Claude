# Promo « erreur ln » : illustrated intro

A 22 s illustrated intro (night, desk lamp, a Bac student) spliced onto the existing promo
`source/Promo_erreur_ln_cahier.mp4` at 11.55 s, just before « La bonne règle ». About 60 s in total, 1080×1920, 30 fps.

| Time | Scene | Shot |
|---|---|---|
| 0–4 s | `s1` | Bedroom at night, she writes under the lamp, slow push-in |
| 4–8 s | `s2` | Notebook: she writes line 2, turning (ln x)² into 2 ln x |
| 8–9.6 s | `s3` | Close-up: she looks at the correction sheet and frowns |
| 9.6–11 s | `s4` | The pencil taps « 2 ln x », a « ? » |
| 11–17 s | `s5` | Tablet over the shoulder: fast scroll 124 → 137, stops on « Propriété », pinch zoom on ln(aʳ) = r ln(a), highlight |
| 17–18.2 s | `s6` | Close-up: it clicks, she smiles and nods |
| 18.2–20 s | `s7` | She crosses out « 2 ln x » and writes (ln x)² ≠ 2 ln x |
| 20–22 s | `s8` | Push into the tablet screen, white flash |
| 22–60.4 s | promo | The existing promo from « La bonne règle » to the end |

Sound: room tone and pencil (synthesised from filtered noise), soft swipes, a whoosh into the flash; then the promo's own music.

## Rebuild

The scene files in `compositions/` are generated, so edit `tools/*.py` and not the HTML.

```bash
python3 tools/build.py                                   # writes compositions/*.html and index.html
node tools/measure.cjs '{"s2":"s2-page","s4":"s4-page","s7":"s7-page","s5":"s5-p137"}'   # after a layout change
python3 tools/build.py                                   # again, with the measured positions
python3 tools/sound.py                                   # room.wav and pencil.wav
npx hyperframes render -o livrables/draft.mp4
```

`measure.cjs` exists because the render mounts scenes hidden, so text positions (for the pencil
and the zoom) are measured once with Playwright and stored in `tools/pos.json`.

## Photoreal version (Higgsfield)

`livrables/Promo_erreur_ln_higgsfield.mp4`: the same 22 s story filmed photoreal (keyframes from
GPT Image 2.6, animated with MiniMax Hailuo), then the same promo tail. 60.4 s, -14 LUFS.
Job IDs, prompts and costs are in `hf/JOBS.md`.

| Time | Shot |
|---|---|
| 0–4 s | Medium shot, push-in, she writes under the lamp |
| 4–8 s | Top-down: her right hand writes = x + (1 − 2 ln x)/x |
| 8–10.5 s | Close-up: she frowns at the correction sheet |
| 10.5–16.3 s | Over the shoulder: fast swipe to page 137, « Propriété », pinch zoom |
| 16.3–17.4 s | Close-up: it clicks, she smiles |
| 17.4–20 s | Top-down: she crosses out 2 ln x and writes (ln x)² ≠ 2 ln x |
| 20–22 s | Push into the screen on ln(aʳ) = r ln(a), white flash |

```bash
python3 tools/hf_screens.py && node tools/hf_screens.cjs   # real page renders used as references
python3 tools/hf_edit.py                                   # cut, push-in, sound, mastering
```
