"""Tablet: s5 (over the shoulder, scroll to page 137, pinch zoom) and s8 (push into the screen, white flash)."""
import json
from parts import FONTS, RNG, NAVY, NAVY_D, YELLOW

W, H = 1080, 1920
SCR_W, SCR_H, BAR = 728, 1148, 64
PAGE_H, GAP = 1030, 14
STEP = PAGE_H + GAP
FILLERS = [2, 3, 4, 5, 6, 3, 2, 4, 6, 5, 3, 4, 2]   # pages 124..136


def page137(p):
    i = lambda v: f"<i>{v}</i>"
    fr = lambda a, b: f'<span class="mfr"><span>{a}</span><span>{b}</span></span>'
    return f"""
      <div id="{p}-p137" class="pg p137">
        <div class="hdr"><span><b>5</b>&nbsp;&nbsp;FONCTIONS LOGARITHMIQUES</span><span><b>I</b>&nbsp;&nbsp;Fonction Logarithme Népérien</span></div>
        <div class="tab ty">Solution :</div>
        <div class="sol"><span class="nb">1</span><div>
          • {i('f')}({i('x')}) = ln(ln {i('x')}) : il faut {i('x')} &gt; 0 et ln {i('x')} &gt; 0, c'est-à-dire {i('x')} &gt; 1 : {i('D')}<sub>{i('f')}</sub> = ]1 ; +∞[.<br>
          • {i('f')}({i('x')}) = √<span class="ov">({i('x')} − 3) ln {i('x')}</span> : il faut {i('x')} &gt; 0 et ({i('x')} − 3) ln {i('x')} ≥ 0. Pour 0 &lt; {i('x')} ≤ 1 : {i('x')} − 3 &lt; 0 et ln {i('x')} ≤ 0,
          donc le produit est ≥ 0 ; pour 1 &lt; {i('x')} &lt; 3 : {i('x')} − 3 &lt; 0 et ln {i('x')} &gt; 0, produit &lt; 0 ; pour {i('x')} ≥ 3 : produit ≥ 0. {i('D')}<sub>{i('f')}</sub> = ]0 ; 1] ∪ [3 ; +∞[.<br>
          • {i('f')}({i('x')}) = {fr('1', 'ln ' + i('x'))} : il faut {i('x')} &gt; 0 et ln {i('x')} ≠ 0, c'est-à-dire {i('x')} ≠ 1 : {i('D')}<sub>{i('f')}</sub> = ]0 ; 1[ ∪ ]1 ; +∞[.
        </div></div>
        <div class="tab ty">Propriété</div>
        <div id="{p}-prop" class="prop">Soient {i('a')} et {i('b')} deux réels strictement positifs et {i('r')} ∈ ℚ<sup>*</sup>, on a :
          <div class="li">•&nbsp;&nbsp;ln({i('ab')}) = ln({i('a')}) + ln({i('b')})</div>
          <div class="li">•&nbsp;&nbsp;<span id="{p}-lnr" class="lnr"><span id="{p}-hl" class="hl"></span>ln({i('a')}<sup>{i('r')}</sup>) = {i('r')} ln({i('a')})</span></div>
          <div class="li">•&nbsp;&nbsp;ln{fr('1', i('a'))} = −ln({i('a')})</div>
          <div class="li">•&nbsp;&nbsp;ln{fr(i('a'), i('b'))} = ln({i('a')}) − ln({i('b')})</div>
        </div>
        <div class="tab tb">Exemple</div>
        <div class="ex">
          <div>ln(√8) = {fr('1', '2')}ln(8) = {fr('1', '2')}ln(2<sup>3</sup>) = {fr('3', '2')}ln(2)</div>
          <div>ln{fr('3', '4')} + ln{fr('4', '3')} = ln(3) − ln(4) + ln(4) − ln(3) = 0</div>
        </div>
        <div class="exapp">▶ Exercice d'application</div>
        <div class="ghost"><i></i><i></i><i></i><i></i><i></i><i></i></div>
        <div class="foot"><span>Cahier de l'élève · Mathématiques 2BAC PC et SVT · Semestre 1 · Mr. Faïçal</span><span>Page 137</span></div>
      </div>"""


def tablet_css(p):
    return f"""
    #{p}-dev {{ position: absolute; left: {(W - 780) // 2}px; top: 330px; width: 780px; height: 1200px; border-radius: 48px;
      background: linear-gradient(135deg, #2A2F38, #0F1217 60%); box-shadow: 0 50px 90px rgba(0,0,0,0.6), inset 0 0 0 3px #3A404B; }}
    #{p}-scr {{ position: absolute; left: 26px; top: 26px; width: {SCR_W}px; height: {SCR_H}px; border-radius: 22px; overflow: hidden; background: #3B414D; }}
    #{p}-bar {{ position: absolute; left: 0; top: 0; width: {SCR_W}px; height: {BAR}px; background: #1C2029; display: flex; align-items: center; justify-content: space-between; padding: 0 22px; z-index: 3;
      font: 500 22px/1 "Inter", sans-serif; color: #E6E9EF; }}
    #{p}-pill .pn {{ grid-area: 1 / 1; opacity: 0; }}
    #{p}-pill {{ display: inline-grid; background: {YELLOW}; color: {NAVY_D}; font: 700 20px/1 "DejaVu Sans", sans-serif; padding: 8px 16px; border-radius: 999px; }}
    #{p}-view {{ position: absolute; left: 0; top: {BAR}px; width: {SCR_W}px; height: {SCR_H - BAR}px; overflow: hidden; }}
    #{p}-zoom {{ position: absolute; left: 0; top: 0; width: {SCR_W}px; height: {SCR_H - BAR}px; }}
    #{p}-strip {{ position: absolute; left: 0; top: 0; width: {SCR_W}px; filter: url(#{p}-vblur); }}
    .pg, .pg * {{ box-sizing: border-box; }}
    .pg {{ position: relative; width: {SCR_W}px; height: {PAGE_H}px; margin-bottom: {GAP}px; background: #fff; overflow: hidden; }}
    .pg img {{ width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }}
    .p137 {{ padding: 30px 34px 0; font: 400 14.5px/1.55 "DejaVu Sans", sans-serif; color: #1D2230; }}
    .p137 i {{ font-style: italic; }}
    .p137 .hdr {{ display: flex; justify-content: space-between; font: 700 11.5px/1 "DejaVu Sans", sans-serif; color: {NAVY_D}; padding-bottom: 7px; border-bottom: 2px solid {YELLOW}; margin-bottom: 26px; }}
    .p137 .tab {{ display: inline-block; font: 700 14px/1 "DejaVu Sans", sans-serif; padding: 7px 12px 6px; border-radius: 6px 6px 0 0; margin-left: 8px; }}
    .p137 .ty {{ background: {YELLOW}; color: {NAVY_D}; }}
    .p137 .tb {{ background: #3F6EA6; color: #fff; }}
    .p137 .sol {{ display: flex; gap: 10px; background: #EEF1F7; padding: 10px 12px; font-size: 12.6px; line-height: 1.6; margin-bottom: 16px; }}
    .p137 .nb {{ flex: none; width: 20px; height: 20px; border-radius: 4px; background: {NAVY_D}; color: #fff; font: 700 12px/20px "DejaVu Sans"; text-align: center; margin-top: 2px; }}
    .p137 .ov {{ border-top: 1.4px solid currentColor; padding-top: 1px; }}
    .p137 .prop {{ border: 1.6px solid {YELLOW}; border-left: 6px solid {YELLOW}; background: #FFF6D6; padding: 12px 16px; margin-bottom: 18px; }}
    .p137 .li {{ padding: 3px 0 3px 6px; }}
    .p137 .lnr {{ position: relative; display: inline-block; padding: 0 6px; }}
    .p137 .hl {{ position: absolute; left: -2px; right: -2px; top: -3px; bottom: -3px; background: {YELLOW}; opacity: 0.5; border-radius: 4px; z-index: -1; transform-origin: left center; }}
    .p137 .lnr {{ isolation: isolate; }}
    .p137 .ex {{ border: 1.6px solid #3F6EA6; padding: 12px 16px; text-align: center; line-height: 2.4; margin-bottom: 16px; }}
    .p137 .exapp {{ background: {NAVY_D}; color: #fff; font: 700 13px/1 "DejaVu Sans"; padding: 8px 12px; margin-bottom: 16px; }}
    .p137 .ghost i {{ display: block; height: 9px; margin: 13px 0; background: #E4E7EE; border-radius: 4px; }}
    .p137 .ghost i:nth-child(2n) {{ width: 82%; }}
    .p137 .foot {{ position: absolute; left: 34px; right: 34px; bottom: 26px; display: flex; justify-content: space-between; border-top: 2px solid {YELLOW}; padding-top: 6px; font-size: 10px; color: #6B7280; }}
    .mfr {{ display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 0.86em; line-height: 1.1; margin: 0 2px; }}
    .mfr span:first-child {{ border-bottom: 1.2px solid currentColor; padding: 0 2px; }}
"""


def tablet_markup(p):
    pages = "".join(f'<div class="pg"><img src="assets/pages/page_{n}.png" alt=""></div>' for n in FILLERS)
    return f"""
      <svg width="0" height="0" style="position:absolute"><filter id="{p}-vblur" x="0" y="-5%" width="100%" height="110%"><feGaussianBlur id="{p}-vb" stdDeviation="0 0"/></filter></svg>
      <div id="{p}-dev">
        <div id="{p}-scr">
          <div id="{p}-bar" data-layout-allow-occlusion><span>Cahier_Maths_2BAC_S1_complet.pdf</span><span id="{p}-pill">{''.join(f'<span id="{p}-pn{n}" class="pn">{n} / 270</span>' for n in range(124, 138))}</span></div>
          <div id="{p}-view"><div id="{p}-zoom"><div id="{p}-strip">{pages}{page137(p)}</div></div></div>
          <div id="{p}-glare"></div>
        </div>
      </div>"""


def geometry(pos, p):
    """Final scroll and zoom numbers from the measured page-137 layout."""
    pp = pos.get(p, {})
    prop = pp.get(f"{p}-prop", {"x": 34, "y": 300, "w": 660, "h": 200})
    lnr = pp.get(f"{p}-lnr", {"x": 60, "y": 360, "w": 200, "h": 24})
    top137 = len(FILLERS) * STEP
    view_h = SCR_H - BAR
    # stop with the Propriété box a little above the middle of the view
    final_y = -(top137 + prop["y"] + prop["h"] / 2 - view_h * 0.46)
    ox = lnr["x"] + lnr["w"] / 2
    oy = top137 + lnr["y"] + lnr["h"] / 2 + final_y
    return final_y, ox, oy


ZOOM = 3.0
CX, CY = SCR_W / 2, (SCR_H - BAR) * 0.45   # where the zoomed line ends up in the view


POINT_HAND = """
          <path d="M 70 200 C 110 170 200 180 240 230 C 280 290 280 380 230 430 C 180 470 100 450 70 400 C 40 350 40 240 70 200 Z" fill="url(#HID-skin)"/>
          <path d="M 18 18 L 92 222" stroke="url(#HID-skin)" stroke-width="44" stroke-linecap="round"/>
          <ellipse cx="24" cy="34" rx="15" ry="20" transform="rotate(-20 24 34)" fill="#EBC1A2" opacity="0.9"/>
          <path d="M 96 236 C 140 220 190 230 220 260" stroke="#8A543E" stroke-width="3" fill="none" opacity="0.5"/>
          <path d="M 120 300 C 160 290 200 300 230 330 M 110 350 C 150 345 190 355 220 380" stroke="#8A543E" stroke-width="3" fill="none" opacity="0.45"/>
          <path d="M 200 420 L 330 640 L 520 560 L 280 300 Z" fill="#5C6069"/>
          <path d="M 200 420 L 230 470 L 300 360 L 280 300 Z" fill="#7C818A"/>
"""


def tablet_scene(p, dur, pos):
    final_y, ox, oy = geometry(pos, "s5")
    style = f"""
    #{p}-bg {{ position: absolute; inset: 0; background: radial-gradient(90% 70% at 60% 60%, #4A2F1C 0%, #24160D 55%, #0D0805 100%); }}
    #{p}-nb {{ position: absolute; left: -120px; top: 1250px; width: 560px; height: 760px; background: #EFE6D4; transform: rotate(-14deg); filter: blur(9px); opacity: 0.7; }}
    #{p}-cam {{ position: absolute; inset: 0; }}
    #{p}-rig {{ position: absolute; inset: 0; }}
    #{p}-hair {{ position: absolute; left: -260px; top: -300px; width: 700px; height: 760px; border-radius: 50%; background: radial-gradient(circle at 60% 60%, #2A1C15 0%, #120B08 60%); filter: blur(14px); }}
    #{p}-shoulder {{ position: absolute; left: -300px; top: 1450px; width: 760px; height: 760px; border-radius: 50%; background: radial-gradient(circle at 70% 30%, #5E636C 0%, #2A2D33 70%); filter: blur(12px); }}
    #{p}-lhand {{ position: absolute; left: 70px; top: 1060px; width: 240px; height: 340px; }}
    #{p}-hand {{ position: absolute; left: 0; top: 0; width: 560px; height: 680px; }}
    #{p}-glare {{ position: absolute; inset: 0; background: linear-gradient(120deg, rgba(255,255,255,0.10) 0%, rgba(255,255,255,0) 35%); pointer-events: none; z-index: 4; }}
    #{p}-light {{ position: absolute; inset: 0; background: radial-gradient(80% 60% at 75% 10%, rgba(255,200,130,0.18), rgba(0,0,0,0) 60%), radial-gradient(130% 100% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%); pointer-events: none; }}
{tablet_css(p)}"""
    body = f"""
    <div id="{p}-bg"></div><div id="{p}-nb"></div>
    <div id="{p}-cam">
      <div id="{p}-rig">
        {tablet_markup(p)}
        <svg id="{p}-lhand" viewBox="0 0 240 340"><defs><linearGradient id="{p}-lskin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C98B66"/><stop offset="1" stop-color="#7E4A36"/></linearGradient></defs>
          <path d="M 120 40 C 170 30 200 60 196 110 L 190 200 C 186 260 150 320 80 330 L 0 330 L 0 80 C 40 50 80 44 120 40 Z" fill="url(#{p}-lskin)"/>
          <path d="M 150 60 C 186 70 200 100 190 150" stroke="#E2B08E" stroke-width="4" fill="none" opacity="0.5"/>
          <ellipse cx="178" cy="70" rx="16" ry="22" transform="rotate(20 178 70)" fill="#E9BFA0" opacity="0.8"/>
        </svg>
        <svg id="{p}-hand" viewBox="0 0 560 680"><defs><linearGradient id="{p}-skin" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="300" y2="450"><stop offset="0" stop-color="#D69A74"/><stop offset="1" stop-color="#7E4A36"/></linearGradient></defs>
      <g id="{p}-thumb" opacity="0"><path d="M 150 300 L 90 150" stroke="url(#{p}-skin)" stroke-width="46" stroke-linecap="round"/><ellipse cx="92" cy="156" rx="16" ry="20" transform="rotate(-25 92 156)" fill="#EBC1A2" opacity="0.85"/></g>
      <g id="{p}-index">{POINT_HAND.replace('HID', p)}</g>
    </svg>
      </div>
      <div id="{p}-hair"></div><div id="{p}-shoulder"></div>
    </div>
    <div id="{p}-light"></div>"""
    swipes = [  # start, scroll to (pages), glide
        (0.62, 2.7, 0.62),
        (1.22, 6.3, 0.62),
        (1.82, 10.1, 0.62),
        (2.42, None, 0.98),
    ]
    sw_js = json.dumps(swipes)
    script = f"""
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const STEP = {STEP}, FINAL = {final_y:.1f}, OX = {ox:.1f}, OY = {oy:.1f};
      const strip = document.getElementById("{p}-strip"), pill = document.getElementById("{p}-pill");
      const DEV_X = {(W - 780) // 2} + 26, DEV_Y = 330 + 26 + {BAR};   // view origin in scene coords (before rig rotation)
      // she picks the tablet up
      tl.fromTo("#{p}-rig", {{ y: 520, rotation: -11, scale: 0.94, transformOrigin: "540px 930px" }}, {{ y: 0, rotation: -4, scale: 1, transformOrigin: "540px 930px", duration: 0.55, ease: "power3.out" }}, 0);
      tl.fromTo("#{p}-cam", {{ scale: 1.0, transformOrigin: "560px 900px" }}, {{ scale: 1.05, transformOrigin: "560px 900px", duration: {dur}, ease: "sine.inOut" }}, 0);
      tl.set(strip, {{ y: 0 }}, 0);
      // the hand: index tip at (18,18) in its box; screen point -> hand position
      const HX = -18, HY = -18;
      tl.set("#{p}-hand", {{ x: 760 + HX, y: 2000 + HY }}, 0);
      const sw = {sw_js};
      sw.forEach(function (s, k) {{
        const t = s[0], target = s[1] === null ? FINAL : -s[1] * STEP, glide = s[2];
        const fx = 600 + k * 14, fy0 = 1260 - k * 10, fy1 = 760 - k * 6;
        tl.to("#{p}-hand", {{ x: fx + HX, y: fy0 + HY, duration: k === 0 ? 0.3 : 0.2, ease: "power2.out" }}, t - (k === 0 ? 0.3 : 0.2));
        tl.to("#{p}-hand", {{ x: fx - 30 + HX, y: fy1 + HY, duration: 0.16, ease: "power2.in" }}, t);
        tl.to("#{p}-hand", {{ x: fx + 40 + HX, y: fy1 + 160 + HY, duration: 0.2, ease: "power2.out" }}, t + 0.16);
        tl.to(strip, {{ y: target, duration: glide, ease: s[1] === null ? "power3.out" : "power2.out" }}, t);
        tl.to("#{p}-vb", {{ attr: {{ stdDeviation: "0 " + (k === 3 ? 10 : 16) }}, duration: 0.08, ease: "none" }}, t);
        tl.to("#{p}-vb", {{ attr: {{ stdDeviation: "0 " + (k === 3 ? 0 : 5) }}, duration: glide - 0.08, ease: "power2.out" }}, t + 0.08);
      }});
      // page counter follows the scroll: replay the scroll on a proxy to find when each page number shows
      const proxy = {{ y: 0 }}, dry = gsap.timeline({{ paused: true }});
      sw.forEach(function (s) {{ dry.to(proxy, {{ y: s[1] === null ? FINAL : -s[1] * STEP, duration: s[2], ease: s[1] === null ? "power3.out" : "power2.out" }}, s[0]); }});
      let last = 124;
      tl.set("#{p}-pn124", {{ opacity: 1 }}, 0);
      for (let f = 0; f <= {dur} * 60; f++) {{
        dry.seek(f / 60);
        const n = Math.min(137, 124 + Math.floor((-proxy.y + 420) / STEP));
        if (n !== last) {{ tl.set("#{p}-pn" + last, {{ opacity: 0 }}, f / 60).set("#{p}-pn" + n, {{ opacity: 1 }}, f / 60); last = n; }}
      }}
      // pinch zoom on ln(a^r) = r ln(a)
      const zt = 3.55;
      const px = DEV_X + OX, py = DEV_Y + OY;
      const qx = DEV_X + {CX:.1f}, qy = DEV_Y + {CY:.1f};
      tl.to("#{p}-hand", {{ x: px + 40 + HX, y: py + 70 + HY, duration: 0.32, ease: "power2.inOut" }}, zt - 0.36);
      tl.fromTo("#{p}-thumb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, zt - 0.14);
      tl.to("#{p}-hand", {{ x: qx + 40 + HX, y: qy + 70 + HY, duration: 0.62, ease: "power2.inOut" }}, zt);
      tl.fromTo("#{p}-index", {{ x: 0, y: 0 }}, {{ x: -70, y: -60, duration: 0.6, ease: "power2.inOut" }}, zt);
      tl.fromTo("#{p}-thumb", {{ x: 0, y: 0 }}, {{ x: 60, y: 70, duration: 0.6, ease: "power2.inOut" }}, zt);
      tl.fromTo("#{p}-zoom", {{ scale: 1, x: 0, y: 0, transformOrigin: OX + "px " + OY + "px" }}, {{ scale: {ZOOM}, x: {CX:.1f} - OX, y: {CY:.1f} - OY, transformOrigin: OX + "px " + OY + "px", duration: 0.62, ease: "power2.inOut" }}, zt);
      tl.to("#{p}-hand", {{ x: 980 + HX, y: 2300 + HY, duration: 0.5, ease: "power2.in" }}, zt + 0.75);
      tl.fromTo("#{p}-hl", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, zt + 0.85);
      window.__timelines["{p}"] = tl;
    }})();"""
    return wrap(p, dur, style, body, script)


def plunge_scene(p, dur, pos):
    """Front view of the tablet at its final state; push into the screen, white flash."""
    final_y, ox, oy = geometry(pos, "s5")
    style = f"""
    #{p}-bg {{ position: absolute; inset: 0; background: radial-gradient(90% 70% at 50% 50%, #3E2818 0%, #1C120B 55%, #0A0604 100%); }}
    #{p}-cam {{ position: absolute; inset: 0; }}
    #{p}-glare {{ position: absolute; inset: 0; background: linear-gradient(120deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0) 35%); z-index: 4; }}
    #{p}-flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
{tablet_css(p)}"""
    body = f"""
    <div id="{p}-bg"></div>
    <div id="{p}-cam">{tablet_markup(p)}</div>
    <div id="{p}-flash"></div>"""
    script = f"""
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const OX = {ox:.1f}, OY = {oy:.1f};
      tl.set("#{p}-pn137", {{ opacity: 1 }}, 0);
      tl.set("#{p}-strip", {{ y: {final_y:.1f} }}, 0);
      tl.set("#{p}-zoom", {{ scale: {ZOOM}, x: {CX:.1f} - OX, y: {CY:.1f} - OY, transformOrigin: OX + "px " + OY + "px" }}, 0);
      tl.set("#{p}-hl", {{ scaleX: 1 }}, 0);
      const cx = {(W - 780) // 2} + 26 + {CX:.1f}, cy = 330 + 26 + {BAR} + {CY:.1f};
      tl.fromTo("#{p}-cam", {{ scale: 1, rotation: -2, transformOrigin: cx + "px " + cy + "px" }}, {{ scale: 4.2, rotation: 0, transformOrigin: cx + "px " + cy + "px", duration: {dur}, ease: "power2.in" }}, 0);
      tl.fromTo("#{p}-flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power2.in" }}, {dur} - 0.45);
      window.__timelines["{p}"] = tl;
    }})();"""
    return wrap(p, dur, style, body, script)


def wrap(p, dur, style, body, script):
    return f"""<template>
  <script src="vendor/gsap.min.js"></script>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #0D0805; }}
{style}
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
