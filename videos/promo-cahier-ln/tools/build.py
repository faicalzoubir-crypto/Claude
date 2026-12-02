"""Writes compositions/*.html and index.html for the illustrated intro.

Run: python3 tools/build.py   (from the project folder)
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from parts import FONTS, RNG, NAVY, NAVY_D, YELLOW, GRAPHITE, defs, head, hand_defs, writing_hand, BROW, MOUTH  # noqa: E402
from notebook import notebook_scene  # noqa: E402
from faces import face_scene  # noqa: E402
from tablet import tablet_scene, plunge_scene  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMP = ROOT / "compositions"
W, H = 1080, 1920
import json as _json
_posf = pathlib.Path(__file__).parent / "pos.json"
POS = _json.loads(_posf.read_text()) if _posf.exists() else {}


def scene_file(cid, dur, style, body, script, extra_head=""):
    return f"""<template>
  <script src="vendor/gsap.min.js"></script>{extra_head}
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #0A111D; }}
{style}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{dur}">
{body}
  </div>
  <script>{RNG}
    window.__timelines = window.__timelines || {{}};
{script}
  </script>
</template>
"""


# ------------------------------------------------------------------ s1: the room
def s1():
    p = "s1"
    stars = []
    import random
    r = random.Random(7)
    for _ in range(34):
        stars.append(f'<circle cx="{r.uniform(90, 410):.0f}" cy="{r.uniform(280, 600):.0f}" r="{r.uniform(0.8, 2.2):.1f}" fill="#DCE6F5" opacity="{r.uniform(0.35, 0.9):.2f}"/>')
    books = []
    x = 640
    cols = [NAVY, YELLOW, "#2F6F73", "#7A2E2E", "#D9CBB0", NAVY_D, "#C98B2B", "#3E5C7E", "#93CDBB"]
    for i in range(14):
        w = r.choice([22, 26, 30, 34])
        h = r.choice([112, 124, 136, 148])
        books.append(f'<rect x="{x}" y="{470 - h}" width="{w}" height="{h}" rx="2" fill="{cols[i % len(cols)]}"/>'
                     f'<rect x="{x + 4}" y="{470 - h + 14}" width="{w - 8}" height="5" fill="#000" opacity="0.18"/>')
        x += w + 3
        if x > 980:
            break
    motes = "".join(
        f'<circle id="{p}-mote{i}" cx="{r.uniform(560, 880):.0f}" cy="{r.uniform(880, 1110):.0f}" r="{r.uniform(1.6, 3.4):.1f}" fill="#FFE2A8" opacity="0.0"/>'
        for i in range(16))
    body = f"""
    <svg id="{p}-svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="position:absolute;left:0;top:0" data-layout-allow-overlap>
      <defs>{defs(p)}
        <radialGradient id="{p}-wallglow" gradientUnits="userSpaceOnUse" cx="860" cy="930" r="760">
          <stop offset="0" stop-color="#7A5230" stop-opacity="0.85"/><stop offset="0.5" stop-color="#3B2C26" stop-opacity="0.45"/><stop offset="1" stop-color="#0E1828" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#08132B"/><stop offset="1" stop-color="{NAVY}"/>
        </linearGradient>
        <linearGradient id="{p}-desk" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stop-color="#3A2416"/><stop offset="0.6" stop-color="#8A5A34"/><stop offset="1" stop-color="#6B4428"/>
        </linearGradient>
        <radialGradient id="{p}-cone" gradientUnits="userSpaceOnUse" cx="870" cy="865" r="420">
          <stop offset="0" stop-color="#FFE7B8" stop-opacity="0.55"/><stop offset="1" stop-color="#FFC266" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="{p}-pool" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stop-color="#FFD58C" stop-opacity="0.75"/><stop offset="1" stop-color="#FFB547" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="{p}-bulb" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stop-color="#FFFBEF"/><stop offset="0.35" stop-color="#FFE6A8" stop-opacity="0.9"/><stop offset="1" stop-color="#FFC266" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="{p}-vig" cx="0.55" cy="0.5" r="0.75">
          <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.7"/>
        </radialGradient>
        <linearGradient id="{p}-deskfront" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#241710"/><stop offset="0.7" stop-color="#3B2617"/><stop offset="1" stop-color="#2A1A10"/>
        </linearGradient>
        <filter id="{p}-grain" x="0" y="0" width="100%" height="100%"><feTurbulence id="{p}-turb" type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="1"/><feColorMatrix type="saturate" values="0"/></filter>
        <filter id="{p}-dof" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>
        <filter id="{p}-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
      </defs>
      <g id="{p}-stage"><g transform="translate(0 170)">
        <!-- wall and background, softened for depth of field -->
        <g filter="url(#{p}-dof)">
          <rect x="-60" y="-400" width="1200" height="2500" fill="#0E1828"/>
          <rect x="-60" y="-400" width="1200" height="2500" fill="url(#{p}-wallglow)"/>
          <path d="M 0 -200 L 1080 -200 L 1080 80 L 0 80 Z" fill="#0B1322"/>
          <rect x="0" y="78" width="1080" height="6" fill="#1A2638"/>
          <rect x="62" y="250" width="380" height="530" rx="10" fill="#0A1222"/>
          <rect x="80" y="268" width="344" height="494" fill="url(#{p}-sky)"/>
          {''.join(stars)}
          <path d="M 352 330 a 30 30 0 1 0 22 52 a 24 24 0 1 1 -22 -52 Z" fill="#F4E9C8" opacity="0.9"/>
          <path d="M 80 762 L 80 676 L 120 676 L 120 650 L 150 650 L 150 690 L 176 690 L 176 588 L 186 578 L 196 588 L 196 690
                   L 238 690 L 238 660 L 300 660 L 300 700 L 330 700 L 330 640 L 372 640 L 372 690 L 424 690 L 424 762 Z" fill="#070D1A"/>
          <rect x="182" y="600" width="10" height="12" fill="{YELLOW}" opacity="0.6"/>
          <rect x="250" y="676" width="12" height="9" fill="{YELLOW}" opacity="0.55"/>
          <rect x="344" y="656" width="10" height="9" fill="{YELLOW}" opacity="0.5"/>
          <rect x="248" y="268" width="10" height="494" fill="#0A1222"/>
          <rect x="80" y="508" width="344" height="10" fill="#0A1222"/>
          <path d="M 40 230 C 70 400 50 600 72 800 L 118 800 C 100 600 120 400 96 230 Z" fill="#2B3A52"/>
          <path d="M 58 240 C 82 420 66 600 86 796" stroke="#3B4D69" stroke-width="6" fill="none"/>
          <rect x="610" y="470" width="440" height="16" fill="#3A2618"/>
          {''.join(books)}
          <path d="M 1000 470 L 990 420 L 1040 420 L 1030 470 Z" fill="#C8693F"/>
          <path d="M 1015 420 C 990 380 1000 350 1012 340 C 1020 370 1030 380 1015 420 Z M 1015 420 C 1040 390 1060 390 1066 380 C 1056 410 1040 416 1015 420 Z" fill="#4E7A55"/>
        </g>
        <!-- chair and girl -->
        <rect x="236" y="980" width="26" height="560" rx="8" fill="#1E140E"/>
        <rect x="236" y="980" width="8" height="560" fill="#3A281C"/>
        <path d="M 382 930 C 345 965 322 1035 318 1115 C 314 1185 322 1245 332 1320 L 560 1320 L 560 1150 C 538 1090 512 1020 476 966 Z" fill="url(#{p}-sweaterbody)"/>
        <path d="M 476 966 C 512 1020 538 1090 556 1140" stroke="#A3A8B0" stroke-width="5" fill="none" opacity="0.45"/>
        <!-- far (right) hand writing, behind the notebook edge -->
        <g id="{p}-wrhand">
          <path d="M 520 1060 C 580 1080 640 1100 690 1118" stroke="#4A4E57" stroke-width="44" stroke-linecap="round" fill="none"/>
          <path d="M 676 1098 C 700 1092 726 1104 734 1124 C 738 1140 722 1150 702 1146 C 684 1142 668 1124 676 1098 Z" fill="#B57552"/>
          <path d="M 722 1132 L 748 1094" stroke="{YELLOW}" stroke-width="7" stroke-linecap="round"/>
          <path d="M 722 1132 L 716 1142" stroke="#E7C49A" stroke-width="5" stroke-linecap="round"/>
        </g>
        <!-- head -->
        <g transform="translate(304 640) scale(1.08)"><g id="{p}-head">{head(p, "down")}</g></g>
        <path d="M 386 932 C 410 958 452 966 482 958 L 478 946 C 450 952 414 946 394 924 Z" fill="#6E737C"/>
        <!-- desk -->
        <path d="M 190 1128 L 1100 1128 L 1100 1206 L 160 1206 Z" fill="url(#{p}-desk)"/>
        <rect x="150" y="1206" width="960" height="34" fill="#2A1A10"/>
        <rect x="-60" y="1560" width="1200" height="400" fill="#0C0F17"/>
        <path d="M -60 1600 L 1140 1600" stroke="#2A2230" stroke-width="3"/>
        <g opacity="0.55">
          <path d="M 40 1660 L 1040 1660 L 1080 1760 L 0 1760 Z" fill="#3A1F1C"/>
          <path d="M 60 1676 L 1030 1676 M 30 1744 L 1060 1744" stroke="#C98B2B" stroke-width="3" stroke-dasharray="16 10"/>
          <path d="M 120 1696 l 30 22 l -30 22 l -30 -22 Z M 300 1696 l 30 22 l -30 22 l -30 -22 Z M 480 1696 l 30 22 l -30 22 l -30 -22 Z M 660 1696 l 30 22 l -30 22 l -30 -22 Z M 840 1696 l 30 22 l -30 22 l -30 -22 Z" fill="#2F6F73"/>
        </g>
        <rect x="150" y="1240" width="960" height="380" fill="url(#{p}-deskfront)"/>
        <rect x="190" y="1240" width="900" height="60" fill="#000" opacity="0.35"/>
        <rect x="640" y="1290" width="400" height="150" rx="6" fill="none" stroke="#120B07" stroke-width="4"/>
        <rect x="800" y="1356" width="80" height="12" rx="6" fill="#B08A3E"/>
        <rect x="640" y="1460" width="400" height="140" rx="6" fill="none" stroke="#120B07" stroke-width="4"/>
        <rect x="800" y="1522" width="80" height="12" rx="6" fill="#8A6C30"/>

        <!-- things on the desk -->
        <path d="M 488 1142 L 800 1142 L 826 1188 L 462 1188 Z" fill="#EFE6D4"/>
        <path d="M 644 1142 L 644 1188" stroke="#C8BBA2" stroke-width="3"/>
        <path d="M 500 1152 L 790 1152 M 496 1162 L 800 1162 M 490 1172 L 808 1172 M 484 1180 L 814 1180" stroke="#A9B8CC" stroke-width="1" opacity="0.6"/>
        <path d="M 660 1156 L 760 1156 M 662 1166 L 740 1166" stroke="{GRAPHITE}" stroke-width="2" opacity="0.7"/>
        <path d="M 790 1150 L 940 1144 L 962 1180 L 806 1188 Z" fill="#F7F5EF"/>
        <path d="M 812 1158 L 930 1154 M 816 1166 L 920 1162 M 820 1174 L 940 1170" stroke="#6B7280" stroke-width="2" opacity="0.6"/>
        <path d="M 500 1190 L 700 1190 L 706 1202 L 492 1202 Z" fill="#1A1E26"/>
        <path d="M 980 1150 L 1050 1150 L 1060 1176 L 976 1176 Z" fill="#2A2E36"/>
        <g opacity="0.8"><circle cx="996" cy="1162" r="3" fill="#8F96A3"/><circle cx="1012" cy="1162" r="3" fill="#8F96A3"/><circle cx="1028" cy="1162" r="3" fill="#8F96A3"/><circle cx="1044" cy="1162" r="3" fill="{YELLOW}"/></g>
        <!-- near (left) arm resting on the desk -->
        <path d="M 412 1000 C 420 1080 436 1130 470 1150" stroke="url(#{p}-sweaterarm)" stroke-width="74" stroke-linecap="round" fill="none"/>
        <path d="M 470 1152 C 520 1160 560 1164 598 1162" stroke="#6E737C" stroke-width="58" stroke-linecap="round" fill="none"/>
        <path d="M 600 1146 C 624 1140 652 1150 650 1168 C 648 1182 620 1186 600 1180 Z" fill="#C4835F"/>
        <!-- lamp -->
        <ellipse cx="960" cy="1146" rx="62" ry="13" fill="#1B2330"/>
        <path d="M 960 1140 L 1010 930 L 905 800" stroke="#27303F" stroke-width="13" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
        <circle cx="1010" cy="930" r="11" fill="#3A4458"/>
        <path d="M 905 780 L 935 800 L 915 897 L 825 833 Z" fill="#2D3A52"/>
        <path d="M 905 780 L 935 800 L 930 820 L 902 800 Z" fill="#41506B"/>
        <ellipse cx="868" cy="866" rx="30" ry="12" transform="rotate(35 868 866)" fill="url(#{p}-bulb)"/>
        <!-- light -->
        <g style="mix-blend-mode:screen">
          <path d="M 825 833 L 915 897 L 960 1180 L 430 1160 Z" fill="url(#{p}-cone)" opacity="0.55"/>
          <ellipse cx="690" cy="1166" rx="320" ry="52" fill="url(#{p}-pool)" opacity="0.7"/>
          <circle cx="868" cy="866" r="70" fill="url(#{p}-bulb)" opacity="0.9"/>
          {motes}
        </g>
        <!-- tea glass -->
        <path d="M 1046 1080 L 1080 1080 L 1080 1146 L 1050 1146 Z" fill="#C7A24A" opacity="0.75"/>
        <path d="M 1046 1080 L 1080 1080 L 1080 1094 L 1047 1094 Z" fill="#E8D9A0" opacity="0.6"/>
      </g></g>
      <rect width="{W}" height="{H}" fill="#fff" filter="url(#{p}-grain)" opacity="0.05" style="mix-blend-mode:overlay"/>
      <rect width="{W}" height="{H}" fill="url(#{p}-vig)"/>
    </svg>"""
    style = ""
    extra_defs = f"""
        <linearGradient id="{p}-sweaterbody" gradientUnits="userSpaceOnUse" x1="320" y1="0" x2="560" y2="0">
          <stop offset="0" stop-color="#2E323A"/><stop offset="0.7" stop-color="#5E636C"/><stop offset="1" stop-color="#8C919A"/>
        </linearGradient>
        <linearGradient id="{p}-sweaterarm" gradientUnits="userSpaceOnUse" x1="380" y1="0" x2="500" y2="0">
          <stop offset="0" stop-color="#4A4E57"/><stop offset="1" stop-color="#8E939C"/>
        </linearGradient>"""
    body = body.replace("<defs>", "<defs>" + extra_defs, 1)
    script = f"""
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const r = rng(11);
      tl.fromTo("#{p}-stage", {{ scale: 1.0, svgOrigin: "620 1150" }}, {{ scale: 1.12, svgOrigin: "620 1150", duration: 4, ease: "sine.inOut" }}, 0);
      // head bent over the notebook, tiny settling moves
      tl.fromTo("#{p}-head", {{ rotation: 26, svgOrigin: "120 215" }}, {{ rotation: 28.5, svgOrigin: "120 215", duration: 4, ease: "sine.inOut" }}, 0);
      // writing hand: small seeded strokes, 7 a second
      let t = 0;
      while (t < 3.95) {{
        const d = 1 / 7;
        tl.to("#{p}-wrhand", {{ x: (r() - 0.3) * 14 + t * 6, y: (r() - 0.5) * 6, duration: d, ease: "sine.inOut" }}, t);
        t += d;
      }}
      // blinks
      [1.35, 3.05].forEach((b) => {{
        tl.set("#{p}-eye", {{ opacity: 0 }}, b).set("#{p}-shut", {{ opacity: 1 }}, b)
          .set("#{p}-eye", {{ opacity: 1 }}, b + 0.12).set("#{p}-shut", {{ opacity: 0 }}, b + 0.12);
      }});
      // dust in the lamp light
      for (let i = 0; i < 16; i++) {{
        const el = "#{p}-mote" + i;
        tl.fromTo(el, {{ opacity: 0, x: 0, y: 0 }}, {{ opacity: 0.35 + r() * 0.45, x: (r() - 0.5) * 50, y: -20 - r() * 40, duration: 2, ease: "sine.inOut" }}, r() * 0.6);
        tl.to(el, {{ opacity: 0.1, x: "+=" + ((r() - 0.5) * 40), y: "-=" + (10 + r() * 30), duration: 2, ease: "sine.inOut" }}, 2);
      }}
      for (let k = 0; k < 4 * 12; k++) tl.set("#{p}-turb", {{ attr: {{ seed: k + 1 }} }}, k / 12);
      window.__timelines["{p}"] = tl;
    }})();"""
    return scene_file(p, 4, style, body, script)


SCENES = [
    # id, start, duration, builder
    ("s1", 0.0, 4.0, s1),
    ("s2", 4.0, 4.0, lambda: notebook_scene("s2", 4.0, "write", POS.get("s2"))),
    ("s3", 8.0, 1.6, lambda: face_scene("s3", 1.6, "doubt")),
    ("s4", 9.6, 1.4, lambda: notebook_scene("s4", 1.4, "tap", POS.get("s4"))),
    ("s5", 11.0, 6.0, lambda: tablet_scene("s5", 6.0, POS)),
    ("s6", 17.0, 1.2, lambda: face_scene("s6", 1.2, "smile")),
    ("s7", 18.2, 1.8, lambda: notebook_scene("s7", 1.8, "fix", POS.get("s7"))),
    ("s8", 20.0, 2.0, lambda: plunge_scene("s8", 2.0, POS)),
]


INTRO = 22.0
SPLICE = 11.55
PROMO_LEN = round(49.9667 - SPLICE, 3)


def index(scenes, total):
    hosts = "\n".join(
        f'      <div id="{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
        f'data-start="{st}" data-duration="{du}" data-track-index="{i + 1}" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>'
        for i, (cid, st, du, _) in enumerate(scenes))
    return f"""<!doctype html>
<html lang="fr" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{hosts}
      <video id="promo" class="clip" src="source/Promo_erreur_ln_cahier.mp4" data-start="{INTRO}" data-media-start="{SPLICE}"
             data-duration="{PROMO_LEN}" data-track-index="10" data-has-audio="true" data-fade-in="0.25" playsinline
             style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:contain;z-index:20"></video>
      <div id="flashout" class="clip" data-start="{INTRO}" data-duration="0.6" data-track-index="11" style="position:absolute;inset:0;z-index:30">
        <div id="flashout-fill" style="position:absolute;inset:0;background:#fff"></div>
      </div>
      <audio id="room" class="clip" src="assets/sfx/room.wav" data-start="0" data-duration="{INTRO}" data-track-index="20" data-volume="2.8"></audio>
      <audio id="pencil" class="clip" src="assets/sfx/pencil.wav" data-start="0" data-duration="{INTRO}" data-track-index="21" data-volume="1.25"></audio>
      <audio id="swipe1" class="clip" src="assets/sfx/swipe-1.wav" data-start="11.325" data-duration="0.7" data-track-index="22" data-volume="0.55"></audio>
      <audio id="swipe2" class="clip" src="assets/sfx/swipe-2.mp3" data-start="12.138" data-duration="0.57" data-track-index="22" data-volume="0.5"></audio>
      <audio id="swipe3" class="clip" src="assets/sfx/swipe-1.wav" data-start="12.525" data-duration="0.7" data-track-index="24" data-volume="0.45"></audio>
      <audio id="swipe4" class="clip" src="assets/sfx/swipe-2.mp3" data-start="13.338" data-duration="0.57" data-track-index="23" data-volume="0.4"></audio>
      <audio id="flashwhoosh" class="clip" src="assets/sfx/whoosh-flash.mp3" data-start="20.97" data-media-start="1.5" data-duration="1.9" data-track-index="25" data-volume="0.7" data-fade-out="0.6"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#flashout-fill", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.45, ease: "power2.out" }}, {INTRO} + 0.04);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    COMP.mkdir(exist_ok=True)
    for cid, st, du, fn in SCENES:
        (COMP / f"{cid}.html").write_text(fn())
    total = round(INTRO + PROMO_LEN, 3)
    (ROOT / "index.html").write_text(index(SCENES, total))
    print("ok", [s[0] for s in SCENES], total)
