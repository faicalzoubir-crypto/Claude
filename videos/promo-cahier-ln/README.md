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

### Darija voice-over

`livrables/Promo_erreur_ln_higgsfield_darija.mp4`: the same film with a Moroccan Darija voice. In the intro you hear
her inner voice (MiniMax TTS, voice « Yara »); over the promo, a narrator (MiniMax, « Marcus »). The music and
effects duck about 11 dB under the voice. -14 LUFS.

| Start | Voice | Darija | Meaning |
|---|---|---|---|
| 0.40 s | elle | تلاتة د الليل... بقا ليا غير هاد التمرين. | Trois heures du matin... il me reste juste cet exercice. |
| 4.10 s | elle | لوغاريتم إكس مربع... كيولي جوج لوغاريتم إكس. | ln x au carré... ça devient 2 ln x. |
| 8.60 s | elle | تسنا... واش متأكدة؟ | Attends... je suis sûre ? |
| 10.80 s | elle | نشوف فالكاهي... صفحة مية و سبعة و تلاتين. | Je regarde dans le cahier... page 137. |
| 16.40 s | elle | آه! هنا المربع على اللوغاريتم، ماشي على إكس. | Ah ! Ici le carré porte sur le ln, pas sur x. |
| 22.15 s | narrateur | هادي هي القاعدة الصحيحة... و كل قاعدة مشروحة فالكاهي. | Voilà la bonne règle... et chaque règle est expliquée dans le cahier. |
| 26.95 s | narrateur | كاهي التلميذ... رياضيات، تانية باكالوريا. | Le Cahier de l'élève... Maths, 2e Bac. |
| 30.40 s | narrateur | سبعة د الفصول، ميتين و سبعين صفحة، و فهرس مفصل. | 7 chapitres, 270 pages, et un sommaire détaillé. |
| 35.70 s | narrateur | من الاشتقاق... حتى للأعداد العقدية. | De la dérivation... jusqu'aux nombres complexes. |
| 38.95 s | narrateur | كل درس خطوة بخطوة: تعريف، أمثلة، و حلول مفصلة. | Chaque leçon pas à pas : définition, exemples et solutions détaillées. |
| 45.00 s | narrateur | و تمارين مصححة... كل حل مشروح مرحلة بمرحلة. | Et des exercices corrigés... chaque solution expliquée étape par étape. |
| 49.95 s | narrateur | باش تفهم... ماشي غير تحفظ. | Pour comprendre... pas seulement apprendre par cœur. |
| 53.20 s | narrateur | السيمستر الأول كامل، فكاهي واحد. | Tout le semestre 1, dans un seul cahier. |
| 56.70 s | narrateur | حجز النسخة ديالك دابا... الباك كيتوجد من اليوم. | Réserve ton exemplaire maintenant... le Bac se prépare dès aujourd'hui. |

To change a line, edit `hf/voice/lines.json` (text, start `at`, speed-up `tempo`, pause cap `cap`) and regenerate only
that `raw_<id>.mp3` (Higgsfield `text2speech_v2`, variant `minimax`, same voice id, about 0.3 credits). Then:

```bash
python3 tools/hf_voice.py                         # hf/work/vo.wav: trimmed, pauses shortened, levelled, placed
python3 tools/hf_edit.py --mix-only --darija      # mix (needs hf/work/intro.mp4 from a full run)
```
