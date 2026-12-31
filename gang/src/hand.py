# -*- coding: utf-8 -*-
"""writing with a big flat brush, the way slogans get onto walls. a character is a few swipes, and every swipe has its own swing"""
import json, gzip, os, math, numpy as np
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
with gzip.open(os.path.join(DATA, 'strokes.json.gz'), 'rt', encoding='utf-8') as f:
    MED = json.load(f)['medians']
with open(os.path.join(DATA, 'kana.json'), encoding='utf-8') as f:
    MED.update(json.load(f)['medians'])
with open(os.path.join(DATA, 'letters.json'), encoding='utf-8') as f:
    MED.update(json.load(f))
MINE = os.path.join(DATA, '..', '..', 'mine', 'strokes.json')
if os.path.exists(MINE):
    with open(MINE, encoding='utf-8') as f:
        MED.update(json.load(f))
def turn(P):
    d = np.diff(P, axis=0); a = np.arctan2(d[:, 1], d[:, 0]); return np.abs((np.diff(a) + np.pi) % (2 * np.pi) - np.pi)
def clean(P, e=.02):
    o = [P[0]]
    for q in P[1:]:
        if np.linalg.norm(q - o[-1]) > e: o.append(q)
    return np.array(o) if len(o) > 1 else np.array([P[0], P[-1] + 1e-3])
def cr(P, n):
    """a soft line through the points"""
    if len(P) < 3: t = np.linspace(0, 1, n)[:, None]; return P[0] * (1 - t) + P[-1] * t
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); s = np.linspace(0, L[-1], n); o = []
    for x in s:
        k = min(max(int(np.searchsorted(L, x, 'right')) - 1, 0), len(P) - 2); f = (x - L[k]) / (L[k + 1] - L[k]); a, b, c, d = Q[k:k + 4]; o.append(.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    return np.array(o)
def ang(a, b): return abs((math.atan2(b[1], b[0]) - math.atan2(a[1], a[0]) + math.pi) % (2 * math.pi) - math.pi)
def split(P):
    """a printed stroke without the airs of the pen: no little hooks where it sets down, cut where it really turns. returns pieces and whether the last is a flick"""
    P = clean(P, .015); l = lambda i: np.linalg.norm(P[i + 1] - P[i]); fl = False
    while len(P) > 2 and l(0) < .13 and ang(P[1] - P[0], P[2] - P[1]) > .30: k = l(0) * .35; d = P[1] - P[2]; P = P[1:].copy(); P[0] = P[0] + d / np.linalg.norm(d) * k
    while len(P) > 2 and l(len(P) - 2) < .15 and .30 < ang(P[-2] - P[-3], P[-1] - P[-2]) < 1.35: k = l(len(P) - 2) * .45; d = P[-2] - P[-3]; P = P[:-1].copy(); P[-1] = P[-1] + d / np.linalg.norm(d) * k
    cut = [0] + [i for i in range(1, len(P) - 1) if ang(P[i] - P[i - 1], P[i + 1] - P[i]) > .80] + [len(P) - 1]; o = [P[cut[i]:cut[i + 1] + 1] for i in range(len(cut) - 1)]
    if len(o) > 1 and np.linalg.norm(o[-1][-1] - o[-1][0]) < .24 and ang(o[-2][-1] - o[-2][-2], o[-1][-1] - o[-1][0]) > 1.2: fl = True
    return o, fl
def fit(q, k):
    """the plainest curve through a piece"""
    r = cr(q, 24); t = np.linspace(0, 1, 24); w = np.where((t < .12) | (t > .88), .35, 1.); A = np.stack([1 + 0 * t, t, t * t], 1); c = np.linalg.lstsq(A * w[:, None], r * w[:, None], rcond=None)[0]; x = np.linspace(0, 1, k); return np.stack([1 + 0 * x, x, x * x], 1) @ c
def known(c): return all(x in MED for x in c)
def swipes(c, seed=0, wild=1., fat=1., slant=None, keep=.35):
    """a character, or a short word in letters: those stand side by side in the same box"""
    if len(c) == 1: return swipes_(c, seed, wild, fat, slant, keep)
    n = len(c); k = min(1., 1 / (.60 * n)); O = []
    for i, x in enumerate(c):
        for r, w, kind in swipes_(x, seed + i, wild * .8, fat * 1.05, slant, .16 if x in 'I1!' else keep): O.append((r * np.array([.56 * k, k]) + np.array([(i - (n - 1) / 2) * .60 * k, 0]), w * k * 1.05, kind))
    return O
def swipes_(c, seed=0, wild=1., fat=1., slant=None, keep=.35):
    """[(points, half width, kind)] in a box from -.5 to .5, x right, y down. kind: 0 swipe, 1 flick that thins out, 2 dab"""
    rng = np.random.default_rng([ord(c[0]), seed]); M = [np.stack([np.array(m)[:, 0] / 1024., (900 - np.array(m)[:, 1]) / 1024.], 1) for m in MED[c]]; A = np.vstack(M); lo, hi = A.min(0), A.max(0); mid = (lo + hi) / 2; sz = np.maximum(hi - lo, keep); n = len(M); R = []
    for m in M:
        o, fl = split((m - mid) / sz); [R.append((q, i, len(o), fl and i == len(o) - 1)) for i, q in enumerate(o)]
    F = [fit(q, 12) for q, *_ in R]; W = .5 * .30 * n ** -.50; ws = []
    for i, f in enumerate(F):            # as fat as its neighbours allow
        d = f[-1] - f[0]; gap = 9.
        for j, h in enumerate(F):
            e = h[-1] - h[0]; a = ang(d, e); a = min(a, math.pi - a)
            if j != i and a < .55 and np.linalg.norm(e) > .10: D = np.linalg.norm(f[3:9, None] - h[None], axis=2).min(1); gap = min(gap, float(np.median(D)))
        ws.append(max(min(W, .37 * gap), .019) * fat)
    sl = (-.12 if slant is None else slant) + rng.normal() * .03 * wild; ln = rng.normal() * .06 * wild; big = rng.normal(size=2) * .10 * wild; o = []
    for (q, j, nj, fl), f, hw in zip(R, F, ws):
        L = np.linalg.norm(f[-1] - f[0]); k = max(4, min(16, int(L / (hw * .6)) + 3)); r = fit(q, k); t = np.linspace(0, 1, k); d0 = r[0] - r[1]; d1 = r[-1] - r[-2]; d0 /= np.linalg.norm(d0) + 1e-9; d1 /= np.linalg.norm(d1) + 1e-9; dab = nj == 1 and L < .24; kind = 1 if fl else 2 if dab else 0; fall = nj == 1 and L > .28 and abs(d1[0]) > .30 and d1[1] > .30
        r[0] = r[0] + d0 * (hw * .75 + abs(rng.normal()) * .025 * wild); r[-1] = r[-1] + d1 * (hw * .55 + (abs(rng.normal()) * .05 * wild if j == nj - 1 else 0) + (.05 if fl else 0))
        ce = r.mean(0); a = rng.normal() * .045 * wild; Q = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); r = (r - ce) @ Q.T * (1 + rng.normal() * .03 * wild) + ce + rng.normal(size=2) * .008 * wild; e = r[-1] - r[0]; r = r + np.outer(np.sin(np.pi * t), [-e[1], e[0]]) * rng.normal() * .035 * wild
        w = hw * (1 + rng.normal() * .10 * wild) * np.ones(k)
        if kind == 1: w = w * (1 - .55 * t ** 1.2)
        elif fall and d1[0] < 0: w = w * (1.08 - .42 * t ** 2.2)
        elif fall: w = w * (.80 + .42 * t)
        r = r * (1 + big * r); r = np.stack([r[:, 0] + ln * r[:, 1], r[:, 1] + sl * r[:, 0]], 1); o.append((r, w, kind))
    return o
class Swipe:
    """one pull of the brush across the paint"""
    def __init__(s, P, w, t0, dur, col=0, seed=0, load=None, thick=.020, dirt=.35, pw=2.2, speed=.022, raw=1., over=False):
        P = np.asarray(P, float); d = np.diff(P, axis=0); l = np.linalg.norm(d, axis=1); s.S = np.concatenate([[0], np.cumsum(l)]); s.P = P; s.L = s.S[-1]; T = np.gradient(P, axis=0) if len(P) > 2 else np.repeat(d, 2, 0); s.T = T / (np.linalg.norm(T, axis=1, keepdims=True) + 1e-9); s.w = np.broadcast_to(np.asarray(w, float), (len(P),)).copy(); s.t0, s.dur, s.col, s.seed, s.thick, s.dirt, s.pw, s.speed, s.raw = t0, max(dur, 1e-3), col, float(seed % 977) + (2000. if over else 0.), thick, dirt, pw, speed, raw; s.load = load or s.L * 1.35 + 5 * s.w.mean()
    def head(s, t): q = min(max((t - s.t0) / s.dur, 0.), 1.); return s.L * (1 - (1 - q) ** s.pw)
    def at(s, x): return np.array([np.interp(x, s.S, s.P[:, 0]), np.interp(x, s.S, s.P[:, 1])]), np.array([np.interp(x, s.S, s.T[:, 0]), np.interp(x, s.S, s.T[:, 1])]), float(np.interp(x, s.S, s.w))
    def piece(s, a, b):
        """what lies between two lengths, as rows for the shader"""
        x = np.unique(np.concatenate([[a], s.S[(s.S > a + 1e-6) & (s.S < b - 1e-6)], [b]])); Q = [s.at(v) for v in x]; v = s.L / s.dur * s.speed; wm = s.w.mean(); return [[*Q[i][0], *Q[i + 1][0], *Q[i][1], *Q[i + 1][1], Q[i][2], Q[i + 1][2], x[i], x[i + 1], s.seed, s.col, s.load, s.L, s.thick, s.dirt, v, s.raw * wm] for i in range(len(x) - 1)]
def write(c, x, z, W, H=None, t0=0., dur=.12, col=0, seed=0, wild=1., fat=1., rot=0., thick=None, each=.055, dirt=.35, slant=None, raw=1., keep=.35, load=None, speed=.022, over=False):
    """a character as swipes at a place in the world, all of it within dur"""
    H = H or W; Q = swipes(c, seed, wild, fat, slant, keep); n = len(Q); m = math.sqrt(abs(W * H)); co, si = math.cos(rot), math.sin(rot); o = []
    for i, (r, w, kind) in enumerate(Q):
        X, Z = r[:, 0] * W, r[:, 1] * H; P = np.stack([x + X * co - Z * si, z + X * si + Z * co], 1); th = thick or .018 + .10 * w.mean() * m; o.append(Swipe(P, w * m, t0 + (dur - each) * i / max(n - 1, 1) if n > 1 else t0, each if n > 1 else dur, col, seed * 31 + i * 7 + ord(c) % 101, thick=th, dirt=dirt, raw=raw, speed=speed, load=None if load is None else load * m, over=over))
    return o
def sdf(c, n=224, seed=1, fat=1.25, wild=.6, pad=1.25):
    """how far inside a character a place lies; the box is pad times the character"""
    g = (np.arange(n) + .5) / n * pad - pad / 2; X, Y = np.meshgrid(g, g); D = np.full((n, n), -9., np.float32)
    for r, w, kd in swipes(c, seed, wild, fat):
        for i in range(len(r) - 1): a, b = r[i], r[i + 1]; e = b - a; t = np.clip(((X - a[0]) * e[0] + (Y - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); D = np.maximum(D, (w[i] + (w[i + 1] - w[i]) * t - np.hypot(X - a[0] - e[0] * t, Y - a[1] - e[1] * t)).astype(np.float32))
    return D
if __name__ == '__main__':
    import sys, cv2
    T = sys.argv[2]; nx = 6; ny = -(-len(T) // nx); im = np.full((300 * ny, 300 * nx, 3), 255, np.uint8)
    for k, c in enumerate(T):
        cx, cy = 150 + 300 * (k % nx), 150 + 300 * (k // nx)
        for P, w, kd in swipes(c, 1):
            T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); N = np.stack([-T_[:, 1], T_[:, 0]], 1); G = np.vstack([P + N * w[:, None], (P - N * w[:, None])[::-1]]); cv2.fillPoly(im, [np.int32(G * 245 * 8 + [cx * 8, cy * 8])], (0, 0, [0, 200, 90][kd]), cv2.LINE_AA, 3)
    cv2.imwrite(sys.argv[1], im)
