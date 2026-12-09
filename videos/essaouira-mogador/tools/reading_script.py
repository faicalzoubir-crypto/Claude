#!/usr/bin/env python3
"""Write livrables/script-lecture.md: every on-screen line with its start time, to record the Darija
voice against the music-only cut."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
raw = (ROOT / "cues.js").read_text()
C = json.loads(raw[raw.index("=") + 1:].strip().rstrip(";"))
S = json.loads((ROOT / "script.json").read_text())


def tc(t):
    m, s = divmod(t, 60)
    return f"{int(m)}:{s:04.1f}"


out = [f"# نص التعليق الصوتي: «{S['title']}»", "",
       "يُقرأ مع الملف `essaouira-mogador-musique.mp4`. ابدا كل سطر فالتوقيت ديالو، حيت الكلمات كتبان على الشاشة فهاد اللحظة.",
       "الإيقاع: هادئ، تقريباً جوج كلمات فالثانية. إلا سالييتي السطر قبل التالي، سكت حتى يجي التوقيت ديالو.",
       "الكلمات بين « » هي اللي كتبان بالأصفر؛ وبين [[ ]] هي اللي كتبان فالشارة.", ""]
for sid, sc_src in zip(C["order"], S["scenes"]):
    sc = C["scenes"][sid]
    name = sc["chapter"] or "الخاتمة"
    out += [f"## {name} ({tc(sc['start'])} – {tc(sc['start'] + sc['dur'])})", "", "| التوقيت | النص |", "| --- | --- |"]
    for g, gsrc in zip(sc["groups"], sc_src["groups"]):
        for ln, text in zip(g["lines"], gsrc):
            out.append(f"| {tc(sc['start'] + ln['start'])} | {text} |")
    out.append("")
(ROOT / "livrables/script-lecture.md").write_text("\n".join(out))
print("written", len(out), "lines")
