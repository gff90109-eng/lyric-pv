# -*- coding: utf-8 -*-
"""a wall that really breaks. it is cut into pieces along edges that run out from where it was hit; every piece is as thick as the coats of paint on it, and it moves as one thing.
bake() works the pieces out once (on the Mac, it needs scipy and contourpy) and leaves them in crack_in.npz; Wall reads that file.
the sheet: u along the wall, y up, off towards whoever stands inside"""
import os, sys, numpy as np, hand
from stage import *; from gang import rad, drad
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(os.path.dirname(HERE), 'cache'); os.makedirs(CACHE, exist_ok=True); FILE = os.path.join(CACHE, 'ref_crack_in.npz'); FILE2 = os.path.join(CACHE, 'ref_crack_out.npz')
TILE = [(0, -10.1, 9.3, 2.3), (1, -10.1, 6.2, 2.3), (2, -5.75, 7.8, 4.7), (3, -.45, 7.8, 4.7), (4, 4.85, 7.8, 4.7), (5, 10.15, 7.8, 4.7), (6, 18.6, 8.3, 5.7), (7, 25.4, 8.3, 5.7), (8, 32.2, 8.3, 5.7), (9, 48.4, 10.3, 15.2)]      # which character, where, how big. the wall goes all the way round (94.2 of it); the last one is as high as the wall lets it
HIT = [(-10.1, 8.9), (-10.0, 6.2), (-5.6, 7.1), (-.4, 7.9), (4.85, 7.2), (10.1, 7.3), (18.6, 7.9), (25.5, 8.1), (32.2, 7.8), (49.0, 10.0)]      # where the hammer lands
NC, THICK = 6, .86      # so many coats; so thick is all of it
ALL = len(TILE)      # what no character takes with it goes with everything else, at the very end
# from outside: the same wall, wound like the vat it is; four characters, two by two (which, u, y, size, how much wider so that the bend does not squeeze it)
R0, H0 = 9., 15.5; TILE2 = [(6, -3.45, 10.75, 5.0, .94), (7, 3.30, 10.75, 5.0, .94), (8, -3.75, 4.75, 5.0, 1.17), (9, 3.70, 4.75, 5.0, 1.17)]; HIT2 = [(-3.4, 10.4), (3.3, 10.6), (-3.7, 4.6), (3.7, 4.6)]
DY = .19; LV = [0., .075, .16, .25, .35, .47]      # rows of the wall; how far back from the hole each coat has chipped off (for a character of 5.2)
def noise_(X, Y, f, seed):
    """soft noise, about -1 .. 1"""
    r = rng(seed); o = 0 * X
    for k in range(5): a = r.random() * 6.283; w = f * r.uniform(.6, 1.5) * 6.283; o = o + np.sin(w * (X * np.cos(a) + Y * np.sin(a)) + r.random() * 6.283 + 1.3 * np.sin(w * .43 * (Y * np.cos(a) - X * np.sin(a)) + r.random() * 6.283))
    return o / 2.6
def bake(U0=-23., U1=-23. + 94.2478, Y0=-2., Y1=23., s=.025, TILE=[t + (1.,) for t in TILE], HIT=HIT, DY=DY, file=FILE, big=4.7, small=2, reach_=5.0, wd=.74, far=(3.4, 3.0), stages=True, sd=400, fat=(.92, .92, .92, .62, .92, .92, .92, .62, .92, .90), rest=ALL):
    import contourpy; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter, label as island
    NT = len(TILE); FS = np.array([(t[3] / big) ** .72 if big == 4.7 else 1. for t in TILE]); r = rng(911); gu, gy = np.arange(U0, U1, s) + s / 2, np.arange(Y0, Y1, s) + s / 2; X, Y = np.meshgrid(gu, gy)
    # ---- how far every place is from the nearest edge of a character (negative: inside)
    D = np.full(X.shape, 9., F); W = np.full(X.shape, -1, int)
    for i, (ch, x, yc, size, wx) in enumerate(TILE):
        for p, w, _ in hand.swipes(word(19, ch), sd + i, .35, fat[i]):
            p = np.asarray(p, float) * [wx, -1] * size + [x, yc]; w = np.asarray(w, float) * size * 1.12; mg = 1.6 * max(1., size / 4.7) + w.max(); lo, hi = p.min(0) - mg, p.max(0) + mg; a, b = np.searchsorted(gu, [lo[0], hi[0]]); c, d = np.searchsorted(gy, [lo[1], hi[1]]); xx, yy = X[c:d, a:b], Y[c:d, a:b]
            for A, B, wa, wb in zip(p[:-1], p[1:], w[:-1], w[1:]): v = B - A; t = np.clip(((xx - A[0]) * v[0] + (yy - A[1]) * v[1]) / (v @ v + 1e-12), 0, 1); e = np.hypot(xx - A[0] - t * v[0], yy - A[1] - t * v[1]) - (wa + (wb - wa) * t); m = e < D[c:d, a:b]; D[c:d, a:b] = np.where(m, e, D[c:d, a:b]); W[c:d, a:b] = np.where(m, i, W[c:d, a:b])
    D = D + .035 * noise_(X, Y, .9, 5) + .018 * noise_(X, Y, 3.1, 6)
    # ---- where it cracks: spokes and rings round every blow, and coarse pieces further out
    S = []; H = np.array(HIT); z = np.array([t[3] / big for t in TILE])
    for i, (hx, hy) in enumerate(HIT):
        fine = z[i] > 2; Q_ = zip((.16, .42, .74, 1.10, 1.50, 1.95, 2.45, 3.0, 3.6, 4.3, 5.1), (4, 8, 11, 14, 16, 18, 20, 22, 24, 26, 28)) if fine else zip((.42, 1.05, 1.75, 2.55, 3.45, 4.55, 6.0, 8.0), (4, 7, 9, 10, 11, 12, 13, 14))      # the biggest one breaks finer, for its size
        for k, (rr, n) in enumerate(Q_):
            a = (np.arange(n) + r.random() + r.normal(size=n) * .20) / n * 6.283; q = rr * z[i] * (1 + r.normal(size=n) * .10); P = np.stack([hx + np.cos(a) * q, hy + np.sin(a) * q], 1); d = np.linalg.norm(P[:, None] - H[None], axis=2) / (np.minimum(z, 1.6)[None] * .5 + .5); S.append(P[(d.argmin(1) == i) & (P[:, 1] > Y0) & (P[:, 1] < Y1) & (P[:, 0] > U0) & (P[:, 0] < U1)])
    S = np.concatenate(S); g = np.stack(np.meshgrid(np.arange(U0, U1, far[0]), np.arange(Y0, Y1, far[1])), -1).reshape(-1, 2); g = g + r.normal(size=g.shape) * .7; S = np.concatenate([S, g[cKDTree(S).query(g)[0] > 2.0]]); keep = np.ones(len(S), bool); T = cKDTree(S)
    for a, b in sorted(T.query_pairs(.42)): keep[b] &= not keep[a]
    S = S[keep]; q = np.stack([X + .07 * noise_(X, Y, .55, 7) + .018 * noise_(X, Y, 3.4, 8), Y + .07 * noise_(X, Y, .55, 9) + .018 * noise_(X, Y, 3.4, 10)], -1).reshape(-1, 2); G = cKDTree(S).query(q)[1].reshape(X.shape); n = len(S)
    # ---- pieces: a cell, and inside a character the part of it that is knocked out
    ins = D < 0; lab = np.where(ins, n + G, G); O = np.zeros_like(lab); names = []; owner = []; cen = []
    for l in np.unique(lab):
        yy, xx = np.nonzero(lab == l); a, b, c, d = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1; I, m = island(lab[c:d, a:b] == l)
        for j in range(1, m + 1):
            M = I == j; names.append(l); O[c:d, a:b][M] = len(names); k = np.nonzero(M); cen.append((gu[a + k[1]].mean(), gy[c + k[0]].mean(), M.sum() * s * s)); owner.append(np.bincount(W[c:d, a:b][M], minlength=NT).argmax() if l >= n else -1)
    cen = np.array(cen); owner = np.array(owner); P_ = O - 1
    # crumbs go to whoever is next to them
    for c_ in np.nonzero(cen[:, 2] < .05)[0]:
        m = P_ == c_
        if not m.any(): continue
        same = np.nonzero((owner == owner[c_]) & (cen[:, 2] >= .05))[0]
        if len(same): P_[m] = same[np.linalg.norm(cen[same, :2] - cen[c_, :2], axis=1).argmin()]
    print('pieces', len(cen), 'inside characters', (owner >= 0).sum()); d = np.linalg.norm(cen[:, None, :2] - H[None], axis=2) / z[None]; near = d.argmin(1); first = np.full(len(cen), 99)      # the blow that breaks it out
    for i in range(NT): m = (d[:, i] < reach_) & (owner < 0) & (first == 99); first[m] = i
    first = np.where(owner >= 0, owner, first)
    if rest is not None: first[first == 99] = rest
    for c_ in np.nonzero(owner >= 0)[0]: pass
    R = {k: [] for k in 'P off w piece kind stage side'.split()}      # strokes: five points (u, y), how deep, how wide, whose, what, when (-1: always), and for a broken face which way it looks along the wall (0, 0: into the room)
    def put(p, off, w, piece, kind, stage=-1, side=(0., 0.)):
        for k, v in zip(('P', 'off', 'w', 'piece', 'kind', 'stage', 'side'), (p, off, w, piece, kind, stage, side)): R[k].append(v)
    def out_of(p, Z, x0, y0):
        """which way it goes down from here in Z, square to the stroke"""
        t = p[-1] - p[0]; n = np.array([t[1], -t[0]]) / (np.hypot(*t) + 1e-9); q = lambda v: Z[min(max(int((v[1] - y0) / s), 0), Z.shape[0] - 1), min(max(int((v[0] - x0) / s), 0), Z.shape[1] - 1)]; return tuple(n if q(p[2] + n * .07) < q(p[2] - n * .07) else -n)
    def runs1(m): e = np.diff(np.concatenate([[0], m.astype(int), [0]])); return zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0])
    def rows(M, lab_, step, off, w, kind, stage=-1, up=False, long_=9., ex=.0, ph=0., amin=.10):
        """strokes along a row (or up a column) wherever M is, ended where the piece changes"""
        L_, Lq = (gy, gu) if not up else (gu, gy); Z, Q = (M, lab_) if not up else (M.T, lab_.T)
        for c in np.arange(L_[0] + ph * step, L_[-1], step):
            i = int((c - L_[0]) / s); line, ids = Z[i], Q[i]
            for a, b in runs1(line):
                cut = np.concatenate([[a], a + 1 + np.nonzero(np.diff(ids[a:b]))[0], [b]])
                for x0, x1 in zip(cut[:-1], cut[1:]):
                    A, B = Lq[x0] - s / 2 - ex, Lq[x1 - 1] + s / 2 + ex
                    if B - A < amin: continue
                    k = max(1, int(np.ceil((B - A) / long_))); e = np.linspace(A, B, k + 1)
                    if k > 1: e[1:-1] += r.uniform(-.3, .3, k - 1) * (B - A) / k
                    for e0, e1 in zip(e[:-1], e[1:]):
                        q_ = np.linspace(e0 - (.10 if e0 > A else 0), e1 + (.10 if e1 < B else 0), 5); o = np.full(5, c) + (0 if up else r.normal() * .008); put(np.stack([o, q_], 1) if up else np.stack([q_, o], 1), off, w, int(ids[(x0 + x1) // 2]), kind, stage)
    one = np.zeros_like(P_); FW = np.where(W < 0, 1., FS[np.maximum(W, 0)]).astype(F); wall = ~ins; crk = np.isin(P_, np.nonzero(first < 99)[0])
    # paint chips: next to a hole every coat has come off a little further than the one below it, in flakes, each flake its own way
    KK = np.full(X.shape, NC, np.int8); base = np.array([.060, .075, .085, .095, .115, .130])
    for i, (ch, x, yc, size, wx) in enumerate(TILE):
        h = size * wx / 2 + 1.7 * max(1., size / 4.7); a, b = np.searchsorted(gu, [x - h, x + h]); c, d_ = np.searchsorted(gy, [yc - h, yc + h]); own = (W[c:d_, a:b] == i) & (D[c:d_, a:b] >= 0); f_ = FS[i]; xx, yy, zz = X[c:d_, a:b], Y[c:d_, a:b], D[c:d_, a:b]; q = rng([sd, i, 17]); n = int((2 * h) ** 2 / (.40 * f_) ** 2); C_ = np.stack([q.uniform(x - h, x + h, n), q.uniform(yc - h, yc + h, n)], 1); g_ = cKDTree(C_).query(np.stack([xx + .05 * f_ * noise_(xx, yy, .9 / f_, 41 + i), yy + .05 * f_ * noise_(xx, yy, .9 / f_, 61 + i)], -1).reshape(-1, 2))[1].reshape(xx.shape)
        wv = np.clip(np.exp(q.normal(size=(n, NC)) * .80), .10, 3.2) * base[None]; lv = np.cumsum(wv, 1) * f_ * q.uniform(.45, 1.30, n)[:, None]; sl = q.normal(size=(n, 2)) * .38; B = zz + (xx - C_[g_, 0]) * sl[g_, 0] + (yy - C_[g_, 1]) * sl[g_, 1] + .012 * f_ * noise_(xx, yy, 2.2 / f_, 81 + i); K_ = np.zeros(xx.shape, np.int8)
        for k in range(NC): K_ += B > lv[g_, k]
        KK[c:d_, a:b][own] = K_[own]
    top_ = KK >= NC
    # broken: the front, a coat behind it that runs the other way, and the back
    rows(wall & crk & top_, P_, DY, 0., DY * wd, 0, ph=.5); rows(wall & crk & (D > .04), P_, .30, -THICK + .13, .22, 1, up=True); rows(wall & crk & (D > .02), P_, .26, -THICK, .19, 1, ph=.5); [rows(wall & crk & ~top_ & (W == i), P_, DY, 0., DY * wd, 6, i, ph=.5) for i in range(NT)]; rows(ins, P_, DY, .02, DY * wd, 2, ph=.5); rows(ins, P_, .30, -THICK + .2, .22, 3, up=True)
    # whole: as long as nobody has hit it there
    for st in range(NT + 1 + (rest is not None)) if stages else ():
        gone = np.isin(P_, np.nonzero(first < st)[0]); m = ~gone
        if not m.any(): continue
        rows(m, one, DY, 0., DY * wd, 4, st, long_=3.6, ex=.03, ph=.5); rows(m, one, .60, -.30, .62, 5, st, up=True, long_=5., ex=.05); rows(m, one, .55, -.52, .58, 5, st, long_=6., ex=.05, ph=.5); rows(m, one, .60, -.75, .62, 5, st, up=True, long_=6., ex=.02, ph=.5)
    # the coats, laid bare round every character: painted across each other, each a step lower than the one that lies on it
    for i, (ch, x, yc, size, wx) in enumerate(TILE):
        f_ = FS[i] ** .75
        for k in range(NC): rows(wall & (W == i) & (KK >= k) & (KK <= k + 1) & (KK < NC), P_, .135 * f_, -.075 - .105 * (NC - 1 - k), .105 * f_, 10 + k, i, up=bool((k + i) % 2), long_=.85 * f_, ex=.035, ph=.3 + .1 * k, amin=.05)
        # and where it is broken right through: the face of the hole itself
        h = size * wx / 2 + 1.2 * max(1., size / 4.7); a, b = np.searchsorted(gu, [x - h, x + h]); c, d_ = np.searchsorted(gy, [yc - h, yc + h]); Z = np.where((W[c:d_, a:b] == i) | (D[c:d_, a:b] < 0), D[c:d_, a:b], 1.); Zs = gaussian_filter(Z, 1.5)
        for q in range(4):
            for L_ in contourpy.contour_generator(gu[a:b], gy[c:d_], Zs + .012 * noise_(X[c:d_, a:b], Y[c:d_, a:b], 1.6, 130 + q)).lines(.03): chain(L_, lambda p, m, q=q: put(p, -.10 - .105 * (NC - 1) - .115 * q, .075, m, 18, i, out_of(p, Zs, gu[a], gy[c])), P_, gu, gy, s, r, wall, (.40, 1.10))
    # the broken faces of every piece
    for c_ in np.nonzero((first < 99) & (cen[:, 2] >= .05))[0]:
        yy, xx = np.nonzero(P_ == c_)
        if not len(yy): continue
        a, b, c, d_ = max(xx.min() - 4, 0), min(xx.max() + 5, len(gu)), max(yy.min() - 4, 0), min(yy.max() + 5, len(gy)); M = gaussian_filter((P_[c:d_, a:b] == c_).astype(F), 1.3); plug = owner[c_] >= 0; far_ = first[c_] == rest or plug
        for q in range(3 if far_ else 5):
            off, w = (-.10 - .27 * q, .15) if far_ else (-.07 - .165 * q, .092)
            for L_ in contourpy.contour_generator(gu[a:b], gy[c:d_], M).lines(.55): chain(L_, lambda p, m, c_=c_, off=off, w=w, q=q: put(p, off, w, c_, (30 if plug else 20) + q, side=out_of(p, M, gu[a], gy[c])), None, gu, gy, s, r, (D < 0) if plug else (D > .10), (.45, 1.25) if far_ else (.35, .95))
    q_ = max(1, int(round(.1 / s))); np.savez_compressed(file, cen=cen.astype(F), owner=owner, first=first, lab=P_[q_ // 2::q_, q_ // 2::q_].astype(np.int16), dis=np.clip(D[q_ // 2::q_, q_ // 2::q_], -9, 9).astype(np.float16), who=W[q_ // 2::q_, q_ // 2::q_].astype(np.int8), dom=np.array([U0, Y0, s * q_]), **{k: np.array(v, F if k in ('P', 'off', 'w', 'side') else np.int32) for k, v in R.items()}); k = np.array(R['kind']); print({int(q): int((k == q).sum()) for q in np.unique(k)}, os.path.getsize(file) // 1024, 'KB')
def chain(L_, put, lab, gu, gy, s, r, ok, ln):
    """a line becomes strokes, ended where the piece changes or where there is no wall"""
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L_, axis=0), axis=1))])
    if d[-1] < .12: return
    n = max(4, int(d[-1] / .04)); q = np.linspace(0, d[-1], n); P = np.stack([np.interp(q, d, L_[:, 0]), np.interp(q, d, L_[:, 1])], 1); i, j = np.clip(((P[:, 0] - gu[0]) / s + .5).astype(int), 0, len(gu) - 1), np.clip(((P[:, 1] - gy[0]) / s + .5).astype(int), 0, len(gy) - 1); m = lab[j, i] if lab is not None else 0 * i; m = np.where(ok[j, i], m, -1); cut = np.concatenate([[0], 1 + np.nonzero(np.diff(m))[0], [n]])
    for a, b in zip(cut[:-1], cut[1:]):
        if m[a] < 0 or b - a < 4: continue
        l = q[b - 1] - q[a]; k = max(1, int(round(l / r.uniform(*ln)))); e = np.linspace(q[a], q[b - 1], k + 1)
        for e0, e1 in zip(e[:-1], e[1:]): t = np.linspace(e0 - .04 * (e0 > q[a]), e1 + .04 * (e1 < q[b - 1]), 5); put(np.stack([np.interp(t, q, P[:, 0]), np.interp(t, q, P[:, 1])], 1), int(m[a]))
# ---- standing in the picture
RW = 15.; COATS = [('#ffd400', '#ff9a00'), ('#ff5a0a', '#ff2a10'), ('#f0107a', '#c00040'), ('#7a1cd8', '#3a0a9a'), ('#0cc060', '#046a3a')]; OLD = rgb('#e6ddcf', '#100e14', '#d00c28', '#f2a400', '#5a1ab8', '#0a9a50', '#f04a0a', '#c80e6c')      # what it has been painted with, one time after the other
def bent(u, y, off=0.): a = u / RW; return np.stack([np.sin(a) * (RW - off), y, -np.cos(a) * (RW - off)], -1)
def oily(P, n, r, lo=.058, hi=.50):
    """dried paint, all colours over each other: nearly black, but never without one of them. (paint, streaks)"""
    C = np.stack([rgb('#ff1030'), rgb('#ff5a00'), rgb('#ffb000'), rgb('#10b060'), rgb('#7a20e0'), rgb('#e0108a')]); x = (P[:, 0] * .055 + P[:, 1] * .13 + .35 * np.sin(P[:, 0] * .31 + P[:, 1] * .22) + r.normal(size=n) * .16) % 1. * 6; i = x.astype(int) % 6; f = (x % 1.)[:, None].astype(F); c = C[i] * (1 - f) + C[(i + 1) % 6] * f; return c * F(lo) * r.uniform(.4, 1.6, n)[:, None].astype(F) + F(.004), c * F(hi) * (r.uniform(.15, 1.2, n) ** 1.6)[:, None].astype(F) + F(.006)
def round_(u, y, off=0.): a = math.pi / 2 - u / R0; q = R0 * rad(y / H0) + off; return np.stack([np.cos(a) * q, y + 0 * a, np.sin(a) * q], -1)
class Wall:
    def __init__(s, file=FILE, out=False):
        z = np.load(file); s.z = {k: z[k] for k in z.files}; k = s.kind = s.z['kind']; s.stage, s.piece, s.first, s.owner = s.z['stage'], s.z['piece'], s.z['first'], s.z['owner']; s.cen = s.z['cen']; n = len(k); P2 = s.z['P']; r = rng(77); u, y = P2[..., 0], P2[..., 1]; off = np.broadcast_to(s.z['off'][:, None], u.shape); f_ = round_ if out else bent; s.f = f_; P = f_(u, y, off).astype(F); a = u / RW if not out else math.pi / 2 - u / R0; N = (np.stack([np.cos(a), -R0 / H0 * drad(y / H0), np.sin(a)], -1) if out else np.stack([-np.sin(a), 0 * a, np.cos(a)], -1)); N = nz(N).astype(F); m2 = P2[:, 2]; ca, cb = oily(m2, n, r) if not out else (any_of(rgb('#060507', '#0a090c', '#0d0c10', '#141217'), n, r), any_of(rgb('#0a090c', '#1c1a20', '#2c2a31', '#060507'), n, r)); s.NT = int(s.owner.max()) + 1; s.um = P2[:, 2, 0]; h = np.full(n, .5, F); e = np.zeros(n, F); g = np.full(n, .33, F)
        V = np.stack([rgb(c[0]) for c in COATS]); pl = lambda m, f: np.floor(2.6 * (np.sin(u[m, 2] * f + 1.3 * np.sin(y[m, 2] * f * .8)) + np.sin(y[m, 2] * f * 1.4 - u[m, 2] * f * .5 + 2.))).astype(int)      # which paint was used there
        for q in range(NC): m = k == 10 + q; n_ = m.sum(); c = OLD[(3 * q + pl(m, .24) + (r.random(n_) < .05)) % len(OLD)]; ca[m] = c * F(1.05 - .11 * q) * r.uniform(.6, 1.05, n_)[:, None]; cb[m] = np.where(r.random((n_, 1)) < .3, OLD[r.integers(len(OLD), size=n_)], c) * r.uniform(.25, .9, n_)[:, None]; e[m] = .15 * (1 - q / NC) ** 1.6; h[m] = .6; g[m] = .36
        for q in range(5):      # broken faces: coat upon coat, as deep as they lie
            for b_, m_ in ((20, 1.), (30, 1.)):
                m = k == b_ + q; n_ = m.sum(); c = OLD[(3 * q + 1 + pl(m, .3) + (r.random(n_) < .25)) % len(OLD)]; ca[m] = c * (.10 if q == 0 else 1.) * r.uniform(.5, 1.05, n_)[:, None]; cb[m] = OLD[r.integers(len(OLD), size=n_)] * r.uniform(.1, .6, n_)[:, None]; e[m] = .05 if q else 0.; h[m] = .45; g[m] = .4
        m = k == 18; n_ = m.sum(); ca[m] = any_of(np.concatenate([rgb('#0a090c', '#1c1a20', '#2c2a31', '#141217'), OLD[[2, 3, 6]] * F(.5)]), n_, r); cb[m] = any_of(rgb('#3a383f', '#8a857c', '#1c1a20'), n_, r); e[m] = .03; h[m] = .45
        m = np.isin(k, (1, 3)); ca[m] = V[r.integers(5, size=m.sum())] * F(.55); cb[m] = V[r.integers(5, size=m.sum())] * F(.25); sd_ = s.z.get('side')
        if sd_ is not None and not out: m = np.abs(sd_).sum(1) > 0; am = a[m, 2]; N[m] = (np.stack([np.cos(am), 0 * am, np.sin(am)], 1) * sd_[m, :1] + np.array([0, 1., 0]) * sd_[m, 1:]).astype(F)[:, None]      # a broken face looks along the wall
        s.K = ink(P, N, s.z['w'], h=h, a=ca, b=cb, seed=9, g=g, e=e, kind=range(0, 8), i=np.arange(n)); s.c3 = f_(s.cen[:, 0], s.cen[:, 1], np.full(len(s.cen), -.15)); a = s.cen[:, 0] / RW if not out else math.pi / 2 - s.cen[:, 0] / R0; s.n = np.stack([np.cos(a), 0 * a, np.sin(a)], 1) if out else np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); s.e = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1) if out else np.stack([np.cos(a), 0 * a, np.sin(a)], 1); s.hit = HIT2 if out else HIT; q = rng(78); s.r = q.normal(size=(len(s.cen), 6)); s.q = q.random((len(s.cen), 4)); s.size = np.sqrt(np.maximum(s.cen[:, 2], .05))
        s.at_ = {j: np.nonzero((np.isin(k, (4, 5))) & (s.stage == j))[0] for j in range(s.NT + 2)}; s.brk = np.nonzero(np.isin(k, (0, 1)))[0]; s.cov = np.nonzero(k == 6)[0]; s.plug = np.nonzero(np.isin(k, (2, 3)) | (k >= 30))[0]; s.coat = np.nonzero((k >= 10) & (k < 20))[0]; s.edge = np.nonzero((k >= 20) & (k < 30))[0]; s.rim = np.zeros(len(s.cen), bool); s.rim[s.piece[s.coat]] = True
    def poses(s, t, H, BL, drop=None, burst=None, ride=None):
        """how every piece of the wall stands: pushed out by each blow, most where it landed, its near edge furthest. H: when each character goes; BL: [(when, (u, y), how hard, how far it is felt, how fast the crack runs)]; drop: when each piece lets go for good; burst: (how far each has flown, how it has turned)"""
        n = len(s.cen); T, V = np.zeros((n, 3)), np.zeros((n, 3)); push = np.zeros(n)
        for h, (hu, hy), a, *z_ in BL:
            rad_, sp = z_ if z_ else (3.3, 95.); q = t - h
            if q <= 0: continue
            du, dy = s.cen[:, 0] - hu, s.cen[:, 1] - hy; d = np.hypot(du, dy) + 1e-6; x = np.maximum(q - d / sp, 0); k = a * np.exp(-(d / rad_) ** 2) * (x > 0) * (1 - np.exp(-x / .022)) * (1 + .50 * np.exp(-x / .10) * np.cos(6.283 * 8.5 * x + 1.)); push += k; o = (s.e * (du / d)[:, None] + np.array([0, 1., 0]) * (dy / d)[:, None]); T += o * (k * .20)[:, None]; V += np.cross(s.n, o) * (-k * .42 / np.maximum(s.size, .6))[:, None]
        p = np.minimum(push, 1.5); T += s.n * p[:, None] * (.55 + .45 * s.r[:, :1]); T += (s.e * s.r[:, 1:2] + np.array([0, 1., 0]) * s.r[:, 2:3]) * p[:, None] * .050; V += s.r[:, 3:6] * p[:, None] * .085
        if drop is not None: q = np.maximum(t - drop, 0)[:, None]; T += s.n * (3.4 * q + 2. * q * q) + np.array([0, -9.5, 0]) * q * q; V += s.r[:, 3:6] * q * 2.4
        if burst is not None: T += burst[0]; V += burst[1]
        if ride is None: return T.astype(F), axis(V), push
        m, R9, c0, c1 = ride; X = (s.c3 + T - c0) @ np.asarray(R9).T + c1 - s.c3; T = np.where(m[:, None], X, T); Q = axis(V); Q[m] = np.einsum('ij,njk->nik', np.asarray(R9, F), Q[m]); return T.astype(F), Q, push      # one part of it goes as one thing
    def moved(s, i, T, R, w=None):
        g = s.piece[i]; K = pick(s.K, i); c = s.c3[g][:, None].astype(F); P = np.einsum('nij,nmj->nmi', R[g], K['P'] - c) + c + T[g][:, None]; K = new(K, P=P, N=np.einsum('nij,nmj->nmi', R[g], K['N'])); return K if w is None else new(K, w=K['w'] * np.asarray(w, F)[:, None])
    def __call__(s, t, H, BL, drop=None, fly=.9, view=None, burst=None, late=None, keep=None, ride=None, glow=None):
        """what stands of it at t, and what has just been knocked out. view: (which way we look, in degrees round the vat; how far to either side is still painted); late: {character: how fast it comes out from where it was hit, or (how fast, how much later)}; keep: which pieces at all; ride: (which pieces hold together, how they have turned, about where, where that is now); glow: how much light stands in the cracks round every piece"""
        j = int(np.searchsorted(H, t, side='right')); T, R, push = s.poses(t, H, BL, drop, burst, ride); up = s.first < j; g = s.piece; see = np.ones(len(s.cen), bool) if keep is None else keep.copy(); sm = np.ones(len(g), bool)
        if view is not None: w_ = lambda u: np.abs((np.degrees(u / RW) - view[0] + 180.) % 360. - 180.) < view[1]; see &= w_(s.cen[:, 0]); sm = w_(s.um)
        O = [pick(s.K, s.at_[j][sm[s.at_[j]]])] if len(s.at_[j]) else []; up = up & see; i = s.brk[up[g[s.brk]]]; O.append(s.moved(i, T, R)); i = s.cov[up[g[s.cov]] & (s.stage[s.cov] >= j)]; len(i) and O.append(s.moved(i, T, R)); i = s.coat[up[g[s.coat]] & (s.stage[s.coat] < j)]; len(i) and O.append(s.moved(i, T, R)); i = s.edge[up[g[s.edge]]]; K = s.moved(i, T, R, np.clip(push[g[i]] * 14, .02, 1)) if len(i) else None
        if K is not None and glow is not None: q_ = np.clip((s.kind[i] - 20) / np.where(s.first[g[i]] == ALL, 2., 4.), 0, 1); gl = (np.asarray(glow)[g[i]] * (.02 + .85 * q_ ** 2.6) * (.45 + .9 * s.q[g[i], 2])).astype(F); x = np.minimum(gl * 1.1, 1.)[:, None]; K = new(K, e=K['e'] + gl, a=K['a'] * (1 - x) + F([1., .93, .78]) * x, b=K['b'] * (1 - x) + F([1., .80, .48]) * x)
        K is not None and O.append(K)
        # the pieces that were the character go out into the light, turning
        q = t - np.asarray(H)[np.clip(s.owner, 0, s.NT - 1)]
        for o, sp in (late or {}).items(): sp, dl = sp if isinstance(sp, tuple) else (sp, 0.); q = np.where(s.owner == o, q - dl - np.hypot(s.cen[:, 0] - s.hit[o][0], s.cen[:, 1] - s.hit[o][1]) / sp, q)
        k = see & (s.owner >= 0) & (q > 0) & (q < fly); k0 = see & (s.owner >= 0) & (q <= 0) & (np.asarray(H)[np.clip(s.owner, 0, s.NT - 1)] <= t); i = s.plug[k0[g[s.plug]]]; len(i) and O.append(s.moved(i, T, R))
        if k.any(): hu = np.array([s.hit[o][0] for o in np.clip(s.owner, 0, s.NT - 1)]); hy = np.array([s.hit[o][1] for o in np.clip(s.owner, 0, s.NT - 1)]); x = np.maximum(q, 0)[:, None]; du, dy = s.cen[:, 0] - hu, s.cen[:, 1] - hy; v = s.n * (20 + 34 * s.q[:, :1]) * (1 + .7 * (s.owner == 9))[:, None] / (1 + .16 * np.hypot(du, dy))[:, None] + s.e * (du * 1.6)[:, None] + np.array([0, 1., 0]) * (dy * 1.4 + 2.)[:, None] + s.r[:, :3] * 1.2; Tq = v * (1 - np.exp(-x * 1.3)) / 1.3 + np.array([0, -7., 0]) * x * x; Rq = axis(s.r[:, 3:6] * x * 5.); i = s.plug[k[g[s.plug]]]; O.append(s.moved(i, Tq.astype(F), Rq))
        return O
@hold
def wall(): os.path.exists(FILE) or bake(); return Wall()      # the first time it works for some minutes
@hold
def shell_(): return Wall(FILE2, True)
if __name__ == '__main__': bake()
if __name__ == '__main__' and 'out' in sys.argv: bake(-28.27, 28.27, .0, H0, .03, TILE2, HIT2, H0 / 26, FILE2, big=5.0, small=0, reach_=6.4, wd=.64, far=(2.6, 2.6), sd=420, fat=(.95, .66, .95, .95), rest=None)
