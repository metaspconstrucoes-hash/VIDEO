/* Motion Kit runtime — deterministic GSAP helpers for HyperFrames compositions.
   Requires gsap (core) only; no plugins. Every tween is fromTo; entrances start at opacity 0 (hidden until their time),
   exits/post-states use immediateRender:false. Laws: knowledge/05, knowledge/15 §B, .claude/rules/motion.md.
   Times are seconds on the ONE master timeline `tl`. Style: asymmetric fast-out / long-settle, short staggers, no dead stops. */
(function (root) {
  "use strict";

  // ---- cubic-bezier -> ease function (bisection; no CustomEase plugin) ----
  function bezier(x1, y1, x2, y2) {
    const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
    const cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
    const X = (t) => ((ax * t + bx) * t + cx) * t;
    const Y = (t) => ((ay * t + by) * t + cy) * t;
    return function (x) {
      if (x <= 0) return 0;
      if (x >= 1) return 1;
      let lo = 0, hi = 1, t = x;
      for (let i = 0; i < 28; i++) {
        t = (lo + hi) / 2;
        if (X(t) < x) lo = t; else hi = t;
      }
      return Y(t);
    };
  }

  // Named eases. Values: (out/inOut/soft) = our defaults (D); (snap/settle) = curves read from the tutorials' AE UI (U±), see knowledge/15.
  const eases = {
    out:    bezier(0.22, 1, 0.36, 1),        // fast out, long settle (default entrance)
    inOut:  bezier(0.76, 0, 0.24, 1),        // morphs, camera
    snap:   bezier(0.85, 0.01, 0.15, 0.99),  // UI snap (Flow/Motion-4 style)
    settle: bezier(0, 0.75, 0, 0.99),        // very fast attack, long tail
    soft:   bezier(0.33, 0, 0.2, 1),
    in:     bezier(0.64, 0, 0.78, 0),        // exits (use ~75 % of entry duration)
    pop: "back.out(1.5)",                    // bubbles / chips only
    press: "power2.out",
  };

  const FPS = 30;
  const f = (n) => n / FPS; // frames -> seconds

  // ---- primitives ----
  function up(tl, sel, at, o) {
    o = o || {};
    tl.fromTo(sel,
      { y: o.y == null ? 36 : o.y, x: o.x || 0, scale: o.scale == null ? 0.96 : o.scale, opacity: 0 },
      { y: 0, x: 0, scale: 1, opacity: 1, duration: o.d || 0.5, ease: o.ease || eases.out, stagger: o.stagger || 0 }, at);
  }
  function fade(tl, sel, at, d, from, to) {
    tl.fromTo(sel, { opacity: from == null ? 0 : from }, { opacity: to == null ? 1 : to, duration: d || 0.3, ease: "none", immediateRender: from == null || from === 0 }, at);
  }
  function out(tl, sel, at, o) {
    o = o || {};
    tl.fromTo(sel, { opacity: 1, y: 0 }, { opacity: 0, y: o.y == null ? -14 : o.y, duration: o.d || 0.25, ease: eases.in, immediateRender: false }, at);
  }
  // word-by-word reveal (spans must exist: .w inside sel). Ramp: first words lead, 40–60 ms apart.
  function words(tl, sel, at, o) {
    o = o || {};
    tl.fromTo(sel + " .w", { y: o.y == null ? 30 : o.y, opacity: 0 }, { y: 0, opacity: 1, duration: o.d || 0.5, ease: o.ease || eases.out, stagger: o.stagger == null ? 0.055 : o.stagger }, at);
  }
  // size + radius morph (never scale-stretch: corners would warp)
  function morph(tl, sel, at, from, to, d, ease) {
    tl.fromTo(sel, from, Object.assign({}, to, { duration: d || 0.55, ease: ease || eases.inOut, immediateRender: false }), at);
  }
  // button press (scale dip + release)
  function press(tl, sel, at, depth) {
    tl.fromTo(sel, { scale: 1 }, { keyframes: [{ scale: depth || 0.94, duration: 0.08 }, { scale: 1, duration: 0.22 }], ease: eases.press, immediateRender: false }, at);
  }
  // expanding ring (CSS rest opacity must be 0)
  function ring(tl, sel, at) {
    tl.fromTo(sel, { opacity: 0.9, scale: 0.4 }, { opacity: 0, scale: 3, duration: 0.55, ease: eases.out, immediateRender: false }, at);
  }
  // slow camera push on a layer (keeps something moving the whole scene)
  function push(tl, sel, at, d, o) {
    o = o || {};
    tl.fromTo(sel, { scale: o.from == null ? 1 : o.from, x: o.x0 || 0, y: o.y0 || 0 }, { scale: o.to == null ? 1.07 : o.to, x: o.x1 || 0, y: o.y1 || 0, duration: d, ease: "sine.inOut", immediateRender: false }, at);
  }
  // velocity blur: peaks mid-move, clear at both ends (deterministic stand-in for AE motion blur)
  function moveBlur(tl, sel, at, d, peak) {
    tl.fromTo(sel, { filter: "blur(0px)" }, { keyframes: [{ filter: "blur(" + (peak || 10) + "px)", duration: d * 0.4 }, { filter: "blur(0px)", duration: d * 0.6 }], ease: "power2.out", immediateRender: false }, at);
  }
  // count-up number (writes text on every update; seek-safe)
  function count(tl, sel, at, d, o) {
    o = o || {};
    const dec = o.dec || 0, pre = o.prefix || "", suf = o.suffix || "";
    const obj = { v: o.from || 0 };
    const fmt = (v) => {
      let s = v.toFixed(dec);
      if (o.sep !== "") { const p = s.split("."); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, o.sep == null ? " " : o.sep); s = p.join(dec ? "," : "."); }
      return pre + s + suf;
    };
    const el = document.querySelector(sel);
    if (el) el.textContent = fmt(obj.v);
    tl.fromTo(obj, { v: o.from || 0 }, { v: o.to, duration: d, ease: eases.out, immediateRender: false, onUpdate: function () { const e = document.querySelector(sel); if (e) e.textContent = fmt(obj.v); } }, at);
  }
  // light sweep across a card (the .sweep child has a diagonal gradient, rest opacity 0)
  function sweep(tl, sel, at, w) {
    tl.fromTo(sel, { x: -(w || 900), opacity: 1 }, { x: (w || 900), duration: 0.9, ease: eases.inOut, immediateRender: false }, at);
    tl.fromTo(sel, { opacity: 0 }, { opacity: 0, duration: 0.01, immediateRender: false }, at + 0.95);
  }
  // scene transition: blur-dissolve. outgoing blurs/scales up while incoming sharpens; overlap = ov seconds
  function sceneIn(tl, sel, at, ov) {
    tl.fromTo(sel, { opacity: 0, filter: "blur(14px)", scale: 0.985 }, { opacity: 1, filter: "blur(0px)", scale: 1, duration: ov, ease: eases.out }, at);
  }
  function sceneOut(tl, sel, at, ov) {
    tl.fromTo(sel, { opacity: 1, filter: "blur(0px)", scale: 1 }, { opacity: 0, filter: "blur(14px)", scale: 1.03, duration: ov, ease: eases.in, immediateRender: false }, at);
  }
  // 3-null camera rig: pan > tilt > dolly with overlapping moves (never a dead stop). moves: [{t,d,pan,tilt,dolly}]
  function rig(tl, ids, moves) {
    moves.forEach(function (m) {
      if (m.pan != null) tl.fromTo(ids.pan, { x: m.panFrom || 0 }, { x: m.pan, duration: m.d, ease: eases.inOut, immediateRender: false }, m.t);
      if (m.tilt != null) tl.fromTo(ids.tilt, { y: m.tiltFrom || 0 }, { y: m.tilt, duration: m.d * 1.1, ease: eases.inOut, immediateRender: false }, m.t + 0.05);
      if (m.dolly != null) tl.fromTo(ids.dolly, { scale: m.dollyFrom || 1 }, { scale: m.dolly, duration: m.d * 1.2, ease: eases.out, immediateRender: false }, m.t + 0.1);
    });
  }
  // caption word wave: line = {id, start, end, n} words #<id>_<j> with times ts[j]
  function captionLine(tl, id, start, end, ts, o) {
    o = o || {};
    const hl = o.hl || "#7fd0ff", base = o.ink || "#f2f6fb";
    tl.fromTo("#" + id, { y: 22, opacity: 0 }, { y: 0, opacity: 1, duration: 0.22, ease: eases.out }, start - 0.03);
    ts.forEach(function (s, j) {
      const nxt = j + 1 < ts.length ? Math.max(ts[j + 1], s + 0.14) : Math.max(end, s + 0.14);
      tl.fromTo("#" + id + "_" + j, { opacity: 0.38, color: base }, { opacity: 1, color: hl, duration: 0.09, ease: "power2.out" }, s);
      tl.fromTo("#" + id + "_" + j, { color: hl }, { color: base, duration: 0.16, ease: "power1.out", immediateRender: false }, nxt);
    });
    tl.fromTo("#" + id, { opacity: 1 }, { opacity: 0, duration: 0.12, ease: "none", immediateRender: false }, end + 0.02);
  }

  root.Kit = { bezier, eases, f, up, fade, out, words, morph, press, ring, push, moveBlur, count, sweep, sceneIn, sceneOut, rig, captionLine };
})(typeof window !== "undefined" ? window : this);
