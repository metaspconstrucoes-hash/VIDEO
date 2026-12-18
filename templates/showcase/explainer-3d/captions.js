/* Captions — 12 animated caption styles for HyperFrames/GSAP (deterministic, fromTo-only, transforms/opacity only).
   words: [{t:"Texto", s:startSec, e:endSec, emph:true?}]   (timestamps from the audio: tools/ or whisper; NEVER guessed)
   Captions.build(tl, "#capLayer", words, {style:"pop", W:1080, H:1920, y:1300, size:96, font:"'Inter'", accent:"#FFE600", ink:"#fff", weight:900, upper:true, maxWords:3, maxChars:22, gap:.55});
   Styles: hormozi · pop · karaoke · boxed · typewriter · stack · mask · blur · underline · punch · lower · outline
   Rules: group lines on pauses (gap) or maxWords; a line appears at its first word's start (−60 ms lead) and leaves at last word's end + .12;
   emphasised words get accent colour + a 6–10 % scale punch; never more than 2 lines on screen; keep inside safe zone (set y accordingly). */
(function (root) {
  "use strict";
  const E = (root.Kit && root.Kit.eases) || { out: "power3.out", in: "power2.in", inOut: "power3.inOut", pop: "back.out(1.6)" };
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
  // font presets: family stack, weight, case, tracking, size multiplier (width-aware), line-height
  const FONTS = {
    impact: ["'Anton',sans-serif", 400, true, "0", 1.18, 1.0], grotesk: ["'Inter',sans-serif", 900, true, "-.02em", 1, 1.05], wide: ["'Syne',sans-serif", 800, true, "-.02em", .78, 1.0],
    editorial: ["'Instrument Serif',serif", 400, false, "-.01em", 1.28, 1.0], serif: ["'Fraunces',serif", 700, false, "-.02em", 1.0, 1.05], mono: ["'JetBrains Mono',monospace", 800, false, "-.02em", .8, 1.1],
    hand: ["'Caveat',cursive", 700, false, "0", 1.45, 1.0], marker: ["'Permanent Marker',cursive", 400, true, ".01em", .95, 1.05], round: ["'Poppins',sans-serif", 800, false, "-.02em", .95, 1.05],
    display: ["'Bebas Neue',sans-serif", 400, true, ".01em", 1.3, .95], bricolage: ["'Bricolage Grotesque',sans-serif", 800, false, "-.03em", 1.0, 1.0], unbounded: ["'Unbounded',sans-serif", 800, true, "-.02em", .72, 1.05],
    clean: ["'DM Sans',sans-serif", 800, false, "-.02em", 1.0, 1.05], mont: ["'Montserrat',sans-serif", 900, true, "-.02em", .9, 1.05], didone: ["'Cormorant Garamond',serif", 700, false, "-.01em", 1.25, 1.0]
  };
  // position presets -> {y (fraction of H), align, x (px margin), rot, anchor}
  const POS = {
    lower: { y: .68, a: "center" }, center: { y: .47, a: "center" }, top: { y: .16, a: "center" }, upper: { y: .30, a: "center" }, "lower-left": { y: .70, a: "left", x: 70 }, "lower-right": { y: .70, a: "right", x: 70 },
    left: { y: .47, a: "left", x: 70 }, right: { y: .47, a: "right", x: 70 }, tilt: { y: .50, a: "center", rot: -6 }, "tilt-up": { y: .55, a: "center", rot: 5 }
  };
  function group(words, o) {
    const L = []; let cur = [];
    words.forEach((w, i) => {
      const prev = cur[cur.length - 1];
      const chars = cur.reduce((a, x) => a + x.t.length + 1, 0) + w.t.length;
      if (cur.length && (cur.length >= o.maxWords || chars > o.maxChars || w.s - prev.e > o.gap)) { L.push(cur); cur = []; }
      cur.push(w);
    });
    if (cur.length) L.push(cur);
    return L;
  }
  function build(tl, rootSel, words, opt) {
    const o = Object.assign({ fontPreset: null, pos: null, fit: true, boxW: 0.88, minScale: 0.5, maxScale: 1.3, style: "pop", W: 1080, H: 1920, y: 1300, size: 96, font: "'Inter',sans-serif", accent: "#FFE600", ink: "#ffffff", weight: 900, upper: true, maxWords: 3, maxChars: 22, gap: 0.55, shadow: true }, opt || {});
    const fp = o.fontPreset && FONTS[o.fontPreset]; if (fp) { o.font = fp[0]; o.weight = fp[1]; o.upper = fp[2]; o.tracking = fp[3]; o.size = Math.round(o.size * fp[4]); o.lh = fp[5]; }
    const host = document.querySelector(rootSel); const lines = group(words, o); const uid = "cp" + (root.__capN = (root.__capN || 0) + 1);
    const base = "position:absolute;left:0;width:" + o.W + "px;text-align:center;font-family:" + o.font + ";font-weight:" + o.weight + ";font-size:" + o.size + "px;line-height:" + (o.lh || 1.05) + ";color:" + o.ink + ";letter-spacing:" + (o.tracking || "-.02em") + ";" + (o.upper ? "text-transform:uppercase;" : "") + (o.shadow ? "text-shadow:0 6px 28px rgba(0,0,0,.55);" : "");
    lines.forEach((ln, li) => {
      const nxt = lines[li + 1], t0 = ln[0].s - 0.06, t1 = Math.min(ln[ln.length - 1].e + 0.12, nxt ? nxt[0].s - 0.06 - 0.01 : 1e9), id = uid + "_" + li; const st = o.style;
      const el = document.createElement("div"); el.id = id; el.style.cssText = base + "top:" + o.y + "px;opacity:0;will-change:transform,opacity;";
      if (st === "lower") { el.style.cssText = "position:absolute;left:" + (o.W * .08) + "px;width:" + (o.W * .84) + "px;top:" + o.y + "px;text-align:center;font-family:" + o.font + ";font-weight:600;font-size:" + (o.size * .45) + "px;line-height:1.3;color:#fff;background:rgba(0,0,0,.68);padding:18px 30px;border-radius:14px;opacity:0;"; }
      if (st === "outline") el.style.cssText += "color:transparent;-webkit-text-stroke:3px " + o.ink + ";text-shadow:none;";
      if (st === "stack") { el.style.cssText = base + "top:" + (o.y - o.size * 1.2) + "px;opacity:0;"; }
      const spans = ln.map((w, wi) => {
        const sz = st === "stack" ? " style='display:block;font-size:" + Math.round(o.size * (w.emph ? 1.5 : wi % 2 ? .8 : 1.05)) + "px'" : "";
        return "<span class='cw' data-i='" + wi + "'" + sz + " style='display:inline-block;margin:0 .05em;" + (st === "stack" ? "display:block;" : "") + "'>" + esc(w.t) + "</span>";
      }).join(st === "stack" ? "" : " ");
      el.innerHTML = spans; host.appendChild(el);
      // position preset (per line; 'alt' alternates top/bottom, 'zig' alternates left/right)
      let pz = o.pos; if (pz === "alt") pz = li % 2 ? "upper" : "lower"; if (pz === "zig") pz = li % 2 ? "lower-right" : "lower-left"; if (pz === "cycle") pz = ["lower", "center", "upper", "tilt"][li % 4];
      if (pz && POS[pz]) { const q = POS[pz]; el.style.top = Math.round(o.H * q.y) + "px"; el.style.textAlign = q.a; if (q.x != null) { el.style.left = q.x + "px"; el.style.width = (o.W - 140) + "px"; } if (q.rot) el.style.rotate = q.rot + "deg"; }
      if (o.fit && st !== "stack") { const bw = o.W * o.boxW, txtLen = ln.reduce((a, x) => a + x.t.length + 1, 0), mult = Math.min(o.maxScale, Math.max(o.minScale, root.Fit ? root.Fit.scale(txtLen, { short: 6, long: 26, big: o.maxScale, small: o.minScale }) : 1));
        el.style.whiteSpace = "nowrap"; const frac = txtLen <= 10 ? 0.84 : txtLen <= 18 ? 0.74 : txtLen <= 26 ? 0.66 : 0.58; const doFit = () => { el.style.fontSize = o.size + "px"; const w0 = el.scrollWidth || 1; let fs = o.size * (bw * frac) / w0; fs = Math.max(o.size * o.minScale, Math.min(o.size * (txtLen <= 6 ? 4 : txtLen <= 10 ? 3 : o.maxScale + 0.9), fs)); el.style.fontSize = Math.round(fs) + "px"; const w = el.scrollWidth; if (w > bw) el.style.fontSize = Math.floor(fs * bw / w) + "px"; }; doFit(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(doFit); }
      const ws = Array.from(el.querySelectorAll(".cw"));
      const inT = Math.max(0, t0), outT = t1;
      // ---- line in/out by style
      const lineIn = { opacity: 1, duration: 0.01 }, lineFrom = { opacity: 0 };
      if (st === "mask") { ws.forEach((w) => { w.style.display = "inline-block"; }); el.style.overflow = "hidden"; el.style.padding = ".08em 0"; }
      tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.01, immediateRender: false }, inT);
      const od = Math.max(0.03, Math.min(0.14, (nxt ? nxt[0].s - 0.06 : outT + 1) - outT)); tl.fromTo(el, { opacity: 1 }, { opacity: 0, duration: od, ease: E.in, immediateRender: false }, outT - (nxt ? od : 0));
      ws.forEach((w, wi) => {
        const wd = ln[wi], ts = Math.max(inT, wd.s), te = wd.e, emph = !!wd.emph, pf = emph ? 1.1 : 1.06;
        const hit = (col) => { if (col) tl.fromTo(w, { color: o.ink }, { color: col, duration: 0.08, ease: "none", immediateRender: false }, ts); };
        switch (st) {
          case "hormozi":
            tl.fromTo(w, { opacity: 0, scale: 0.7, y: 16 }, { opacity: 1, scale: 1, y: 0, duration: 0.18, ease: E.pop, immediateRender: true }, ts - 0.02);
            tl.fromTo(w, { color: o.accent }, { color: emph ? o.accent : o.ink, duration: 0.05, ease: "none", immediateRender: false }, te);
            w.style.color = o.accent; break;
          case "pop":
            tl.fromTo(w, { opacity: 0, scale: 0.4, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.28, ease: E.pop }, ts - 0.04);
            if (emph) { w.style.color = o.accent; tl.fromTo(w, { scale: 1 }, { scale: pf, duration: 0.12, ease: E.out, yoyo: true, repeat: 1, immediateRender: false }, ts + 0.1); } break;
          case "karaoke":
            w.style.color = "rgba(255,255,255,.35)"; tl.fromTo(w, { color: "rgba(255,255,255,.35)" }, { color: emph ? o.accent : o.ink, duration: Math.max(0.08, te - ts), ease: "none", immediateRender: false }, ts); break;
          case "boxed": {
            w.style.position = "relative"; w.style.padding = "0 .22em"; w.style.borderRadius = ".22em"; w.style.color = o.ink;
            const bg = document.createElement("i"); bg.style.cssText = "position:absolute;inset:-.02em 0;background:" + o.accent + ";border-radius:.2em;z-index:-1;transform-origin:left;transform:scaleX(0);"; w.appendChild(bg); w.style.zIndex = 0; el.style.isolation = "isolate";
            tl.fromTo(w, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.22, ease: E.out }, ts - 0.04);
            tl.fromTo(bg, { scaleX: 0 }, { scaleX: 1, duration: 0.14, ease: E.out }, ts); tl.fromTo(bg, { opacity: 1 }, { opacity: 0, duration: 0.1, ease: "none", immediateRender: false }, te);
            tl.fromTo(w, { color: o.ink }, { color: "#111", duration: 0.05, ease: "none", immediateRender: false }, ts); tl.fromTo(w, { color: "#111" }, { color: o.ink, duration: 0.05, ease: "none", immediateRender: false }, te); break; }
          case "typewriter": {
            const txt = w.textContent; w.innerHTML = txt.split("").map((c) => "<span style='opacity:0'>" + esc(c) + "</span>").join("");
            const cs = w.querySelectorAll("span"); const d = Math.max(0.12, te - ts) / cs.length;
            cs.forEach((c, ci) => tl.fromTo(c, { opacity: 0 }, { opacity: 1, duration: 0.01, immediateRender: false }, ts + ci * d)); if (emph) w.style.color = o.accent; break; }
          case "stack":
            tl.fromTo(w, { opacity: 0, y: 70, scale: 1.25, filter: "blur(12px)" }, { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.34, ease: E.out }, ts - 0.04); if (emph) w.style.color = o.accent; break;
          case "mask":
            w.style.overflow = "hidden"; tl.fromTo(w, { yPercent: 110, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.4, ease: E.out }, ts - 0.04); if (emph) w.style.color = o.accent; break;
          case "blur":
            tl.fromTo(w, { opacity: 0, filter: "blur(16px)", y: 14, scale: 1.08 }, { opacity: 1, filter: "blur(0px)", y: 0, scale: 1, duration: 0.5, ease: E.out }, ts - 0.05); if (emph) w.style.color = o.accent; break;
          case "underline": {
            const u = document.createElement("i"); u.style.cssText = "position:absolute;left:.1em;right:.1em;bottom:-.06em;height:.1em;background:" + o.accent + ";border-radius:9px;transform-origin:left;transform:scaleX(0);"; w.style.position = "relative"; w.appendChild(u);
            tl.fromTo(w, { opacity: 0.0, y: 18 }, { opacity: 1, y: 0, duration: 0.22, ease: E.out }, ts - 0.04); tl.fromTo(u, { scaleX: 0 }, { scaleX: 1, duration: Math.max(0.16, te - ts), ease: E.out }, ts); break; }
          case "punch":
            tl.fromTo(w, { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.16, ease: E.out }, ts - 0.03); if (emph) { w.style.color = o.accent; tl.fromTo(el, { scale: 1 }, { scale: 1.1, duration: 0.09, ease: E.out, yoyo: true, repeat: 1, immediateRender: false, transformOrigin: "50% 50%" }, ts); } break;
          case "lower": tl.fromTo(w, { opacity: 0 }, { opacity: 1, duration: 0.01, immediateRender: false }, ts); if (emph) w.style.color = o.accent; break;
          case "outline":
            tl.fromTo(w, { color: "rgba(255,255,255,0)" }, { color: emph ? o.accent : o.ink, duration: Math.max(0.1, te - ts), ease: "none", immediateRender: false }, ts);
            tl.fromTo(w, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.2, ease: E.out }, ts - 0.05); break;
        }
      });
      // line-level entrance motion (small, one direction)
      if (st !== "lower" && st !== "typewriter") tl.fromTo(el, { y: 0 }, { y: 0, duration: 0.01, immediateRender: false }, inT);
    });
    return lines.length;
  }
  root.Captions = { build, group, fonts: Object.keys(FONTS), positions: Object.keys(POS), styles: ["hormozi", "pop", "karaoke", "boxed", "typewriter", "stack", "mask", "blur", "underline", "punch", "lower", "outline"] };
})(typeof window !== "undefined" ? window : this);
