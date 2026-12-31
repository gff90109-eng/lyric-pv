# -*- coding: utf-8 -*-
"""纸面上的世界：一大片涂出来的地、地上小孩乱画的东西、站着的树和房子、三维的风"""
from deep import *; from wax import *; from kid import *; import numpy as np, math
_C = {}
def dark(c, k=.80, sat=1.12): q = rgb(c); g = q.mean(); return np.clip((g + (q - g) * sat) * k, 0, 1)
def lite(c, k=.18): q = rgb(c); return q * (1 - k) + k
def _cache(R, key, fn):
    """只画一次，以后直接用（地面不抖）"""
    if key not in _C:
        S, rg = R.S, R.rng; R.S = []; R.rng = np.random.default_rng(abs(hash(str(key))) % 9999 if False else sum(map(ord, str(key)))); fn(); _C[key] = np.concatenate(R.S); R.S, R.rng = S, rg
    return _C[key]
def land(R, D, c, rad=30., cen=(0, 0), ang=.42, amt=1., doodle=.5, seed=0, h=None):
    """一大片地。两遍斜涂，远处细、近处粗，镜头一动就看得出空间"""
    def f():
        a = np.linspace(0, 2 * np.pi, 40)[:-1]; P = np.stack([np.cos(a), np.sin(a)], 1) * rad; R.fill(P, c, w=1.25, gap=.60, ang=ang, pr=.92, ov=0, h=.7, seed=.3); r_ = np.random.default_rng(5 + seed)
        for q in range(150): r = rad * math.sqrt(r_.random()) * .9; b = r_.uniform(0, 6.28); p = np.array([math.cos(b), math.sin(b)]) * r; l = r_.uniform(1.2, 5); an = ang + 1.2 + r_.normal() * .12; u = np.array([math.cos(an), math.sin(an)]); R.line([p - u * l, p + u * l], r_.uniform(.3, .8), dark(c, .86) if q % 3 else lite(c, .22), .62)
    A = _cache(R, ('land', str(c), rad, ang, seed), f).copy(); A[:, 0:4] += np.tile(cen, 2)
    if amt < 1: A = A[:int(len(A) * amt)]
    z = (lambda P: np.zeros(len(P))) if h is None else h; D.add(2e6, D._map(A, lambda P: np.column_stack([P, z(P)]), 3.2))
    if doodle > 0: B = _cache(R, ('dood', str(c), seed), lambda: doodles(R, c, seed)).copy(); B[:, 0:4] += np.tile(cen, 2); D.add(1.9e6, D._map(B, lambda P: np.column_stack([P, z(P)])))
def doodles(R, c, seed=0, n=64, r0=6.6, r1=27.):
    """小孩在地上乱画的：花、星星、王八、跳房子、太阳、小人、1+1=3"""
    r_ = np.random.default_rng(40 + seed); K = dark(c, .62, 1.3); W_ = '#FFFFFF'
    for i in range(n):
        r = r0 + (r1 - r0) * (i / n) ** .8; b = i * 2.399 + r_.normal() * .2; p = np.array([math.cos(b), math.sin(b)]) * r; s = r_.uniform(.7, 1.5); a = r_.uniform(-.5, .5); ca, sa = math.cos(a), math.sin(a); g = lambda Q: np.asarray(Q, float) * s @ np.array([[ca, sa], [-sa, ca]]) + p; col = (W_, K, W_, K)[i % 4]; w = .11 * s; L = lambda Q, sm=1, ww=1.: R.line(smooth(g(Q), 5) if sm else g(Q), w * ww, col, .95, jit=.012); k = i % 9
        if k == 0: [L([(0, 0), (math.cos(q) * .5 - .15 * math.sin(q), math.sin(q) * .5 + .15 * math.cos(q)), (math.cos(q) * .75, math.sin(q) * .75), (math.cos(q) * .5 + .15 * math.sin(q), math.sin(q) * .5 - .15 * math.cos(q)), (0, 0)]) for q in np.linspace(0, 6.28, 6)[:-1]]; L([(0, -.2), (.1, -.9), (0, -1.5)])
        elif k == 1: L([(math.cos(q) * .8, math.sin(q) * .8) for q in np.pi / 2 + np.arange(6) * 4 * np.pi / 5], 0)
        elif k == 2: L(ell((0, 0), .8, .6, n=12)); L([(.8, .1), (1.2, .35), (1.3, .05), (.85, -.1)]); [L([(x, y), (x * 1.35, y * 1.7)], 0) for x, y in ((-.55, .42), (.5, .45), (-.5, -.45), (.5, -.42))]; L([(-.5, .2), (.5, -.2)], 0); L([(-.5, -.2), (.5, .2)], 0); L([(0, .55), (0, -.55)], 0)
        elif k == 3: [L([(x - .4, y - .4), (x + .4, y - .4), (x + .4, y + .4), (x - .4, y + .4), (x - .4, y - .4)], 0) for x, y in ((0, -1.2), (0, -.4), (-.4, .4), (.4, .4), (0, 1.2))]
        elif k == 4: L(ell((0, 0), .45, .45, n=12)); [L([(math.cos(q) * .6, math.sin(q) * .6), (math.cos(q) * .95, math.sin(q) * .95)], 0) for q in np.linspace(0, 6.28, 9)[:-1]]
        elif k == 5: L(ell((0, .7), .3, .3, n=10)); L([(0, .4), (0, -.3)], 0); L([(-.45, .15), (0, .2), (.45, .1)], 0); L([(-.35, -.95), (0, -.3), (.35, -.95)], 0)
        elif k == 6: L([(0, -.6), (-.7, .1), (-.4, .65), (0, .3), (.4, .65), (.7, .1), (0, -.6)])
        elif k == 7: L([(t * .09 * math.cos(t), t * .09 * math.sin(t)) for t in np.linspace(0, 14, 40)], 0)
        else: L([(-1.2, 0), (-.7, .3), (-.2, 0), (.3, .3), (.8, 0), (1.2, .3)]); L([(-1.0, -.35), (-.5, -.05), (0, -.35), (.5, -.05), (1., -.35)])
def blob_sh(R, D, p, r, c):
    """脚底下一小团影子"""
    n0 = len(R.S); R.fill(ell(p, r, r, n=12), c, w=.22, gap=.55, pr=.95, ang=.3, ov=0, h=.2, seed=.4); D.ground(n0, 0, 9.5e5)
def wind3(D, t, k, ph, up, hgt, cen=(0, 0), n=(60, 40), cols=None, seed=77, R0=.5, R1=10., w=(.08, .34), bend=0.):
    """龙卷风：一圈圈往上散开的乱线，有的从镜头跟前过。k 吹了多久；ph 转了多少；up 多猛；hgt 多高"""
    r_ = np.random.default_rng(seed); cs = cols or ['#FFFFFF', '#FFFFFF', '#FFFFFF', '#1A1030', '#FFE600', '#00E0D0', '#FF2E63', '#1B49FF']; g = 1 - math.exp(-k * 5.); bk = math.floor(t * 24)
    for j in range(int((n[0] + n[1]) * min(up, 1))):
        fine = j >= n[0]; q, wd, ln, lp, ci, p0, dr, hh = r_.random(), r_.uniform(*w), r_.uniform(1.0, 3.4), r_.uniform(3, 9), r_.integers(len(cs)), r_.uniform(0, 6.28), r_.uniform(.45, 1.), r_.random(); cyc = (k * dr * .5 + q) % 1; hz = hh ** 1.5 * hgt; rm = (R0 + (R1 - R0) * cyc ** .8) * g * (.55 + .75 * hz / max(hgt, 1e-3) if hgt > .3 else 1); x = np.linspace(0, 1, 40); a = p0 + ph * (1.3 - .45 * cyc) - (1 - x) * ln; r = rm * (.84 + .16 * x); a2 = x * ln * lp + p0 + bk * .7; lo = .08 + .13 * cyc; b = min(cyc * 7, 1) * min((1 - cyc) * 7, 1)
        P = np.stack([cen[0] + np.cos(a) * r + np.cos(a2) * lo + bend * hz * .2, cen[1] + np.sin(a) * r + np.sin(a2) * lo, .08 + hz + .35 * hgt * .12 * np.sin(a * 2 + p0) + np.sin(a2 * 1.3) * lo * (hgt > .3)], 1); D.line3(P, wd * (.35 if fine else 1) * (.45 + .8 * cyc) * min(up, 1.3) * b, cs[ci], pr=.95, taper=.2, seed=j * .13, chunk=5)
