/* Env + Fx — layered, textured backgrounds ("environments") and finishing effects for HyperFrames/GSAP. Deterministic (seeded), transform/opacity motion only.
   Why: flat gradients read as template/AI. A master builds a SPACE: base colour → large light shapes → mid texture → small particles → vignette → grain, each layer drifting at a different speed (parallax).
   Env.build("#bg", "paper", {seed:3, W:1080, H:1920, palette:{...}})  -> handle
   Env.drift(tl, handle, 0, 12, {amount:1})                              // slow parallax + light breathing over [0,12]s (one direction, long ease)
   Env.presets = [studio, paper, concrete, blueprint, aurora, bokeh, halftone, floor, topo, linen, rays, ember]
   Fx.grain(host,{opacity:.08,size:220,fps:12,dur:T,tl})  Fx.vignette(host,{strength:.55})  Fx.grade(host,"teal-orange"|"filmic"|"clean"|"noir"|"warm")
   Fx.leak(tl,host,at,{color,dur})  Fx.ca(tl,sel,at,{amount:4,dur:.25})  Fx.flash(tl,host,at,{color,dur})  Fx.letterbox(tl,host,at,{h:140}) */
(function (root) {
  "use strict";
  const E = (root.Kit && root.Kit.eases) || { out: "power3.out", inOut: "power3.inOut" };
  function rng(seed) { let a = seed >>> 0; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  let U = 0; const uid = () => "e" + (++U);
  function layer(host, css, cls) { const d = document.createElement("div"); d.style.cssText = "position:absolute;inset:" + (cls && /^d\d/.test(cls) ? "-12%" : "0") + ";" + (css || ""); if (cls) d.className = cls; host.appendChild(d); return d; }
  function noiseSvg(freq, oct, seed, extra) { // returns data-URI of a feTurbulence tile (grayscale alpha-able)
    const s = "<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n' x='0' y='0' width='100%' height='100%'><feTurbulence type='fractalNoise' baseFrequency='" + freq + "' numOctaves='" + oct + "' seed='" + seed + "' stitchTiles='stitch'/>" + (extra || "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.4 -.2'/>") + "</filter><rect width='400' height='400' filter='url(%23n)'/></svg>";
    return "url(\"data:image/svg+xml;utf8," + s.replace(/#/g, "%23").replace(/"/g, "'") + "\")";
  }
  function lit(freq, seed, light, surf, col) { // diffuse-lit relief texture (paper / concrete)
    const s = "<svg xmlns='http://www.w3.org/2000/svg' width='500' height='500'><filter id='l' x='0' y='0' width='100%' height='100%'><feTurbulence type='fractalNoise' baseFrequency='" + freq + "' numOctaves='5' seed='" + seed + "' result='t'/><feDiffuseLighting in='t' lighting-color='" + (col || "#fff") + "' surfaceScale='" + surf + "'><feDistantLight azimuth='" + light + "' elevation='62'/></feDiffuseLighting></filter><rect width='500' height='500' filter='url(%23l)'/></svg>";
    return "url(\"data:image/svg+xml;utf8," + s.replace(/#/g, "%23").replace(/"/g, "'") + "\")";
  }
  const P = {
    studio(h, o, r) { // dark stage: floor reflection, spotlight cone, dust motes
      const p = Object.assign({ base: "#07080d", mid: "#1a2036", glow: "rgba(120,150,255,.35)" }, o.palette);
      const L = []; L.push(layer(h, "background:radial-gradient(1400px 1100px at 50% 28%," + p.mid + "," + p.base + " 70%)"));
      L.push(layer(h, "background:conic-gradient(from 180deg at 50% -8%,transparent 160deg," + p.glow + " 180deg,transparent 200deg);filter:blur(30px);opacity:.8", "d1"));
      L.push(layer(h, "top:62%;background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.06) 55%,rgba(255,255,255,.015));mask-image:radial-gradient(900px 700px at 50% 0,#000,transparent 75%);-webkit-mask-image:radial-gradient(900px 700px at 50% 0,#000,transparent 75%)"));
      dust(h, r, L, 46, o); return L; },
    paper(h, o, r) {
      const p = Object.assign({ base: "#ece7dc", ink: "#1c1a17" }, o.palette);
      const L = []; L.push(layer(h, "background:" + p.base)); L.push(layer(h, "background-image:" + lit(0.035, o.seed || 3, 235, 1.6) + ";background-size:520px;mix-blend-mode:multiply;opacity:.55"));
      L.push(layer(h, "background-image:" + noiseSvg(0.9, 2, 7) + ";mix-blend-mode:multiply;opacity:.12;background-size:260px"));
      L.push(layer(h, "background:radial-gradient(1300px 1700px at 40% 35%,rgba(255,250,235,.55),rgba(255,250,235,0) 60%)", "d1")); return L; },
    concrete(h, o, r) {
      const p = Object.assign({ base: "#8d8b86", dark: "#2a2926" }, o.palette);
      const L = []; L.push(layer(h, "background:" + p.base)); L.push(layer(h, "background-image:" + lit(0.012, o.seed || 5, 210, 3.2) + ";background-size:700px;mix-blend-mode:multiply;opacity:.8"));
      L.push(layer(h, "background-image:" + lit(0.14, 9, 200, 1.1) + ";background-size:360px;mix-blend-mode:overlay;opacity:.6"));
      L.push(layer(h, "background:repeating-linear-gradient(90deg,transparent 0 358px,rgba(0,0,0,.22) 358px 360px);opacity:.5")); // form-work seams
      L.push(layer(h, "background:radial-gradient(1200px 1500px at 30% 20%,rgba(255,244,220,.35),transparent 60%)", "d1"));
      L.push(layer(h, "background:linear-gradient(180deg,rgba(0,0,0,.0),rgba(0,0,0,.35))")); return L; },
    blueprint(h, o, r) {
      const p = Object.assign({ base: "#0a2540", line: "120,200,255" }, o.palette);
      const L = []; L.push(layer(h, "background:radial-gradient(1200px 900px at 50% 45%,#0f3a66,#0a2540 55%,#06182d)"));
      L.push(layer(h, "background-image:linear-gradient(rgba(" + p.line + ",.07) 1px,transparent 1px),linear-gradient(90deg,rgba(" + p.line + ",.07) 1px,transparent 1px),linear-gradient(rgba(" + p.line + ",.17) 1px,transparent 1px),linear-gradient(90deg,rgba(" + p.line + ",.17) 1px,transparent 1px);background-size:54px 54px,54px 54px,270px 270px,270px 270px", "d1"));
      L.push(layer(h, "background-image:" + noiseSvg(0.8, 2, 4) + ";opacity:.1;mix-blend-mode:screen;background-size:300px")); return L; },
    aurora(h, o, r) {
      const p = Object.assign({ base: "#07061a", c: ["#4a37d8", "#c2349a", "#1a8fd8", "#13c4a3"] }, o.palette);
      const L = [layer(h, "background:" + p.base)];
      p.c.forEach((c, i) => L.push(layer(h, "left:" + (r() * 60 - 20) + "%;top:" + (r() * 70 - 10) + "%;width:" + (480 + r() * 380) + "px;height:" + (480 + r() * 380) + "px;inset:auto;border-radius:50%;background:" + c + ";filter:blur(110px);opacity:" + (0.45 + r() * 0.3), "d" + (1 + i % 3))));
      bokeh(h, r, L, 12, o); return L; },
    bokeh(h, o, r) {
      const p = Object.assign({ base: "#0a0a12", c: ["#ffb26b", "#ff6f91", "#7fd3ff"] }, o.palette);
      const L = [layer(h, "background:radial-gradient(1300px 1500px at 50% 60%,#1d1626,#0a0a12 70%)")]; bokeh(h, r, L, 26, { palette: p, big: true }); return L; },
    halftone(h, o, r) {
      const p = Object.assign({ base: "#ffe600", dot: "rgba(17,17,17,.2)" }, o.palette);
      const L = [layer(h, "background:" + p.base)];
      L.push(layer(h, "background-image:radial-gradient(" + p.dot + " 34%,transparent 36%);background-size:26px 26px;mask-image:radial-gradient(1200px 1200px at 85% 90%,#000,transparent 75%);-webkit-mask-image:radial-gradient(1200px 1200px at 85% 90%,#000,transparent 75%)", "d1"));
      L.push(layer(h, "background-image:" + noiseSvg(0.85, 2, 2) + ";opacity:.2;mix-blend-mode:multiply;background-size:300px")); return L; },
    floor(h, o, r) {
      const p = Object.assign({ base: "#05060c", line: "130,160,255" }, o.palette);
      const L = [layer(h, "background:linear-gradient(180deg,#05060c 0,#0b1022 52%,#05060c 100%)")];
      const hy = 1000, sv = document.createElementNS("http://www.w3.org/2000/svg", "svg"); sv.setAttribute("viewBox", "0 0 1080 1920"); sv.style.cssText = "position:absolute;inset:0;width:100%;height:100%"; let g = "";
      for (let i = -16; i <= 16; i++) g += "<line x1='540' y1='" + hy + "' x2='" + (540 + i * 260) + "' y2='1920' stroke='rgba(" + p.line + "," + (0.1 + 0.18 * (1 - Math.abs(i) / 17)) + ")' stroke-width='2'/>";
      for (let k = 1; k < 18; k++) { const y = hy + Math.pow(k / 17, 2.2) * 920; g += "<line x1='0' y1='" + y.toFixed(1) + "' x2='1080' y2='" + y.toFixed(1) + "' stroke='rgba(" + p.line + "," + (0.08 + 0.2 * k / 17) + ")' stroke-width='" + (1 + k / 8) + "'/>"; }
      sv.innerHTML = "<defs><linearGradient id='fm' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0'/><stop offset='.2' stop-color='#fff'/></linearGradient><mask id='fmk'><rect y='" + hy + "' width='1080' height='920' fill='url(#fm)'/></mask></defs><g mask='url(#fmk)'>" + g + "</g>"; const fw = layer(h, "", "d1"); fw.style.inset = "0"; fw.appendChild(sv); L.push(fw);
      L.push(layer(h, "top:49%;height:6%;background:radial-gradient(700px 120px at 50% 50%,rgba(" + p.line + ",.55),transparent 70%);filter:blur(18px)")); dust(h, r, L, 22, o); return L; },
    topo(h, o, r) {
      const p = Object.assign({ base: "#0d1b17", line: "120,230,190" }, o.palette); const L = [layer(h, "background:radial-gradient(1300px 1700px at 50% 40%,#13302a,#0d1b17 70%)")];
      const s = document.createElementNS("http://www.w3.org/2000/svg", "svg"); s.setAttribute("viewBox", "0 0 1080 1920"); s.style.cssText = "position:absolute;inset:0;width:100%;height:100%"; let d = "";
      for (let k = 0; k < 34; k++) { const R = 60 + k * 46, ph = r() * 6; let pth = ""; for (let i = 0; i <= 90; i++) { const a = i / 90 * Math.PI * 2, rr = R * (1 + 0.09 * Math.sin(a * 3 + ph + k * 0.2) + 0.05 * Math.sin(a * 5 - ph)); pth += (i ? "L" : "M") + (540 + Math.cos(a) * rr * 1.15).toFixed(1) + " " + (900 + Math.sin(a) * rr * 1.5).toFixed(1); } d += "<path d='" + pth + "Z' fill='none' stroke='rgba(" + p.line + "," + (k % 5 === 0 ? 0.42 : 0.16) + ")' stroke-width='" + (k % 5 === 0 ? 2.4 : 1.2) + "'/>"; }
      s.innerHTML = d; const w = layer(h, "", "d1"); w.appendChild(s); L.push(w); return L; },
    linen(h, o, r) {
      const p = Object.assign({ base: "#d9d2c3" }, o.palette); const L = [layer(h, "background:" + p.base)];
      L.push(layer(h, "background-image:" + noiseSvg("0.012 0.9", 2, 6, "<feColorMatrix values='0 0 0 0 .3  0 0 0 0 .26  0 0 0 0 .2  0 0 0 1.6 -.55'/>") + ";background-size:380px;mix-blend-mode:multiply;opacity:.55"));
      L.push(layer(h, "background-image:" + noiseSvg("0.9 0.012", 2, 8, "<feColorMatrix values='0 0 0 0 .3  0 0 0 0 .26  0 0 0 0 .2  0 0 0 1.6 -.6'/>") + ";background-size:380px;mix-blend-mode:multiply;opacity:.4"));
      L.push(layer(h, "background:radial-gradient(1300px 1700px at 45% 30%,rgba(255,250,240,.5),transparent 60%)", "d1")); return L; },
    rays(h, o, r) {
      const p = Object.assign({ base: "#0a0705", ray: "255,190,110" }, o.palette); const L = [layer(h, "background:radial-gradient(1300px 1300px at 50% 0,#2a160a," + p.base + " 70%)")];
      L.push(layer(h, "inset:-40%;background:repeating-conic-gradient(from 160deg at 50% 0,rgba(" + p.ray + ",.0) 0 4deg,rgba(" + p.ray + ",.14) 5deg,rgba(" + p.ray + ",0) 7deg);filter:blur(8px);-webkit-mask-image:linear-gradient(180deg,#000,transparent 70%);mask-image:linear-gradient(180deg,#000,transparent 70%)", "d1")); dust(h, r, L, 60, { palette: { dust: "255,220,170" } }); return L; },
    ember(h, o, r) {
      const p = Object.assign({ base: "#120a07", glow: "214,86,36" }, o.palette); const L = [layer(h, "background:radial-gradient(1300px 1300px at 50% 92%,rgba(" + p.glow + ",.5),rgba(90,30,12,.2) 55%," + p.base + " 80%)", "d1")];
      dust(h, r, L, 70, { palette: { dust: "255,170,100" }, rise: true }); L.push(layer(h, "background-image:" + noiseSvg(0.7, 2, 5) + ";opacity:.12;mix-blend-mode:overlay;background-size:300px")); return L; }
  };
  function dust(h, r, L, n, o) { const col = (o.palette && o.palette.dust) || "255,255,255"; for (let i = 0; i < n; i++) { const s = 2 + r() * 5, e = layer(h, "inset:auto;left:" + (r() * 100) + "%;top:" + (r() * 100) + "%;width:" + s + "px;height:" + s + "px;border-radius:50%;background:rgba(" + col + "," + (0.15 + r() * 0.45) + ");filter:blur(" + (r() > 0.7 ? 2 : 0.6) + "px)", "mote"); e.dataset.sp = (0.4 + r() * 1.2).toFixed(2); e.dataset.dx = ((r() - 0.5) * 120).toFixed(0); L.push(e); } }
  function bokeh(h, r, L, n, o) { const cs = (o.palette && o.palette.c) || ["#ffffff"]; for (let i = 0; i < n; i++) { const s = 60 + r() * (o.big ? 260 : 160), c = cs[Math.floor(r() * cs.length)]; const e = layer(h, "inset:auto;left:" + (r() * 110 - 5) + "%;top:" + (r() * 110 - 5) + "%;width:" + s + "px;height:" + s + "px;border-radius:50%;background:radial-gradient(circle," + c + "55," + c + "22 55%,transparent 70%);box-shadow:inset 0 0 0 2px " + c + "22;opacity:" + (0.25 + r() * 0.5) + ";filter:blur(" + (r() * 5) + "px)", "mote"); e.dataset.sp = (0.3 + r() * 0.9).toFixed(2); e.dataset.dx = ((r() - 0.5) * 220).toFixed(0); L.push(e); } }
  function build(hostSel, preset, o) {
    o = o || {}; const host = typeof hostSel === "string" ? document.querySelector(hostSel) : hostSel; const wrap = layer(host, "overflow:hidden;z-index:0"); wrap.className = "env env-" + preset; const r = rng(o.seed || 7);
    if (!P[preset]) throw new Error("unknown env " + preset + " (have " + Object.keys(P).join(",") + ")"); const L = P[preset](wrap, o, r); return { wrap, L, preset };
  }
  function drift(tl, hd, at, dur, o) {
    o = o || {}; const a = o.amount == null ? 1 : o.amount;
    hd.L.forEach((l, i) => {
      if (l.classList.contains("mote")) { const sp = +l.dataset.sp, dx = +l.dataset.dx * a; tl.fromTo(l, { x: 0, y: 0 }, { x: dx, y: (hd.preset === "ember" ? -1 : -0.6) * 220 * sp * a, duration: dur, ease: "none", immediateRender: false }, at);
        tl.fromTo(l, { opacity: 0.0 }, { keyframes: [{ opacity: +(l.style.opacity || 0.7), duration: Math.min(1, dur * 0.2) }], immediateRender: false, ease: E.out }, at); }
      else if (l.classList.contains("d1") || l.classList.contains("d2") || l.classList.contains("d3")) { const k = l.classList.contains("d1") ? 1 : l.classList.contains("d2") ? -1.3 : 0.8; tl.fromTo(l, { x: 0, y: 0, scale: 1 }, { x: 70 * k * a, y: 40 * k * a, scale: 1 + 0.06 * a, duration: dur, ease: "sine.inOut", immediateRender: false }, at); }
    });
  }
  const $ = (h) => typeof h === "string" ? document.querySelector(h) : h;
  const Fx = {
    grain(host, o) { o = o || {}; const h = $(host); const g = layer(h, "z-index:90;pointer-events:none;inset:-60px;background-image:" + noiseSvg(0.85, 2, 11, "<feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 -.35'/>") + ";background-size:" + (o.size || 220) + "px;mix-blend-mode:" + (o.blend || "overlay") + ";opacity:" + (o.opacity == null ? 0.09 : o.opacity)); const r = rng(5);
      if (o.tl) { const fps = o.fps || 12, n = Math.floor((o.dur || 10) * fps), kf = []; for (let i = 0; i < n; i++) kf.push({ x: Math.round(r() * 60), y: Math.round(r() * 60), duration: 1 / fps, ease: "none" }); o.tl.fromTo(g, { x: 0, y: 0 }, { keyframes: kf, immediateRender: false }, o.at || 0); } return g; },
    vignette(host, o) { o = o || {}; const s = o.strength == null ? 0.55 : o.strength; return layer($(host), "z-index:80;pointer-events:none;background:radial-gradient(ellipse at 50% 46%,rgba(0,0,0,0) 48%,rgba(0,0,0," + s + ") 100%)"); },
    grade(host, name) { const G = { "teal-orange": ["linear-gradient(180deg,rgba(0,120,140,.35),rgba(255,140,40,.28))", "soft-light"], filmic: ["linear-gradient(180deg,rgba(255,200,150,.18),rgba(20,40,90,.28))", "soft-light"], clean: ["linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,0))", "soft-light"], noir: ["linear-gradient(180deg,rgba(0,0,0,.2),rgba(0,0,0,.4))", "multiply"], warm: ["linear-gradient(180deg,rgba(255,170,70,.3),rgba(180,60,20,.25))", "soft-light"], cool: ["linear-gradient(180deg,rgba(90,150,255,.3),rgba(20,30,110,.28))", "soft-light"] }[name || "filmic"]; return layer($(host), "z-index:85;pointer-events:none;background:" + G[0] + ";mix-blend-mode:" + G[1]); },
    leak(tl, host, at, o) { o = o || {}; const e = layer($(host), "z-index:70;pointer-events:none;inset:-20%;background:radial-gradient(600px 900px at 0% 50%," + (o.color || "rgba(255,150,60,.65)") + ",transparent 70%);mix-blend-mode:screen;opacity:0"); const d = o.dur || 1.4;
      tl.fromTo(e, { x: -500, opacity: 0 }, { keyframes: [{ x: 0, opacity: 0.9, duration: d * 0.4, ease: E.out }, { x: 700, opacity: 0, duration: d * 0.6, ease: E.inOut }], immediateRender: false }, at); return e; },
    flash(tl, host, at, o) { o = o || {}; const e = layer($(host), "z-index:95;pointer-events:none;background:" + (o.color || "#fff") + ";opacity:0"); tl.fromTo(e, { opacity: 0 }, { keyframes: [{ opacity: o.peak || 0.7, duration: 0.04 }, { opacity: 0, duration: o.dur || 0.22, ease: E.out }], immediateRender: false }, at); return e; },
    ca(tl, sel, at, o) { o = o || {}; const a = o.amount || 4, d = o.dur || 0.25; tl.fromTo(sel, { textShadow: "0px 0 rgba(255,0,60,0),0px 0 rgba(0,200,255,0)" }, { keyframes: [{ textShadow: a + "px 0 rgba(255,0,60,.7)," + -a + "px 0 rgba(0,200,255,.7)", duration: d * 0.3 }, { textShadow: "0px 0 rgba(255,0,60,0),0px 0 rgba(0,200,255,0)", duration: d * 0.7, ease: E.out }], immediateRender: false }, at); },
    letterbox(tl, host, at, o) { o = o || {}; const h = o.h || 140, hd = $(host), t = layer(hd, "z-index:88;inset:auto;left:0;right:0;top:0;height:" + h + "px;background:#000"), b = layer(hd, "z-index:88;inset:auto;left:0;right:0;bottom:0;height:" + h + "px;background:#000");
      tl.fromTo(t, { yPercent: -100 }, { yPercent: 0, duration: 0.7, ease: E.inOut }, at); tl.fromTo(b, { yPercent: 100 }, { yPercent: 0, duration: 0.7, ease: E.inOut }, at); }
  };
  root.Env = { build, drift, presets: Object.keys(P) }; root.Fx = Fx;
})(typeof window !== "undefined" ? window : this);
