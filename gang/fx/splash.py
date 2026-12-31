# -*- coding: utf-8 -*-
"""飞溅：一锅颜料，唱到哪个字，那个字就从里面溅起来，在空中停一下，颜料还顺着笔画流，然后落回去"""
from .base import *
def splash(t0, t1, words=None, cols=None, pool=None, back=(*rgb('#f4efe2'), .55), hang=None, size=3.05, rise_=.30):
    """cols: 字的颜料，一套颜色，或者每个字一套；pool: 锅里的颜料；back: 底色；hang: 每个字停多久（默认停到下一个字，字多时最多 1.6 秒）"""
    W = words_(words, t0, t1, 12); n = len(W); T = [t for _, t in W]; MIX = np.stack([RD, OR, MG, YE, GR, RD, VI, OR, MG, PK]) * F(.80); CL = (lambda i: MIX) if cols is None else (lambda i: np.atleast_2d(cols[i % len(cols)] if isinstance(cols, (list, tuple)) else cols)); PO = VIVID if pool is None else np.atleast_2d(pool)
    q = rows(max(n, 1), 4); one = n <= 1; sz = size * (1. if n <= 2 else .82 if n <= 4 else .66); P = []
    for j, c in enumerate(q): P += [((i - (c - 1) / 2) * sz * 1.10, .42 * sz + (len(q) - 1 - j) * sz * 1.12 + .38 * size * .45, -.9 * (len(q) - 1 - j)) for i in range(c)]
    wide = max(max(q) * sz * 1.10, 3.2); high = P[0][1] + .6 * sz if P else 3.; A1, HG = [t + .06 for t in T], []
    for i, t in enumerate(T): nx = T[i + 1] if i + 1 < n else t1 - .35; HG.append(min(t + (hang if hang else max(min(t1 - .45 - t, 3.6) if n <= 4 else min(nx - t + .5, 1.6), .35)), t1 - .12))
    TAU = [SP.clock(a + .02, max(h, a + .2), .15) for a, h in zip(A1, HG)]
    @hold
    def flow(i): return SP.Flow(W[i][0], 2600 if n <= 2 else 1700 if n <= 4 else 1100, seed=7 + i, wild=.45, fat=1.10, ln=.20, w=.027 if n <= 4 else .032, thick=.11, cols=CL(i), mix_=.13)
    @hold
    def drops(i, m=760): r = rng(27 + i); a = r.random(m) * 6.283; v = 1.0 + 4.6 * r.random(m) ** 1.5; C_ = np.concatenate([CL(i), PO]); return np.stack([np.cos(a) * .3, 0 * a, np.sin(a) * .3], 1), np.stack([np.cos(a) * v, 2.6 + 5.6 * r.random(m) ** .8, np.sin(a) * v], 1).astype(F), .010 + .055 * r.random(m) ** 3, any_of(C_, m, r) * F(.85), any_of(C_, m, r) * F(.7), r.uniform(.03, .10, m)
    def soup(t, R=9.):
        """锅里的颜料一圈圈转，谁溅起来，那儿就有一道圈推出去"""
        m = 560; r = rng(61); rr = R * np.sqrt(np.linspace(.0008, 1, m)); a = np.arange(m) * 2.39996 + (t - t0) * .9 * (1.35 - rr / R); s = np.linspace(-.5, .5, 9)[None] * np.minimum(2.6 / (rr + .7), 1.5)[:, None]; aa = a[:, None] + s; R_ = rr[:, None] * (1 + .02 * np.sin(aa * 3 + rr[:, None])); X, Z = np.cos(aa) * R_, np.sin(aa) * R_; Y = .035 * np.sin(aa * 3 + rr[:, None] * 2.1 - t * 6) + .03 * np.sin(rr[:, None] * 4 - t * 8)
        for (x, _, z), ta, h in zip(P, T, HG):
            for tk, am in ((ta - rise_ + .06, .34), (h + .30, .26)):
                e = t - tk
                if 0 < e < 1.6: d = np.hypot(X - x, Z - z); Y = Y + am * math.exp(-e / .5) * np.exp(-((d - .5 - 4.6 * e) / (.35 + .5 * e)) ** 2)
        gy = np.gradient(Y, axis=1); N = nz(np.stack([.25 * np.cos(aa), 1 + 0 * aa, .25 * np.sin(aa)], -1) - np.stack([0 * gy, 2. * gy, 0 * gy], -1)); b = PO[(np.floor(a / 6.2832 * 3.3 + rr * .55 + r.normal(size=m) * .35).astype(int)) % len(PO)]; return ink(np.stack([X, Y - .05 * r.random(m)[:, None], Z], -1).astype(F), N.astype(F), r.uniform(.16, .34, m) * (.55 + .5 * rr / R), h=.45, a=b, b=any_of(PO, m, r), seed=62, g=.08)
    @hold
    def bowl(): return cat(finer(lip(9.05, .42, MILK, .05, seed=3, C2=rgb('#cfc9bc', '#f4efe4')), 9))
    first = min(T) if T else t0; w0 = max(first - t0, .01)
    def fn(t):
        q_, k = last(T, t); x = ss(0, 1, (t - t0) / (t1 - t0)); up = ss(first - rise_ - .15, first + .12, t); end = ss(t1 - .40, t1, t); D = max(wide / 2 / (16 / 9 * .344), high / 2 / .344 * .92) * 1.16 + 1.; yaw = math.radians(-14 + 30 * x); el = math.radians(62 - 52 * up + 10 * end); A = np.array([0, .1 + (high * .47 - .1) * up - .5 * end, 0]); E = A + (D + 2.2 * (1 - up) - .9 * x) * np.array([math.sin(yaw) * math.cos(el), math.sin(el), math.cos(yaw) * math.cos(el)]); K = [soup(t), bowl()]; R = rot(yaw * .45)[0]
        for i in range(n):
            a, h = A1[i], HG[i]; b = a - rise_
            if t <= b: continue
            fl = flow(i); at = np.array(P[i], float); tau = TAU[i]; run = 1.3 * (t - b) if t < a else 1.3 * rise_ + 3.4 * tau(t); G, ff, un = SP.rising(fl, t, b, a, sz, tuple(at), (at[0], 0, at[2]), run=run, R=R, foot=.34, fall=h, g=15., floor_=0.)
            if ff.max() > 1e-3: K.append(SP.as_ink(fl, G, ff, sz, eye=E, face=.35, h=.6, g=.08, seed=3 + i))
            qc = (t - b if t < a else rise_ + tau(t)) + max(t - h, 0) * .5; k_ = sz / 3.05; C1 = CL(i); K.append(SP.crowned(qc, (at[0], .02, at[2]), 1.02 * k_, .62 * k_, 60, C1, E, seed=2 + i, w=.034 * k_, life=1.25)); K.append(SP.crowned(qc - .06, (at[0], .02, at[2]), .52 * k_, .80 * k_, 36, C1[::-1] * F(.8), E, seed=3 + i, w=.030 * k_, life=1.15, lean=.5)); st = ss(a - .06, a + .20, t) * (1 - ss(h - .05, h + .22, t))
            if st > .01: Q, w_, c_ = SP.threads(fl, G, (at[0], 0, at[2]), 48, 7.1 + tau(t) * 3, 3 + i, w=.0085, size=sz, sag=.07, foot=.70, low=.5); K.append(ink(Q, facing(Q, E), w_ * st, h=.8, a=c_, b=c_ * F(.6), seed=9 + i))
            qs = rise_ + tau(t) if t > a else t - b; P0, V, w, ca, cb, tl = drops(i, 760 if n <= 4 else 380); y = V[:, 1] * qs - 4.5 * qs * qs; m = np.nonzero(y > -.05)[0]
            if len(m): K.append(streak(thrown(P0[m] + at.astype(F) * F([1, 0, 1]), V[m] * F(.6 + .4 * k_), 9., .5), qs, tl[m] * (.35 + .65 * (1 - ss(a, a + .2, t) + ss(h, h + .15, t))), E, w[m], a=ca[m], b=cb[m], seed=14 + i, h=.6, i=m))
        f = math.exp(-max(q_, 0) / .08) if k >= 0 else 0.; cam = shook(rolled(look(E, A, fov=38., ap=.02, fd=float(np.linalg.norm(E - np.array([0, high * .5, 0])))), 3 * math.sin((t - t0) * 1.1) - 6 * f * (-1) ** max(k, 0)), shake(t, [a - .03 for a in A1], a=.09, tau=.14)); s = D / 8.
        return dict(cam=cam, lamps=[key(np.array([-4.6, 6.2, 6.4]) * s, (0, 1.2, 0), 620 * s * s * (1 + .7 * f), .5 * s), lamp(np.array([6., 3., -5.]) * s, to=(0, 1, 0), w=.5 * s, h=2. * s, e=90., mir=0, hard=1), bar(np.array([5.6, 3.4, 4.6]) * s, (0, 1.4, 0), .5 * s, 3.6 * s, 5.), bar((0, 6. * s, 3. * s), (0, 0, 0), 4. * s, .4 * s, 6.), lamp((0, 9. * s, 0), to=(0, 0, 0), w=4. * s, h=4. * s, e=1.6, mir=0)], ink=K, bg=back, far=(90., 14.), vig=.15, floor=None)
    return shot(t0, t1, fn)
