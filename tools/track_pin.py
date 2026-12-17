#!/usr/bin/env python3
"""track_pin.py — 2D point/patch tracking for pinning graphics onto footage (what AE "Track Motion" does).
  python3 tools/track_pin.py video.mp4 --x 540 --y 900 [--t0 0] [--dur 3] [--patch 80] [--smooth 7] [--scale] [--out track.json] [--debug dbg.mp4]
Method: Shi-Tomasi corners in a square patch around (x,y) at t0, pyramidal Lucas-Kanade between frames, robust (median) translation of the points,
optional similarity scale from point-spread ratio, forward-backward error rejection, re-seeding when <8 points survive, Savitzky-Golay smoothing.
Output JSON: [{"t": seconds_from_t0, "x":px, "y":px, "s":scale?}] in VIDEO pixel coordinates (map to canvas if the video is scaled/cropped).
Use in a composition: Ov.pin(tl, "#el", TRACK, {at: clipStart}) (toolkit/motion/overlays.js)."""
import sys, json, argparse
import numpy as np, cv2
from scipy.signal import savgol_filter
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--x", type=float, required=True); ap.add_argument("--y", type=float, required=True)
ap.add_argument("--t0", type=float, default=0); ap.add_argument("--dur", type=float, default=None); ap.add_argument("--patch", type=int, default=80)
ap.add_argument("--smooth", type=int, default=7); ap.add_argument("--scale", action="store_true"); ap.add_argument("--out", default="track.json"); ap.add_argument("--debug", default=None)
a = ap.parse_args()
cap = cv2.VideoCapture(a.video); fps = cap.get(cv2.CAP_PROP_FPS) or 30; cap.set(cv2.CAP_PROP_POS_FRAMES, int(a.t0 * fps))
ok, fr = cap.read(); assert ok, "cannot read video"
g0 = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); H, W = g0.shape
def seed(g, cx, cy, half):
    m = np.zeros_like(g); x0, y0 = int(max(0, cx - half)), int(max(0, cy - half)); m[y0:int(min(H, cy + half)), x0:int(min(W, cx + half))] = 255
    return cv2.goodFeaturesToTrack(g, 60, 0.01, 5, mask=m)
pts = seed(g0, a.x, a.y, a.patch / 2); assert pts is not None and len(pts) >= 4, "no trackable texture in patch — pick a textured spot or raise --patch"
cx, cy, sc = a.x, a.y, 1.0; rel = pts.reshape(-1, 2) - np.array([cx, cy]); track = [dict(t=0.0, x=cx, y=cy, s=1.0)]
lk = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
n = 1; maxn = int((a.dur or 1e9) * fps); out = None; prev = g0
if a.debug: out = cv2.VideoWriter(a.debug, cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))
while n < maxn:
    ok, fr = cap.read()
    if not ok: break
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, **lk); p0, st2, _ = cv2.calcOpticalFlowPyrLK(g, prev, p1, None, **lk)
    good = (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm(p0 - pts, axis=2).ravel() < 1.0)
    if good.sum() >= 4:
        d = (p1[good] - pts[good]).reshape(-1, 2); mv = np.median(d, axis=0); cx += mv[0]; cy += mv[1]
        if a.scale and good.sum() >= 6:
            c = p1[good].reshape(-1, 2); c0 = pts[good].reshape(-1, 2); r1 = np.median(np.linalg.norm(c - c.mean(0), axis=1)); r0 = np.median(np.linalg.norm(c0 - c0.mean(0), axis=1)); sc *= (r1 / r0) if r0 > 1e-3 else 1
        pts = p1[good].reshape(-1, 1, 2)
        if len(pts) < 8:  # reseed around the new centre, keep relative offsets from fresh corners
            new = seed(g, cx, cy, a.patch / 2)
            if new is not None and len(new) >= 4: pts = new
    track.append(dict(t=n / fps, x=float(cx), y=float(cy), s=float(sc)))
    if out is not None:
        v = fr.copy(); cv2.circle(v, (int(cx), int(cy)), 14, (0, 255, 255), 3); out.write(v)
    prev = g; n += 1
if out is not None: out.release()
xs = np.array([k["x"] for k in track]); ys = np.array([k["y"] for k in track]); ss = np.array([k["s"] for k in track])
w = a.smooth if a.smooth % 2 else a.smooth + 1
if len(track) > w and w >= 5:
    xs, ys, ss = (savgol_filter(v, w, 2) for v in (xs, ys, ss))
res = [dict(t=round(k["t"], 4), x=round(float(x), 2), y=round(float(y), 2), s=round(float(s_), 4)) for k, x, y, s_ in zip(track, xs, ys, ss)]
if not a.scale:
    for r in res: r.pop("s")
json.dump(res, open(a.out, "w")); print("tracked %d frames (%.2fs) -> %s" % (len(res), res[-1]["t"], a.out))
