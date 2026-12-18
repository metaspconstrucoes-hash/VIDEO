/* Fit — size text to its space (never one fixed size). Fit.text(sel|el, {w, h, min, max, lines}) sets font-size so the text fits in w×h (binary search on real layout).
   Short copy grows toward `max`, long copy shrinks toward `min`; if even `min` overflows, the text is allowed to wrap onto up to `lines` lines. Runs now and again when fonts are ready.
   Fit.scale(len, {short:8, long:40, big:1.25, small:.55}) -> multiplier from character count (use to pre-size a hero line vs a paragraph). */
(function (root) {
  "use strict";
  const $ = (h) => typeof h === "string" ? document.querySelector(h) : h;
  function once(el, o) {
    let lo = o.min || 12, hi = o.max || 400, best = lo; const wrap = o.lines && o.lines > 1;
    el.style.whiteSpace = wrap ? "normal" : "nowrap"; el.style.maxWidth = o.w + "px"; if (!wrap) el.style.width = "auto";
    for (let i = 0; i < 14; i++) { const m = (lo + hi) / 2; el.style.fontSize = m + "px"; const w = el.scrollWidth, h = el.scrollHeight; const ok = w <= o.w + 0.5 && (!o.h || h <= o.h + 0.5);
      if (ok) { best = m; lo = m; } else hi = m; }
    el.style.fontSize = best + "px"; return best;
  }
  function text(sel, o) { const el = $(sel); if (!el) return 0; const f = once(el, o); if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => once(el, o)); return f; }
  function scale(len, o) { o = Object.assign({ short: 8, long: 40, big: 1.25, small: 0.55 }, o || {}); if (len <= o.short) return o.big; if (len >= o.long) return o.small; const t = (len - o.short) / (o.long - o.short); return o.big + (o.small - o.big) * t; }
  root.Fit = { text, scale };
})(typeof window !== "undefined" ? window : this);
