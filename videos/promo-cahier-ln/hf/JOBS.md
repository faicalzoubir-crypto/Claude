# Higgsfield version: what was generated

58 credits in total: 11 keyframes (GPT Image 2.6, high, 2K, 2 credits each) and 6 clips (MiniMax Hailuo, 768p, 6 s).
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
