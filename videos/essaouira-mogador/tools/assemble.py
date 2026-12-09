#!/usr/bin/env python3
"""Lay the film out from script.json.

Writes
  cues.js     window.CUES: chapters, scene windows, groups, lines and word reveal times (seconds,
              relative to each scene's start)
  index.html  root composition: scene hosts (alternating tracks, 0.5 s cross-fades), chrome overlay,
              music, sound effects

Timing source: reading time (text + music version, no voice yet). When a voice exists, replace
line_times() with the recorded phrase times and keep the rest.

  python3 tools/assemble.py
"""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "script.json").read_text())

FPS = 30
XF = 0.5            # scene cross-fade
LEAD = 0.55         # scene start -> first word
WORD_STEP = 0.085   # word-by-word reveal step
GROUP_GAP = 0.45    # old group out -> new group in
TAIL = 0.35         # last line hold -> scene end (before the cross-fade)
CTA_HOLD = 2.5

TOKEN = re.compile(r"\[\[(.+?)\]\]|«(.+?)»|(\S+)")


def tokens(text):
    """Split a line into display units: plain words, «highlight» words, [[pill]] (one unit)."""
    out = []
    for m in TOKEN.finditer(text):
        pill, hl, word = m.groups()
        if pill:
            out.append({"k": "pill", "text": pill})
        elif hl:
            # keep the guillemets on screen; a multi-word highlight reveals word by word
            parts = hl.split()
            for i, p in enumerate(parts):
                t = ("«" if i == 0 else "") + p + ("»" if i == len(parts) - 1 else "")
                out.append({"k": "hl", "text": t})
        else:
            out.append({"k": "w", "text": word})
    # bare punctuation ("...", ":") rides on the unit before it
    merged = []
    for u in out:
        if merged and u["k"] == "w" and all(unicodedata.category(ch)[0] == "P" for ch in u["text"]):
            merged[-1] = dict(merged[-1], text=merged[-1]["text"] + u["text"])
        else:
            merged.append(u)
    return merged


def hold_for(units):
    n = sum(len(u["text"].split()) for u in units)
    pill = any(u["k"] == "pill" for u in units)
    return max(1.3, 0.5 + 0.27 * n) + (0.3 if pill else 0)


def round3(x):
    return round(x + 1e-9, 3)


scenes_out = {}
order = []
t = 0.0
sfx = []
for i, sc in enumerate(S["scenes"]):
    start = t if i == 0 else t - XF
    local = LEAD + (0.0 if i == 0 else XF * 0.4)
    if sc.get("title"):
        local += 0.35
    groups = []
    for gi, g in enumerate(sc["groups"]):
        if gi > 0:
            local += GROUP_GAP
        gstart = local
        lines = []
        for text in g:
            units = tokens(text)
            ws = []
            for u in units:
                u = dict(u, t=round3(local))
                ws.append(u)
                if u["k"] == "pill":
                    sfx.append(("pop", start + local))
                local += WORD_STEP * (1.6 if u["k"] == "pill" else 1)
            lstart = ws[0]["t"]
            local = lstart + hold_for(units)
            lines.append({"start": round3(lstart), "units": ws})
        groups.append({"start": round3(gstart), "end": round3(local), "lines": lines})
    if sc["comp"] == "cta":
        local += CTA_HOLD
    end_local = local + TAIL + (XF if i < len(S["scenes"]) - 1 else 0)
    dur = end_local
    scenes_out[sc["id"]] = {
        "comp": sc["comp"], "chapter": sc.get("chapter"), "title": sc.get("title"),
        "source": sc.get("source"), "start": round3(start), "dur": round3(dur),
        "groups": groups,
    }
    order.append(sc["id"])
    if i > 0:
        sfx.append(("whoosh", start))
    t = start + dur

TOTAL = round3(t)

# chapters: from the first scene that carries the name to the start of the next chapter
chapters = []
for sid in order:
    sc = scenes_out[sid]
    name = sc["chapter"]
    if name is None:
        continue
    if not chapters or chapters[-1]["name"] != name:
        chapters.append({"name": name, "start": sc["start"]})
for a, b in zip(chapters, chapters[1:]):
    a["end"] = b["start"]
cta = next(scenes_out[s]["start"] for s in order if scenes_out[s]["comp"] == "cta")
chapters[-1]["end"] = cta
for c in chapters:
    c["start"], c["end"] = round3(c["start"]), round3(c["end"])

CUES = {"duration": TOTAL, "fps": FPS, "xf": XF, "channel": S["channel"], "cta": round3(cta),
        "chapters": chapters, "order": order, "scenes": scenes_out}
(ROOT / "cues.js").write_text("window.CUES = " + json.dumps(CUES, ensure_ascii=False) + ";\n")

# ---------------------------------------------------------------- index.html
hosts = []
for i, sid in enumerate(order):
    sc = scenes_out[sid]
    hosts.append(
        f'      <div id="{sid}" class="scene clip" data-composition-id="{sid}" '
        f'data-composition-src="compositions/{sid}-{sc["comp"]}.html"\n'
        f'        data-start="{sc["start"]}" data-duration="{sc["dur"]}" '
        f'data-track-index="{1 + i % 2}" data-track-kind="graphics" style="z-index: {i + 1}"></div>'
    )

audio = [
    f'      <audio id="music" class="clip" src="assets/music/bed.m4a" data-start="0" '
    f'data-duration="{TOTAL}" data-volume="1" data-track-index="11"></audio>'
]
SFX = {"whoosh": ("assets/sfx/whoosh.wav", 0.7, 0.35), "pop": ("assets/sfx/pop.wav", 0.25, 0.45)}
for k, (kind, at) in enumerate(sorted(sfx, key=lambda x: x[1])):
    src, d, vol = SFX[kind]
    at = max(0.0, at - (0.15 if kind == "whoosh" else 0.0))
    audio.append(
        f'      <audio id="sfx-{k:02d}-{kind}" class="clip" src="{src}" data-start="{round3(at)}" '
        f'data-duration="{d}" data-volume="{vol}" data-track-index="{20 + k % 2}"></audio>'
    )

INDEX = f"""<!doctype html>
<html lang="ar">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="vendor/gsap.min.js"></script>
    <script src="cues.js"></script>
    <script src="tools/geo-morocco.js"></script>
    <script src="lib/art.js"></script>
    <script src="lib/text.js"></script>
    <link rel="stylesheet" href="lib/film.css" />
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0D1316; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #0D1316; }}
      .scene {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(hosts)}
      <div id="chrome" class="scene clip" data-composition-id="chrome" data-composition-src="compositions/chrome.html"
        data-start="0" data-duration="{TOTAL}" data-track-index="5" data-track-kind="graphics" style="z-index: 50"></div>

{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
(ROOT / "index.html").write_text(INDEX)

print(f"total {TOTAL:.2f} s")
for sid in order:
    sc = scenes_out[sid]
    print(f"  {sid:4} {sc['comp']:8} {sc['start']:6.2f} +{sc['dur']:5.2f}  chapter={sc['chapter']}")
print("chapters", [(c["name"], c["start"], c["end"]) for c in chapters])
