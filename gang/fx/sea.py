# -*- coding: utf-8 -*-
"""海：头一个字从海里站起来，后面的被风从前一个字身上吹出去，一个比一个远、比一个淡"""
from .base import *
BLUE = rgb('#010410', '#03103a', '#0726a0', '#0b46e6', '#1f86ff', '#7cc8ff', '#eaf7ff'); FOAM = rgb('#ffffff', '#f4fbff', '#d6ecff'); CALM = [(1.35, 17., .50, 4.4, 0.), (1.9, 9.1, .26, 3.4, 1.), (1.0, 5.3, .13, 2.6, 2.), (2.3, 2.9, .06, 1.9, 3.)]
OC = Sea(((40., 30., 1.15, .27, 3600), (150., 110., 4.0, .85, 2800), (760., 520., 17., 3.3, 2400)), seed=12)
def burst_(t, t_, at, n, seed, col, v=(4., 14.), ax=(0, 1, .4), sp=.8, g=11., w=(.03, .16), life=1.1, eye=(0, 5, 16)):
    q = t - t_
    if q <= 0 or q > life: return None
    r = rng([seed, 504]); return streak(thrown(np.asarray(at, F) + r.normal(size=(n, 3)) * [1.4, .8, .3], cone(n, r, ax, sp, v), g, 1.1), q, r.uniform(.03, .09, n), eye, r.uniform(*w, n) * (1 - q / life) ** .6, a=any_of(col, n, r), b=any_of(col, n, r), seed=seed, h=.4)
@hold
def heaven(k=0, C=None): H = dome((0, 0, 0), (0, -1), rgb('#ffffff', '#f6faff', '#e6f0fb', '#ffffff', '#d4e5f8') if C is None else np.atleast_2d(C), seed=4 + k, lum=lambda x, u: .10 + u * .85, slope=.10, bow=.05, wide=420., D=330., h0=-10., h1=230., ln=46., w=7.5, n=900, jit=.22); H['e'][:] = .42; return H
def sea(t0, t1, words=None, water=None, sky=None, wind=(15., 2.2, -9.), afloat=('Television_01', 'rubber_duck_toy'), let_go=None):
    """water: 水从深到亮的七种颜色；sky: 天的颜色；afloat: 漂在近处的东西（扫描件的名字）；let_go: 什么时候字塌回海里（默认快结束时）"""
    WT = BLUE if water is None else np.atleast_2d(water); W = words_(words, t0, t1, 7); n = len(W); T = [t for _, t in W]; WIND = np.array(wind, float); LG = t1 - .55 if let_go is None else let_go; look_t = (T[-1] + LG) / 2 if T else (t0 + t1) / 2
    dc = np.array([1., .82, .71, .60, .54, .50, .46])[:max(n, 1)]; k = min(1.72 / (dc.sum() * 9 / 8 * 1.06), .62); hs = dc * k; w_ = hs * 9 / 8 * 1.07; x = np.cumsum(w_) - w_ / 2 - w_.sum() / 2; ds = 44. * np.array([1., 1.36, 1.9, 2.68, 3.4, 4.2, 5.])[:max(n, 1)]
    base = [np.minimum(WT[[2, 2, 3, 2, 4]] * F(.9), 1), WT[[3, 3, 4, 2, 4]], WT[[4, 4, 3, 5]] * F(.92), (WT[[5, 4, 5, 5]] * F(.86))]; D = [dict(px=float(x[i]), d=float(ds[i]), h=float(hs[i]), y=[-.6, .4, 1.2, 2.6, 3.2, 3.8, 4.4][i], n=1300 if i == 0 else 2000, w=.030 if i == 0 else .0265, ln=.17 if i == 0 else .15, C=base[min(i, 3)], fat=1.16 - .04 * min(i, 3), foam=.17 - .02 * min(i, 3)) for i in range(n)]
    def watch(t):
        u = clamp((t - t0) / (t1 - t0)); X = [(-.2, (-.1, .7, 7.4), (-4.5, 6., -30.)), (.10, (-.2, 1.1, 8.2), (-6.0, 8.8, -36.)), (.35, (-1.5, 2.1, 11.4), (-6.0, 9.6, -38.)), (.62, (-3.4, 3.0, 14.6), (-4.4, 9.4, -40.)), (.85, (-3.0, 3.8, 15.4), (-3.6, 8.4, -38.)), (1.2, (-2.2, 5.2, 15.6), (-3.0, 6.8, -36.))]; return path(u, [(a, b) for a, b, _ in X]), path(u, [(a, b) for a, _, b in X])
    E, A = watch(look_t); c0 = look(E, A, fov=46.)
    for d in D: d['s'] = 2 * d['d'] * c0['fov'] * d['h']; p = E + np.asarray(c0['cz']) * d['d'] + np.asarray(c0['cx']) * (d['px'] * d['d'] * c0['fov'] * 16 / 9); d['at'] = (float(p[0]), d['s'] * .5 + d['y'], float(p[2]))
    @hold
    def flow(j): d = D[j]; return SP.Flow(W[j][0], d['n'], seed=520 + j, wild=.34, fat=d['fat'], ln=d['ln'], w=d['w'], thick=.10, cols=d['C'], mix_=.10)
    @hold
    def white(j): f = flow(j); r = rng([j, 88]); P, _, _ = f.lay(0., wave=.8); return r.random(f.n) < D[j]['foam'] * (.45 + 1.5 * np.clip(P[:, 2, 1] + .5, 0, 1))
    @hold
    def from_(j): r = rng([j, 89]); d = D[j - 1]; P, _, f = flow(j - 1).lay(1.); c = P[:, 2] * d['s'] + np.array(d['at']); p = f * np.exp(1.1 * P[:, 2, 0]); return c[r.choice(len(c), flow(j).n, p=p / p.sum())]
    def sung(t, j, E):
        d = D[j]; fl = flow(j); a, b = T[j] - (.10 if j == 0 else .28), T[j] + (.14 if j == 0 else .06); fall = LG + .07 * j if j < 2 else None
        if t < a: return []
        kw = dict(run=.55 * (t - a) + j, wob=[1., .55, .4][min(j, 2)], g=26., floor_=-1., fall=fall); bs = (d['at'][0], -1.2, d['at'][2]); P, f, un = SP.rising(fl, t, a, b, d['s'], d['at'], bs, foot=6., tail=.16, late=.45, out=.28, **kw) if j == 0 else SP.rising(fl, t, a, b, d['s'], d['at'], bs, tail=.13, late=.55, src=from_(j), arc=5., out=.35, **kw)
        if j > 1: q = np.maximum(t - (LG - .15 * (j - 1) + .5 * fl.U[:, 6]), 0); P = P + (WIND * (.5 + fl.U[:, 7:8]) * (q * .8 + 1.7 * q * q)[:, None])[:, None].astype(F) + (np.sin(fl.U[:, 8:9] * 40 + q[:, None] * 5) * q[:, None] * 2.)[..., None].astype(F) * F([0, 1, 0]); f = f * np.clip(1 - q / .75, 0, 1)
        if t > b: g_ = ss(b, b + .9, t) * (1 - ss(LG - .1, LG + .05, t)); ph = 4.0 * (t - T[0]) - (P[..., 0] - D[0]['at'][0]) * .062; hh = np.clip(P[..., 1:2] / d['s'], 0, 1.2); P = P + (g_ * d['s'] * np.stack([.085 * hh[..., 0] ** 1.5 * np.sin(ph + .5), .062 * np.sin(ph), 0 * ph], -1)).astype(F)
        K = SP.as_ink(fl, P, f, d['s'], eye=E, face=.35, h=.45, g=.16, seed=60 + j); on = white(j)[f > 1e-3]; K['a'] = np.where(on[:, None], F(.98), K['a']); K['b'] = np.where(on[:, None], F([.80, .90, 1.]), K['b']); return [K]
    @hold
    def loose_(j): d = D[j]; P, _, f = flow(j).lay(1.); c = P[:, 2] * d['s'] + np.array(d['at']); r = rng([j, 91]); p = np.exp(2.2 * P[:, 2, 0] + 1.2 * P[:, 2, 1]) * f; q = np.exp(-3. * P[:, 2, 1]) * f; return c[r.choice(len(c), 797, p=p / p.sum())], c[r.choice(len(c), 797, p=q / q.sum())]
    def torn(t, j, E):
        d = D[j]; a, b = T[j] + .10, LG + .05
        if t < a: return []
        c1, c2 = loose_(j); O = []; src = lambda C1, rate: lambda tb: np.where(((tb > a) & (tb < b))[:, None], C1[np.floor(tb * rate + .5).astype(int) % 797], np.array([0, 9e3, 0]))
        G = spray_(src(c1, 330.), t, E, rate=330, life=1.0, v=(.5, 3.), up=(-.5, 2.5), w=(.05, .24), col=np.concatenate([FOAM, d['C']]), seed=40 + j, g=3., back=tuple(WIND * .9), T=(.05, .16)); O.append(pick(G, G['P'][:, 0, 1] < 2e3))
        if j < 2: G = spray_(src(c2, 240.), t, E, rate=240, life=.95, v=(.1, 1.), up=(-1., .5), w=(.05, .20), col=np.concatenate([FOAM[1:], d['C'][1:]]), seed=50 + j, g=22., back=(1.2, 0, -.6), T=(.05, .13)); O.append(pick(G, (G['P'][:, 0, 1] < 2e3) & (G['P'][:, 0, 1] > -1.)))
        return O
    def heave(t):
        x0, _, z0 = D[0]['at'] if n else (0, 0, -30.)
        def f(x, z):
            r = np.hypot(x - x0, z - z0); h = 0 * r; w = 0 * r
            for a, b in ((T[0] if n else 1e9, 2.3), (T[1] if n > 1 else 1e9, .8), (T[-1] if n > 2 else 1e9, .7), (LG + .1, 2.6)):
                q = t - a
                if q > 0: c = 4. + 24. * q; g = np.exp(-((r - c) / (3.4 + 1.4 * q)) ** 2) * math.exp(-q / 1.5) * min(1., q / .12); h = h + b * g; w = w + .75 * np.clip(g * b - .35, 0, 1)
            on_ = ss((T[0] if n else 1e9) - .1, (T[0] if n else 1e9) + .1, t); m = np.exp(-(r / 9.) ** 2) * .9 * on_ * (1 if t < LG + .1 else math.exp(-(t - LG - .1) / .5)); return h, np.clip(w + m, 0, .95)
        return f
    @hold
    def thing_(j): nm = afloat[j]; return statue(part(nm) if nm in PIECE else nm, look_of(nm), light=(-.5, .8, .3), seed=1 + j, streak=.3, k=1.3, s=1., lvl=1)
    def fn(t):
        q, i = last(T, t) if n else (9., -1); f = math.exp(-q / .10) if i >= 0 else 0.; E, A = watch(t); hv = heave(t); K = OC(t, E, (0, -1), WT[:6], W=CALM, sun=(-.35, -1), glit=np.stack([WH, WT[-1], WT[-2]]), lum=.40, tilt=.40, high=.24, gl_e=.35, far_calm=.6, foam=np.stack([FOAM[0], WT[-2]]), wake=hv) + [deep(WT[1:3]), heaven(0, None if sky is None else np.atleast_2d(sky))]
        for j in range(n): K += sung(t, j, E) + torn(t, j, E)
        if n: a = D[0]['at']; K += [burst_(t, T[0] - .04, (a[0], 0, a[2] + 2), 420, 40, np.concatenate([FOAM, FOAM, WT[3:6]]), v=(10., 36.), ax=(0, 1, .1), sp=.55, g=26., w=(.08, .46), life=1.6, eye=E), burst_(t, LG + .13, (a[0], 0, a[2] + 2), 420, 60, FOAM, v=(9., 34.), ax=(0, 1, 0), sp=.7, g=27., w=(.09, .5), life=1.5, eye=E)]
        for j in range(len(afloat)):
            x_, z_ = [(1.6, 1.2), (4.2, -1.4), (-2.6, -4.6), (6.4, -5.)][j % 4]; h = lambda a, b: float(swell(CALM, np.array([a]), np.array([b]), t)[0] + hv(np.array([a]), np.array([b]))[0][0]); y = h(x_, z_); K.append(turn(thing_(j), rot(-.5 + 1.2 * j + .25 * math.sin(t * .8 + j), -.35 + .5 * (y - h(x_, z_ + .9)) + .08 * math.sin(t * 1.3), .25 * (-1) ** j + .5 * (h(x_ + .9, z_) - y))[0] @ rot(LOOKS[afloat[j]][1] if afloat[j] in LOOKS else 0.)[0], (x_, y + .28, z_), 1.7)); e = (t * .7 + .5 * j) % 1.; K.append(ripple((x_, y + .10, z_), .9 + 1.5 * e, .055 * (1 - e) + 1e-4, FOAM, 9, seed=40 + j, C2=WT[4:6], g=.14))
        return dict(cam=shook(look(E, A, fov=46., ap=.02, fd=26.), shake(t, T + [LG + .13], a=.06)), lamps=[key((-60., 90., 40.), (0, 5, -40), 5200 * (1 + .3 * f), 2.4), lamp((-26., 34., -90.), to=(0, 0, -10), w=6., h=6., e=14., mir=0, hard=0), bar((-14., 14., 8.), (0, 2, -10), 1., 8., 5.)], ink=K, bg=(.88, .945, 1.0, .75) if sky is None else (*np.atleast_2d(sky)[0], .75), far=(900., 14.), floor=(-1.4, 1., 1., 0., RED), pal=dict(p3=tuple(WT[1] * F(.9))), ex=1., vig=.12)
    return shot(t0, t1, fn)
