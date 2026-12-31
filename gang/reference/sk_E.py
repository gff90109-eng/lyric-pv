# -*- coding: utf-8 -*-
"""43.94 - 53.83: a god with a thousand hands and a light bulb for a head; the cheapest wine; the earth on top"""
from stage import *
from moves import *
import deity as DE, props
S = begin(); T6 = [at_(6, i) for i in range(10)]; T7 = [at_(7, i) for i in range(11)]; OPEN = [44.12, 44.65, 45.05, 45.43, 45.70]; HB_ = [44.12, 44.65, 45.05, 45.43, 45.70, 46.23, 46.49, 46.75, 47.15]
IDOL = rgb('#120300', '#4a1200', '#b84a00', '#ff9a00', '#ffd42a', '#fff6c0'); GOODS = ['bottle0', 'Camera_01', 'pistol', 'food_apple_01', 'Megaphone_01', 'alarm_clock_01', 'skull2', 'goblet', 'sledgehammer_01', 'pocket_watch', 'Television_01', 'croissant', 'Ukulele_01', 'strawberry_chocolate_cake', 'bottle3', 'boombox', 'food_pomegranate_01', 'dutch_ship_large_01', 'ornate_mirror_01', 'treasure_chest', 'lightbulb_01', 'rubber_duck_toy']
PC = [rgb('#120006', '#6a0320', '#e01020', '#ff5a30'), rgb('#020604', '#0b4a35', '#14a06a', '#6af08a'), BONE, rgb('#2a0418', '#8c0b4a', '#f0287e', '#ff6fb0'), rgb('#1b1200', '#7a4a00', '#e8a400', '#ffe000')]
SH = np.array([0, .62, -.12], F); RG = [(2.02, 9, 3.1), (2.62, 13, 3.3), (3.22, 17, 3.5), (3.86, 21, 3.7), (4.52, 25, 3.9)]; POSES = ['open', 'horns', 'ok', 'finger', 'claw', 'one', 'flat', 'fist', 'two', 'limp']
@hold
def limb(l, i):
    """one arm of ring l with what it holds, already in its place"""
    R_, n, sz = RG[l]; r = rng([l, i, 8]); a = math.radians(-38 + 256. * (i + .5) / n); u = np.array([math.cos(a), math.sin(a), 0], F); z = -.16 - .20 * l; S_ = SH + u * (R_ - .262 * sz * .92) + np.array([0, 0, z]); H_ = SH + u * R_ + np.array([0, 0, z + .16]); side = 1 if math.cos(a) > 0 else -1; held = (i + l) % 2 == 0; k = (i * 5 + l * 7) % len(GOODS); pose = 'grip' if held else POSES[(i * 3 + l) % len(POSES)]; f = nz(u + np.array([0, .25, .12])); A, (at, Rh) = arm(S_, H_, pole=(side * .6 * math.sin(a), -abs(math.cos(a)) - .3, -.4), fdir=f, palm=(0, 0, 1), hand=pose, size=sz, C=IDOL, flip=side < 0, seed=l * 40 + i, lvl=1 if l < 2 else 0, only='fore' if l else None, light=(0, -.2, .95), k=1.25, streak=.25)
    A = big_w(A, 1.16)
    e0 = SH + u * (.55 + .1 * l) + np.array([0, 0, z - .05]); e1 = S_ + u * (.10 * sz if not l else .06 * sz); m_ = 3; o_ = np.linspace(-.055, .055, m_)[:, None] * np.array([-u[1], u[0], 0]) * (1 + .25 * l); O = [A, pull_(e0 + o_ * .3, e1 + o_ + r.normal(size=(m_, 3)) * .02, .085 + .012 * l, seed=l * 50 + i, m=5, face=(0, 0, 1), col=any_of(rgb('#7a0410', '#b00a12', '#e3120b'), m_, r), col2=any_of(rgb('#e3120b', '#ff4a10'), m_, r), h=.22)]
    if held:
        g = GOODS[k]; C = PC[(i + 2 * l) % 5] if not g.startswith('bottle') else WINE; O.append(thing(g, C, light=(0, 0, 1.), R=rot(r.normal() * .4, 0, r.normal() * .25 - .3 * math.cos(a))[0], t=at + np.array([0, .12, .14]) + u * .16, s=.86 if g.startswith('bottle') or 'hammer' in g or 'Uku' in g else .66, seed=i, lvl=1 if l < 2 else 0, streak=.3))
    elif pose in ('open', 'flat'): O.append(ball(at + np.array([0, 0, .06]), .085, rgb('#fffaf0', '#fff0e4', '#ffd8c0'), 34, i, spot=1, sr=.55))
    return cat(*O), a
@hold
def body_(): return DE.seated()
def swung(K, t, ph):
    """hung by its upper end"""
    def f(P): k = np.clip((3.4 - P[..., 1]) / 6.7, 0, 1) ** 1.2; return np.stack([P[..., 0] + k * (.20 * np.sin(1.1 * P[..., 1] + 3.4 * t + ph)), P[..., 1], P[..., 2] + k * .42 * np.sin(1.5 * P[..., 1] + 3.0 * t + ph + 1.)], -1)
    return warp(K, f, 2e-3)
def column(n, i0, x, t, T, C=RD):
    """five characters on a red strip that falls open"""
    q = t - T[i0] + .12; u = snap(q, .32, 3.); K = [grow(pull_((x, 3.4, .55), (x + .05, -3.3, .55), .70, seed=n + i0, m=9, col=C, col2=rgb('#a00610'), h=.10, wob=.004, L=np.array([2 + i0 % 3])), u)] if q > 0 else []
    for i in range(5):
        tt = T[i0 + i]
        if t > tt - .05: s = spring(t - tt + .05, 26., .45); K.append(turn(finer(glyph(word(n, i0 + i), 80 + i0 + i, a=rgb('#fff2c8'), b=rgb('#ffd23a'), h=.24, wild=.5, fat=1.12), 9), rot(0, 0, .04 * (-1) ** i)[0], (x + .02, 2.30 - i * 1.10, .86 + .8 * (1 - s)), 1.10 * (1.6 - .6 * s)))
    return K
@scene(T6[0], T7[0], wet=False)
class god:
    def frame(t, c, p):
        dead = t - T6[9]; f = max(math.exp(-(t - x) / .10) if t >= x else 0 for x in HB_); K = [body_()]; on = ss(43.98, 44.12, t) * (.35 + .65 * (t > 44.12)) * (1 + .5 * f); fl = 1.
        if t > T6[8]: fl = .55 + .45 * math.sin(t * 90) * math.sin(t * 37)      # it flickers before it goes
        if dead > 0: on = 0.
        for l in range(5):
            u = spring(t - OPEN[l] + .02, 11., .50)
            if u <= .01: continue
            for i in range(RG[l][1]):
                A, a = limb(l, i); b = math.pi / 2 + (a - math.pi / 2) * u; ph = 6.2832 * bt(t) / 2 - abs(a - math.pi / 2) * 1.7 + l * .8; go = ss(OPEN[l] + .15, OPEN[l] + .7, t) * (1 - ss(0, .12, dead)); tw = (.035 * math.sin(t * 5.96 * .5 + l * 1.3) * (-1) ** l + .05 * f * (-1) ** l * math.sin(i * 2.)) + .15 * go * math.sin(ph) * (1 if math.cos(a) > 0 else -1) - (.30 * ss(0, .27, dead) * math.cos(a) * (1 + .4 * math.sin(i * 3.)) if dead > 0 else 0); R = rot(0, 0, b - a + tw)[0]; th = go * (.26 * max(math.sin(ph + .9), 0) ** 2 - .05); K.append(turn(A, R, (math.cos(b + tw) * th, math.sin(b + tw) * th + .02 * math.sin(t * 6 + i), .12 * f * math.sin(i * 1.7) + .5 * th), 1., at=SH))
        hd = np.array([0, 1.42, .10], F)
        if dead < 0: B = statue('lightbulb_01', rgb('#ffb020', '#ffd860', '#fff2b0', '#ffffff'), t=hd, s=1.28, k=1.3, seed=3); yb = mid(B)[:, 1] < 1.05; B['a'][yb] = rgb('#2a2a2e'); B['b'][yb] = rgb('#8a8a90'); B['e'] = np.where(yb, 0., 2.6 * on * fl).astype(F); K.append(B)
        else:
            if dead < .9: B = statue('lightbulb_01', rgb('#4a4a50', '#d8d8d0', '#ffffff'), t=hd, s=1.28, seed=3); m = len(B['P']); r = rng(5); e = 1 - math.exp(-dead / .14); K.append(each(B, v=r.normal(size=(m, 3)) * e * 6, t=(nz(mid(B) - hd + r.normal(size=(m, 3)) * .2) * r.uniform(.8, 5., m)[:, None] + np.array([0, .3, 1.6])) * F(e) + np.array([0, -5 * dead * dead, 0], F), s=max(1 - dead / .9, .05)))
        # a sunburst of gold pulls behind him
        hr = halo_(t); K.append(turn(new(hr, e=hr['e'] * F(.38 * on * fl)), rot(0, 0, t * .22)[0], (0, .62, -1.6), .9 + .1 * f))
        K += [swung(k, t, 0.) for k in column(6, 0, 4.55, t, T6)] + [swung(k, t, 2.) for k in column(6, 5, -4.55, t, T6)]
        L = [lamp(hd + np.array([0, 0, .66]), to=hd + np.array([0, 0, 2.]), w=.3, h=.3, e=np.array([1., .74, .36]) * 210 * on * fl, mir=0, hard=0), lamp((0, 3.0, 5.5), to=(0, 0, 0), w=1.2, h=.6, e=np.array([1., .8, .5]) * 26 * (on * .8 + .05), mir=0)]; k = 1. if dead < 0 else 1 + 1.5 * math.exp(-dead / .1); L += [lamp((-7., 2.5, -4.5), to=(0, .5, 0), w=.5, h=2.5, e=np.array([1., .08, .04]) * (34 if dead < 0 else 85), mir=0, hard=1), lamp((7., 2.5, -4.5), to=(0, .5, 0), w=.5, h=2.5, e=np.array([1., .08, .04]) * (34 if dead < 0 else 85), mir=0, hard=1), key((0, 6., 7.), (0, 0, 0), 30 + 130 * ss(.12, .25, dead), .4), bar((0, 6., 4.), (0, 0, 0), 5., .3, 4.)]
        d = 5.6 + 4.15 * spring(t - 44.12, 5.5, .85) - .45 * f - .5 * ss(45.9, 47.3, t); E = np.array([.8 * math.sin((t - 44.) * .7), -.75 + .30 * (t - 44), d]); A = np.array([0, .10 + .25 * ss(46.6, 47.2, t), 0]); go = clamp((t - 47.02) / .42) ** 2.6; E = E + (np.array([0, 1.22, -2.4]) - E) * go; A = A + (np.array([0, 1.24, -6.]) - A) * ss(47.02, 47.24, t)      # where the head was there is a hole now, and nothing in it
        return dict(cam=shook(rolled(look(E, A, fov=40. + 14 * go, ap=.02 * (1 - go), fd=max(d * (1 - go), .8)), 1.2 * math.sin(t * 2) + 40 * go), shake(t, HB_ + [T6[9]], a=.06)), lamps=L, ink=K, bg=(.010, .003, .002, 1.), far=(60., 12.), vig=.25)
def halo_(t, n=560):
    """the light does not stand round him, it streams away from him"""
    r = rng(12); a = r.random(n) * 6.283; q = (r.random(n) + .30 * (t - 43.) * r.uniform(.8, 1.25, n) + .05 * sum(snap(t - h, .25) for h in HB_ if t > h)) % 1.; ri = 1.2 + 4.6 * q ** .8; l = r.uniform(.3, .9, n) * (.6 + ri * .16) * np.clip(q / .08, .05, 1) * np.clip((1 - q) / .08, .05, 1); u = np.stack([np.cos(a), np.sin(a), 0 * a], 1); K = pull_(u * ri[:, None], u * (ri + l)[:, None] + np.array([0, 0, -.1]), r.uniform(.03, .085, n) * (.6 + ri * .2), seed=12, m=5, col=ramp(rgb('#c22a06', '#8a1204', '#5a0804', '#2a0402'), (ri - 1.) / 4.8 + r.normal(size=n) * .12), col2=ramp(rgb('#ff7a10', '#c22a06', '#8a1204', '#3a0402'), (ri - 1.) / 4.8), h=.25); K['e'][:] = np.clip(1.2 - ri * .2, .05, 1); return K
# ---- the cheapest wine: glass with light coming through
GLASS = rgb('#000d06', '#012214', '#034a28', '#067a40', '#17a34e', '#8fdc84'); Y0 = -1.15
@hold
def bottle(i, lvl=9, s=2.3): K = thing(f'bottle{i % 4}', GLASS, light=(-.70, .20, .60), seed=i, streak=.22, jit=.07, k=1.25, s=s, lvl=lvl, g=.07); q = K['a'].max(1); K['e'] = (np.clip(q, 0, 1) ** 1.6 * (.75 + .5 * rng(i).random(len(q)))).astype(F); return K
@hold
def label(i):
    r = rng(i + 5); y = np.linspace(-.47, .43, 8); a = np.stack([np.full(8, -.42) + r.normal(size=8) * .02, y, np.full(8, .40)], 1); b = np.stack([np.full(8, .42) + r.normal(size=8) * .02, y + r.normal(size=8) * .02, np.full(8, .40)], 1); P = pull_(a, b, .115, seed=i, m=9, col=rgb('#fbf4e2'), col2=rgb('#e6dabc'), h=.10, wob=.004); G = turn(finer(glyph(word(7, i), 100 + i, a=[RD, K0][i % 2], b=[rgb('#8a0308'), rgb('#26262c')][i % 2], h=.20, wild=.35, fat=1.18), 9), None, (0, -.02, .48), .92)
    K = cat(P, G); K['e'][:len(P['P'])] = .22; return warp(K, lambda q: np.stack([.42 * np.sin(q[..., 0] / .42), q[..., 1], q[..., 2] - .42 + .42 * np.cos(q[..., 0] / .42)], -1))
BX = [(i - 3.5) * .86 for i in range(8)]; ROWS = 15
@hold
def rank(j):
    r = rng([6, j]); O = []
    for i in range(-15 - j, 16 + j): x, z = (i + .5 * (j % 2)) * (.86 + .03 * j) + r.normal() * .05, -j * 1.25 + r.normal() * .06; O.append(turn(big_w(bottle(int(r.integers(4)), 1 if j < 3 else 0), 1. if j < 3 else 1.25), rot(r.random() * 6.28, 0, r.normal() * .03)[0], (x, 0, z)))
    return cat(*O)
def crowd(j, t, k):
    """row behind row, and all of them jump"""
    K = rank(j)
    if k <= 0: return K
    x = mid(K)[:, 0]; p = .86 + .03 * j; i = np.floor(x / p + .5 - .5 * (j % 2)).astype(int); u = np.abs(np.modf(np.sin(i * 12.9898 + j * 78.233) * 43758.5453)[0]); b = bt(t) + .5 * (i % 2) + .10 * u + .06 * j; return each(K, t=np.stack([.09 * np.sin(math.pi * b), k * (.20 + .42 * u) * np.abs(np.sin(math.pi * b)), 0 * x], 1))
@scene(T7[0], T7[10], wet=False)
class wine:
    def frame(t, c, p):
        k = int(np.searchsorted(T7, t + 1e-6)) - 1; f = math.exp(-(t - T7[k]) / .09); K = []; q8 = t - T7[7]; dim = .16 + .84 * ss(.05, .5, q8)
        for i in range(8):
            q = t - T7[i]; on = 0. if q < 0 else .20 + 1.05 * math.exp(-q / .16); u = spring(q + .03, 22., .4) if q > -.03 else 0; dn = ss(.45, .9, q); R = rot(.10 * math.sin(t * 3 + i), 0, .13 * math.sin(max(q, 0) * 17) * math.exp(-max(q, 0) * 4.5) + .075 * swing(t, 2, .5 * (i % 2)) * dn)[0]; at = (BX[i] + .035 * swing(t, 2, .5 * (i % 2)) * dn, (.22 * math.exp(-max(q, 0) * 7) * abs(math.sin(max(q, 0) * 14)) if q > 0 else 0) + .10 * abs(math.sin(math.pi * (bt(t) + .5 * (i % 2)))) * dn, 0); B = bottle(i); K.append(turn(new(B, e=B['e'] * F(max(on, .05) * (1.3 if q8 < 0 else .9))), R, at)); L_ = label(i); K.append(turn(new(L_, e=L_['e'] * F(.18 + .9 * on), a=L_['a'] * F(.18 + .62 * min(on * 4.5, 1)), b=L_['b'] * F(.18 + .62 * min(on * 4.5, 1))), R, at))
        for j in range(1, ROWS): lit = .03 if q8 < 0 else .03 + (.24 + .75 * math.exp(-max(q8 - j * .035, 0) / .16)) * ss(j * .035, j * .035 + .05, q8); Q = crowd(j, t, ss(j * .035, j * .035 + .3, q8)); K.append(new(Q, e=Q['e'] * F(lit), a=Q['a'] * F(.35 + .65 * min(1, lit * 2)), b=Q['b'] * F(.35 + .65 * min(1, lit * 2))))
        # somebody long dead stands among them and drinks to us
        if q8 > -.02: Z = statue('transi', rgb('#080204', '#3a0a14', '#b03a4a', '#f0dcc0', '#fffaf0'), light=(-.5, .55, .65), R=rot(-.15 + .1 * math.sin(t * 2))[0], t=(0, 3.7, -6.6), s=10.4, seed=2, spice=np.stack([RD]), much=.08, k=1.35); K.append(Z); hnd = np.array([1.27, 8.95, -6.0]); K.append(turn(new(bottle(1), e=bottle(1)['e'] * F(1.1)), rot(0, 0, 2.05 + .1 * math.sin(t * 5.96))[0], hnd + np.array([-.1, .1, 0]), 1.15)); r = 70; tb = np.arange(int((t - .8) * r), int(t * r)) / r; tb = tb[tb > T7[7] - .3]; n = len(tb); K.append(streak(thrown(np.tile(hnd + np.array([-1.15, -.5, .2]), (n, 1)), np.stack([-1.3 + .35 * np.sin(tb * 40), -.8 + 0 * tb, .5 + .2 * np.cos(tb * 31)], 1), 9., .3), (t - tb).astype(F), .08, (0, 3, 11), .075, a=rgb('#c00418'), b=rgb('#ff4a50'), h=.4, seed=3) if n > 2 else None)
        for i, tt in ((8, T7[8]), (9, T7[9])):
            if t > tt - .05: s_ = spring(t - tt + .05, 24., .42); K.append(turn(finer(glyph(word(7, i), 120 + i, a=RD, b=rgb('#ff5a1a'), h=.26, wild=.5, fat=1.2), 13), rot(0, 0, (.05, -.04)[i - 8])[0], ((-4.3, 4.5)[i - 8], 4.2 + .9 * (1 - s_), -6.2), 5.6 * (1.35 - .35 * s_)))
        Z = [(BX[0], 1.75), (BX[0] + .35, 2.1), (BX[1] + .35, 2.55), (BX[2] + .3, 3.0), (BX[2] + .75, 3.6), (BX[3] - .1, 4.3), (-.15, 5.0), (0, 5.4), (0, 12.2), (0, 13.4)]; kk = min(k, 9); x, d = Z[kk]; x0, d0 = Z[max(kk - 1, 0)] if kk else (BX[0], 1.02); u = spring(t - T7[kk], 13., .78) if kk != 8 else ss(0, .5, t - T7[8]) ** .6; x, d = x0 + (x - x0) * u, d0 + (d - d0) * u; hi = ss(T7[8] - .15, T7[8] + .45, t); fa = max(t - 50.40, 0); E = np.array([x + .08 * math.sin(t * 2), .0 + 4.1 * hi - 135. * fa * fa, d - 12. * fa]); A = (x, -.02 + 2.15 * hi - 24. * fa * fa, -2.5 * hi)
        L = [key((x - 4., 5. + 5 * hi, 6. + 3 * hi), (x, 2.5 * hi, -2. * hi), (90 + 200 * f) * (1 + 6.5 * hi), .4), lamp((x + 5, 5, -9. if hi < .5 else -20.), to=(x, 1. + 2 * hi, 0), w=2., h=2., e=np.array([1., .06, .04]) * (18 + 130 * hi), mir=0, hard=1), bar((x - 4., .5, 3.), (x, 0, 0), .16, 2.5, 7. * (1 - ss(50.02, 50.12, t)) + 1e-3), bar((x + 3.6, .8, 3.4), (x, 0, 0), .12, 2.5, 6. * (1 - ss(50.02, 50.12, t)) + 1e-3)]; return dict(cam=shook(look(E, A, fov=44., ap=.02, fd=float(d - .3)), shake(t, T7[:10], a=.04)), lamps=L, ink=[k_ for k_ in K if k_ is not None], bg=(.002, .006, .003, 1.), far=(90., 14.), vig=.25, floor=(Y0, 1., 1., 0., (.010, .02, .012)))
# ---- from down there
DIRT = [50.97, 51.35, 51.75, 52.02, 52.54, 52.80, 53.07, 53.32]
W_, D_, H_ = 2.6, 1.55, 3.75
LAY = [rgb('#7a0810', '#b0101c', '#3a0408'), rgb('#4a0a78', '#7a1fb8', '#200438'), rgb('#0b5a3a', '#12905a', '#042818'), rgb('#a83a04', '#e06a10', '#4a1402'), rgb('#8a0a5a', '#d01488', '#3a0428'), rgb('#5a0a4a', '#9a1478', '#22041c')]
def strata(y, r):
    """the earth here is old dye, one dried layer on the other, black in between"""
    k = (y + 1.3) * 1.45 + r.normal(size=len(y)) * .13; i = np.floor(k).astype(int) % len(LAY); C = np.stack([LAY[m][r.choice(3, p=[.5, .2, .3])] for m in i]); return np.where((((k % 1.) > .80) | (r.random(len(y)) < .16))[:, None], rgb('#08070a'), C * F(.42))
@hold
def walls():
    r = rng(8); A, B, N, W = [], [], [], []
    for (a, b, nn) in (((-W_, -D_), (W_, -D_), (0, 0, 1)), ((W_, D_), (-W_, D_), (0, 0, -1)), ((-W_, D_), (-W_, -D_), (1, 0, 0)), ((W_, -D_), (W_, D_), (-1, 0, 0))):
        a, b = np.array(a, F), np.array(b, F); L = float(np.linalg.norm(b - a)); m = 16; yy = np.linspace(-1.2, H_ - .12, m); dv = np.array([b[0] - a[0], 0, b[1] - a[1]]) / L; A.append(np.stack([np.full(m, a[0]), yy, np.full(m, a[1])], 1) - np.array(nn) * .30 - dv * .5); B.append(np.stack([np.full(m, b[0]), yy, np.full(m, b[1])], 1) - np.array(nn) * .30 + dv * .5); N.append(np.tile(np.array(nn, F), (m, 1))); W.append(np.full(m, .30)); n = int(110 * L); u = r.random(n); y = r.random(n) ** .8 * (H_ + 1.) - 1.; q = a + (b - a) * u[:, None]; o = np.stack([q[:, 0], y, q[:, 1]], 1) - np.array(nn) * (.24 * r.random(n))[:, None]; d = dv * r.uniform(.12, .42, n)[:, None] + np.stack([0 * u, r.normal(size=n) * .12, 0 * u], 1); A.append(o - d); B.append(o + d); N.append(np.tile(np.array(nn, F), (n, 1))); W.append(r.uniform(.05, .15, n))
    A, B, N, W = map(np.concatenate, (A, B, N, W)); return pull_(A, B, W, seed=8, m=5, face=N, col=strata((A[:, 1] + B[:, 1]) / 2, r), h=.4)
HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4')      # his colour in the whole film
MOURN = [('horsehead', HRP, -3.0, -1.0), ('bull_head', FIRE, 3.0, -1.0), ('skull2', BONE, 3.15, .25), ('lion_head', GOLD, -3.15, .35), ('Television_01', LEMON, -1.9, -2.05), ('horned', BLOOD, 1.9, 2.1), ('david', MOSS, 1.75, -2.1), ('grotesque', PINK, -1.8, 2.1), ('old_gas_mask', MOSS, 3.0, 1.25)]
DYED = [rgb('#e3120b', '#ff5a3a', '#7a0810', '#0b0a0c'), rgb('#ffb400', '#ffe040', '#e06a10', '#0b0a0c'), rgb('#e0107e', '#ff7ab8', '#7a0a4a', '#0b0a0c'), rgb('#0c9c55', '#8af0a8', '#0b4a35', '#0b0a0c'), rgb('#6a1fb8', '#c88aff', '#2a0a50', '#0b0a0c'), rgb('#ff6a10', '#ffc070', '#8a2a04', '#0b0a0c'), rgb('#3a0a14', '#7a0810', '#1a0a10', '#0b0a0c'), rgb('#0b0a0c', '#1a1218', '#060507', '#2a0a10')]      # a shovelful of every dye; the last ones are what they all become
AT = [(-1.40, -.74), (1.34, .70), (-.90, .50), (.82, -.40), (-.36, -.05), (.42, .08), (0, .02), (0, 0)]
LAND = 50.967 - T7[10]      # one falls till the snare
# what is buried with one: with every shovelful comes something that was sung about
GIFT = [('bottle1', WINE, 1.0, (.2, .25, 1.15)), ('alarm_clock_01', rgb('#3a0010', '#b00a30', '#e8204a', '#ff6a7a', '#ffd8d8'), .66, (.45, .25, .35)), ('Television_01', rgb('#3a1000', '#a83a00', '#ff6a00', '#ffa01a', '#ffd86a'), .80, (-.32, .22, -.28)), ('Megaphone_01', rgb('#2a0004', '#a80a14', '#e8202a', '#ff7a6a', '#ffffff'), .84, (.9, .15, .5)), ('skull2', BONE, .66, (.35, -.1, -.4)), ('Ukulele_01', rgb('#1a0424', '#5a0a7a', '#a828c8', '#e070ff', '#ffe0ff'), 1.20, (.25, .1, -.95)), ('pocket_watch', rgb('#3a1a00', '#b87000', '#ffb818', '#ffe070', '#ffffff'), .74, (-.2, .1, .3))]
DOWN = np.array([[-1., 0, 0], [0, 0, -1.], [0, -1., 0]])      # what faces us looks down into the hole
@hold
def gift(j): n, C, s, _ = GIFT[j]; K = thing(n, C, light=(-.6, .75, .35), seed=j + 40, streak=.25, k=1.0, s=s, lvl=1); return new(K, a=K['a'] * F(.62), b=K['b'] * F(.66))
@hold
def clods(j, n=15):
    """a shovelful is not confetti: lumps of old paint, dried and broken"""
    O = []; r = rng([j, 91]); C = DYED[min(j, len(DYED) - 1)]
    for k in range(n):
        B = ball((0, 0, 0), 1., C, int(r.integers(20, 34)), j * 40 + k, g=.12); D_ = nz(B['P']); q = 1 + .20 * np.sin(D_ @ r.normal(size=3) * 3.1 + k) + .16 * np.sin(D_ @ r.normal(size=3) * 5.3 + 2 * k); v = np.clip(.30 + .75 * np.clip(-(D_[:, 2] @ np.array([.25, .85, -.3])), 0, 1), .22, 1.); O.append(new(B, P=(B['P'] * q[..., None]).astype(F), w=B['w'] * F(1.15), a=(any_of(C[[0, 0, 1, 0, 2]], len(D_), r) * v[:, None]).astype(F), b=(any_of(C[[1, 0, 2]], len(D_), r) * v[:, None]).astype(F)))
    return O
@scene(T7[10], at_(8, 0), wet=False)
class grave:
    def frame(t, c, p):
        q = t - T7[10]; K = [walls()]; f = max(math.exp(-(t - x) / .10) if t >= x else 0 for x in [T7[10]] + DIRT)
        for i, (n, C, x, z) in enumerate(MOURN):
            yaw = math.atan2(-x, -z); J, L = act('carry_shovel_1' if i % 2 else 'drink_bottle_1', .3 + i * .31 + q * (1.0 if i % 2 else .8), at=(x, H_, z), size=3.1, yaw=yaw); J = J + np.array([-x * .6, 0, -z], F) * F(.26) * (np.maximum(J[..., 1:2] - H_, 0) / 3.1) ** 1.5; J = chin_up(J, (-x * .5, -1.0, -z * .5), 3.1); K.append(MAN(J, nz(np.array([-x * .3, -1., -z * .3])), 3.1, INKY, light=(.2, -.2, .2), head=n, hC=C, hs=2.5, seed=i, lvl=1, hR=rot(math.pi / 2)[0] if n == 'horsehead' else None))
        s = 1.; G = finer(glyph(word(7, 10), 130, a=rgb('#8a0002'), b=rgb('#2a0003'), h=.16, wild=.18, fat=.98, g=.03), 13); R, o = frame((0, 4.45 + 2.6 * (1 - s), .04), (0, -1, 0), (0, 0, -1)); K.append(turn(G, R, o, 2.72))
        for j, h in enumerate(DIRT[:-1]):      # what they throw down
            e = t - (h - .32)
            if e < 0: continue
            r = rng([j, 31]); m = 64 + 14 * j; (cx, cz), x0 = AT[j], np.array([AT[j][0] * 2.6, H_ + 1.2, AT[j][1] * 4.2]); big = 1. + .10 * j; en = np.stack([cx + r.normal(size=m) * .34 * big, 1.62 - .05 * j + r.random(m) * .14, cz + r.normal(size=m) * .21 * big], 1); st_ = x0 + r.normal(size=(m, 3)) * np.array([.5, .35, .3]); u = np.clip(e / (.32 * r.uniform(.86, 1.22, m)), 0, 1)[:, None]; o = st_ * (1 - u) + en * u + np.array([0, 1., 0]) * (u * (1 - u)) * .9; d = nz(np.stack([r.normal(size=m), 0 * u[:, 0], r.normal(size=m)], 1)) * (.03 + .10 * r.random(m) ** 2)[:, None]; on = (u[:, 0] >= 1); since = np.maximum(e - .36, 0); c_ = np.array([cx, 0, cz]); jo = sum(math.exp(-(t - x) / .11) * math.cos((t - x) * 31) for x in DIRT[j + 1:] if 0 <= t - x < .8); r2 = rng([j, 32]); o = o + (on * (1 - math.exp(-since / .7)))[:, None] * ((o - c_) * [.30, 0, .30] + np.stack([0 * u[:, 0], -.10 * r2.random(m), .10 * r2.random(m)], 1)) + on[:, None] * jo * r2.normal(size=(m, 3)) * .055; P = pull_(o - d, o + d, (.018 + .050 * r.random(m) ** 2) * (1 + .05 * j), seed=j, m=5, face=(0, -1, 0), col=any_of(DYED[min(j, len(DYED) - 1)], m, r, [.38, .22, .16, .24]), h=.4); K.append(each(P, v=r.normal(size=(m, 3)) * np.where(u < 1, 7.0 * (1 - u) + .3, .3) + r2.normal(size=(m, 3)) * (on * (.35 * jo + .30 * (1 - math.exp(-since / .8))))[:, None]))
            # the lumps, and what comes with them
            nc = 15; rc = rng([j, 33]); a_ = rc.random(nc) * 6.283; q_ = rc.random(nc) ** .6 * (.46 + .035 * j); ec = np.stack([cx + np.cos(a_) * q_ * 1.45, 1.62 - .045 * j + .16 * rc.random(nc), cz + np.sin(a_) * q_ * .95], 1); sc = (.085 + .13 * rc.random(nc) ** 1.6) * (1 + .05 * j); s0 = x0 + rc.normal(size=(nc, 3)) * np.array([.45, .3, .3]); uc = np.clip(e / (.30 * rc.uniform(.88, 1.2, nc)), 0, 1); sq = .6 * np.exp(-np.maximum(e - .33, 0) / .05); ax_ = rc.normal(size=(nc, 3))
            for k, B in enumerate(clods(j)):
                x = uc[k]; y = s0[k] * (1 - x) + ec[k] * x + np.array([0, 1., 0]) * (x * (1 - x)) * .9; x >= 1 and y.__iadd__((ec[k] - c_) * [.22, 0, .22] * (1 - math.exp(-since / .7)) + np.array([0, .04 * jo * rc.random(), 0])); K.append(turn(B, axis(ax_[k] * (6. * (1 - x) + .3))[0], tuple(y), float(sc[k])))
            x = clamp(e / .33); g_s = np.array([AT[j][0] * 2.4, H_ + 1.0, AT[j][1] * 4.0]); g_e = np.array([cx * .92, 1.50 - .045 * j, cz * .92]); go_ = np.array(GIFT[j][3]); K.append(turn(gift(j), DOWN @ rot(*(go_ + np.array([2.6, -1.8, 3.4]) * (1 - x) + .10 * jo * np.array([1, -1, 1])))[0], tuple(g_s * (1 - x) + g_e * x + np.array([0, .8 * x * (1 - x) + .05 * jo, 0])), 1.))
        r = rng(77); m = 260; T_ = r.uniform(.45, .95, m); g_ = ((q / T_ + r.random(m)) % 1.); a_ = r.random(m) * 6.2832; sx, sz_ = np.cos(a_), np.sin(a_); ed = np.minimum(W_ / np.maximum(np.abs(sx), 1e-3), D_ / np.maximum(np.abs(sz_), 1e-3)) * .97; st_ = np.stack([sx * ed, np.full(m, H_ + .2), sz_ * ed], 1); en = np.stack([r.normal(size=m) * .75, np.full(m, .75), r.normal(size=m) * .45], 1); o = st_ + (en - st_) * (g_ ** 1.7)[:, None]; d = nz(r.normal(size=(m, 3))) * r.uniform(.02, .08, m)[:, None]; al = DYED[int(np.searchsorted(DIRT, t)) % 6]; K.append(each(pull_(o - d, o + d, r.uniform(.012, .045, m) * np.clip(g_ / .05, .02, 1) * np.clip((1 - g_) / .05, .02, 1) * ss(0, .3, q), seed=78, m=5, face=(0, -1, 0), col=any_of(np.vstack([al, rgb('#08070a', '#3a0408')]), m, r), h=.4), v=r.normal(size=(m, 3)) * (9 * g_)[:, None]))      # and all the while it trickles down from the edge
        lid = ss(53.20, 53.32, t); zz = np.linspace(-1.1, 1.1, 7); dq = q - LAND; E = np.array([.17 * math.sin(t * 2.4), .10 * math.sin(t * 4.9) + (max(3.0 - 5.0 * q - 20.4 * .5 * q * q * 1.02, 0) if dq < 0 else .30 * math.exp(-dq / .13) * abs(math.sin(dq * 17))), .13 * math.cos(t * 1.9)]); K += [pull_(np.stack([np.full(7, -3.4 + 7.4 * (1 - lid)), np.full(7, 1.2), zz], 1), np.stack([np.full(7, 3.4 + 7.4 * (1 - lid)), np.full(7, 1.2), zz], 1), .24, seed=9, m=9, face=(0, -1, 0), col=K0, col2=rgb('#3a0a0c'))] if lid > 0 else []
        out = 1 - ss(53.32, 53.50, t); return dict(cam=shook(rolled(look(E, (0, 5, .01), up=(0, 0, -1), fov=76., ap=.006, fd=4.4), 9 * math.sin(q * 1.9) - 5 + 16 * (1 - ss(0, LAND, q))), shake(t, [T7[10] + LAND], a=.16, tau=.12) + shake(t, DIRT, a=.05)), lamps=[lamp((-1.5, -.75, .9), to=(.45, 5., -.25), w=.5, h=.5, e=np.array([1., .95, .90]) * 72 * (1 + .5 * f) * out, mir=0, hard=1), lamp((3.5, 12., -4.), to=(0, 3, 0), w=.7, h=.7, e=1500 * out, mir=0, hard=1)], ink=K, bg=(*(np.array([.95, .90, .74]) * out), .5), far=(60., 12.), vig=.25)
