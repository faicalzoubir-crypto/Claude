// Shared map for the MA-INDAR scenes (2, 5, 6): one SVG in map units (window.GEO), a camera that
// is a pure function of the scene time, an optional 3D tilt of the map plane, and a projection
// that tells where a map point lands on screen (for labels and phones drawn in HTML on top).
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const W = 1080, H = 1920;
  const OY = 900; // tilt pivot (portrait)

  function el(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }

  // layers: which parts to draw. ids are prefixed so several scenes can each have a map.
  function create(host, prefix, layers) {
    const G = window.GEO;
    const L = Object.assign({ relief: true, regions: false, draa: false, midelt: false, sidi: false, provinces: false }, layers || {});
    // flatten the tilted plane inside its host: without this the 3D plane is depth-sorted against
    // everything drawn after it (labels, captions) and covers them
    host.style.overflow = "hidden";
    host.style.isolation = "isolate";
    host.style.transformStyle = "flat";
    const plane = document.createElement("div");
    plane.className = "map-plane";
    plane.style.cssText = `position:absolute;left:0;top:0;width:${W}px;height:${H}px;transform-origin:${W / 2}px ${OY}px;`;
    host.appendChild(plane);
    const svg = el("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, style: "display:block;overflow:visible" }, plane);
    const defs = el("defs", {}, svg);
    const cp = el("clipPath", { id: prefix + "-clip" }, defs);
    el("path", { d: G.nationFine }, cp);
    const cam = el("g", { id: prefix + "-cam" }, svg);
    const ns = { "vector-effect": "non-scaling-stroke" };
    el("path", Object.assign({ d: G.neighbours, fill: "#F2F0E9", stroke: "#DDD9CE", "stroke-width": 1.5 }, ns), cam);
    const land = el("path", Object.assign({ id: prefix + "-land", d: G.nationFine, fill: "#ECE8DD" }), cam);
    const rel = {};
    if (L.relief) {
      // the clipped group multiplies onto the land (blend on the group: a blend inside a clipped
      // group would only see the group's own transparent backdrop)
      const g = el("g", { "clip-path": `url(#${prefix}-clip)`, style: "mix-blend-mode:multiply" }, cam);
      for (const k of ["country", "region", "midelt", "commune"]) {
        if (L.relief !== true && !L.relief.includes(k)) continue;
        const r = G.relief[k];
        rel[k] = el("image", { href: r.href, x: r.x, y: r.y, width: r.w, height: r.h, preserveAspectRatio: "none", opacity: k === "country" ? 1 : 0 }, g);
      }
    }
    const out = { plane, svg, cam, land, rel, layers: {} };
    const add = (name, attrs) => (out.layers[name] = el("path", Object.assign({ id: `${prefix}-${name}` }, ns, attrs), cam));
    if (L.regions) add("regions", { d: G.regionLines, fill: "none", stroke: "#B9B4A7", "stroke-width": 1.4, opacity: 0 });
    if (L.provinces) add("provinces", { d: G.provinceLines, fill: "none", stroke: "#CFCABE", "stroke-width": 1, opacity: 0 });
    if (L.draa) {
      add("draa", { d: G.draa.d, fill: "rgba(217,119,87,0.10)", stroke: "#D97757", "stroke-width": 2.5, opacity: 0 });
      add("draaProv", { d: G.draaProvinceLines, fill: "none", stroke: "#C9A898", "stroke-width": 1.3, opacity: 0 });
    }
    if (L.midelt) add("midelt", { d: G.midelt.d, fill: "rgba(217,119,87,0.12)", stroke: "#D97757", "stroke-width": 2.5, opacity: 0 });
    if (L.sidi) add("sidi", { d: G.sidi.d, fill: "rgba(217,119,87,0.16)", stroke: "#D97757", "stroke-width": 3.5, opacity: 0, "stroke-linejoin": "round" });
    el("path", Object.assign({ id: prefix + "-coast", d: G.nationFine, fill: "none", stroke: "#141413", "stroke-width": 2, "stroke-linejoin": "round" }, ns), cam);

    // camera state: map point (x, y) at screen point (sx, sy), s px per map unit, tilt degrees
    let st = { x: 430, y: 426, s: 1, sx: W / 2, sy: H / 2, tilt: 0 };
    const PERSP = 1700;
    out.set = function (c) {
      st = Object.assign({}, st, c);
      const tx = st.sx - st.x * st.s, ty = st.sy - st.y * st.s;
      cam.setAttribute("transform", `translate(${tx.toFixed(3)} ${ty.toFixed(3)}) scale(${st.s.toFixed(5)})`);
      plane.style.transform = st.tilt ? `perspective(${PERSP}px) rotateX(${st.tilt.toFixed(3)}deg)` : "none";
      return st;
    };
    // screen position (and perspective scale) of a map point under the current camera
    out.project = function (mx, my) {
      const px = st.sx + (mx - st.x) * st.s, py = st.sy + (my - st.y) * st.s;
      if (!st.tilt) return { x: px, y: py, k: 1 };
      const ox = W / 2, oy = OY, a = (st.tilt * Math.PI) / 180;
      const yy = (py - oy) * Math.cos(a), zz = (py - oy) * Math.sin(a);
      const k = PERSP / (PERSP - zz);
      return { x: ox + (px - ox) * k, y: oy + yy * k, k };
    };
    out.state = () => st;
    // relief detail follows the zoom: each layer fades in as the previous one gets too coarse
    const ramp = (v, a, b) => Math.max(0, Math.min(1, (v - a) / (b - a)));
    out.relief = function (sc) {
      // the images are opaque, so a finer layer simply covers the coarser one where it has data
      const o = { country: 1, region: ramp(sc, 2.0, 3.2), midelt: ramp(sc, 7.0, 10.0), commune: ramp(sc, 20, 28) };
      for (const k in rel) rel[k].setAttribute("opacity", o[k].toFixed(3));
    };
    return out;
  }

  // Camera path through keyframes {t, s, x, y, sx, sy, tilt}. Between two keyframes the zoom is
  // log-linear on an ease, and the centre moves in step with 1/s, so the zoom feels like a dive
  // toward the next target rather than a pan plus a zoom.
  function path(keys, ease) {
    const E = ease || ((u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2));
    return function (t) {
      if (t <= keys[0].t) return Object.assign({}, keys[0]);
      for (let i = 0; i < keys.length - 1; i++) {
        const a = keys[i], b = keys[i + 1];
        if (t <= b.t) {
          const u = E((t - a.t) / (b.t - a.t));
          const s = Math.exp(Math.log(a.s) + (Math.log(b.s) - Math.log(a.s)) * u);
          const w = Math.abs(b.s - a.s) < 1e-9 ? u : (1 / s - 1 / a.s) / (1 / b.s - 1 / a.s);
          const lerp = (p, q, f) => p + (q - p) * f;
          return {
            s, x: lerp(a.x, b.x, w), y: lerp(a.y, b.y, w),
            sx: lerp(a.sx, b.sx, u), sy: lerp(a.sy, b.sy, u), tilt: lerp(a.tilt || 0, b.tilt || 0, u),
          };
        }
      }
      return Object.assign({}, keys[keys.length - 1]);
    };
  }

  // lon/lat -> map units (Web Mercator at GEO.Z, shifted by X0/Y0), as in tools/build_map.py
  function ll(lon, lat) {
    const G = window.GEO, s = Math.sin((lat * Math.PI) / 180);
    return [((lon + 180) / 360) * G.WORLD - G.X0, (0.5 - Math.log((1 + s) / (1 - s)) / (4 * Math.PI)) * G.WORLD - G.Y0];
  }

  // the commune view shared by scenes 5 (end of the dive) and 6 (the test)
  const SIDI_CAM = { s: 52, x: 632.23, y: 231.5, sx: 540, sy: 830, tilt: 28 };

  window.MIMap = { create, path, ll, SIDI_CAM };
})();
