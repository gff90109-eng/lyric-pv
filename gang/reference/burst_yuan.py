# -*- coding: utf-8 -*-
"""what becomes of the wall when it goes: slabs as big as rooms that come apart in the air, and three plates with writing on the side that nobody inside ever saw"""
from gang import *
from rig import keys
import crack_yuan as CR
RV = CR.RW; UPV = np.array([0, 1., 0])
def tempo(K, dt=.004):
    """how time runs in there: K = [(real second, how fast it goes)] -> t -> seconds gone by since the first"""
    T = np.arange(K[0][0], K[-1][0] + .6, dt); v = np.interp(T, [k[0] for k in K], [k[1] for k in K]); q = np.ones(9) / 9; v = np.convolve(np.pad(v, 4, 'edge'), q, 'valid'); c = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * dt)]); return lambda t: float(np.interp(t, T, c))
# ---- slabs: what broke along the big lines stays together for a while, and lets go of its pieces one by one
@hold
def slabs():
    """-> which slab each piece is in; of every slab: its middle, and how all of it is thrown"""
    W = CR.wall(); r = rng(421); u, y, A = W.cen.T; g = np.stack(np.meshgrid(np.arange(-23, 71.2, 8.1) + 4., (1.2, 7.4, 14.2, 20.4)), -1).reshape(-1, 2); g = g + r.normal(size=g.shape) * [1.9, 1.5]; q = np.stack([u + 1.1 * np.sin(y * .7 + 1.), y + .8 * np.sin(u * .6)], 1); k = np.linalg.norm(q[:, None] - g[None], axis=2).argmin(1); ids, k = np.unique(k, return_inverse=True); m = len(ids); wt = np.bincount(k, A, m); C = np.stack([np.bincount(k, A * W.c3[:, i], m) / wt for i in range(3)], 1); a = np.arctan2(C[:, 0], -C[:, 2]); n = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); e = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); z = np.sqrt(wt)
    V = n * (10. + 19. * r.random(m))[:, None] + UPV * (6. + 11. * r.random(m) + .55 * (C[:, 1] - 8.))[:, None] + e * (r.normal(size=m) * 4.)[:, None]; J = n * (2.0 + 3.4 * r.random(m))[:, None] + UPV * (.16 * (C[:, 1] - 7.))[:, None]; da = (np.degrees(a) + 7. + 180.) % 360. - 180.; part_ = np.clip(1 - np.abs(da) / 62., 0, 1) ** .6; V += e * (np.where(da >= 0, 1., -1.) * part_ * (15. + 9. * r.random(m)))[:, None] - UPV * (part_ * 5.)[:, None]; O = e * (r.choice([-1, 1], m) * r.uniform(.5, 1.9, m))[:, None] + r.normal(size=(m, 3)) * .55
    N = len(k); sz = W.size; s0 = np.where(r.random(N) < np.clip(1.25 - .42 * sz, .08, 1.), .02 + .95 * r.random(N) ** 1.2, 1e9); o = nz(W.c3 - C[k] + r.normal(size=(N, 3)) * .4); X = (o * (2. + 5. * r.random(N))[:, None] + r.normal(size=(N, 3)) * 2.2) / (.55 + .35 * sz)[:, None]; S = r.normal(size=(N, 3)) * (3.4 / (.55 + .45 * sz))[:, None]; stays = (y < .9) & (r.random(N) < .72)
    return k, C, V, J, O, s0, X, S, stays
def flight(q, S):
    """q: seconds since it went, S: seconds as they run in there -> how far each piece has gone, how it has turned"""
    W = CR.wall(); k, C, V, J, O, s0, X, Z, stays = slabs(); b = 1 - math.exp(-max(q, 0) / .050); ang = O * (.10 * b + S); R = axis(ang); rel = W.c3 - C[k]; T = np.einsum('nij,nj->ni', R[k], rel) * (1 + .035 * b + .06 * S) + C[k] - W.c3 + (J * b + V * S)[k] - UPV * (13. * S * S); d = np.maximum(S - s0, 0)[:, None]; T = T + X * d; Q = ang[k] + Z * d; return np.where(stays[:, None], 0., T), np.where(stays[:, None], 0., Q)
# ---- plates
TH = 1.15
def field(x, y, f, seed):
    r = rng([seed, 77]); o = 0 * x
    for _ in range(4): a = r.random() * 6.283; w = f * r.uniform(.6, 1.5) * 6.283; o = o + np.sin(w * (x * np.cos(a) + y * np.sin(a)) + r.random() * 6.283)
    return o / 2.4
def torn(P, k=1.): x, y = P.T; return P + k * (.20 * np.stack([field(x, y, .16, 1), field(x, y, .16, 2)], 1) + .075 * np.stack([field(x, y, .75, 3), field(x, y, .75, 4)], 1) + .025 * np.stack([field(x, y, 2.6, 5), field(x, y, 2.6, 6)], 1))      # the same place goes the same way on both sides of a crack
def cut(P, n, c):
    """what of a polygon lies on this side of a line"""
    O = []; d = P @ n - c
    for i in range(len(P)):
        a, b, da, db = P[i - 1], P[i], d[i - 1], d[i]
        if da * db < 0: O.append(a + (b - a) * (da / (da - db)))
        if db <= 0: O.append(b)
    return np.array(O).reshape(-1, 2)
def dense(P, s=.07): Q = np.concatenate([P, P[:1]]); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T)) + 1e-9 * np.arange(1, len(P) + 1)]); q = np.arange(0, d[-1], s); return np.stack([np.interp(q, d, Q[:, 0]), np.interp(q, d, Q[:, 1])], 1)
def scan(Q, y): a, b = Q, np.roll(Q, -1, 0); m = (a[:, 1] <= y) != (b[:, 1] <= y); x = np.sort(a[m, 0] + (y - a[m, 1]) / (b[m, 1] - a[m, 1]) * (b[m, 0] - a[m, 0])); return x[:len(x) // 2 * 2].reshape(-1, 2)
def onto(x, y, off): a = x / RV; q = RV + off; return np.stack([np.sin(a) * q, y + 0 * a, np.cos(a) * q - RV], -1), np.stack([np.sin(a), 0 * a, np.cos(a)], -1)
def hatch(Q, step, off, w, ca, cb, side, seed, up=False, ln=(1.2, 3.6), h=.4, g=.2, e=0., ex=.04, m=7):
    """rows of paint over a piece, ended at its edge"""
    r = rng([seed, 5]); Z = Q[:, ::-1] if up else Q; P, C = [], []
    for y in np.arange(Z[:, 1].min() + step * r.random(), Z[:, 1].max(), step):
        for x0, x1 in scan(Z, y):
            if x1 - x0 < .10: continue
            k = max(1, int(round((x1 - x0) / r.uniform(*ln)))); c = np.linspace(x0 - ex, x1 + ex, k + 1); c[1:-1] += r.uniform(-.3, .3, k - 1) * (x1 - x0) / k
            for a, b in zip(c[:-1], c[1:]): q = np.linspace(a - .12 * (a > x0), b + .12 * (b < x1), m); yy = y + .05 * step * np.sin(q * 3 + r.random() * 6.28) + r.normal() * .06 * step; P.append(np.stack([yy, q], 1) if up else np.stack([q, yy], 1))
    if not P: return None
    P = np.stack(P); n = len(P); X, N = onto(P[..., 0], P[..., 1], off + r.normal(size=n)[:, None] * .012); return ink(X.astype(F), (N * side).astype(F), w * r.uniform(.85, 1.15, n), h=h, a=ca(P[:, m // 2], n, r), b=cb(P[:, m // 2], n, r), seed=seed, g=g, e=e)
STRATA = rgb('#1c1a20', '#7a1cd8', '#f0107a', '#ff5a0a', '#ffd400', '#0cc060', '#ff2a10', '#ff9a00', '#3a0a9a', '#e0108a')
def rim(Q, seed, L=10):
    """its broken edge: coat upon coat, as thick as they are"""
    r = rng([seed, 6]); s_ = ((Q[:, 0] * np.roll(Q[:, 1], -1) - np.roll(Q[:, 0], -1) * Q[:, 1]).sum() > 0); Q = Q if s_ else Q[::-1]; Z = np.concatenate([Q, Q, Q[:2]]); n0 = len(Q); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Z, axis=0).T))]); full = d[n0]; tg = np.gradient(Z, axis=0); tg = tg / (np.linalg.norm(tg, axis=1, keepdims=True) + 1e-9); O = []
    for l in range(L):
        off = -.04 - (TH - .06) * l / (L - 1); k = max(4, int(full / r.uniform(.8, 1.3))); c = np.sort((np.arange(k) + r.random(k) * .6) / k * full); ln = np.diff(np.concatenate([c, [c[0] + full]])) + .10; q = c[:, None] + ln[:, None] * np.linspace(0, 1, 5)[None]; x, y, tx, ty = (np.interp(q, d, v) for v in (Z[:, 0], Z[:, 1], tg[:, 0], tg[:, 1])); nx, ny = ty, -tx; i_ = (.05 * np.sin(q * 2.1 + l * 1.7) + .035 * np.sin(q * 5.3 + l * 2.9) - .02) * (l > 0); X, _ = onto(x + nx * i_, y + ny * i_, off + .02 * np.sin(q * 3 + l)); a = x / RV; N = np.stack([nx * np.cos(a), ny, -nx * np.sin(a)], -1); col = STRATA[np.where(r.random(k) < .82, l, r.integers(1, 10, k)) % 10]; O.append(ink(X.astype(F), N.astype(F), (TH / L * .62) * r.uniform(.8, 1.25, k), h=.5, a=col * r.uniform(.7, 1.1, k)[:, None], b=any_of(STRATA[1:], k, r) * F(.7), seed=seed + 20 + l, g=.25, e=.0 if l == 0 else .10))
    return cat(*O)
def parts_(K, m):
    """every stroke in m short ones that lie end to end"""
    K = finer(K, 4 * m + 1); u0, u1 = K['uv'].T; return cat(*[new(K, P=K['P'][:, 4 * j:4 * j + 5], N=K['N'][:, 4 * j:4 * j + 5], w=K['w'][:, 4 * j:4 * j + 5], uv=np.stack([u0 + (u1 - u0) * j / m, u0 + (u1 - u0) * (j + 1) / m], 1).astype(F), i=K['i'] * 16 + j) for j in range(m)])
@hold
def plate(c, seed, size=7.2, R=5.0, n=5, fat=1.22, stretch=(1., 1.), white=rgb('#ffffff', '#fbfaf6', '#f0f1f5'), wild=.36):
    """a piece of the vat with a character on its outer side, cracked through. -> [(strokes, middle of this piece)], x to the right, y up, z outwards"""
    r = rng([seed, 9]); k = 7; a = (np.arange(k) + r.uniform(-.28, .28, k)) / k * 6.2832; q = R * np.where(np.arange(k) % 2 == 0, r.uniform(1.14, 1.36, k), r.uniform(.90, 1.04, k)); B = np.stack([np.cos(a) * q * stretch[0], np.sin(a) * q * stretch[1]], 1); b = (np.arange(n) + r.uniform(-.2, .2, n)) / n * 6.2832 + r.random() * 6; S = np.stack([np.cos(b), np.sin(b)], 1) * (R * r.uniform(.42, .62, n))[:, None]; S[0] *= .25; G = parts_(turn(glyph(c, seed, a=white[0], b=white[2], h=.34, wild=wild, fat=fat, g=.40), None, (0, 0, 0), size), 9); gm = mid(G); own = np.linalg.norm(gm[:, None, :2] - S[None], axis=2).argmin(1); O = []
    X, N = onto(G['P'][..., 0], G['P'][..., 1], .10 + G['P'][..., 2] * .9); G = new(G, P=X.astype(F), N=nz(N + G['N'] * F([.6, .6, 0])).astype(F), a=any_of(white, len(gm), r))
    dark = rgb('#060507', '#0a090c', '#141217', '#1c1a20', '#0a090c'); lite = rgb('#1c1a20', '#2c2a31', '#3a383f', '#55525a', '#141217'); V_ = VIVID[[0, 2, 3, 4, 5, 8, 9]]
    for i in range(n):
        P = B
        for j in range(n):
            if j != i: v = S[j] - S[i]; P = cut(P, v, (S[j] @ S[j] - S[i] @ S[i]) / 2)
            if len(P) < 3: break
        if len(P) < 3: continue
        Q = torn(dense(P)); sd = seed * 40 + i; pc = lambda p, n, r: any_of(dark, n, r); lc = lambda p, n, r: any_of(lite, n, r); vc = lambda p, n, r: V_[((p[:, 0] * .35 + p[:, 1] * .55 + r.normal(size=n) * .5) % 7).astype(int)] * F(.62); vd = lambda p, n, r: any_of(V_, n, r) * F(.5); kc = lambda p, n, r: any_of(rgb('#0a090c', '#1c1a20'), n, r)
        K = [hatch(Q, .42, 0., .30, pc, lc, 1, sd, h=.45, g=.44), hatch(Q, .46, -.16, .30, kc, kc, 1, sd + 1, up=True), hatch(Q, .38, -TH, .25, vc, vd, -1, sd + 2, h=.5, g=.3), hatch(Q, .46, -TH + .16, .30, vd, vd, -1, sd + 3, up=True), rim(Q, sd)]; m = own == i
        if m.any(): K.append(pick(G, m))
        K = cat(*[finer(x, 5) for x in K if x is not None]); c_ = Q.mean(0); O.append((K, np.append(onto(c_[0], c_[1], -TH / 2)[0], 0)[:3]))
    return O
def placed(PL, M, at, gap=0., own=None, s=1., seed=0):
    """the plate as it hangs there: M its axes, at its middle. gap: how far its pieces have drifted apart; own: how much each has turned by itself"""
    r = rng([seed, 13]); O = []
    for K, c in PL:
        d = nz(c * [1, 1, .2] + r.normal(size=3) * .2) * gap * r.uniform(.6, 1.5) + np.array([0, 0, 1.]) * r.normal() * gap * .5; R = axis(r.normal(size=3) * ((own if own is not None else gap * .35) * .6))[0]; O.append(turn(turn(K, R, tuple(d), 1., at=tuple(c)), M, tuple(at), s))
    return O
