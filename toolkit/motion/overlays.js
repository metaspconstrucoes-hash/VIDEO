/* Overlays — "demonstrative" graphics that point at things: hand-drawn circle, underline, curved arrow, marker highlight, callout bubble,
   tracked-pin, camera punch/push. Deterministic GSAP (fromTo only; stroke-dashoffset + transforms + opacity).
   Coordinates are canvas px (1080×1920 default). `host` = selector of a position:absolute container covering the canvas.
   Ov.circle(tl, host, {x,y,w,h,at,d:.6,color:"#FFE600",stroke:10,out:null})        // x,y = centre
   Ov.underline(tl, host, {x,y,w,at,d,color,stroke,wave:false})                      // x = left, y = baseline
   Ov.arrow(tl, host, {from:[x,y], to:[x,y], bend:.25, at, d, color, stroke})
   Ov.highlight(tl, host, {x,y,w,h,at,d,color:"rgba(255,230,0,.55)"})                // marker swipe, behind text if host is below
   Ov.callout(tl, host, {x,y,text,at,side:"right",color,ink})                         // pill with pop-in
   Ov.pin(tl, "#el", track, {at, ox:0, oy:0, follow:["x","y"]})                       // track = [{t,x,y,s?,r?}] from tools/track_pin.py (t relative to clip start)
   Ov.punch(tl, "#scene", at, {s:1.08, d:.5, ox:50, oy:45})                          // quick punch-in that settles back (emphasis)
   Ov.push(tl, "#scene", at, d, {from:1, to:1.18, ox, oy, x, y})                     // slow push / pull (zoom in = focus, zoom out = reveal context) */
(function (root) {
  "use strict";
  const K = root.Kit || {}; const E = K.eases || { out: "power3.out", inOut: "power3.inOut", in: "power2.in", pop: "back.out(1.6)" };
  let n = 0; const id = (p) => p + "_" + (++n);
  const NS = "http://www.w3.org/2000/svg";
  function svg(host, extra) {
    const h = document.querySelector(host); const s = document.createElementNS(NS, "svg");
    s.setAttribute("width", 1080); s.setAttribute("height", 1920); s.setAttribute("viewBox", "0 0 1080 1920"); s.style.cssText = "position:absolute;left:0;top:0;overflow:visible;pointer-events:none;" + (extra || ""); h.appendChild(s); return s;
  }
  function path(s, d, o) {
    const p = document.createElementNS(NS, "path"); p.setAttribute("d", d); p.setAttribute("fill", "none"); p.setAttribute("stroke", o.color || "#FFE600"); p.setAttribute("stroke-width", o.stroke || 10);
    p.setAttribute("stroke-linecap", "round"); p.setAttribute("stroke-linejoin", "round"); p.setAttribute("pathLength", 1); p.style.strokeDasharray = 1; p.style.strokeDashoffset = 1; s.appendChild(p); return p;
  }
  function draw(tl, p, at, d, out) {
    tl.fromTo(p, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d, ease: E.inOut }, at);
    if (out != null) tl.fromTo(p, { opacity: 1 }, { opacity: 0, duration: 0.2, ease: E.in, immediateRender: false }, out);
  }
  function circle(tl, host, o) {
    const s = svg(host), cx = o.x, cy = o.y, rx = o.w / 2, ry = o.h / 2;
    // slightly open, overshooting ellipse (hand-drawn feel): start at -100°, go 400°
    const pts = []; for (let i = 0; i <= 48; i++) { const a = (-100 + (i / 48) * 395) * Math.PI / 180, k = 1 + 0.045 * Math.sin(i / 48 * 5.2) + (i / 48) * 0.05; pts.push([cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]); }
    const d = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" ");
    draw(tl, path(s, d, o), o.at || 0, o.d || 0.6, o.out);
  }
  function underline(tl, host, o) {
    const s = svg(host); let d = "M" + o.x + " " + o.y;
    if (o.wave) { const n_ = Math.max(2, Math.round(o.w / 60)); for (let i = 0; i < n_; i++) d += " q" + (o.w / n_ / 2) + " " + (i % 2 ? 14 : -14) + " " + (o.w / n_) + " 0"; } else d += " q" + (o.w * 0.5) + " " + (-8) + " " + o.w + " " + (-4);
    draw(tl, path(s, d, o), o.at || 0, o.d || 0.45, o.out);
  }
  function arrow(tl, host, o) {
    const s = svg(host), [x1, y1] = o.from, [x2, y2] = o.to, dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), b = (o.bend == null ? 0.25 : o.bend) * L;
    const mx = (x1 + x2) / 2 - dy / L * b, my = (y1 + y2) / 2 + dx / L * b; const d = "M" + x1 + " " + y1 + " Q" + mx + " " + my + " " + x2 + " " + y2;
    const p = path(s, d, o); draw(tl, p, o.at || 0, o.d || 0.55, o.out);
    const a = Math.atan2(y2 - my, x2 - mx), hl = 38; const h = path(s, "M" + (x2 - Math.cos(a - 0.5) * hl) + " " + (y2 - Math.sin(a - 0.5) * hl) + " L" + x2 + " " + y2 + " L" + (x2 - Math.cos(a + 0.5) * hl) + " " + (y2 - Math.sin(a + 0.5) * hl), o);
    draw(tl, h, (o.at || 0) + (o.d || 0.55) * 0.85, 0.16, o.out);
  }
  function highlight(tl, host, o) {
    const e = document.createElement("div"); e.style.cssText = "position:absolute;left:" + o.x + "px;top:" + o.y + "px;width:" + o.w + "px;height:" + o.h + "px;background:" + (o.color || "rgba(255,230,0,.55)") + ";border-radius:10px;transform-origin:left;transform:scaleX(0) skewX(-6deg);mix-blend-mode:" + (o.blend || "normal") + ";";
    document.querySelector(host).appendChild(e); tl.fromTo(e, { scaleX: 0 }, { scaleX: 1, duration: o.d || 0.4, ease: E.out }, o.at || 0);
    if (o.out != null) tl.fromTo(e, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, o.out);
  }
  function callout(tl, host, o) {
    const e = document.createElement("div"); const right = (o.side || "right") === "right";
    e.style.cssText = "position:absolute;left:" + o.x + "px;top:" + o.y + "px;transform:translate(" + (right ? "0" : "-100%") + ",-50%);padding:18px 30px;border-radius:999px;background:" + (o.color || "#FFE600") + ";color:" + (o.ink || "#111") + ";font:800 38px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 12px 40px rgba(0,0,0,.4);opacity:0;";
    e.textContent = o.text; document.querySelector(host).appendChild(e);
    tl.fromTo(e, { opacity: 0, scale: 0.5, x: right ? -30 : 30 }, { opacity: 1, scale: 1, x: 0, duration: 0.4, ease: E.pop, transformOrigin: right ? "0 50%" : "100% 50%" }, o.at || 0);
    if (o.out != null) tl.fromTo(e, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, o.out);
  }
  function pin(tl, sel, track, o) {
    o = o || {}; const at = o.at || 0;
    for (let i = 0; i < track.length; i++) {
      const k = track[i], nx = track[i + 1], d = nx ? nx.t - k.t : 0.0334;
      const to = { x: k.x + (o.ox || 0), y: k.y + (o.oy || 0), duration: Math.max(0.0166, d), ease: "none", immediateRender: false };
      if (k.s != null) to.scale = k.s; if (k.r != null) to.rotation = k.r;
      if (i === 0) tl.fromTo(sel, { x: to.x, y: to.y }, to, at + k.t); else tl.to(sel, to, at + k.t);
    }
  }
  function punch(tl, sel, at, o) {
    o = o || {}; const s = o.s || 1.08, d = o.d || 0.5;
    tl.fromTo(sel, { scale: 1, transformOrigin: (o.ox || 50) + "% " + (o.oy || 45) + "%" }, { keyframes: [{ scale: s, duration: d * 0.25, ease: E.out }, { scale: 1, duration: d * 0.75, ease: E.inOut }], immediateRender: false }, at);
  }
  function push(tl, sel, at, d, o) {
    o = o || {}; tl.fromTo(sel, { scale: o.from || 1, x: o.x0 || 0, y: o.y0 || 0, transformOrigin: (o.ox || 50) + "% " + (o.oy || 50) + "%" }, { scale: o.to || 1.18, x: o.x || 0, y: o.y || 0, duration: d, ease: o.ease || E.inOut, immediateRender: false }, at);
  }
  root.Ov = { circle, underline, arrow, highlight, callout, pin, punch, push };
})(typeof window !== "undefined" ? window : this);
