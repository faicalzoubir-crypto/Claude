# essaouira-mogador

Faceless Darija explainer reel: «واش ترجع الصويرة موكادور؟» (1080 × 1920, 30 fps, ~90 s). It opens on
André Azoulay's November 2026 call to bring back the name Mogador, tells the history of both names, and ends
by asking viewers whether they agree with changing the administrative name. Current cut: v3
(`livrables/essaouira-mogador-v4.mp4`, 89.6 s, sound effects only, no music). Earlier cuts, with the synthesized
music: v3 (same 89.6 s), v2 (110.8 s) and v1 (history only, 92.6 s), also in `livrables/`.
Brief, facts and sources: `BRIEF.md`.

## Build

```bash
python3 tools/assemble.py      # script.json -> cues.js (timings) + index.html (scene hosts, audio)
python3 tools/sfx.py           # sound effects only (whooshes, tick, hit, riser, thud, flap); no music
python3 tools/reading_script.py  # livrables/script-lecture.md (timed lines for a voice take)
npm run check
npx --yes hyperframes@0.8.177 render --quality high --output livrables/essaouira-mogador-v4.mp4
```

## Layout

- `script.json` — the Darija lines. `«…»` = amber word, `[[…]]` = amber pill; lines in one group stack,
  a new group replaces the block; `title` = big number above the lines; `source` = small tag.
- `lib/text.js` — word-by-word reveal, titles, source tags (`TXT`) and motion helpers (`MOV`).
- `lib/art.js` — the flat vector kit (sky, sea, ramparts, towers, cannons, medina, boats, caravel,
  Phoenician ship, brig, camels, murex, pins…), deterministic.
- `compositions/sN-*.html` — one scene each; `chrome.html` — progress bar, channel pill, chapter label.
- `tools/geo-morocco.js` — Morocco map geometry (Natural Earth, from minurso-sahara).

## Adding a voice later

The user adds music and voice in their own edit, over the SFX-only render. To fit the text to a recorded voice
instead: record against `livrables/script-lecture.md`, transcribe the take (word times), replace the
reading-time estimate in `tools/assemble.py` (`hold_for` / per-unit `t`) with the recorded word times, and add
the voice `<audio>` to the index.

Sound cues: `tools/assemble.py` puts a whoosh on each scene change and a tick on each pill; the extra cues
(thud, riser + hit, flap, end hit) are the `sfx` lists in `script.json`.
