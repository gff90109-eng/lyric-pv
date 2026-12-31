# -*- coding: utf-8 -*-
"""148.78 - 155.72: he takes a hammer to it, and we are inside with him. every blow knocks a character of light out of the wall. the second time he goes round faster and faster, lets go of the hammer, and what it knocks out is as high as the wall"""
from gang import *
from rig import *
import crack_yuan as CR, smith as SM
S = begin(); T19 = [at_(19, i) for i in range(10)]; STEEL = rgb('#050506', '#1a1a1e', '#5a5a62', '#c8c8cc', '#ffffff'); HITT, OUT9, CUTB = SM.HITT, SM.OUT9, SM.CUTB; JOLT = OUT9 + .02
DYED = rgb('#ffd400', '#ff5a0a', '#f0107a', '#7a1cd8', '#0cc060', '#e8102a', '#fff4e0')
@hold
def hammer(k=0):
    """(1 long, the foot at y -.5, the head lying along x) steel, eight-sided, its two faces worn bright. k: how often it has struck: every blow leaves some of the paint on it"""
    r = rng(5); O = []; H_, R_ = .196, .094; yc = .455; P, N, w, a, b = [], [], [], [], []
    def put(p, n, w_, a_, b_): P.append(p); N.append(np.tile(n, (5, 1)) if np.ndim(n) == 1 else n); w.append(w_); a.append(a_); b.append(b_)
    ST = rgb('#1a1a20', '#26262e', '#34343e', '#1a1a20'); LT = rgb('#8a8a96', '#5a5a66', '#c0c0cc'); q = np.linspace(-1, 1, 5)
    for i in range(8):      # its sides
        t = (i + .5) / 8 * 6.2832; n = np.array([0, math.sin(t), math.cos(t)]); e = np.array([0, math.cos(t), -math.sin(t)]); hw = R_ * math.tan(math.pi / 8); d = R_
        for j in (-.62, 0., .62):
            for x0, x1 in ((-H_ * .93, -H_ * .08), (-H_ * .12, H_ * .93)): x = (x0 + x1) / 2 + (x1 - x0) / 2 * q; put(np.stack([x, 0 * x, 0 * x], 1) + n * d + e * hw * j, n, hw * .42, ST[r.integers(4)], LT[r.integers(3)])
        for s_ in (-1, 1): put(np.array([s_ * H_ * .70, 0, 0]) + n * (d + .003) + e[None] * (hw * 1.05 * q)[:, None], n, .017, rgb('#c80e22') if s_ > 0 else rgb('#f2b200'), rgb('#7a0410') if s_ > 0 else rgb('#a85a00')); put(np.array([s_ * H_ * .965, 0, 0]) + n * d * .96 + e[None] * (hw * q)[:, None], nz(n + np.array([s_ * 1., 0, 0])), .0105, rgb('#c8c8d4'), rgb('#ffffff'))
    for s_ in (-1, 1):      # its faces
        for y in np.linspace(-.80, .80, 6): l = R_ * min(1.0, 1.36 - abs(y)) * .96; put(np.stack([0 * q + s_ * H_, 0 * q + y * R_, l * q], 1), np.array([s_, 0, 0.]), R_ * .19, any_of(rgb('#a8a8b4', '#d8d8e0', '#f4f4fa'), 1, r)[0], rgb('#5a5a66'))
    for x in range(len(P)): P[x] = P[x] + [0, yc, 0]
    for i in range(7):      # the shaft
        t = i / 7 * 6.2832; n = np.array([math.sin(t), 0, math.cos(t)]); e_ = np.linspace(-.30, .40, 5)
        for y0, y1 in zip(e_[:-1], e_[1:]): y = np.linspace(y0 - .01, y1 + .01, 5); put(np.stack([0 * y, y, 0 * y], 1) + n * .0215, n, .0118, any_of(rgb('#b00e1a', '#8a0a14', '#d42a20'), 1, r)[0], rgb('#4a0208'))
    for i in range(9):      # what he holds it by
        t = np.linspace(0, 6.2832, 5) + i; put(np.stack([np.sin(t) * .026, 0 * t - .485 + i * .0225, np.cos(t) * .026], 1), np.stack([np.sin(t), 0 * t, np.cos(t)], 1), .0135, rgb('#0a090c') if i % 2 else rgb('#1c1a20'), rgb('#3a383f'))
    for i in range(min(k, 14) * 7):
        t = (r.integers(8) + .5) / 8 * 6.2832; n = np.array([0, math.sin(t), math.cos(t)]); e = np.array([0, math.cos(t), -math.sin(t)]); c = np.array([r.uniform(-.95, .95) * H_, yc, 0]) + n * (R_ + .004) + e * r.uniform(-.8, .8) * R_ * .41; d = r.normal(size=2); d = d / np.hypot(*d) * r.uniform(.006, .040); put(c + (np.array([1., 0, 0]) * d[0] + e * d[1]) * q[:, None], n, r.uniform(.004, .013), DYED[r.integers(7)], DYED[r.integers(7)])
    return ink(np.stack(P).astype(F), np.stack(N).astype(F), np.array(w), h=.35, a=np.stack(a), b=np.stack(b), seed=3, g=.24)
# the wall is all the coats of paint there ever were, dried on; what he knocks out of it is the characters, and what comes in is daylight
HRM = rgb('#080003', '#5a0030', '#d0005c', '#ff2a80', '#ff80b4') * F([[.9], [.62], [.50], [.46], [.55]])
HIT9 = SM.PT[-1]; HITS = [(b, q, a) for b, q, a in zip(SM.TB_[:13], SM.PT[:13], (.55, .95, .90, .95, 1.15, .8, .85, .7, .95, 1.0, 1.20, 1.15, 1.30))] + [(HITT, HIT9, .62, 2.3, 70.), (OUT9, HIT9, .42, 7., 85.), (JOLT, HIT9, .40, 60., 150.)]; WHEN = T19[:10] + [JOLT]; LATE = {9: (150., OUT9 - HITT)}
BIG = [70, 150, 130, 150, 220, 90, 90, 70, 110, 120, 210, 200, 240]
@hold
def drop_():
    """which pieces of the wall between the characters give up, and when"""
    W = CR.wall(); r = rng(79); n = len(W.cen); o = np.full(n, 1e9); w = (W.owner < 0) & (W.first < CR.ALL) & (W.size < 1.9); u, y = W.cen[:, 0], W.cen[:, 1]; d = np.abs(u - 9.6); x = r.random(n)
    for h, m in ((151.75, w & ~W.rim & (d < 5.) & (x < .45)), (152.02, w & ~W.rim & (d < 8.) & (np.abs(y - 7.8) > 4.2) & (W.size < 1.3) & (x < .4)), (152.55, w & ~W.rim & (np.hypot(u - 12.9, y - 9.7) < 2.0)), (153.06, w & ~W.rim & (np.hypot(u - 13.8, y - 6.) < 2.6) & (x < .8))): k = m & (o > 1e8); o[k] = h + r.random(k.sum()) * .10
    return o
@hold
def nine():
    """what of the wall goes with the last character: as wide as it is and a little more, broken off along the cracks"""
    W = CR.wall(); r = rng(909); n = len(W.cen); a = np.abs(W.cen[:, 0] - SM.U9) / (9.7 + .7 * r.normal(size=n)); b = np.abs(W.cen[:, 1] - 9.7) / (9.6 + .6 * r.normal(size=n)); return ((a ** 3 + b ** 3 < 1) | (W.first == 9)) & (W.owner != 9)
def swelling(t):
    """after the last blow it still stands, but only just: what runs along it from there loosens it, and all of it is pressed outwards, further and further, and trembles"""
    W = CR.wall(); d = np.hypot(np.remainder(W.cen[:, 0] - HIT9[0] + 47.12, 94.25) - 47.12, W.cen[:, 1] - HIT9[1]); t0 = JOLT + d / 170.; x = np.clip((t - t0) / np.maximum(CUTB - t0, .05), 0, 1); b = (1.30 * x ** 2.0)[:, None]; r = W.r; tr = .040 * x[:, None] * np.sin(t * 151. + r[:, :1] * 9.); up = np.clip((W.c3[:, 1] - 1.) / 9., 0, 1)[:, None]; up = up * ~nine()[:, None]; return (W.n * (b * (.55 + .30 * np.abs(r[:, :1])) + tr) + np.array([0, 1., 0]) * (b * .10 * r[:, 1:2])) * up, r[:, 3:6] * (.085 * b * up)
def glow_(t):
    """the light that stands in the cracks: a star where he has struck; then it runs, along the wall and over their heads, and gets more"""
    if t < HITT: return None
    W = CR.wall(); d = np.hypot(np.remainder(W.cen[:, 0] - HIT9[0] + 47.12, 94.25) - 47.12, W.cen[:, 1] - HIT9[1]); q = t - HITT; o = 2.4 * np.exp(-(d / (1.2 + 3.4 * (1 - math.exp(-q / .03)))) ** 2) * math.exp(-max(t - OUT9, 0) / .08)
    if t > JOLT: x = np.clip((t - JOLT - d / 160.) / .03, 0, 1); y = clamp((t - JOLT) / (CUTB - JOLT)); o = np.maximum(o, x * (.55 + .8 * np.exp(-np.maximum(t - JOLT - d / 160., 0) / .05) + .6 * y ** 2) * np.where(nine(), .5, 1.))
    return o
@hold
def skirt():
    """what lies outside, down where a black floor would show"""
    n = 90; r = rng(31); a = np.tile(np.linspace(-math.pi, math.pi, n, endpoint=False), 2) + np.repeat([0., .035], n); R_ = 27.; P = np.stack([np.stack([np.sin(a) * R_, 0 * a + y, -np.cos(a) * R_], 1) for y in np.linspace(-1.5, 8.5, 5)], 1); W_ = rgb('#ffffff', '#f7f3ea', '#eef0f2', '#ffffff', '#e4e2de'); return ink(P.astype(F), -nz(P[:, 2] * [1, 0, 1]), np.full(2 * n, 2.2), h=.05, a=any_of(W_, 2 * n, r), b=any_of(W_, 2 * n, r), seed=3, e=r.uniform(.62, .84, 2 * n), g=.9)
CRUMB = np.concatenate([VIVID[[0, 2, 3, 4, 5, 9]] * F(.8), rgb('#1c1a20', '#0c0b0e', '#3a383f', '#1c1a20', '#0c0b0e', '#141217')])
def broken(t, E):
    """crumbs and sparks where he has struck"""
    O = []
    for j, (h, (hu, hy)) in enumerate(zip(SM.TB_[:13], SM.PT)):
        e = t - h
        if not 0 < e < 1.3: continue
        at = CR.bent(np.array([hu]), np.array([hy]), .4)[0]; nn = -SM.axes(hu)[0]; O.append(chunks(t, h, at, BIG[j], 50 + j, CRUMB, v=(3., 15.), g=19., ax=tuple(nn + np.array([0, .3, 0])), spread=.95, l=(.05, .42), w=(.03, .17), wide=(1.9, 1.7, .3), life=1.25, spin=11.))
        if e < .20: O.append(pow_(at, e, rgb('#ffffff', '#fffdf0', '#ffe9a0'), n=90, seed=j, v=(5., 22.), s=1.3, eye=tuple(E), w=(.012, .06), life=.20))
    at = CR.bent(np.array([HIT9[0]]), np.array([HIT9[1]]), .5)[0]; nn = -SM.axes(HIT9[0])[0]
    if 0 < t - HITT < 1.: O.append(chunks(t, HITT, at, 90, 89, CRUMB, v=(6., 30.), g=17., ax=tuple(nn + np.array([0, .3, 0])), spread=1.45, l=(.05, .34), w=(.03, .14), wide=(.8, .8, .2), life=.9, spin=11.))
    if 0 < t - HITT < .18: O.append(pow_(at, t - HITT, rgb('#ffffff', '#fffdf0', '#ffe9a0', '#ffb030'), n=150, seed=92, v=(14., 60.), s=1.2, eye=tuple(E), w=(.015, .07), life=.18))
    e = t - OUT9
    if 0 < e < 1.3:
        O.append(chunks(t, OUT9, at, 360, 90, CRUMB, v=(16., 58.), g=17., ax=tuple(nn + np.array([0, .25, 0])), spread=1.35, l=(.08, .70), w=(.04, .26), wide=(2.6, 2.4, .4), life=.62, spin=9.))
        if e < .26: O.append(pow_(at, e, rgb('#ffffff', '#fffdf0', '#ffe9a0'), n=260, seed=91, v=(9., 46.), s=1.6, eye=tuple(E), w=(.02, .11), life=.26))
    return O
HOT = rgb('#ffffff', '#fff6d0', '#ffe070', '#ffb020', '#ff6a10', '#ff2a30', '#f0107a')
def arc_(t, E, n=34, m=13):
    """what the head of the hammer leaves in the air: as long as it is fast, and gone a blink after it has struck"""
    q, i = last(SM.TB_, t); te = SM.TB_[i] if i >= 0 and q < .07 else t; H = lambda x: SM.was(x)['head']; lag0 = .080 if te == t else .080 - q; v = H(te - .002) - H(te - .010); sp = float(np.linalg.norm(v)) / .008
    if sp < 30. or lag0 < .012 or t < 148.79: return []
    r = rng(97); U = r.random((n, 5)); s = np.linspace(0, 1, m); nx = min([b - t for b in SM.TB_ if b >= te - 1e-6 and b > t] or [9.]); k = clamp((sp - 30.) / 70.) * (1. if te != t else ss(.17, .09, nx))
    if k < .02: return []
    T = te - (0. if te == t else 1e-4) - np.linspace(0, lag0, 25); Q = np.stack([H(x) for x in T]); D = np.stack([SM.was(x)['d'] for x in T]); V = np.gradient(-Q, axis=0); X = nz(np.cross(V, D)); lg = (.35 + .65 * U[:, :1]) * s[None] * 24.; j = np.minimum(lg.astype(int), 23); f = (lg - j)[..., None]; at = lambda Z: Z[j] * (1 - f) + Z[j + 1] * f; P = at(Q) + at(X) * ((U[:, 1] - .5) * 1.9)[:, None, None] + at(D) * ((U[:, 2] - .62) * 1.3)[:, None, None]; c = np.clip(np.abs(U[:, 1] - .5) * 7. + U[:, 3] * 2.2, 0, 6).astype(int)
    return [ink(P.astype(F), facing(P, E), ((.045 + .13 * U[:, 4] ** 2) * k)[:, None] * (1 - s[None]) ** .7 + 1e-4, h=.35, a=HOT[c], b=HOT[np.minimum(c + 1, 6)], seed=98, g=.3, e=(.55 - .07 * c) * k)]
HRD = rgb('#24000e', '#8a0040', '#f01880', '#ff7ab4', '#fff0f4')
def him(t, E, C=None):
    """the one with the hammer, everything that hangs on him, and the hammer"""
    out_ = ss(SM.CUTB, SM.CUTB + .16, t); C = HRM * F(1 - out_) + HRD * F(out_) if C is None else C; sea_ = ss(SM.LAND, SM.LAND + .30, t)      # when the light gets to him one sees what colour he is
    B_ = SM.smith(t); J, d = B_['J'], B_['d']; free = 'ride' in B_; sq = nz(np.cross(np.cross(d, [0, 1., 0]) + 1e-6, d)); x0 = np.cross(d, sq); fi = math.radians(SM.turned_(t)); lx = sq * math.cos(fi) + x0 * math.sin(fi); M = np.stack([lx, d, np.cross(lx, d)], 1); K = [turn(hammer(int(np.searchsorted(SM.TB_, t))), M, tuple(B_['foot'] + d * SM.LN_ * .45), SM.LN_)]; lk = SM.looks(t); K.append(MAN(chin_up(J, lk, SM.SZ), lk, SM.SZ, C, light=(-.45, .5, .7), head='horsehead', hs=1.75, hR=rot(0, -math.radians(74.) * SM.sky_(t))[0] @ HORSE if SM.sky_(t) > 0 else HORSE, seed=0, lvl=1, g=.42, e=.10 * out_)); wind = ss(OUT9, OUT9 + .10, t) * (1 - .92 * ss(156.40, 156.66, t) * (1 - ss(157.14, 157.36, t))) if free else 0.; nk = lambda x: SM.was(x)['J'][NECK]
    K.append(tail_(t, nk, lambda x: nz(-SM.was(x)['f'] * (1 - .72 * ss(OUT9, OUT9 + .10, x)) + (np.array([0, .62 + .50 * ss(SM.LAND, SM.LAND + .3, x), 0]) + SM.was(x)['lf'] * (1.15 - .35 * ss(SM.LAND, SM.LAND + .3, x))) * ss(OUT9, OUT9 + .10, x)), L=3.4 + 1.2 * wind, w=.24, eye=tuple(E), sag=.30 - .26 * wind, flut=1. + .5 * wind)); b_ = SM.was(t); K.append(mane(t, SM.crest, L=1.9 + .4 * wind, eye=tuple(E), sag=.55 - .5 * wind, flut=1. + 1.2 * wind, blow=nz(b_['lf'] * (1.0 - .66 * sea_) + np.array([0, .6 + .5 * sea_, 0]) - b_['f'] * .12) * 1.05 * wind if free else None)); return K, B_
# light that comes through the wall has the colour of the wall: every character throws its own into the vat. only the last one lets in plain day
BEAM = [(0, (-10.1, 7.7), 4.0, (1., .52, .06), 0), (2, (-5.75, 7.8), 3.9, (1., .085, .03), 0), (3, (-.45, 7.8), 3.9, (1., .60, .03), 0), (4, (4.85, 7.8), 3.9, (1., .05, .36), 0), (5, (10.15, 7.8), 3.9, (.10, 1., .30), 0), (6, (18.6, 8.3), 4.8, (1., .085, .03), 1), (7, (25.4, 8.3), 4.8, (1., .60, .03), 1), (8, (32.2, 8.3), 4.8, (1., .05, .36), 1), (9, (48.4, 10.3), 11.5, (1., .985, .95), 2)]
def beams(t, az, n=5, k=1.):
    """the shafts: those that are open and that we can see. every lamp stands far outside, straight behind its own hole"""
    O = []
    for i, (u, y), cone, col, wh in BEAM:
        q = t - T19[i] - (OUT9 - HITT) * (i == 9); d = abs((math.degrees(u / SM.RW) - az + 180.) % 360. - 180.)
        if q <= 0 or d > 100: continue
        a = u / SM.RW * (.30 if wh == 0 else .96) + .05 * math.sin(t * .8); el = math.radians([37., 35., 24.][wh]); D = [38., 38., 46.][wh]; at = SM.wallp(u, y, 0.) + np.array([math.sin(a) * math.cos(el), math.sin(el), -math.cos(a) * math.cos(el)]) * D; on_ = ss(0., .05, q) * (1. + 1.3 * math.exp(-q / .10)); c = np.asarray(col) / (np.asarray(col) @ np.array([.30, .59, .11])) ** .55; O.append((d - 200. * (wh == 2), lamp(tuple(at), to=tuple(SM.wallp(u, y, 0.)), w=.8, h=.8, e=c * [4600., 4600., 2400.][wh] * on_ * k, mir=0, hard=1, cone=cone)))
    return [x[1] for x in sorted(O, key=lambda x: x[0])[:n]]
@hold
def brow(n=22, k=13):
    """the wall goes on up and closes over him: no light but what he lets in"""
    r = rng(83); m = n * k; s = np.arange(m) / m; f = s * 1.52; a = (np.arange(m) / k + r.random(m) * .1) * 6.2832; q = np.linspace(-.5, .5, 5)[None] * 6.2832 / k * 1.35; aa = a[:, None] + q; rr = 15.15 * np.cos(f)[:, None] + .4; y = 22.4 + 11. * np.sin(f)[:, None] + .25 * np.sin(aa * 5); P = np.stack([np.sin(aa) * rr, y, -np.cos(aa) * rr], -1); ca, cb = CR.oily(np.stack([a * 15., y[:, 2]], 1), m, r); K = ink(P.astype(F), -nz(P - F([0, 14., 0])), r.uniform(.66, .80, m), h=.3, a=ca, b=cb, seed=12, g=.24); return cat(K, new(ink((P * F([1.05, 1., 1.05]) + F([0, .75, 0])).astype(F), -nz(P - F([0, 14., 0])), np.full(m, 1.25), h=.1, a=rgb('#0a0710'), b=rgb('#141018'), seed=13, g=.5)))
@hold
def island():
    """what is left of the vat: its floor, with everything that ever dripped on it, and a hand's breadth of its foot"""
    r = rng(71); P, N, w, x = [], [], [], []
    for i in range(24):
        R = .4 + i * .64; k = max(4, int(R * 6.2832 / 3.0)); a = (np.arange(k) + r.random()) / k * 6.2832; aa = a[:, None] + np.linspace(-.58, .58, 5)[None] * 6.2832 / k; rr = R + .10 * np.sin(aa * 3 + i); P.append(np.stack([np.sin(aa) * rr, -.70 + .03 * r.random((k, 1)) + 0 * aa, -np.cos(aa) * rr], -1)); N.append(np.tile(F([0, 1, 0]), (k, 5, 1))); w.append(np.full(k, .43)); x.append(np.stack([a * 15, np.full(k, R)], 1))
    P, N, w, x = np.concatenate(P), np.concatenate(N), np.concatenate(w), np.concatenate(x); ca, cb = CR.oily(x, len(P), r, .07, .7); O = [ink(P.astype(F), N, w, h=.25, a=ca, b=cb, seed=72, g=.30)]; n = 190; a = r.random(n) * 6.283; R = 14.4 * np.sqrt(r.random(n)); d = r.random(n) * 6.283; l = r.uniform(.2, 1.5, n); c = np.stack([np.sin(a) * R, 0 * a - .63, -np.cos(a) * R], 1); t_ = np.stack([np.cos(d), 0 * d, np.sin(d)], 1) * l[:, None]; O.append(pull_(c - t_, c + t_, r.uniform(.05, .34, n), seed=73, m=5, face=(0, 1, 0), col=any_of(VIVID[[0, 2, 3, 4, 5, 8, 9]], n, r) * F(.7), col2=any_of(VIVID[[0, 2, 3, 4, 5]], n, r) * F(.6), h=.3))
    for j in range(5): k = 44; a = (np.arange(k) + r.random()) / k * 6.2832; aa = a[:, None] + np.linspace(-.6, .6, 5)[None] * 6.2832 / k; rr = 15.1 - .12 * j; O.append(ink(np.stack([np.sin(aa) * rr, -.75 - .60 * j + .05 * np.sin(aa * 9), -np.cos(aa) * rr], -1).astype(F), np.stack([np.sin(aa), 0 * aa, -np.cos(aa)], -1), np.full(k, .42), h=.35, a=any_of(rgb('#0a090c', '#141217', '#1c1a20'), k, r), b=any_of(rgb('#2c2a31', '#3a1030', '#40200a'), k, r), seed=74 + j, g=.25))
    return cat(*O)
@scene(T19[0], CUTB, wet=False)
class inside_:
    def frame(t, c, p):
        E, A, fov, roll = SM.eye(t); B_ = SM.was(t); f = math.exp(-B_['q'] / .09) if B_['i'] >= 0 and t < HITT else 0.; last_ = t - OUT9; f = max(f, math.exp(-last_ / .10) if last_ > 0 else 0.); az = math.degrees(math.atan2(A[0] - E[0], -(A[2] - E[2]))); K = CR.wall()(t, WHEN, HITS, drop_(), view=(az, 100.), late=LATE, burst=swelling(t) if t > JOLT else None, glow=glow_(t), ride=(nine(),) + SM.slab_(t) if t > OUT9 else None); K2, B_ = him(t, E); K += K2; K += [skirt(), brow(), island()]; K += broken(t, E); K += arc_(t, E)
        u = B_['u']; n, e = SM.axes(u); m_ = SM.wallp(u, 0, B_['dist']); up = np.array([0, 1., 0]); calm = ss(154.60, 154.84, t) * (last_ < 0); big = ss(0, .07, last_); hold_ = ss(154.62, 154.80, t) * (1 - ss(OUT9, OUT9 + .05, t))
        lit = keys(t, [(148.7, .06, 0), (T19[0], .10, 0), (T19[0] + .05, .30, 0), (T19[2], .34, 0), (T19[2] + .04, .75, 0), (T19[3], .75, 0), (T19[3] + .04, .9, 0), (T19[5] + .04, 1.1, 0), (153.1, 1.3, 0), (154.6, 1.4, 0)]) * (1 - .72 * calm); o_ = ss(150.36, 150.91, t) * (1 - ss(152.6, 153.3, t))
        L = beams(t, az, 5, (1 - .35 * calm)) + [lamp((0, 21., 0), to=(0, 0, 0), w=9., h=9., e=np.array([1., .97, .94]) * (.5 + 1.9 * lit + 1.6 * big), mir=0, hard=0, lit=.25)]
        if hold_ > 0: h_ = np.asarray(B_['J'][0, NECK] if B_['J'].ndim == 3 else B_['J'][NECK], float); L += [lamp((13.6, 10., -4.6), to=tuple(h_), w=.55, h=.55, e=np.array([1., .30, .20]) * 2300 * hold_ * (1 - .62 * ss(HITT - .02, HITT, t)), mir=0, hard=1, lit=.2, cone=15.), lamp(tuple(E + [1.5, 7., -4.]), to=tuple(h_), w=1.2, h=1.2, e=np.array([.95, .97, 1.]) * 60 * hold_, mir=0, hard=1, lit=.2)]
        if 0 <= t - HITT < .2: L.append(lamp(tuple(SM.HITP - n * 1.3 + up * .2), to=tuple(m_ + up * 4.), w=.9, h=.9, e=np.array([1., .92, .78]) * 300 * math.exp(-(t - HITT) / .07), mir=0, hard=0, lit=.3))
        if hold_ <= 0: L += [lamp(tuple(m_ - e * 7.5 + up * 9.5 - n * 5.5), to=tuple(m_ + up * 3.5), w=1.6, h=1.6, e=30. * lit * (1 + .5 * f), mir=0, hard=1, lit=.25), bar(tuple(m_ - e * 7. + up * 5. - n * 4.), to=tuple(m_ + up * 3.5), w=.5, h=5., e=3.5 * lit)]
        fd = float(np.linalg.norm(E - (m_ + up * 3.5))) * (1 - o_) + 17. * o_; x_ = clamp((t - JOLT) / (CUTB - JOLT)); sh = shake(t, SM.TB_[:13], a=.10) + np.array([math.sin(math.floor((t - HITT) * 30.) * 2.1 + .8), math.cos(math.floor((t - HITT) * 30.) * 2.9), 0.]) * .30 * math.exp(-math.floor((t - HITT) * 30.) / 1.6) * (HITT <= t < OUT9) + shake(t, [OUT9], a=.42, tau=.16) * [1, 1, .22] + np.array([math.sin(t * 131), math.cos(t * 117), 0]) * .060 * x_ ** 1.5; return dict(cam=shook(rolled(look(E, A, fov=fov, ap=.02, fd=max(fd, 1.)), roll), sh), lamps=L, ink=[k for k in K if k is not None and len(k['P'])], bg=(.84, .83, .81, .07), far=(120., 12.), floor=(-.85, 1., 1., 0., BLACK), haze=(.0085 - .0045 * big, 60., .45, .55), halo=(.35, .55, .55), ex=1.05 * (1 + .9 * math.exp(-last_ / .045) * (last_ > 0)) * (1 - .18 * calm) * (1 + .55 * x_ ** 2), vig=.25)
