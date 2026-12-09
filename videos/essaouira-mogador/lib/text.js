/* Word-by-word Arabic text block, title and source chip for one scene, driven by window.CUES.
   TXT.mount(sid, host) builds the DOM; TXT.animate(tl, sid) adds the reveals to the scene timeline.
   Times in CUES are relative to the scene start. */
(function () {
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  // western digits inside Arabic text get the number face
  const num = (s) => esc(s).replace(/(\d[\d.,–-]*)/g, '<span class="n">$1</span>');

  function mount(sid, host) {
    const sc = window.CUES.scenes[sid];
    const box = document.createElement("div");
    box.className = "txt";
    box.id = sid + "-txt";
    let h = "";
    if (sc.title) h += `<div class="ttl" id="${sid}-ttl">${esc(sc.title)}</div>`;
    h += `<div class="grps">`;
    sc.groups.forEach((g, gi) => {
      h += `<div class="grp" id="${sid}-g${gi}">`;
      g.lines.forEach((ln, li) => {
        const big = ln.units.some((u) => u.k === "pill") ? " big" : "";
        const parts = ln.units.map((u, ui) => {
          const cls = u.k === "pill" ? "u pill" : u.k === "hl" ? "u hl" : "u";
          return `<span class="${cls}" id="${sid}-u${gi}-${li}-${ui}">${num(u.text)}</span>`;
        });
        h += `<div class="ln${big}">${parts.join(" ")}</div>`;
      });
      h += `</div>`;
    });
    h += `</div>`;
    box.innerHTML = h;
    host.appendChild(box);
    if (sc.source) {
      const s = document.createElement("div");
      s.className = "src";
      s.id = sid + "-src";
      s.textContent = sc.source;
      host.appendChild(s);
    }
  }

  function animate(tl, sid, opts) {
    opts = opts || {};
    const C = window.CUES, sc = C.scenes[sid];
    const last = C.order[C.order.length - 1] === sid;
    const outAt = sc.dur - (last ? 0.4 : C.xf) - 0.3;
    if (sc.title) {
      const t0 = Math.max(0.05, sc.groups[0].lines[0].start - 0.45);
      tl.fromTo(`#${sid}-ttl`, { opacity: 0, y: 30, scale: 0.92, filter: "blur(10px)" },
        { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.6)" }, t0);
    }
    sc.groups.forEach((g, gi) => {
      tl.set(`#${sid}-g${gi}`, { opacity: 1 }, 0);
      g.lines.forEach((ln, li) => {
        ln.units.forEach((u, ui) => {
          const sel = `#${sid}-u${gi}-${li}-${ui}`;
          if (u.k === "pill") {
            tl.fromTo(sel, { opacity: 0, scale: 0.4, rotation: -4 },
              { opacity: 1, scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2.4)" }, u.t);
          } else {
            tl.fromTo(sel, { opacity: 0, y: 18, filter: "blur(8px)" },
              { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power2.out" }, u.t);
          }
        });
      });
      const next = sc.groups[gi + 1];
      const gOut = next ? next.start - 0.42 : outAt;
      if (!(last && !next && opts.keepEnd)) {
        tl.to(`#${sid}-g${gi}`, { opacity: 0, y: -14, filter: "blur(8px)", duration: 0.3, ease: "power2.in" }, gOut);
      }
    });
    if (sc.title && !opts.keepTitle) tl.to(`#${sid}-ttl`, { opacity: 0, filter: "blur(8px)", duration: 0.3, ease: "power2.in" }, outAt);
    if (sc.source) {
      tl.fromTo(`#${sid}-src`, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power1.out" }, sc.groups[0].lines[0].start + 0.6);
      tl.to(`#${sid}-src`, { opacity: 0, duration: 0.3 }, outAt);
    }
  }

  /* first unit time of line li in group gi (scene-relative), to cue art on the text */
  function at(sid, gi, li, ui) {
    const ln = window.CUES.scenes[sid].groups[gi].lines[li];
    return ln.units[ui || 0].t;
  }

  /* scene-level fade-in (cross-fade over the previous scene) */
  function fadeIn(tl, sid, sel) {
    if (window.CUES.order[0] === sid) return;
    tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: window.CUES.xf, ease: "power1.inOut" }, 0);
  }

  window.TXT = { mount, animate, at, fadeIn };

  /* small seek-safe motion helpers (finite repeats only) */
  const reps = (D, p) => Math.max(0, Math.floor(D / p) - 1);
  window.MOV = {
    bob(tl, sel, D, amp = 7, period = 1.4, rot = 1.4, t0 = 0) {
      tl.fromTo(sel, { y: -amp / 2, rotation: -rot / 2, transformOrigin: "50% 100%" },
        { y: amp / 2, rotation: rot / 2, duration: period, ease: "sine.inOut", repeat: reps(D - t0, period), yoyo: true }, t0);
    },
    drift(tl, sel, D, from, to, t0 = 0, ease = "none") {
      tl.fromTo(sel, from, Object.assign({ duration: D - t0, ease }, to), t0);
    },
    pulse(tl, sel, D, a = 0.7, b = 1, period = 0.9, t0 = 0) {
      tl.fromTo(sel, { opacity: a }, { opacity: b, duration: period, ease: "sine.inOut", repeat: reps(D - t0, period), yoyo: true }, t0);
    },
    pop(tl, sel, t, d = 0.45) {
      tl.fromTo(sel, { opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: d, ease: "back.out(2)" }, t);
    },
    show(tl, sel, t, d = 0.5) {
      tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d, ease: "power1.out" }, t);
    },
    draw(tl, sel, t, d = 1.2, ease = "power2.inOut") {
      document.querySelectorAll(sel).forEach((el) => {
        const L = el.getTotalLength ? el.getTotalLength() : 1000;
        el.style.strokeDasharray = L;
        tl.fromTo(el, { strokeDashoffset: L }, { strokeDashoffset: 0, duration: d, ease }, t);
      });
    },
  };
})();
