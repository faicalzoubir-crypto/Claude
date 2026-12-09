/* Flat vector illustration kit (SVG strings) for the Essaouira film. Deterministic: every
   "random" value comes from a seeded generator. Canvas 1080 x 1920. */
(function () {
  const W = 1080, H = 1920;
  const rng = (seed) => {
    let s = seed >>> 0;
    return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  };
  const f1 = (n) => Math.round(n * 10) / 10;

  // ------------------------------------------------------------------ paint
  function lin(id, stops, x1 = 0, y1 = 0, x2 = 0, y2 = 1) {
    const st = stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a != null ? ` stop-opacity="${a}"` : ""}/>`).join("");
    return `<linearGradient id="${id}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}">${st}</linearGradient>`;
  }
  function rad(id, stops, cx = 0.5, cy = 0.5, r = 0.5) {
    const st = stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a != null ? ` stop-opacity="${a}"` : ""}/>`).join("");
    return `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${st}</radialGradient>`;
  }
  function sky(id, stops, y0 = 0, h = H) {
    return `<defs>${lin(id, stops)}</defs><rect x="0" y="${y0}" width="${W}" height="${h}" fill="url(#${id})"/>`;
  }
  function glow(id, cx, cy, r, color, a = 0.55) {
    return `<defs>${rad(id, [[0, color, a], [1, color, 0]])}</defs><circle cx="${cx}" cy="${cy}" r="${r}" fill="url(#${id})"/>`;
  }
  function sun(cx, cy, r, color = "#F4A62A") {
    return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${color}"/>`;
  }
  function stars(seed, n, y1, color = "#E8EEEC") {
    const r = rng(seed);
    let s = "";
    for (let i = 0; i < n; i++) {
      const x = f1(r() * W), y = f1(r() * y1), rr = f1(0.8 + r() * 2.2), a = f1(0.25 + r() * 0.6);
      s += `<circle cx="${x}" cy="${y}" r="${rr}" fill="${color}" opacity="${a}"/>`;
    }
    return s;
  }
  function grid(color = "#26343B", op = 0.55, step = 60) {
    let s = `<g stroke="${color}" stroke-width="1" opacity="${op}">`;
    for (let x = step; x < W; x += step) s += `<line x1="${x}" y1="0" x2="${x}" y2="${H}"/>`;
    for (let y = step; y < H; y += step) s += `<line x1="0" y1="${y}" x2="${W}" y2="${y}"/>`;
    return s + "</g>";
  }

  // ------------------------------------------------------------------ sky things
  function cloud(x, y, s = 1, fill = "#F3E9DC", op = 1) {
    return `<g transform="translate(${x} ${y}) scale(${s})" fill="${fill}" opacity="${op}">
      <ellipse cx="0" cy="0" rx="92" ry="26"/><circle cx="-34" cy="-18" r="30"/><circle cx="8" cy="-34" r="40"/>
      <circle cx="48" cy="-14" r="26"/></g>`;
  }
  function gull(x, y, s = 1, color = "#E8EEEC", flap = 0) {
    const k = 14 + flap;
    return `<path transform="translate(${x} ${y}) scale(${s})" d="M-30,0 Q-15,-${k} 0,0 Q15,-${k} 30,0" fill="none" stroke="${color}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`;
  }
  function gulls(seed, n, x0, x1, y0, y1, s0 = 0.6, s1 = 1.2, color) {
    const r = rng(seed);
    let o = "";
    for (let i = 0; i < n; i++) o += gull(f1(x0 + r() * (x1 - x0)), f1(y0 + r() * (y1 - y0)), f1(s0 + r() * (s1 - s0)), color, f1(r() * 6 - 3));
    return o;
  }

  // ------------------------------------------------------------------ water / land
  function sea(id, y, h, top, bottom) {
    return `<defs>${lin(id, [[0, top], [1, bottom]])}</defs><rect x="-40" y="${y}" width="${W + 80}" height="${h}" fill="url(#${id})"/>`;
  }
  function waves(seed, y0, y1, n, color = "#E8EEEC", op = 0.22) {
    const r = rng(seed);
    let o = `<g stroke="${color}" stroke-width="3" stroke-linecap="round" opacity="${op}" fill="none">`;
    for (let i = 0; i < n; i++) {
      const y = y0 + (i / n) * (y1 - y0) + r() * 12;
      const w = 30 + r() * 90 * (0.5 + (y - y0) / (y1 - y0));
      const x = -60 + r() * (W + 120);
      o += `<path d="M${f1(x)},${f1(y)} q${f1(w / 4)},-6 ${f1(w / 2)},0 t${f1(w / 2)},0"/>`;
    }
    return o + "</g>";
  }
  function island(seed, x, y, w, h, fill, edge) {
    const r = rng(seed);
    const n = 9;
    let d = `M${x - w / 2},${y}`;
    for (let i = 0; i <= n; i++) {
      const px = x - w / 2 + (i / n) * w;
      const bell = Math.sin((i / n) * Math.PI);
      const py = y - h * (0.25 + 0.75 * bell) * (0.75 + r() * 0.35);
      d += ` L${f1(px)},${f1(py)}`;
    }
    d += ` L${x + w / 2},${y} Z`;
    return `<path d="${d}" fill="${fill}" stroke-linejoin="round"/>` + (edge ? `<path d="M${x - w / 2},${y} L${x + w / 2},${y}" stroke="${edge}" stroke-width="3" opacity="0.6"/>` : "");
  }
  function dunes(y, fill, amp = 40, seed = 3, w = W) {
    const r = rng(seed);
    let d = `M-40,${H} L-40,${y}`;
    for (let x = -40; x <= w + 40; x += 180) d += ` Q${f1(x + 90)},${f1(y - amp * (0.4 + r()))} ${f1(x + 180)},${f1(y + r() * 10)}`;
    return `<path d="${d} L${w + 40},${H} Z" fill="${fill}"/>`;
  }

  // ------------------------------------------------------------------ architecture
  /* crenellated wall: square merlons on top (Skala style) */
  function wall(x0, x1, yTop, yBot, o = {}) {
    const mw = o.mw || 34, mh = o.mh || 30, gap = o.gap || 26, fill = o.fill || "#B79A74", shade = o.shade || "#9A7F5E";
    let d = `M${x0},${yBot} L${x0},${yTop}`;
    let x = x0;
    while (x + mw <= x1) {
      d += ` L${x},${yTop - mh} L${x + mw},${yTop - mh} L${x + mw},${yTop}`;
      x += mw;
      if (x + gap > x1) break;
      d += ` L${x + gap},${yTop}`;
      x += gap;
    }
    d += ` L${x1},${yTop} L${x1},${yBot} Z`;
    let s = `<path d="${d}" fill="${fill}"/>`;
    s += `<rect x="${x0}" y="${yTop}" width="${x1 - x0}" height="${Math.min(18, yBot - yTop)}" fill="${shade}" opacity="0.6"/>`;
    if (o.stones !== false) {
      const r = rng(o.seed || 11);
      s += `<g stroke="${shade}" stroke-width="2.5" opacity="0.55">`;
      for (let yy = yTop + 40; yy < yBot - 10; yy += 34) {
        for (let k = 0; k < (x1 - x0) / 120; k++) {
          const xx = x0 + r() * (x1 - x0 - 60);
          s += `<line x1="${f1(xx)}" y1="${yy}" x2="${f1(xx + 30 + r() * 50)}" y2="${yy}"/>`;
        }
      }
      s += "</g>";
    }
    return s;
  }
  function tower(x, yTop, w, yBot, o = {}) {
    const fill = o.fill || "#B79A74", shade = o.shade || "#8E7556", mh = o.mh || 26;
    let s = wall(x, x + w, yTop, yBot, { fill, shade, mw: o.mw || 22, gap: o.gap || 16, mh, stones: false });
    s += `<rect x="${x + w * 0.62}" y="${yTop - mh}" width="${w * 0.38}" height="${yBot - yTop + mh}" fill="${shade}" opacity="0.35"/>`;
    if (o.window !== false) s += `<rect x="${x + w / 2 - 7}" y="${yTop + 40}" width="14" height="34" rx="7" fill="#2A2420" opacity="0.8"/>`;
    return s;
  }
  function cannon(x, y, s = 1, color = "#2B3135") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-6" y="-12" width="78" height="20" rx="9" fill="${color}" transform="rotate(-10)"/>
      <circle cx="6" cy="8" r="15" fill="#3E3328"/><circle cx="6" cy="8" r="5" fill="${color}"/></g>`;
  }
  function house(x, yBase, w, h, o = {}) {
    const wallC = o.wall || "#EDEBE3", shade = o.shade || "#D3D0C6", blue = o.blue || "#2F6FB3";
    let s = `<rect x="${x}" y="${yBase - h}" width="${w}" height="${h}" fill="${wallC}"/>`;
    s += `<rect x="${x}" y="${yBase - h - 8}" width="${w}" height="10" fill="${shade}"/>`;
    s += `<rect x="${x + w * 0.7}" y="${yBase - h}" width="${w * 0.3}" height="${h}" fill="${shade}" opacity="0.55"/>`;
    if (o.door) s += `<path d="M${x + w * 0.25},${yBase} L${x + w * 0.25},${yBase - 46} Q${x + w * 0.25 + 15},${yBase - 64} ${x + w * 0.25 + 30},${yBase - 46} L${x + w * 0.25 + 30},${yBase} Z" fill="${blue}"/>`;
    const r = rng(o.seed || 5);
    const rows = Math.max(1, Math.floor((h - 60) / 70));
    for (let i = 0; i < rows; i++) {
      if (r() < 0.75) s += `<rect x="${f1(x + w * (0.2 + r() * 0.4))}" y="${yBase - h + 24 + i * 70}" width="18" height="24" rx="2" fill="${blue}"/>`;
    }
    return s;
  }
  function minaret(x, yBase, w, h, o = {}) {
    const c = o.wall || "#EDEBE3", sh = o.shade || "#D3D0C6", b = o.blue || "#2F6FB3";
    return `<rect x="${x}" y="${yBase - h}" width="${w}" height="${h}" fill="${c}"/>
      <rect x="${x + w * 0.66}" y="${yBase - h}" width="${w * 0.34}" height="${h}" fill="${sh}" opacity="0.55"/>
      <rect x="${x - 4}" y="${yBase - h - 10}" width="${w + 8}" height="12" fill="${sh}"/>
      <rect x="${x + w * 0.25}" y="${yBase - h - 46}" width="${w * 0.5}" height="38" fill="${c}"/>
      <path d="M${x + w * 0.25},${yBase - h - 46} L${x + w / 2},${yBase - h - 66} L${x + w * 0.75},${yBase - h - 46} Z" fill="${b}"/>
      <rect x="${x + w / 2 - 6}" y="${yBase - h + 30}" width="12" height="26" rx="6" fill="${b}"/>`;
  }
  function medina(seed, x0, x1, yBase, hMin, hMax, o = {}) {
    const r = rng(seed);
    let s = "";
    let x = x0;
    let i = 0;
    while (x < x1) {
      const w = 70 + r() * 90, h = hMin + r() * (hMax - hMin);
      if (o.minaretAt != null && i === o.minaretAt) s += minaret(x + 10, yBase, 46, hMax + 120, o);
      s += house(f1(x), yBase, f1(w), f1(h), { ...o, door: r() < 0.35, seed: seed + i });
      x += w - 8;
      i++;
    }
    return s;
  }
  function tent(x, y, s = 1, fill = "#EDE3CF", shade = "#CDBF9F") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-60,0 L0,-70 L60,0 Z" fill="${fill}"/><path d="M0,-70 L60,0 L0,0 Z" fill="${shade}"/>
      <path d="M-10,0 L0,-30 L10,0 Z" fill="#5A4632"/></g>`;
  }
  function flag(x, y, s = 1, color = "#C1272D", pole = "#3A2E25") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-2.5" y="-150" width="5" height="150" fill="${pole}"/>
      <path class="flagcloth" d="M2,-148 Q30,-156 58,-146 Q74,-140 92,-146 L92,-96 Q74,-90 58,-96 Q30,-106 2,-98 Z" fill="${color}"/></g>`;
  }
  function parasol(x, y, s = 1) {
    return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-3" y="-190" width="6" height="190" fill="#4A3826"/>
      <path d="M-70,-150 Q0,-230 70,-150 Z" fill="#B8322A"/><path d="M-70,-150 L70,-150" stroke="#F4A62A" stroke-width="6"/>
      <g fill="#F4A62A">${[-60, -40, -20, 0, 20, 40, 60].map((k) => `<rect x="${k - 3}" y="-150" width="6" height="14"/>`).join("")}</g>
      <circle cx="0" cy="-206" r="9" fill="#F4A62A"/></g>`;
  }

  // ------------------------------------------------------------------ boats
  /* Essaouira fishing boat (blue hull, red stripe, white gunwale), bow to the right */
  function boat(x, y, s = 1, o = {}) {
    const hull = o.hull || "#2563A8", stripe = o.stripe || "#C8402F", trim = o.trim || "#EDEBE3";
    const flip = o.flip ? -1 : 1;
    return `<g transform="translate(${x} ${y}) scale(${s * flip} ${s})">
      <path d="M0,6 L196,6 L232,-16 Q224,30 196,50 L34,50 Q8,42 0,6 Z" fill="${hull}"/>
      <path d="M0,6 L196,6 L232,-16" fill="none" stroke="${trim}" stroke-width="7" stroke-linejoin="round"/>
      <path d="M6,20 L200,20 L226,4" fill="none" stroke="${stripe}" stroke-width="6" stroke-linejoin="round"/>
      <rect x="96" y="-60" width="5" height="66" fill="#5A4632"/><path d="M101,-58 L130,-50 L101,-42 Z" fill="${stripe}"/>
      <path d="M20,50 Q110,64 196,50" fill="none" stroke="#0D1316" stroke-width="3" opacity="0.25"/></g>`;
  }
  /* Portuguese caravel, cross of the Order of Christ on the sails, bow to the left */
  function caravel(x, y, s = 1, o = {}) {
    const cross = (cx, cy, k) => `<g fill="#B3262B"><rect x="${cx - 5 * k}" y="${cy - 24 * k}" width="${10 * k}" height="${48 * k}"/><rect x="${cx - 24 * k}" y="${cy - 5 * k}" width="${48 * k}" height="${10 * k}"/></g>`;
    return `<g transform="translate(${x} ${y}) scale(${s})">
      <g stroke="#3A2E25" stroke-width="2" opacity="0.7"><line x1="60" y1="-210" x2="-30" y2="-10"/><line x1="160" y1="-180" x2="290" y2="-30"/></g>
      <rect x="57" y="-215" width="6" height="215" fill="#4A3826"/><rect x="157" y="-185" width="6" height="185" fill="#4A3826"/>
      <path d="M8,-190 Q60,-176 112,-190 L116,-80 Q60,-70 4,-80 Z" fill="#EFE6CF"/>${cross(60, -134, 1)}
      <path d="M118,-162 Q160,-150 202,-162 L206,-70 Q160,-62 114,-70 Z" fill="#EFE6CF"/>${cross(160, -116, 0.8)}
      <path d="M-40,-30 L320,-30 L300,40 L0,40 Z" fill="#6B4A2E"/>
      <path d="M220,-30 L320,-30 L322,-62 L232,-62 Z" fill="#5A3D25"/>
      <path d="M-40,-30 L320,-30" stroke="#E8D9B8" stroke-width="5"/>
      <path d="M10,8 L300,8" stroke="#4A321F" stroke-width="4" opacity="0.6"/></g>`;
  }
  /* Phoenician merchant ship: curved hull, horse-head prow, striped square sail */
  function phoenician(x, y, s = 1) {
    let stripes = "";
    for (let i = 0; i < 5; i++) stripes += `<rect x="${60 + i * 24}" y="-200" width="12" height="130" fill="#7A2E6E" opacity="0.85"/>`;
    let oars = "";
    for (let i = 0; i < 7; i++) oars += `<line x1="${50 + i * 26}" y1="20" x2="${36 + i * 26}" y2="64" stroke="#4A3826" stroke-width="4"/>`;
    return `<g transform="translate(${x} ${y}) scale(${s})">${oars}
      <rect x="117" y="-215" width="6" height="225" fill="#4A3826"/>
      <path d="M48,-202 L192,-202 L196,-70 L44,-70 Z" fill="#EFE6CF"/>${stripes}
      <path d="M-10,-70 Q20,6 60,18 L200,18 Q250,4 270,-60 Q262,40 210,46 L50,46 Q0,36 -10,-70 Z" fill="#7B5634"/>
      <circle cx="-8" cy="-76" r="11" fill="#7B5634"/><path d="M-8,-86 L-2,-100 L4,-84 Z" fill="#7B5634"/>
      <path d="M8,10 Q60,30 210,26" stroke="#E8D9B8" stroke-width="4" fill="none" opacity="0.7"/></g>`;
  }
  /* 18th-19th c. merchant brig, bow to the left */
  function brig(x, y, s = 1, flagColor = "#3B5BA5") {
    return `<g transform="translate(${x} ${y}) scale(${s})">
      <rect x="77" y="-260" width="6" height="260" fill="#3A2E25"/><rect x="187" y="-240" width="6" height="240" fill="#3A2E25"/>
      <path d="M30,-240 L130,-240 L136,-180 L24,-180 Z M24,-172 L136,-172 L142,-100 L18,-100 Z" fill="#EFE6CF"/>
      <path d="M140,-222 L240,-222 L246,-162 L134,-162 Z M134,-154 L246,-154 L252,-86 L128,-86 Z" fill="#E6DCC3"/>
      <path d="M82,-250 L-40,-40" stroke="#3A2E25" stroke-width="2"/><path d="M-40,-40 L80,-200 L80,-60 Z" fill="#EFE6CF" opacity="0.9"/>
      <path d="M-50,-40 L300,-40 L282,30 L-10,30 Z" fill="#2E2A28"/><path d="M-50,-40 L300,-40" stroke="#C9A24B" stroke-width="5"/>
      <rect x="196" y="-262" width="34" height="20" fill="${flagColor}"/></g>`;
  }

  // ------------------------------------------------------------------ nature, people, objects
  function palm(x, y, s = 1, c = "#2F5A3C", trunk = "#5E4630") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0,0 Q10,-90 -6,-190" stroke="${trunk}" stroke-width="14" fill="none" stroke-linecap="round"/>
      <g fill="${c}"><path d="M-6,-190 Q-80,-220 -130,-170 Q-70,-196 -6,-182 Z"/><path d="M-6,-190 Q70,-230 128,-176 Q60,-200 -6,-182 Z"/>
      <path d="M-6,-190 Q-40,-260 -100,-250 Q-40,-232 -10,-184 Z"/><path d="M-6,-190 Q30,-268 92,-252 Q34,-236 -2,-184 Z"/>
      <path d="M-6,-190 Q-90,-170 -110,-110 Q-70,-160 -8,-180 Z"/><path d="M-6,-190 Q80,-176 104,-112 Q64,-160 -4,-180 Z"/></g></g>`;
  }
  function camel(x, y, s = 1, c = "#3A2A1E", flip = false) {
    return `<g transform="translate(${x} ${y}) scale(${flip ? -s : s} ${s})"><path fill="${c}" d="M8,22 Q2,14 6,8 L18,6 Q24,8 24,16 L30,44 Q40,28 56,28 Q66,10 78,26 Q90,20 98,34 Q110,40 108,58 L104,62 L106,100 L99,100 L96,66 L88,66 L86,100 L79,100 L79,66 Q62,70 50,66 L48,100 L41,100 L41,66 L35,66 L33,100 L26,100 L28,58 Q22,52 20,40 L14,20 Z"/>
      <path d="M108,46 Q118,56 114,72" stroke="${c}" stroke-width="4" fill="none"/></g>`;
  }
  function murex(x, y, s = 1, c = "#D9C3B0", accent = "#7A2E6E") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><path fill="${c}" d="M0,-90 L14,-60 L34,-66 L24,-40 L44,-30 L24,-14 L38,8 L14,8 L12,40 L0,22 L-12,40 L-14,8 L-38,8 L-24,-14 L-44,-30 L-24,-40 L-34,-66 L-14,-60 Z"/>
      <path d="M0,-70 Q16,-30 0,10 Q-12,-30 0,-70 Z" fill="${accent}" opacity="0.8"/><path d="M0,22 L0,70" stroke="${c}" stroke-width="10" stroke-linecap="round"/></g>`;
  }
  function amphora(x, y, s = 1, c = "#A8643A") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><path fill="${c}" d="M-8,-90 L8,-90 L8,-74 Q34,-60 30,-20 Q26,20 0,40 Q-26,20 -30,-20 Q-34,-60 -8,-74 Z"/>
      <path d="M-8,-80 Q-28,-80 -24,-60 M8,-80 Q28,-80 24,-60" stroke="${c}" stroke-width="5" fill="none"/></g>`;
  }
  /* dark fade at the bottom (keeps the Instagram UI zone calm) and at the top behind the chrome */
  function vignette(id, y0 = 1480, a = 0.85, top = true) {
    let s = `<defs>${lin(id + "b", [[0, "#0D1316", 0], [1, "#0D1316", a]])}${lin(id + "t", [[0, "#0D1316", 0.7], [1, "#0D1316", 0]])}</defs>`;
    s += `<rect x="-40" y="${y0}" width="${W + 80}" height="${H - y0 + 40}" fill="url(#${id}b)"/>`;
    if (top) s += `<rect x="-40" y="-40" width="${W + 80}" height="360" fill="url(#${id}t)"/>`;
    return s;
  }
  function pin(x, y, s = 1, c = "#F4A62A") {
    return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0,0 Q-34,-44 -34,-70 A34,34 0 1 1 34,-70 Q34,-44 0,0 Z" fill="${c}"/><circle cx="0" cy="-70" r="13" fill="#0D1316"/></g>`;
  }

  window.ART = { W, H, rng, lin, rad, sky, glow, sun, stars, grid, cloud, gull, gulls, sea, waves, island, dunes,
    wall, tower, cannon, house, minaret, medina, tent, flag, parasol, boat, caravel, phoenician, brig,
    palm, camel, murex, amphora, pin, vignette };
})();
