"""Face close-ups: s3 (doubt) and s6 (she understands, smiles, nods)."""
from parts import FONTS, RNG, NAVY, YELLOW, defs, head, BROW, MOUTH, LID

W, H = 1080, 1920


def face_scene(p, dur, mood):
    tab = mood == "smile"
    bokeh = f"""
        <g filter="url(#{p}-bk)">
          <rect x="-100" y="-100" width="1300" height="2200" fill="#0D1626"/>
          <circle cx="980" cy="260" r="330" fill="#C98A45" opacity="0.55"/>
          <circle cx="980" cy="260" r="150" fill="#FFE2A8" opacity="0.55"/>
          <rect x="-40" y="120" width="330" height="520" rx="20" fill="{NAVY}" opacity="0.8"/>
          <circle cx="170" cy="300" r="16" fill="#F4E9C8" opacity="0.6"/>
          <circle cx="120" cy="560" r="10" fill="{YELLOW}" opacity="0.5"/>
          <rect x="420" y="40" width="60" height="200" fill="{YELLOW}" opacity="0.35"/>
          <rect x="500" y="70" width="50" height="170" fill="#2F6F73" opacity="0.45"/>
          <rect x="570" y="50" width="56" height="190" fill="#7A2E2E" opacity="0.4"/>
        </g>"""
    tabedge = ""
    if tab:
        tabedge = f"""
        <g filter="url(#{p}-bk)">
          <rect x="760" y="1500" width="520" height="620" rx="40" transform="rotate(-18 1000 1800)" fill="#DCE8FF" opacity="0.85"/>
          <rect x="760" y="1500" width="520" height="160" rx="30" transform="rotate(-18 1000 1800)" fill="{YELLOW}" opacity="0.5"/>
        </g>
        <rect x="0" y="0" width="{W}" height="{H}" fill="url(#{p}-tabwash)" style="mix-blend-mode:screen"/>"""
    body = f"""
    <svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="position:absolute;left:0;top:0" data-layout-allow-overlap>
      <defs>{defs(p, tablet_light=tab)}
        <filter id="{p}-bk" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="40"/></filter>
        <linearGradient id="{p}-sw" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1080" y2="0">
          <stop offset="0" stop-color="#262A31"/><stop offset="0.6" stop-color="#555A63"/><stop offset="1" stop-color="#8C919A"/>
        </linearGradient>
        <radialGradient id="{p}-tabwash" gradientUnits="userSpaceOnUse" cx="980" cy="1500" r="900">
          <stop offset="0" stop-color="#9DBBEB" stop-opacity="0.35"/><stop offset="1" stop-color="#9DBBEB" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="{p}-vig" cx="0.55" cy="0.45" r="0.75">
          <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/>
        </radialGradient>
        <filter id="{p}-grain" x="0" y="0" width="100%" height="100%"><feTurbulence id="{p}-turb" type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="1"/><feColorMatrix type="saturate" values="0"/></filter>
      </defs>
      <g id="{p}-cam">
        {bokeh}
        <g transform="translate(37 248) scale(4.2)"><g id="{p}-head">{head(p, "down")}</g></g>
        <path d="M -80 1920 C -60 1600 60 1440 220 1380 C 290 1350 330 1330 362 1318 C 460 1370 650 1380 790 1330 C 860 1380 930 1480 980 1600 C 1010 1700 1020 1820 1030 1920 Z" fill="url(#{p}-sw)"/>
        <path d="M 362 1318 C 460 1370 650 1380 790 1330 L 800 1372 C 650 1428 450 1418 352 1360 Z" fill="#6E737C"/>
        <path d="M 360 1342 C 460 1392 650 1402 796 1352" stroke="#4E525A" stroke-width="4" fill="none" opacity="0.6"/>
        {tabedge}
      </g>
      <rect width="{W}" height="{H}" fill="#fff" filter="url(#{p}-grain)" opacity="0.05" style="mix-blend-mode:overlay"/>
      <rect width="{W}" height="{H}" fill="url(#{p}-vig)"/>
    </svg>"""
    if mood == "doubt":
        acting = f"""
      tl.fromTo("#{p}-cam", {{ scale: 1.0, svgOrigin: "700 800" }}, {{ scale: 1.06, svgOrigin: "700 800", duration: {dur}, ease: "sine.inOut" }}, 0);
      tl.set("#{p}-head", {{ rotation: 9, svgOrigin: "120 215" }}, 0);
      // stops writing, lifts her eyes to the correction sheet
      tl.to("#{p}-head", {{ rotation: 3, svgOrigin: "120 215", duration: 0.4, ease: "power2.inOut" }}, 0.12);
      tl.to("#{p}-lid", {{ morphSVG: "{LID['ahead']}", duration: 0.25, ease: "power2.out" }}, 0.15);
      tl.to("#{p}-iris", {{ attr: {{ cx: 167.6, cy: 123.2 }}, duration: 0.25, ease: "power2.out" }}, 0.15);
      // the take: a flicker up, then the frown lands and holds
      tl.to("#{p}-brow", {{ morphSVG: "{BROW['lift']}", duration: 0.1, ease: "power1.out" }}, 0.42);
      tl.to("#{p}-brow", {{ morphSVG: "{BROW['frown']}", duration: 0.28, ease: "back.out(2)" }}, 0.52);
      tl.to("#{p}-lid", {{ morphSVG: "{LID['squint']}", duration: 0.28, ease: "power2.out" }}, 0.56);
      tl.to("#{p}-mouth", {{ morphSVG: "{MOUTH['frown']}", duration: 0.3, ease: "power2.out" }}, 0.6);
      tl.to("#{p}-head", {{ rotation: 1, svgOrigin: "120 215", duration: 0.7, ease: "sine.inOut" }}, 0.8);
"""
    else:
        acting = f"""
      tl.fromTo("#{p}-cam", {{ scale: 1.04, svgOrigin: "700 800" }}, {{ scale: 1.0, svgOrigin: "700 800", duration: {dur}, ease: "sine.out" }}, 0);
      tl.set("#{p}-head", {{ rotation: 6, svgOrigin: "120 215" }}, 0);
      tl.set("#{p}-brow", {{ morphSVG: "{BROW['frown']}" }}, 0);
      tl.set("#{p}-mouth", {{ morphSVG: "{MOUTH['frown']}" }}, 0);
      // it clicks: eyes open, brows lift, then the smile
      tl.to("#{p}-lid", {{ morphSVG: "{LID['wide']}", duration: 0.16, ease: "power2.out" }}, 0.08);
      tl.to("#{p}-iris", {{ attr: {{ cy: 122.6 }}, duration: 0.16 }}, 0.08);
      tl.to("#{p}-brow", {{ morphSVG: "{BROW['lift']}", duration: 0.2, ease: "back.out(2.5)" }}, 0.08);
      tl.to("#{p}-mouth", {{ morphSVG: "{MOUTH['smile']}", duration: 0.3, ease: "back.out(1.6)" }}, 0.3);
      tl.to("#{p}-cheek", {{ attr: {{ cy: 159, ry: 11 }}, opacity: 0.34, duration: 0.3, ease: "power2.out" }}, 0.32);
      tl.to("#{p}-lid", {{ morphSVG: "{LID['ahead']}", duration: 0.25, ease: "power2.out" }}, 0.36);
      tl.to("#{p}-lowlid", {{ attr: {{ d: "M 157 124.5 Q 164 125.5 170 121.8" }}, duration: 0.25 }}, 0.36);
      tl.to("#{p}-brow", {{ morphSVG: "{BROW['neutral']}", duration: 0.35, ease: "sine.inOut" }}, 0.5);
      // two small nods, head leads
      tl.to("#{p}-head", {{ rotation: 12, svgOrigin: "120 215", duration: 0.16, ease: "power2.inOut" }}, 0.5);
      tl.to("#{p}-head", {{ rotation: 4, svgOrigin: "120 215", duration: 0.18, ease: "power2.inOut" }}, 0.66);
      tl.to("#{p}-head", {{ rotation: 10, svgOrigin: "120 215", duration: 0.16, ease: "power2.inOut" }}, 0.84);
      tl.to("#{p}-head", {{ rotation: 5, svgOrigin: "120 215", duration: 0.22, ease: "power2.out" }}, 1.0);
"""
    script = f"""
    (function () {{
      gsap.registerPlugin(MorphSVGPlugin);
      const tl = gsap.timeline({{ paused: true }});
{acting}
      for (let k = 0; k < Math.ceil({dur} * 12); k++) tl.set("#{p}-turb", {{ attr: {{ seed: k + 40 }} }}, k / 12);
      window.__timelines["{p}"] = tl;
    }})();"""
    return f"""<template>
  <script src="vendor/gsap.min.js"></script>
  <script src="vendor/MorphSVGPlugin.min.js"></script>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #0D1626; }}
  </style>
  <div id="root" data-composition-id="{p}" data-width="{W}" data-height="{H}" data-duration="{dur}">
{body}
  </div>
  <script>{RNG}
    window.__timelines = window.__timelines || {{}};
{script}
  </script>
</template>
"""
