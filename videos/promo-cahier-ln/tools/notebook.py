"""Notebook close-ups: s2 (writes line 2), s4 (pencil taps, correction sheet), s7 (crosses out, writes the rule)."""
from parts import FONTS, RNG, GRAPHITE, YELLOW, hand_defs, writing_hand

W, H = 1080, 1920


def frac(p, num_parts, den, idp):
    nums = "".join(f'<span id="{p}-{idp}n{i}" class="seg">{t}</span>' for i, t in enumerate(num_parts))
    return (f'<span class="fr"><span class="num">{nums}</span>'
            f'<span id="{p}-{idp}bar" class="bar"></span>'
            f'<span id="{p}-{idp}den" class="seg den">{den}</span></span>')


def notebook_scene(p, dur, mode, pos=None):
    import json
    pos_json = json.dumps(pos or {})
    """mode: 'write' | 'tap' | 'fix'"""
    line2_hidden = mode == "write"
    style = f"""
    #{p}-bg {{ position: absolute; inset: 0; background: radial-gradient(120% 80% at 85% 10%, #6B4426 0%, #3A2416 45%, #160D08 100%); }}
    #{p}-cam {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
    #{p}-tilt {{ position: absolute; left: 40px; top: 110px; width: 1000px; height: 1700px; transform: rotate(-2.5deg); }}
    #{p}-page {{ position: absolute; inset: 0; border-radius: 6px;
      background-color: #F4EEE2;
      background-image: linear-gradient(to right, rgba(98,128,170,0.30) 2px, transparent 2px),
                        linear-gradient(to bottom, rgba(98,128,170,0.30) 2px, transparent 2px);
      background-size: 40px 40px; background-position: 18px 14px;
      box-shadow: 0 30px 60px rgba(0,0,0,0.55); }}
    #{p}-margin {{ position: absolute; left: 118px; top: 0; bottom: 0; width: 3px; background: rgba(200,70,70,0.55); }}
    #{p}-gutter {{ position: absolute; left: 0; top: 0; bottom: 0; width: 70px; background: linear-gradient(to right, rgba(60,40,20,0.35), rgba(60,40,20,0)); }}
    .hw {{ position: absolute; font: 700 86px/1 "Caveat", cursive; color: {GRAPHITE}; white-space: nowrap; display: flex; align-items: center; gap: 16px; opacity: 0.93; }}
    .hw .seg {{ display: inline-block; padding: 6px 2px; }}
    .fr {{ display: inline-flex; flex-direction: column; align-items: center; font-size: 0.86em; }}
    .fr .num {{ display: inline-flex; gap: 10px; padding: 0 8px; }}
    .fr .bar {{ display: block; align-self: stretch; height: 5px; border-radius: 3px; background: {GRAPHITE}; margin: 2px 0 4px; transform-origin: left center; }}
    #{p}-title {{ left: 150px; top: 112px; font-size: 62px; }}
    #{p}-title-ul {{ position: absolute; left: 150px; top: 196px; width: 700px; height: 4px; border-radius: 2px; background: {GRAPHITE}; opacity: 0.8; transform: rotate(-0.6deg); }}
    #{p}-l1 {{ left: 150px; top: 300px; }}
    #{p}-l2 {{ left: 262px; top: 610px; }}
    #{p}-l3 {{ left: 262px; top: 940px; }}
    #{p}-neq {{ position: relative; }}
    #{p}-neqslash {{ position: absolute; left: 50%; top: 50%; width: 6px; height: 64px; margin: -30px 0 0 -3px; border-radius: 3px; background: {GRAPHITE}; transform: rotate(34deg); transform-origin: center; }}
    #{p}-strike {{ position: absolute; left: 0; top: 0; overflow: visible; }}
    #{p}-hand {{ position: absolute; left: 0; top: 0; width: 620px; height: 440px; }}
    #{p}-light {{ position: absolute; inset: 0; pointer-events: none;
      background: radial-gradient(90% 60% at 80% 12%, rgba(255,214,150,0.35) 0%, rgba(255,190,110,0.08) 45%, rgba(0,0,0,0) 70%),
                  radial-gradient(120% 90% at 50% 45%, rgba(0,0,0,0) 55%, rgba(10,6,4,0.6) 100%); }}
    #{p}-sheet {{ position: absolute; left: 770px; top: 60px; width: 560px; height: 1000px; background: #FBFAF6; transform: rotate(7deg);
      box-shadow: -20px 30px 50px rgba(0,0,0,0.45); filter: blur(5px); padding: 60px 50px; font: 400 32px/1.7 "DejaVu Sans", sans-serif; color: #2A2E36; }}
    #{p}-sheet b {{ font-weight: 700; color: #1F3F67; }}
"""
    l2_attr = ' style="opacity:1"'
    tap = mode == "tap"
    fix = mode == "fix"
    sheet = ""
    if tap:
        sheet = (f'<div id="{p}-sheet"><b>Corrigé – Exercice 3</b><br>f(x) = x + 1/x − (ln x)²/x<br>'
                 'lim f(x) quand x → 0⁺<br>f′(x) = 1 − 1/x² …<br>…</div>')
    l3 = ""
    if fix:
        l3 = (f'<div id="{p}-l3" class="hw"><span id="{p}-l3a" class="seg">(ln x)²</span>'
              f'<span id="{p}-neq" class="seg">=<span id="{p}-neqslash"></span></span>'
              f'<span id="{p}-l3b" class="seg">2 ln x</span></div>')
    body = f"""
    <div id="{p}-bg"></div>
    <div id="{p}-cam">
      <div id="{p}-tilt">
        <div id="{p}-page">
          <div id="{p}-gutter"></div><div id="{p}-margin"></div>
          <div id="{p}-title" class="hw"><span class="seg">Exercice 3 – Fonctions logarithmiques</span></div>
          <div id="{p}-title-ul"></div>
          <div id="{p}-l1" class="hw"><span class="seg">f(x) = x +</span>{frac(p, ["1 – (ln x)²"], "x", "a")}</div>
          <div id="{p}-l2" class="hw"{l2_attr}><span id="{p}-l2a" class="seg">= x +</span>{frac(p, ["1 –", "2 ln x"], "x", "b")}</div>
          {l3}
          <svg id="{p}-strike" width="1000" height="1700" viewBox="0 0 1000 1700">
            <path id="{p}-strikepath" d="M 0 0" stroke="{GRAPHITE}" stroke-width="7" fill="none" stroke-linecap="round" opacity="0"/>
            <path id="{p}-ul3" d="M 0 0" stroke="{GRAPHITE}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"/>
            <text id="{p}-q" x="0" y="0" font-family="Caveat" font-weight="700" font-size="90" fill="{GRAPHITE}" opacity="0">?</text>
          </svg>
          {sheet}
          <div id="{p}-hand">
            <svg width="620" height="440" viewBox="-60 -80 620 440" overflow="visible"><defs>{hand_defs(p)}</defs>{writing_hand(p)}</svg>
          </div>
        </div>
      </div>
    </div>
    <div id="{p}-light"></div>"""

    script = f"""
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const r = rng({ {'write': 21, 'tap': 22, 'fix': 23}[mode] });
      const page = document.getElementById("{p}-page");
      const POS = {pos_json};
      function box(id) {{ return POS[id] || {{ x: 0, y: 0, w: 0, h: 0 }}; }}
      // page-local point -> camera coordinates (page is rotated -2.5deg about its centre)
      function toCam(px, py) {{
        const a = -2.5 * Math.PI / 180, vx = px - 500, vy = py - 850;
        return {{ x: 540 + vx * Math.cos(a) - vy * Math.sin(a), y: 960 + vx * Math.sin(a) + vy * Math.cos(a) }};
      }}
      const HX = -60, HY = -80;   // hand div offset: pencil tip sits at (60, 80) in the div
      function handTo(x, y, t, d, ease) {{ tl.to("#{p}-hand", {{ x: x + HX, y: y + HY, duration: d, ease: ease || "power2.inOut" }}, t); }}
      function write(id, t, d, opts) {{
        opts = opts || {{}};
        const b = box(id);
        const base = b.y + b.h * (opts.yk || 0.62);
        tl.fromTo("#" + id, {{ clipPath: "inset(-30% 100% -30% -5%)" }}, {{ clipPath: "inset(-30% -5% -30% -5%)", duration: d, ease: "none" }}, t);
        tl.fromTo("#{p}-hand", {{ x: b.x + HX }}, {{ x: b.x + b.w + HX, duration: d, ease: "none", immediateRender: false }}, t);
        const n = Math.max(2, Math.round(d * 10));
        for (let i = 0; i < n; i++) {{
          tl.to("#{p}-hand", {{ y: base + HY + (i % 2 ? 8 : -16) * (0.6 + r() * 0.5), duration: d / n, ease: "sine.inOut" }}, t + i * d / n);
        }}
        return b;
      }}
      function hidden(id) {{ tl.set("#" + id, {{ clipPath: "inset(-30% 100% -30% -5%)" }}, 0); }}
      function bar(id, t, d) {{
        const b = box(id);
        tl.fromTo("#" + id, {{ scaleX: 0 }}, {{ scaleX: 1, duration: d, ease: "none" }}, t);
        tl.fromTo("#{p}-hand", {{ x: b.x + HX, y: b.y + 4 + HY }}, {{ x: b.x + b.w + HX, y: b.y + 2 + HY, duration: d, ease: "none", immediateRender: false }}, t);
      }}

      document.fonts.load('700 86px "Caveat"').then(function () {{
{SCRIPTS[mode](p)}
        window.__timelines["{p}"] = tl;
      }});
    }})();"""
    return f"""<template>
  <script src="vendor/gsap.min.js"></script>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #160D08; }}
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


def _write(p):
    return f"""
        // line 2 is written in this shot
        ["{p}-l2a", "{p}-bn0", "{p}-bn1", "{p}-bden"].forEach(hidden);
        tl.set("#{p}-bbar", {{ scaleX: 0 }}, 0);
        const d1 = box("{p}-aden");
        const s = box("{p}-l2a");
        tl.set("#{p}-hand", {{ x: d1.x + d1.w + 40 + HX, y: d1.y + 40 + HY }}, 0);
        tl.fromTo("#{p}-cam", {{ scale: 1.08, x: 0, y: 40, transformOrigin: "540px 760px" }}, {{ scale: 1.16, x: -20, y: 0, transformOrigin: "540px 760px", duration: 4, ease: "sine.inOut" }}, 0);
        handTo(s.x, s.y + s.h * 0.62, 0.25, 0.32);
        write("{p}-l2a", 0.6, 0.42);
        const n0 = box("{p}-bn0");
        handTo(n0.x, n0.y + n0.h * 0.62, 1.02, 0.08, "power1.inOut");
        write("{p}-bn0", 1.1, 0.24);
        write("{p}-bn1", 1.36, 0.46);
        const bb = box("{p}-bbar");
        handTo(bb.x, bb.y + 4, 1.82, 0.08, "power1.inOut");
        bar("{p}-bbar", 1.9, 0.18);
        const dn = box("{p}-bden");
        handTo(dn.x, dn.y + dn.h * 0.62, 2.08, 0.08, "power1.inOut");
        write("{p}-bden", 2.16, 0.16);
        handTo(dn.x + 140, dn.y + 120, 2.4, 0.5, "power2.out");
"""


def _tap(p):
    return f"""
        const t2 = box("{p}-bn1");
        const c = toCam(t2.x + t2.w / 2, t2.y + t2.h / 2);
        tl.fromTo("#{p}-cam", {{ scale: 1.7, transformOrigin: c.x + "px " + c.y + "px" }}, {{ scale: 1.82, transformOrigin: c.x + "px " + c.y + "px", duration: 1.4, ease: "sine.out" }}, 0);
        const tx = t2.x + t2.w * 0.35, ty = t2.y + t2.h * 0.55;
        tl.set("#{p}-hand", {{ x: tx + 30 + HX, y: ty - 40 + HY }}, 0);
        [0.22, 0.56].forEach(function (k) {{
          tl.to("#{p}-hand", {{ x: tx + HX, y: ty + HY, duration: 0.07, ease: "power2.in" }}, k);
          tl.to("#{p}-hand", {{ x: tx + 24 + HX, y: ty - 36 + HY, duration: 0.16, ease: "power2.out" }}, k + 0.07);
        }});
        const q = document.getElementById("{p}-q");
        q.setAttribute("x", t2.x + t2.w + 70); q.setAttribute("y", t2.y + t2.h * 0.8);
        tl.fromTo(q, {{ opacity: 0, clipPath: "inset(0 0 100% 0)" }}, {{ opacity: 0.9, clipPath: "inset(0 0 0% 0)", duration: 0.3, ease: "none" }}, 0.92);
        tl.to("#{p}-hand", {{ x: t2.x + t2.w + 90 + HX, y: t2.y + t2.h * 0.7 + HY, duration: 0.3, ease: "none" }}, 0.92);
"""


def _fix(p):
    return f"""
        ["{p}-l3a", "{p}-neq", "{p}-l3b"].forEach(hidden);
        tl.set("#{p}-neqslash", {{ scaleY: 0 }}, 0);
        const t2 = box("{p}-bn1");
        const l3 = box("{p}-l3");
        const c = toCam(t2.x + 60, (t2.y + l3.y + l3.h) / 2);
        tl.fromTo("#{p}-cam", {{ scale: 1.32, transformOrigin: c.x + "px " + c.y + "px" }}, {{ scale: 1.4, transformOrigin: c.x + "px " + c.y + "px", duration: 1.8, ease: "sine.inOut" }}, 0);
        // cross out "2 ln x"
        const sp = document.getElementById("{p}-strikepath");
        const y0 = t2.y + t2.h * 0.62, y1 = t2.y + t2.h * 0.36;
        sp.setAttribute("d", "M " + (t2.x - 6) + " " + y0 + " L " + (t2.x + t2.w + 8) + " " + y1);
        const len = Math.hypot(t2.w + 14, y0 - y1) + 4;
        tl.set("#{p}-hand", {{ x: t2.x - 30 + HX, y: y0 - 50 + HY }}, 0);
        handTo(t2.x - 6, y0, 0.05, 0.08, "power2.in");
        tl.fromTo(sp, {{ opacity: 1, strokeDasharray: len, strokeDashoffset: len }}, {{ strokeDashoffset: 0, duration: 0.2, ease: "power2.in" }}, 0.14);
        tl.fromTo("#{p}-hand", {{ x: t2.x - 6 + HX, y: y0 + HY }}, {{ x: t2.x + t2.w + 8 + HX, y: y1 + HY, duration: 0.2, ease: "power2.in", immediateRender: false }}, 0.14);
        // write the rule under it
        const a = box("{p}-l3a");
        handTo(a.x, a.y + a.h * 0.62, 0.38, 0.14);
        write("{p}-l3a", 0.52, 0.4);
        write("{p}-neq", 0.94, 0.12);
        const nq = box("{p}-neq");
        tl.fromTo("#{p}-neqslash", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.1, ease: "none" }}, 1.08);
        handTo(nq.x + nq.w * 0.62, nq.y + nq.h * 0.25, 1.06, 0.04, "none");
        handTo(nq.x + nq.w * 0.38, nq.y + nq.h * 0.85, 1.1, 0.08, "none");
        write("{p}-l3b", 1.22, 0.34);
        const ul = document.getElementById("{p}-ul3");
        const uy = l3.y + l3.h + 6;
        ul.setAttribute("d", "M " + (l3.x - 6) + " " + uy + " Q " + (l3.x + l3.w / 2) + " " + (uy + 8) + " " + (l3.x + l3.w + 10) + " " + (uy - 4));
        const ulen = l3.w + 40;
        tl.fromTo(ul, {{ opacity: 0.85, strokeDasharray: ulen, strokeDashoffset: ulen }}, {{ strokeDashoffset: 0, duration: 0.14, ease: "power1.in" }}, 1.6);
        tl.fromTo("#{p}-hand", {{ x: l3.x - 6 + HX, y: uy + HY }}, {{ x: l3.x + l3.w + 10 + HX, y: uy - 4 + HY, duration: 0.14, ease: "power1.in", immediateRender: false }}, 1.6);
        handTo(l3.x + l3.w + 120, uy + 90, 1.76, 0.3, "power2.out");
"""


SCRIPTS = {"write": _write, "tap": _tap, "fix": _fix}
