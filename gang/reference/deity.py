# -*- coding: utf-8 -*-
"""somebody who is prayed to: he sits, his legs crossed, on a flower, and the cloth hangs in folds from one shoulder to the other, ring under ring. painted fold by fold; where the head should be there is a socket"""
from stage import *
UP_ = np.array([0, 1., 0])
DEEP, RED_, FIRE_, GOLD_, PALE = rgb('#4a0408', '#6a060a'), rgb('#a00c0a', '#c81a0a'), rgb('#f05a08', '#ff7a10'), rgb('#ffac1e', '#ffc23a', '#ff9c0c', '#ffb428'), rgb('#ffe48a', '#fff2c0')
def folds(S, nf, seed=0, m=9, cut=0., amp=.05, fat=1., lo=0., hi=1., ends=1., glint=.5):
    """cloth. S(u, v) -> places and which way is out; u runs along a fold (-1 .. 1), v from fold to fold (0 .. 1). every fold: a bottom in the dark, a flank, a back that catches the light, and on some of them a thin edge that catches more"""
    r = rng([seed, 41]); O = []; u = np.linspace(-1, 1, m)[None] * (1 - cut); v0 = lo + (hi - lo) * (np.arange(nf) + .5) / nf; dv = (hi - lo) / nf
    for dvv, off_, w, C, k, h in ((.0, -.25, .86, DEEP, 1, .10), (.36, .05, .34, RED_, 1, .3), (.17, .50, .40, FIRE_, 1, .35), (-.10, 1., .44, GOLD_, 2, .45), (-.22, 1.2, .13, PALE, 2, .5)):
        for j in range(k):
            on = np.ones(nf, bool) if C is not PALE else r.random(nf) < glint
            half = u if k == 1 else (u[:, :] * .5 + (-.5 if j == 0 else .5) * (1 - cut)) * (1 + .03 * r.normal(size=(nf, 1))); vv = np.clip(v0[:, None] + dv * (dvv + .10 * r.normal(size=(nf, 1)) * (C is not DEEP)) + 0 * half, 0, 1); hu = np.broadcast_to(half, vv.shape); P, N = S(hu, vv); P2, _ = S(hu, np.clip(vv + dv * .5, 0, 1.02)); P1, _ = S(hu, np.clip(vv - dv * .5, -.02, 1)); gap = np.linalg.norm(P2 - P1, axis=-1); wd = gap * w * fat * (.80 + .4 * r.random((nf, 1))) * (1 - (1 - ends) * np.abs(hu) ** 3); P = P + N * (amp * off_ * np.minimum(gap / .10, 1.3))[..., None]; O.append(ink(P[on].astype(F), N[on].astype(F), wd[on], h=h, a=any_of(C, int(on.sum()), r), b=any_of(C if C is not GOLD_ else np.concatenate([GOLD_, PALE[:1], FIRE_[1:]]), int(on.sum()), r), seed=seed * 9 + j + int(100 * w), g=.10))
    return cat(*O)
def tube(C, R, squash_=1.):
    """a limb inside the cloth. C: the places it runs through, R: how thick there -> S(u, v): u round it (0 towards whoever looks, and up), v along it"""
    C, R = np.asarray(C, float), np.asarray(R, float); T_ = np.linspace(0, 1, len(C)); q = np.linspace(0, 1, 60); D = np.array([path(x, [(a, tuple(c)) for a, c in zip(T_, C)]) for x in q]); rr = np.interp(q, T_, R); tg = nz(np.gradient(D, axis=0)); f = nz(np.array([0, .55, 1.])); a = nz(f - tg * (tg @ f)[:, None]); b = np.cross(tg, a)
    def S(u, v, skew=0., wrap=2.0):
        v = np.clip(v + skew * u, 0, 1); i = lambda A: np.stack([np.interp(v, q, A[:, k]) for k in range(3)], -1); th = u * wrap; n = i(a) * np.cos(th)[..., None] + i(b) * np.sin(th)[..., None]; r_ = np.interp(v, q, rr)[..., None]; return i(D) + n * r_ * np.array([1, squash_, 1]), nz(n)
    return S
def chest(u, v):
    """from shoulder to shoulder, hanging down in front, lower every time"""
    u, v = np.asarray(u, float), np.clip(np.asarray(v, float), 0, None); ys = .66 - .66 * v ** 1.5; yc = .40 - 1.16 * v; y = ys - (ys - yc) * (1 - np.abs(u) ** 2.3); W = np.interp(y, [-.95, -.4, 0., .35, .60, .70], [.60, .53, .55, .64, .66, .50]); D = np.interp(y, [-.95, -.4, 0., .35, .60, .70], [.50, .47, .42, .36, .26, .20]); th = u * 1.62; n = np.stack([np.sin(th) / W, .25 * np.clip(y, -.2, .7) + 0 * th, np.cos(th) / D], -1); return np.stack([W * np.sin(th), y, D * np.cos(th)], -1), nz(n)
def fall_(u, v):
    """what lies over the edge of the flower, in front"""
    u, v = np.asarray(u, float), np.asarray(v, float); x = .92 * u * (1 - .12 * v); y = -1.17 - .52 * v * (1 - .55 * np.abs(u) ** 1.8) + .03 * np.sin(u * 13.) * v; z = 1.02 + .10 * v - .42 * u * u + .035 * np.cos(u * 13.) * v; return np.stack([x, y, z], -1), nz(np.stack([.55 * u - .35 * np.sin(u * 13.) * v, .30 + 0 * u, 1. + 0 * u], -1))
def petals(n, rx, rz, y, l, up, w, seed, C, C2, a0=0., k=5):
    """a ring of petals round an oval, each a few pulls from its foot to its tip"""
    r = rng([seed, 7]); a = np.repeat((np.arange(n) + a0) / n * 6.2832, k); s_ = np.tile(np.linspace(-1, 1, k), n); a = a[np.cos(a) > -.35] if False else a; o = np.stack([np.sin(a), 0 * a, np.cos(a)], 1); t = np.stack([np.cos(a), 0 * a, -np.sin(a)], 1); foot = o * [rx, 0, rz] + UP_ * y; q = np.linspace(0, 1, 9)[None, :, None]; ln = l * (1 - .22 * s_ ** 2) * (1 + .06 * r.normal(size=len(a))); d = nz(o + UP_ * up); belly = np.sin(q * math.pi * .8); P = foot[:, None] + d[:, None] * q * ln[:, None, None] + o[:, None] * (.10 * belly - .06 * q ** 3) + t[:, None] * (s_ * w)[:, None, None] * (.55 + .75 * np.sin(q * math.pi * .85) - .95 * q ** 2.6); N = nz(o[:, None] * 1. + t[:, None] * (s_ * .5)[:, None, None] + UP_ * (.35 * (up > 0) - .1)); c = ramp(C, np.clip(.62 - .22 * np.abs(s_) + .1 * r.normal(size=len(a)), 0, 1)); return ink(P.astype(F), np.broadcast_to(N, P.shape).astype(F), (w * .36)[:, None] * np.array([.7, .95, 1.1, 1.2, 1.2, 1.1, .95, .7, .4])[None] if np.ndim(w) else w * .36 * np.array([.7, .95, 1.1, 1.2, 1.2, 1.1, .95, .7, .4])[None] * np.ones((len(a), 1)), h=.35, a=c, b=ramp(C2, r.random(len(a))), seed=seed, g=.12)
def lump(c, R, C, n=60, seed=0, **q):
    """something rounded: hands, feet"""
    K = ball((0, 0, 0), 1., C, n, seed); P = K['P'] * np.asarray(R, F) + np.asarray(c, F); N = nz(K['N'] / np.asarray(R, F)); K = new(K, P=P.astype(F), N=N.astype(F), w=K['w'] * F(float(np.mean(R)))); return finer(K, 9)
SKIN = rgb('#ffc24a', '#ffd676', '#ffe9a8', '#ffb030')
@hold
def seated():
    O = [folds(chest, 13, seed=1, amp=.075, ends=.6)]
    # the collar: thick, where all of it hangs from
    P, N = chest(np.linspace(-1, 1, 9)[None], np.array([[.0]]));
    for j, (dy, w, c, o_) in enumerate(((0., .085, GOLD_[1], .10), (-.055, .040, RED_[1], .08), (.045, .030, PALE[1], .13))): O.append(ink((P + UP_ * dy + N * o_).astype(F), N.astype(F), np.full((1, 9), w), h=.5, a=c, b=FIRE_[1], seed=50 + j, g=.1))
    sh = lump((0, .60, -.02), (.62, .17, .25), RED_, 40, 3); O.append(sh)
    for s in (-1, 1):
        A = tube([(s * .60, .52, .02), (s * .84, .02, .08), (s * .90, -.42, .22), (s * .60, -.68, .56), (s * .24, -.72, .76)], [.20, .24, .23, .19, .13]); O.append(folds(lambda u, v, A=A: A(u, v, .07, 1.9), 13, seed=5 + s, amp=.06, ends=.5))
        L = tube([(s * .30, -.86, .16), (s * .86, -.98, .42), (s * 1.44, -1.10, .46), (s * 1.10, -1.16, .84), (s * .42, -1.12, 1.02 + .04 * s), (-s * .30, -1.06, .98 + .10 * s)], [.32, .34, .27, .25, .21, .12], .86); O.append(folds(lambda u, v, L=L, s=s: L(u, v, -.055 * s, 1.75), 19, seed=8 + s, amp=.07, ends=.5))
        O.append(lump((-s * .46, -1.02 + .02 * s, 1.02 + .10 * s), (.24, .09, .12), SKIN, 40, 12 + s))
        for k in range(5): O.append(lump((-s * (.66 + .012 * k), -1.05 + .02 * s + .036 * k, 1.05 + .10 * s - .012 * k), (.05, .024 + .004 * (k == 4), .035), SKIN[1:3], 8, 20 + k))
    O.append(lump((0, -.80, .80), (.34, .10, .17), SKIN, 60, 31)); O.append(lump((0, -.70, .82), (.32, .09, .15), SKIN, 60, 32))
    for s in (-1, 1): q = np.linspace(-.5, .5, 9)[None]; y = np.arange(4)[:, None] * .035 - .78 + .10 * (s > 0); O.append(ink(np.stack([s * .06 + q * .40 + 0 * y, y + .02 * np.cos(q * 3), .965 + .02 * np.cos(q * 3) - .03 * np.abs(y + .74)], -1).astype(F), (0, .2, 1.), np.full((4, 9), .017), h=.5, a=SKIN[1:3][[0, 1, 0, 1]], b=PALE[0], seed=36 + s)); O.append(ink(np.stack([s * (.02 + .15 * (q + .5)), -.62 + .06 * np.sin((q + .5) * 3.1), .90 + 0 * q], -1).astype(F), (0, .3, 1.), np.full((1, 9), .030), h=.5, a=SKIN[2], b=PALE[1], seed=38 + s))
    O.append(folds(fall_, 7, seed=14, amp=.06, ends=.6))
    # the flower
    PK, PK2 = rgb('#3a0014', '#8a0038', '#e0107e', '#ff6ab0', '#ffc4dc'), rgb('#ff9ac8', '#ffe0ee', '#ffffff', '#ff4a9a')
    O += [petals(17, 1.52, .92, -1.72, .52, 1.1, .27, 61, PK, PK2), petals(17, 1.42, .84, -1.70, .62, 1.9, .27, 62, PK, PK2, .5), petals(17, 1.46, .88, -1.74, .50, -1.15, .27, 63, PK[::1], PK2, .25)]
    # the socket
    for i in range(6): y = .66 + .055 * i; th = np.linspace(-1.75, 1.75, 9)[None]; O.append(ink(np.stack([(.25 - .012 * (i % 2)) * np.sin(th), y + 0 * th, .10 + (.25 - .012 * (i % 2)) * np.cos(th)], -1).astype(F), np.stack([np.sin(th), 0 * th, np.cos(th)], -1).astype(F), np.full((1, 9), .030), h=.6, a=rgb('#26262c') if i % 2 else rgb('#8c8c96'), b=rgb('#c8c8d2') if i % 2 == 0 else rgb('#3a3a42'), seed=80 + i))
    return cat(*[finer(k, 9) if k['P'].shape[1] != 9 else k for k in O if k is not None])
