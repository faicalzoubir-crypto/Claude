"""Tablet screen stills for the Higgsfield version (real page 137, rendered, not generated).

Run: python3 tools/hf_screens.py && node tools/hf_screens.cjs
Writes hf/screens/*.html, then the .cjs screenshots them to hf/screens/*.png (2x).
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from parts import FONTS, YELLOW, NAVY_D  # noqa: E402
from tablet import page137, tablet_css, SCR_W, SCR_H, BAR, geometry  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "hf" / "screens"
pos = json.loads((ROOT / "tools" / "pos.json").read_text())
p = "s5"
prop = pos[p][f"{p}-prop"]
lnr = pos[p][f"{p}-lnr"]
VIEW_H = SCR_H - BAR


def screen(name, page_html, page_no, ty, zoom=1.0, ox=0.0, oy=0.0, hl=True):
    # zoom about (ox, oy) in page coordinates, putting that point at the view centre
    if zoom == 1.0:
        tf = f"translateY({ty}px)"
    else:
        tx = SCR_W / 2 - ox * zoom
        tyz = VIEW_H * 0.45 - oy * zoom
        tf = f"translate({tx}px, {tyz}px) scale({zoom})"
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{FONTS.replace('url("assets', 'url("../../assets')}
html, body {{ margin: 0; background: #000; }}
{tablet_css(p)}
#{p}-scr {{ position: relative; left: 0; top: 0; border-radius: 0; }}
#{p}-pill .pn {{ opacity: 1; }}
#{p}-bar {{ box-sizing: border-box; }}
#{p}-strip {{ filter: none; transform-origin: 0 0; transform: {tf}; }}
.p137 .hl {{ opacity: {0.5 if hl else 0}; }}
</style></head><body>
<div id="{p}-scr">
  <div id="{p}-bar"><span>Cahier_Maths_2BAC_S1_complet.pdf</span><span id="{p}-pill"><span class="pn">{page_no} / 270</span></span></div>
  <div id="{p}-view"><div id="{p}-zoom"><div id="{p}-strip">{page_html}</div></div></div>
</div></body></html>"""
    (OUT / f"{name}.html").write_text(html)


filler = '<div class="pg"><img src="../../assets/pages/page_4.png" alt=""></div>'
screen("scr_124", filler, 124, 0)
screen("scr_137", page137(p), 137, 0, hl=False)
screen("scr_137_hl", page137(p), 137, 0)
screen("scr_zoom", page137(p), 137, 0, zoom=3.0,
       ox=lnr["x"] + lnr["w"] / 2, oy=lnr["y"] + lnr["h"] / 2)
print("wrote", sorted(x.name for x in OUT.glob("*.html")))
