# Higgsfield version: what was generated

58 credits for the film: 11 keyframes (GPT Image 2.6, high, 2K, 2 credits each) and 6 clips (MiniMax Hailuo, 768p, 6 s).
The Darija voice-over added 3.5 credits (14 lines plus a 3-engine test).
The real page 137 is not generated: `tools/hf_screens.py` renders it from the HTML of the
illustrated version, and those renders are given to the image model as references.

## Keyframes (`keys/`)

| File | Job | Made from | Content |
|---|---|---|---|
| k1 | 14c7693b | text | Medium shot: she writes at the desk, lamp on the left (reference for every other frame) |
| k2b | c93a3906 | k1 + notebook frame of the promo | Top-down: both lines written, right hand from the bottom |
| k2a | e2701e88 | edit of k2b | Same, line 2 erased, pencil at its start |
| k3 | 999babf6 | k1 | Close-up: frown at the correction sheet, pencil in the right hand |
| k4a | 522ba669 | k1 + `refs/scr_124` | Over the shoulder: tablet on page 124 |
| k4b | bfa824e8 | edit of k4a + `refs/scr_zoom` | Same, zoomed on « Propriété », ln(aʳ) = r ln(a) highlighted |
| k5f | 4ddb616f | edit of k3 | Close-up: relieved smile, pencil in the right hand |
| k5n_a | 84a6c171 | edit of k2b | Top-down: pencil on « 2 ln x » |
| k5n_b | 9463a3fe | edit of k2b | Top-down: 2 ln x crossed out, (ln x)² ≠ 2 ln x written; a stray « ; » was erased by hand → `k5n_b_fix` (upload a8948117) |

## Clips (`shots/`)

| File | Job | Model | Start → end frame | Used |
|---|---|---|---|---|
| shot1 | 8e3eb6bf | Hailuo 2.3 Fast | k1 | 0–4 s |
| shot2 | 210a6217 | Hailuo (minimax) | k2a → k2b | 0.2–5.9 s, x1.43 |
| shot3 | c112bba7 | Hailuo 2.3 Fast | k3 | 0–2.5 s |
| shot4 | 03210a40 | Hailuo (minimax) | k4a → k4b | 0–5.9 s |
| shot5a | f0eeba0d | Hailuo 2.3 Fast | k5f | 1.6–2.7 s |
| shot5b | a9416f76 | Hailuo (minimax) | k5n_a → k5n_b_fix | 1.1–5.85 s, x1.83 |

Hailuo 2.3 does not accept an end frame, so the shots that must land on exact text
(the written line, page 137, the correction) use the older `minimax` variant.

The first version of shot 5 (her facing the camera, writing at the bottom of the frame) was
dropped: the text faced the camera and she wrote with her left hand. Each writing shot
is now either top-down from her side (text facing her, right hand from the bottom right)
or shows her face without readable text.

Shot 6 (push into the tablet + white flash) is not generated: `tools/hf_edit.py` builds it from `keys/k4b.jpg`.

## Voice lines (`voice/`)

`text2speech_v2`, variant `minimax`, preset voices Yara (`fd25dc29-6495-5df3-9332-26bb58fdd575`) and
Marcus (`6f98d3dd-324f-4845-8c28-c1d1647a06cd`). About 0.25 credits per line.

| File | Job | Voice | Text |
|---|---|---|---|
| raw_v1 | 257f50e7 | Yara | تلاتة د الليل... بقا ليا غير هاد التمرين. |
| raw_v2 | 5f4c4ce4 | Yara | لوغاريتم إكس مربع... كيولي جوج لوغاريتم إكس. |
| raw_v3 | 1c57fb74 | Yara | تسنا... واش متأكدة؟ |
| raw_v4 | 9b1f936a | Yara | نشوف فالكاهي... صفحة مية و سبعة و تلاتين. |
| raw_v5 | 8613e0a0 | Yara | آه! هنا المربع على اللوغاريتم، ماشي على إكس. |
| raw_p1 | 92941464 | Marcus | هادي هي القاعدة الصحيحة... و كل قاعدة مشروحة فالكاهي. |
| raw_p2 | c58a927c | Marcus | كاهي التلميذ... رياضيات، تانية باكالوريا. |
| raw_p3 | 11591f15 | Marcus | سبعة د الفصول، ميتين و سبعين صفحة، و فهرس مفصل. |
| raw_p4 | fc882bc4 | Marcus | من الاشتقاق... حتى للأعداد العقدية. |
| raw_p5 | 3a7ff106 | Marcus | كل درس خطوة بخطوة: تعريف، أمثلة، و حلول مفصلة. |
| raw_p6 | 9707007e | Marcus | و تمارين مصححة... كل حل مشروح مرحلة بمرحلة. |
| raw_p7 | 74355a34 | Marcus | باش تفهم... ماشي غير تحفظ. |
| raw_p8 | 3e5a715a | Marcus | السيمستر الأول كامل، فكاهي واحد. |
| raw_p9 | 42588cc0 | Marcus | حجز النسخة ديالك دابا... الباك كيتوجد من اليوم. |

Engine test on one Darija line, checked by transcribing it back with Whisper: MiniMax came back almost word for word;
ElevenLabs was intelligible but slow, with long pauses; Seed Audio was read with an English accent.
`raw_v2` says a stray syllable after the last « إكس »; `lines.json` cuts it at 5.1 s.
