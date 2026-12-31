# -*- coding: utf-8 -*-
"""72.01 - 88.29: swallowed. there is a band playing down there, until the beast cannot keep it in"""
from gang import *
from rig import keys, limb, ARM
import props      # screens, dials, candles
S = begin(); SN = [h for h in C_.snare if 72 < h < 88.3]; KK = [h for h in C_.kick if 72 < h < 88.3]; TM = [87.41, 87.67, 87.93, 88.06]; ALL = sorted(SN + KK + TM); BT = [b for b in C_.beats if 71.9 < b < 88.4]
SEA = Sea(layers=((26., 18., .9, .20, 2300), (90., 60., 3., .6, 1000)), seed=4); LOW = [(1.35, 5., .10, 2.6, 0.), (1.9, 2.9, .07, 2.1, 1.), (1.0, 1.7, .04, 1.7, 2.)]
FL = rgb('#1c010a', '#5a0322', '#a80c40', '#ff2f6e', '#ff7fa8', '#ffd0dc'); ACW = rgb('#101200', '#3c4600', '#93a200', '#e8ff10', '#faffa0', '#ffffff'); LE = rgb('#e8ff10')
SPLASH = np.stack([RD, MG, PK, WH, LE, K0])
def beat(t): q, i = last(BT, t); d = (BT[i + 1] - BT[i]) if i + 1 < len(BT) else .53; return i + q / d
# ---- down the gullet
@hold
def gut(n=2500): r = rng(81); return r.random(n) * 6.283, r.random(n), r.uniform(.6, 1.7, n), r.uniform(.12, .36, n), r.normal(size=n), r.normal(size=n)
def gullet(z0, squeeze, L=30., R0=2.5, zend=-1e9, zbeg=1e9, ahead=3.):
    """a wet tube of rings, ahead of us towards -z. squeeze(z): how far it closes there; zend: where it opens"""
    a, u, l, w, j, j2 = gut(); zz = z0 + ahead - ((z0 + ahead - u * L) % L); k = (zz > zend) & (zz < zbeg); num = np.flatnonzero(k); a, l, w, j, j2, zz = a[k], l[k], w[k], j[k], j2[k], zz[k]; fold = np.sin(zz * 2.3 + .7 * np.sin(a * 2 + 1)); s = np.linspace(-.5, .5, 5)[None]; aa = a[:, None] + s * (l / R0)[:, None]; zs = zz[:, None] + s * j2[:, None] * .12; R_ = (R0 * (1 + .07 * np.sin(aa * 3 + zs * .7) + .05 * np.sin(aa * 5 - zs * 1.3)) - .22 * np.sin(zs * 2.3 + .7 * np.sin(aa * 2 + 1)) + .06 * j[:, None]) * (1 - squeeze(zs)); P = np.stack([np.cos(aa) * R_, np.sin(aa) * R_, zs], -1); N = nz(np.stack([-np.cos(aa), -np.sin(aa), .55 * np.cos(zs * 2.3)], -1)); v = .42 + .36 * fold + j * .10; return ink(P.astype(F), N.astype(F), w, h=.30, a=ramp(FL, v), b=ramp(FL, v + j2 * .16), seed=81, g=.07, i=num)
@hold
def good(n, C, s): return thing(n, C, light=(-.4, .6, .7), s=s, seed=3, lvl=1, streak=.25)
@hold
def gall(n=1500): r = rng(83); return r.random(n) * 6.283, r.random(n), r.uniform(.9, 2.6, n), r.uniform(.16, .46, n), r.normal(size=n), r.normal(size=n), r.uniform(1.6, 4.2, n)
def bile(z0, t, squeeze, L=30., R0=3.38, zend=-1e9, ahead=3., run=1.):
    """what stands behind the folds: acid, thick as paint, and it runs"""
    a, u, l, w, j, j2, v = gall(); zz = z0 + ahead - ((z0 + ahead - u * L - run * v * t) % L); k = zz > zend; num = np.flatnonzero(k); a, l, w, j, j2, zz = a[k], l[k], w[k], j[k], j2[k], zz[k]; s = np.linspace(-.5, .5, 7)[None]; zs = zz[:, None] + s * l[:, None]; aa = a[:, None] + .30 * run * t + .16 * np.sin(zs * 1.7 + j[:, None] * 3 + t * 3) + .10 * s * j2[:, None]; R_ = (R0 + .09 * np.clip(j, -1, 2)[:, None] + .14 * np.sin(zs * 1.3 + aa * 2 + t * 4)) * (1 - squeeze(zs)); P = np.stack([np.cos(aa) * R_, np.sin(aa) * R_, zs], -1); N = nz(np.stack([-np.cos(aa), -np.sin(aa), .35 * np.cos(zs * 1.3 + aa * 2 + t * 4)], -1)); q = .50 + .13 * j + .16 * np.sin(zz * 1.3 + a * 2 + t * 4)
    return ink(P.astype(F), N.astype(F), w[:, None] * (1 - .55 * np.abs(2 * s) ** 2.4), h=.55, a=ramp(ACW, q), b=ramp(ACW, q + .22 * j2), seed=85, g=.05, i=num)
def lake(t, z, R1=9.):
    """what he falls into: it turns, and it has a hole"""
    r = rng(87); n = 900; q = R1 * np.sqrt((np.arange(n) + .5) / n); a = np.arange(n) * 2.39996 - t * (2.6 / (1 + .5 * q)) * 2; th = np.linspace(-.5, .5, 7)[None] * (r.uniform(.9, 2.2, n) / (q + .55))[:, None]; aa = a[:, None] + th; qq = q[:, None] + .22 * th * q[:, None]; Z = z - 1.6 * np.exp(-(qq / 1.1) ** 2) + .18 * np.sin(qq * 2.2 - t * 9 + aa * 2); P = np.stack([np.cos(aa) * qq, np.sin(aa) * qq, Z], -1); N = nz(np.stack([-.35 * np.cos(aa) * np.cos(qq * 2.2 - t * 9 + aa * 2), -.35 * np.sin(aa) * np.cos(qq * 2.2 - t * 9 + aa * 2), 1 + 0 * aa], -1)); v = .47 + .16 * np.sin(q * 2.2 - t * 9 + a * 2) + .11 * r.normal(size=n) - .35 * np.exp(-(q / .8) ** 2)
    return ink(P.astype(F), N.astype(F), (r.uniform(.24, .44, n) * (.45 + .55 * np.minimum(q / 2., 1)))[:, None] * (1 - .5 * np.abs(np.linspace(-1, 1, 7))[None] ** 2.4), h=.5, a=ramp(ACW, v), b=ramp(ACW, v + .16 * r.normal(size=n)), seed=88, g=.05)
def squirt(t, z, E, hits, far=(3.5, 9.), m=70):
    """each blow presses some of it through the folds"""
    O = []
    for i, h in enumerate(hits):
        e = t - h
        if .0 < e < .55: r = rng([i, 86]); a = r.random(m) * 6.283; d = np.stack([np.cos(a), np.sin(a), 0 * a], 1); zz = z(h) - r.uniform(*far, m); P0 = d * 2.35 + np.stack([0 * a, 0 * a, zz], 1); V = -d * r.uniform(2.5, 8.5, m)[:, None] + np.stack([r.normal(size=m) * .8, r.normal(size=m) * .8, r.uniform(-3., 3.5, m)], 1); K = streak(thrown(P0, V, 6., .8), e, r.uniform(.04, .11, m), E, r.uniform(.04, .15, m), a=any_of(np.stack([LE, LE, rgb('#faffa0'), rgb('#93a200'), WH]), m, r), seed=i, h=.7); K['w'] = K['w'] * np.clip((np.linalg.norm(K['P'] - np.asarray(E, F), axis=-1).min(1) - .7) / .9, 0, 1)[:, None].astype(F); O.append(K)
    return O
JUNK = [('Television_01', LEMON, 1.0), ('chinese_armchair', BLOOD, 1.4), ('bottle1', WINE, 1.1), ('rubber_duck_toy', LEMON, .8), ('alarm_clock_01', FIRE, .8), ('strawberry_chocolate_cake', PINK, .9), ('boombox', PINK, 1.2), ('Ukulele_01', FIRE, 1.5), ('pocket_watch', GOLD, .8), ('Megaphone_01', BLOOD, 1.0)]
def tumble(t, z, sgn=1., seed=0, fast=1., far=4.2, gap=1.15, R=1.25):
    """he and his things, on the same way down (or up)"""
    O = [fig('swim_free_2', 1.2 + t * 1.3, (.55 * math.sin(t * 2.6), .35 * math.cos(t * 2.1), z - far - .4), 1.9, HRP, 'horsehead', yaw=.6 + t * .9, pitch=.6 + t * 1.6 * fast, roll=.8 * math.sin(t * 2), hC=HRP, hs=1.6, seed=3, light=(0, .3, .95))]
    for i, (n, C, s) in enumerate(JUNK): r = rng([i, 5 + seed]); a = i * 2.4 + t * r.uniform(.4, 1.2) * r.choice([-1, 1]); rad = R * r.uniform(.45, 1.); O.append(turn(good(n, C, s), rot(t * r.normal() * 2 + i, t * r.normal() * 1.6, t * r.normal() * 1.6)[0], (rad * math.cos(a), rad * math.sin(a), z - far - .5 - gap * i + .5 * math.sin(t * 2 + i))))
    for i, (hd, C) in enumerate((('lion_head', BLOOD), ('skull2', INKY), ('bull_head', INKY))): O.append(fig(['fall_back_1', 'dance_break_1', 'swim_fly_1'][i], .5 + t * 1.2, (1.0 * math.cos(i * 2.1 + t), 1.0 * math.sin(i * 2.1 + t), z - far - 2.6 - 2.2 * i), 1.7, C, hd, yaw=i + t * 1.1, pitch=i * 2 + t * 1.7 * fast, seed=i, hC=[GOLD, BONE, FIRE][i], light=(0, .3, .95)))
    return O
GZ = 74.12
def zdown(t): q = t - 72.01; return -(8.5 * q + sum(2.4 * (1 - math.exp(-(t - h) / .12)) for h in ALL if 72 < h <= t))
@scene(72.01, GZ, wet=False)
class down:
    def frame(t, c, p):
        q, i = last(ALL, t); f = math.exp(-q / .09); z = zdown(t); ze = zdown(GZ) - 1.5; zs = z - 6. - 9 * (q / .25); sq = lambda zz: .34 * np.exp(-((zz - zs) / 1.6) ** 2) * math.exp(-q / .3); E = np.array([.35 * math.sin(t * 3.1), .3 * math.cos(t * 2.3), z]); K = [gullet(z, sq, zend=ze), bile(z, t, sq, zend=ze), lake(t, ze - 6.5)] + squirt(t, zdown, E, [h for h in ALL if h < GZ]) + tumble(t - 72, z); near = ss(GZ - .55, GZ, t); L = [lamp((-1.1, 1.2, z + .6), to=(.3, 0, z - 6), w=.35, h=.35, e=np.array([1., .9, .8]) * 95 * (1 + 1.4 * f), mir=0, hard=1), lamp((0, 0, ze - 3.), to=(0, 0, z), w=2.4, h=2.4, e=np.array([1., .96, .30]) * (8 + 3 * near), mir=0), lamp((1.4, -1.2, z - 9), to=(0, 0, z - 13), w=.3, h=.3, e=np.array([1., .25, .1]) * 60, mir=0, hard=1), bar((0, 1.9, z - 2.), (0, -1, z - 5), 1.2, .08, 6.)]
        return dict(cam=shook(rolled(look(E, (.2 * math.sin(t * 2.2), 0, z - 6), fov=78. - 14 * f, ap=.008, fd=4.6), 30 * (t - 72) + 14 * math.sin(t * 2)), shake(t, ALL, a=.07)), lamps=L, ink=K, bg=(.030, .034, .004, .25), far=(70., 14.), vig=.35)
# ---- the hall
XR, YR, YC = 8.4, 8.4, -.4
def arc(th, z, k=1.): return np.stack([XR * k * np.cos(th), YC + YR * k * np.sin(th), np.broadcast_to(z, np.shape(th))], -1)
@hold
def flesh(n=3000): r = rng(82); th = r.uniform(-.25, 3.39, n); z = r.uniform(-9., 17., n); fold = np.sin(z * 2.2 + .8 * np.sin(th * 3)); s = np.linspace(-1, 1, 5)[None]; tt = th[:, None] + s * r.uniform(.05, .15, n)[:, None]; zz = z[:, None] + s * r.normal(size=n)[:, None] * .12; k = 1.07 + .025 * fold + r.normal(size=n) * .008; P = arc(tt, zz, k[:, None]); N = np.stack([-np.cos(tt), -np.sin(tt), .4 * np.cos(zz * 2.2)], -1); v = .40 - .34 * fold + r.normal(size=n) * .12; return ink(P.astype(F), nz(N).astype(F), r.uniform(.13, .36, n), h=.30, a=ramp(FL, v), b=ramp(FL, v + r.normal(size=n) * .16), seed=82, g=.08)
RZ = np.arange(-7.6, 17., 2.55)
@hold
def ribs():
    r = rng(83); P, N, W, C = [], [], [], []; s = np.linspace(0, 1, 9)
    for z in RZ:
        for d in (1, -1):
            for kk, (dz, dk, w) in enumerate(((-.20, .985, .19), (.0, .955, .22), (.20, .985, .19), (.05, .965, .10))): th = 1.50 - 1.78 * s; th = th if d > 0 else math.pi - th; w_ = w * (1 - .62 * s ** 2.2); q = arc(th, z + dz * (1 - .5 * s) + .22 * np.sin(s * 3 + z) + .8 * s ** 2, dk + .012 * r.normal()); P.append(q); N.append(np.stack([-np.cos(th), -np.sin(th), np.full(9, dz * 4.)], -1)); W.append(w_); C.append(rgb(['#b8a888', '#fff6e0', '#d8c8a4', '#ffffff'][kk]))
    P, N, W, C = np.array(P, F), nz(np.array(N, F)), np.array(W, F), np.array(C); K = ink(P, N, W, h=.22, a=C, b=C * F(.7), seed=83, g=.12); sp = [ball((0, YC + YR * .985, z), .52, rgb('#fff6e0', '#e0d0aa', '#b8a888', '#ffffff'), 26, int(z * 10) + 200) for z in RZ]; return K, cat(*sp)
def hall(f): k = np.array([1 - .06 * f, 1 - .05 * f, 1.], F); R_, S_ = ribs(); return [new(K, P=K['P'] * k) for K in (flesh(), R_, S_)]
AM = [(x, y) for y in range(3) for x in range(7)]
@hold
def amps():
    O = []
    for i, (x, y) in enumerate(AM):
        r = rng(i + 90); tv = (x + y) % 2 == 1; at = ((x - 3) * 1.86 + r.normal() * .04, .62 + .62 + y * 1.28, -5.3 + r.normal() * .08); O.append(statue('Television_01', INKY, light=(0, .4, .9), R=rot(r.normal() * .06)[0], t=at, s=1.72, seed=i, lvl=1) if tv else statue('boombox', [BLOOD, INKY, PINK][i % 3], light=(0, .4, .9), R=rot(r.normal() * .06)[0], t=at, s=1.80, seed=i, lvl=1))
    return cat(*O)
def screens(t, f):
    O = []
    for i, (x, y) in enumerate(AM):
        if (x + y) % 2 == 0: continue
        r = rng([i, int(t * 15)]); at = np.array([(x - 3) * 1.86 - .16, .62 + .62 + y * 1.28 + .02, -4.58]); n = 5; yy = np.linspace(-.42, .42, n); O.append(new(pull_(at + np.stack([np.full(n, -.52), yy, 0 * yy], 1), at + np.stack([np.full(n, .52), yy, 0 * yy], 1), .12, seed=i, m=3, col=any_of(np.stack([LE, WH, PK, K0, LE]), n, r), h=.15), e=(r.random(n) * (1.1 + 2.2 * f)).astype(F)))
    return O
@hold
def stage_():
    r = rng(84); n = 15; z = np.linspace(-6., .5, n); O = [pull_(np.stack([np.full(n, -7.2), np.full(n, .55), z], 1), np.stack([np.full(n, 7.2), np.full(n, .55), z], 1), .27, seed=84, m=5, face=(0, 1, 0), col=rgb('#0c0a0e'), col2=rgb('#2a2430'), h=.14)]; x = np.linspace(-7, 7, 34); O.append(pull_(np.stack([x, np.full(34, .60), np.full(34, .66)], 1), np.stack([x + r.normal(size=34) * .05, np.full(34, -.5), np.full(34, .70)], 1), .20, seed=85, m=5, col=any_of(np.stack([RD, WH]), 34, r), h=.2)); return cat(*O)
@hold
def kit_():      # the drums: on the big one, their name
    at = np.array([0, 1.75, -2.75]); O = [drum(at, 1.12, 1.0, skin=WH, shell=RD, axis_=(0, .06, 1), seed=1, n=15), drum((-1.35, 1.95, -2.9), .55, .55, shell=RD, axis_=(.12, 1, .45), seed=2), drum((1.35, 1.95, -2.9), .55, .55, shell=RD, axis_=(-.12, 1, .45), seed=3), drum((-.62, 3.0, -3.1), .48, .42, shell=RD, axis_=(.1, .9, .6), seed=4), drum((.62, 3.0, -3.1), .48, .42, shell=RD, axis_=(-.1, .9, .6), seed=5)]; O.append(finer(turn(glyph(word(8, 7), 402, a=K0, b=rgb('#5a0410'), h=.16, wild=.6, fat=1.25), rot(0, -.06)[0], at + np.array([0, .01, .09]), 1.6), 5)); return cat(*[finer(o, 5) for o in O])
@hold
def cym(): O = []; [O.append(finer(hoop((0, 0, 0), R_, .085, np.stack([GOLD[3], GOLD[4], GOLD[5]]), 9, (0, 1, 0), seed=i, h=.12), 5)) for i, R_ in enumerate((.12, .28, .44, .58))]; return cat(*O)
def guitar(J, size, yaw=0., C=FIRE, s=1.05, tilt=1.95, t=0., low=.0, wide=1.):
    """hung round his neck; returns it and where his hands go"""
    Rb = rot(yaw)[0]; ce = .5 * (J[0, SPINE] + J[0, HIPS]) + Rb @ np.array([-.02, .02 + low, .13], F) * size; Rg = Rb @ rot(0, 0, tilt)[0].astype(F); up = Rg @ np.array([0, 1., 0], F); G = turn(thing('Ukulele_01', C, light=(-.3, .6, .7), seed=2, streak=.3), Rg, ce + up * .10 * s * size, s * size); neck = ce + up * .40 * s * size + Rb @ np.array([0, 0, .05], F) * size; pick_ = ce - up * .10 * s * size + Rb @ np.array([0, .075 * math.sin(beat(t) * 12.566), .09], F) * size; return G, neck, pick_
def player(i, t, f, at, size, C, hd, yaw, clip='dance_headbang_1', gC=FIRE, hC=None, ph=0., tilt=-1.95):
    tt = beat(t) * .3375 + ph; J, L = act(clip, tt, at=at, size=size, yaw=yaw); G, nk, pk = guitar(J, size, yaw, gC, t=t, tilt=tilt); return [G, fig(clip, tt, at, size, C, hd, yaw=yaw, hs=1.75, seed=i, hC=hC, hands={'r': (nk, (-1, -1, .2)), 'l': (pk, (1, -.6, -.3))} if tilt < 0 else {'l': (nk, (1, -1, .2)), 'r': (pk, (-1, -.6, -.3))}, light=(-.4, .6, .7), k=1.2, streak=.3)], J
def wall_(t, f): return rays((0, 3.2, -8.8), (0, 0, 1), .3, 9.5, 620, np.stack([rgb('#ff2f6e'), rgb('#2a0312'), rgb('#e8ff10'), rgb('#2a0312')]), sect=28, seed=5, w=.42, e=.06 + .55 * f, spin=t * .35 + .10 * f, l=(1., 2.6))
def band(t, f, E, close=0):
    """who they are"""
    O = [kit_()]; b = beat(t); y0 = .58
    for x, y, z, tl in ((-1.95, 3.35, -3.1, .3), (1.95, 3.35, -3.1, -.3), (0, 4.25, -3.4, 0)): w = .30 * f * math.sin(t * 60 + x); O.append(turn(cym(), rot(0, .35 + w, tl)[0], (x, y, z), 1.25)); O.append(pull_((x, y - .05, z), (x * .96, .6, z - .1), .035, seed=int(x * 9) + 70, m=5, col=rgb('#d8d0c0')))
    # the drummer has four arms and beats with bones
    bob = .14 * f; hd = np.array([0, 3.72 - bob, -4.0]); O.append(statue('skull2', BONE, light=(0, .5, .85), R=rot(.25 * math.sin(b * 3.1416), .15 + .5 * f)[0], t=hd, s=1.25, seed=4, k=1.25)); O.append(hair(lambda x: (rot(.25 * math.sin(beat(x) * 3.1416), .15 + .5 * math.exp(-last(ALL, x)[0] / .09))[0], np.array([0, 3.72 - .14 * math.exp(-last(ALL, x)[0] / .09), -4.0])), t, 1.25, E, np.stack([K0, RD, K0]), 150, 1.3, seed=31, w=.04)); O.append(statue('david', INKY, keep=lambda c: c[:, 1] < -.05, t=(0, 3.35, -4.1), s=2.4, seed=5, lvl=1))
    for k, (sx, tx, ty, tz) in enumerate(((-1, -1.35, 2.1, -2.85), (1, 1.35, 2.1, -2.85), (-1, -1.7, 3.5, -3.05), (1, .62, 3.15, -3.05))):
        q, i = last(SN if k % 2 else KK, t); up = 1 - math.exp(-q / .09) if q < 5 else 1.; nx = [h for h in (SN if k % 2 else KK) if h > t]; up *= 1 - math.exp(-((nx[0] - t) if nx else 9.) / .05); H_ = np.array([tx * .92, ty + .28 + .75 * up, tz - .28]); S_ = np.array([sx * (.42 + .1 * (k > 1)), 3.0 + .35 * (k > 1), -4.0]); A, (pa, Rh) = arm(S_, H_, pole=(sx, -.3, .2), fdir=(tx * .1, -.5 + .5 * up, .9), palm=(0, -1, 0), hand='fist', size=2.7, C=BONE, flip=sx < 0, seed=k, lvl=1, light=(0, .5, .85)); tip = np.array([tx, ty + .10 + 1.1 * up, tz + .15]); O += [A, pull_(pa - (tip - pa) * .35, tip, .055, seed=k + 60, m=5, col=rgb('#fff6e0'), col2=rgb('#c8b890'), h=.5), ball(tip, .10, rgb('#fff6e0', '#d8c8a4'), 12, k)]
    O.append(player(2, t, f, (-3.1, y0, -1.9), 2.75, BLOOD, 'lion_head', .28, gC=LEMON, hC=GOLD)[0][0]); O.append(player(2, t, f, (-3.1, y0, -1.9), 2.75, BLOOD, 'lion_head', .28, gC=LEMON, hC=GOLD)[0][1]); q = player(4, t, f, (3.1, y0, -1.9), 2.85, MOSS, 'bull_head', -.28, gC=INKY, hC=FIRE, ph=.6, tilt=1.95)[0]; O += q
    return O
def singer(t, f, at=(0, .58, -.75), size=2.85, yaw=0., aim=(0, .1, 1)):
    tt = beat(t) * .3375 + .2; J, L = act('dance_headbang_1', tt, at=at, size=size, yaw=yaw); J = chin_up(J, aim, size); a = nz(np.asarray(aim, F)); m = J[0, HEAD] + a * .42 * size + np.array([.03, -.09, 0], F) * size; Rm = frame((0, 0, 0), a)[0] @ rot(math.pi / 2)[0]; Mg = turn(thing('Megaphone_01', rgb('#3a0206', '#a00a12', '#e3120b', '#ff5a3a', '#ffd0b0'), light=(-.4, .6, .7), seed=4, streak=.3), Rm, m, .95 * size * (.36 + .03 * f)); up = 1 + .15 * math.sin(beat(t) * 6.283); h2 = J[0, LSH] + np.array([.20, .34 * up, .10], F) * size; return [Mg, fig('dance_headbang_1', tt, at, size, INKY, 'horsehead', yaw=yaw, hs=1.7, hC=BONE, chin=aim, hands={'r': (m - a * .10 * size + np.array([-.02, -.10, 0], F) * size, (-1, -.8, 0)), 'l': (h2, (1, -.3, 0))}, seed=3, light=(-.4, .5, .75), k=1.2)], m
# ---- hands
PO = ['horns', 'fist', 'open', 'horns', 'one', 'horns', 'fist', 'open', 'two', 'horns', 'claw', 'horns']; HC = [INKY, INKY, BLOOD, INKY, BONE, INKY, PINK, INKY, GOLD, INKY, BLOOD, MOSS]
@hold
def hv(i): r = rng(i + 300); fl = i % 2 == 0; H_ = (.16 * r.normal(), .98 + .1 * r.random(), -.18 + .1 * r.normal()); K, (at, Rh) = arm((0, 0, 0), H_, pole=(1 if fl else -1, 0, .4), fdir=(.12 * r.normal(), 1, -.10), palm=(0, 0, -1), hand=PO[i % 12], size=4.0, C=HC[i % 12], flip=fl, seed=i, lvl=1, light=(0, .5, -.85), k=1.3); return K
@hold
def crowd_(): r = rng(301); n = 92; x = r.uniform(-7., 7., n); z = 1.25 + 13. * r.random(n) ** 1.45; return x, z, r.random((n, 5))
def hands_(t, f, E, k_=1.):
    x, z, v = crowd_(); b = beat(t); O = []
    for i in range(len(x)):
        if z[i] > E[2] + .3: continue
        near = abs(x[i] - E[0]) < .9 and E[2] - z[i] < 3.4; p_ = abs(math.sin((b + v[i, 0] * .22) * math.pi)); y = -.62 + .42 * v[i, 1] + .34 * p_ * k_ + .16 * f - (.75 if near else 0); O.append(turn(hv(i % 12), rot(.5 * (v[i, 2] - .5) - x[i] * .05, .30 * p_ * k_ - .15, .22 * math.sin(b * 3.1416 + i) * (v[i, 3] - .3))[0], (x[i], y, z[i]), 1.05 + .45 * v[i, 4]))
    return O
def shine(t, f, k=1.): return [key((-5.2, 7., 6.5), (0, 1.8, -2), 520 * k * (.55 + 1.5 * f), .4), lamp((4.6, 6.8, -4.4), to=(0, .5, 4.), w=.5, h=.5, e=np.array([.9, 1., .25]) * 330 * k * (.6 + .8 * f), mir=0, hard=1), lamp((-4.6, 6.8, -4.4), to=(0, .5, 4.), w=.5, h=.5, e=np.array([1., .35, .55]) * 330 * k * (.6 + .8 * f), mir=0, hard=1), lamp((0, .15, 5.), to=(0, 5, 4.9), w=6., h=5., e=np.array([.80, 1., .05]) * .55, mir=0), bar((0, 7., 2.), (0, 2, -2), 4., .2, 5.), lamp((0, 2.2, 14.), to=(0, 3, 0), w=2., h=2., e=np.array([1., .55, .65]) * 7 * k, mir=0)]
def acid(t, E, go=(0, -1)): return SEA(t, E, go, ACW, W=LOW, lum=.44, tilt=.65, high=1.1, sun=(0, -1), g=.08)
@scene(GZ, 76.22, wet=False)
class arena:
    def frame(t, c, p):
        q, i = last(ALL, t); f = math.exp(-q / .10); u = t - GZ; E = path(t, [(GZ, (0, 6.0, 15.5)), (74.6, (.5, 3.6, 11.6)), (75.3, (-.5, 2.05, 7.9)), (76.22, (.1, 1.95, 4.6))]); A = path(t, [(GZ, (0, 3.0, -3)), (75.2, (0, 2.7, -3)), (76.22, (0, 2.6, -3))]); K = hall(f) + [stage_(), amps(), wall_(t, f)] + screens(t, f) + band(t, f, E) + singer(t, f)[0] + hands_(t, f, E) + acid(t, E); return dict(cam=shook(rolled(look(E, A, fov=62. - 5 * f, ap=.02, fd=float(max(E[2] + 1., 3.))), 7 * math.sin(u * 2.) + (12 * math.exp(-u / .25))), shake(t, ALL, a=.05)), lamps=shine(t, f), ink=K, bg=(.05, .004, .015, .7), far=(90., 14.), vig=.3)
@scene(76.22, 78.33, wet=False)
class three:      # they come up to the edge
    def frame(t, c, p):
        q, i = last(ALL, t); f = math.exp(-q / .10); u = t - 76.22; E = np.array([-2.7 + 2.9 * u / 2.1, 1.05 + .12 * math.sin(t * 3), 3.35 - .5 * f - .3 * u]); K = hall(f) + [stage_(), amps(), wall_(t, f)] + screens(t, f) + band(t, f, E) + singer(t, f, aim=(-.18 + .2 * u / 2.1, .02, 1))[0] + hands_(t, f, E) + acid(t, E); return dict(cam=shook(rolled(look(E, (.0 - .5 + .5 * u / 2.1, 2.55, -2.), fov=68. - 6 * f, ap=.02, fd=4.6), -8 + 8 * u), shake(t, ALL, a=.05)), lamps=shine(t, f, 1.05), ink=K, bg=(.05, .004, .015, .7), far=(90., 14.), vig=.3)
# ---- the strings: what they do is what the guitar does
ZW = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'song', 'strings.npz')); WV, WF, WT = ZW['w'].astype(F), float(ZW['fs']), float(ZW['t0']); GH = [h for h in C_.hits if 78.2 < h < 81.4]
YS = [1.35 - .05 * k for k in range(6)]; ZS = [-3.1 + 1.24 * k for k in range(6)]; RS = [.21, .185, .16, .135, .112, .092]
HN = [78.328, 78.856, 79.384, 79.911, 80.436, 80.827]; SNAP = 81.217; BACK = [7.6, 6.7, 5.8, 4.9, 3.9, 2.6]      # the hand comes down on the beat, and every time nearer; the last time on him
def pluck(k, x, t, slow=.030, v=26.):
    """height of string k at x: the guitar's own wave, running out from where it was struck, thirty times slower"""
    H_ = [h for h in HN if h <= t]; y = 0 * x
    for h in H_[-3:]: q = t - h; xh = strike(h); d = np.abs(x - xh); tau = q * slow * 1.6 + .004 - d / v * .030 + .030; w = np.interp(np.clip(h + .01 + tau * 1.3 - WT, 0, 99) * WF, np.arange(WV.shape[1]), WV[k]); y = y + w * np.exp(-q / .42) * np.exp(-d / 13.) * (d < 60 * q + .4) * (1.25 + .12 * k)
    return y
def xcam(t): q = t - 78.33; return 9.5 * q + sum(1.1 * (1 - math.exp(-(t - h) / .15)) for h in HN if h <= t)
def xrun(t): return xcam(t) + 9.
def strike(h): return xrun(h) - BACK[HN.index(h)]
XH = xrun(SNAP) + 1.0; KZ = 3; RUN = 4.3      # the middle of the hole; which string he is on; how tall he is there
HOPS = [(h + b / 60., T_, H_) for h, b, T_, H_ in zip(HN, BACK, (.38, .40, .40, .43, .33, .28), (1.0, 1.2, 1.35, 2.3, 1.6, .7))]
def hop(t):
    """-> how high he has been thrown, how far through it he is, which one"""
    for j, (h, T_, H_) in enumerate(HOPS):
        if 0 <= t - h < T_: x = (t - h) / T_; return 4 * x * (1 - x) * H_, x, j
    return 0., 0., -1
def sagx(x, t): j = hop(t); return -.24 * np.exp(-((x - xrun(t)) / 1.3) ** 2) * (1 if j[2] < 0 else max(0., 1 - j[1] * 6)) * (t < SNAP)
def foot(t): j = hop(t); return YS[KZ] + .10 + (float(pluck(KZ, np.array([xrun(t)]), t)[0]) * .6 - .24 if j[2] < 0 else 0.) + j[0]
@hold
def neckwood(): r = rng(86); n = 1500; x = r.uniform(-10, XH - 9.5, n); z = r.uniform(-5.2, 5.2, n); l = r.uniform(.8, 2.8, n); l = np.minimum(l, XH - 8.6 - x); return pull_(np.stack([x - l, r.normal(size=n) * .02, z], 1), np.stack([x + l, r.normal(size=n) * .02, z + r.normal(size=n) * .06], 1), r.uniform(.16, .42, n), seed=86, m=5, face=(0, 1, 0), col=any_of(rgb('#12040a', '#2a0612', '#4a0a1c', '#0a0608', '#6a1024'), n, r), h=.25)
@hold
def frets():
    x = np.arange(-8, XH - 9., 3.6); n = len(x); O = [pull_(np.stack([x + d, np.full(n, .14 + .12 * (k == 1)), np.full(n, -5.3)], 1), np.stack([x + d, np.full(n, .14 + .12 * (k == 1)), np.full(n, 5.3)], 1), .13, seed=87 + k, m=9, face=((k - 1) * .8, 1, 0), col=[rgb('#a89860'), rgb('#fff6d0'), rgb('#c8b878')][k], h=.25) for k, d in enumerate((-.14, 0, .14))]; m = x[1::2] + 1.8; m = m[m < XH - 10.]; O += [finer(ball((a, .02, 0), .62, rgb('#fff6e0', '#ffd0dc', '#ffffff'), 40, 88 + i), 9) for i, a in enumerate(m)]; return cat(*O)
@hold
def body_():
    """the guitar: yellow, with a painted ring round the hole. the hole is a vat"""
    r = rng(92); n = 3400; x, z = r.uniform(XH - 15, XH + 30, n), r.uniform(-19, 19, n); l = r.uniform(.8, 2.4, n); d = np.minimum(np.hypot(x - l - XH, z), np.minimum(np.hypot(x + l - XH, z), np.hypot(x - XH, z))); k = (d > 8.9) & ((x - l > XH - 9.4) | ((np.abs(z) > 5.7) & (x - l > XH - 15 + .06 * (np.abs(z) - 11) ** 2))); O = [pull_(np.stack([x - l, .02 * r.normal(size=n) - .06, z], 1)[k], np.stack([x + l, .02 * r.normal(size=n) - .06, z + .1 * r.normal(size=n)], 1)[k], r.uniform(.24, .60, n)[k], seed=92, m=5, face=(0, 1, 0), col=any_of(rgb('#ffd400', '#ffe23a', '#f0b800', '#fff07a', '#ff9a00'), n, r)[k], h=.28)]
    for i, (R_, w, C) in enumerate(((6.62, .26, K0), (7.06, .27, RD), (7.50, .27, WH), (7.94, .27, MG), (8.38, .27, OR), (8.80, .26, K0), (9.16, .22, WH))): m = 24; a = (np.arange(m)[:, None] + np.linspace(-.10, 1.10, 5)[None]) / m * 6.2832 + i; O.append(ink(np.stack([XH + np.cos(a) * R_, .02 + .012 * i + 0 * a, np.sin(a) * R_], -1).astype(F), (0, 1., 0), w, h=.25, a=any_of(np.stack([C, np.asarray(C) * F(.75)]), m, r), b=C, seed=90 + i))
    return cat(*O)
LOADS = np.array(list(LOAD))
def strings(t, x0):
    O = []; n = 28; j0 = int(math.floor((x0 - 4.) / 1.25)); jj = j0 + np.arange(n); xs = jj * 1.25; q = t - SNAP; xb = xrun(SNAP) + .3
    for k in range(6):
        x = xs[:, None] + np.linspace(-.05, 1.30, 9)[None]; y = YS[k] + pluck(k, x, t) + (sagx(x, t) if k == KZ else 0); zz = np.full_like(x, ZS[k]); wd = np.ones(n)
        if q > 0:      # all six at once, and they whip back
            sd = np.where(x > xb, 1., -1.); d = np.abs(x - xb); g = 1 - math.exp(-q / .06); x = x + sd * 11. * g * np.exp(-d / 6.); y = y + g * np.exp(-d / 5.) * (3.4 * np.sin(d * .9 - q * 26 + k) + 3.2); zz = zz + g * np.exp(-d / 5.) * 2.6 * np.cos(d * .8 - q * 23 + 2 * k); wd = np.where((xs < xb + .1) & (xs + 1.3 > xb - .1), .001, 1.)
        for j in range(3): a = j * 2.094 + .5; P = np.stack([x, y + math.sin(a) * RS[k] * .5, zz + math.cos(a) * RS[k] * .5], -1); O.append(ink(P.astype(F), np.broadcast_to(np.array([0, math.sin(a) + .6, math.cos(a)], F), P.shape), (RS[k] * .85 * wd).astype(F), h=.25, a=[rgb('#ffdc5a'), rgb('#ffae00'), rgb('#d85a00')][j], b=[rgb('#fff2b4'), rgb('#ff8a00'), rgb('#7a2004')][j], seed=k * 5 + j, g=.05, L=LOADS[(jj * 7 + k * 3 + j) % len(LOADS)], i=jj + 100))
    return O
def runner(t):
    """-> joints, look. he runs; whatever comes along the string throws him"""
    y, x, j = hop(t); at = (xrun(t), foot(t), ZS[KZ]); yw = math.pi / 2; A_, _ = act('run_sprint_1', t * 1.15, at=at, size=RUN, yaw=yw); J = np.array(A_[0], float); f_ = np.array([1., 0, 0])
    if j >= 0:
        B_, _ = act('leap_run_1', .50 + .58 * x, at=(0, 0, 0), size=RUN, yaw=yw); B_ = np.array(B_[0], float); B_ = B_ + J[HIPS] - B_[HIPS]; m = ss(0, .16, x) * (1 - ss(.86, 1., x)); J = J * (1 - m) + B_ * m
        for l in (1, 0): a = -t * 21. + (0 if l else 2.6); J = limb(J, ARM[l], np.array([.16 * math.cos(a), .10 + .20 * math.sin(a), -.16 if l else .16]) @ np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1.]]), (-.3, -.4, -1. if l else 1.), RUN) if m > .3 else J
        if j == 3: a = 6.2832 * (x - .12 * math.sin(6.2832 * x)); ca, sa = math.cos(a), math.sin(a); c = J[HIPS] + np.array([0, .10 * RUN, 0]); R = np.array([[ca, sa, 0], [-sa, ca, 0], [0, 0, 1.]]); J = (J - c) @ R.T + c; f_ = R @ f_      # once head over heels
    up_ = nz(J[NECK] - J[CHEST]); J[HEAD] = J[NECK] + (up_ * .06 + f_ * .045) * RUN; J[CROWN] = J[HEAD] + (up_ * .8 + np.array([0, .35, 0]) * (j != 3)) * .07 * RUN; return J.astype(F), f_.astype(F)
def blend(A, B, u):
    """from one row of paints to another, however many each of them has"""
    x = np.linspace(0, 1, len(B)); y = np.linspace(0, 1, len(A)); A_ = np.stack([np.interp(x, y, np.asarray(A)[:, k]) for k in range(3)], 1); return (A_ + (np.asarray(B) - A_) * u).astype(F)
def drops(t):
    """the string is gone. he falls into it, and by the time he is down he is one of them, as small as they are, and dyed. -> joints, look, size, paints"""
    q = (t - SNAP) / (CH[0] - SNAP); u = clamp(q); p0 = posts(0)[0]; a = np.array([xrun(SNAP), foot(SNAP - .001), ZS[KZ]]); b = np.array([XH + p0[0], -VH + .05, p0[1]]); y = a[1] + (b[1] - a[1]) * (.18 * u + .82 * u * u); e = ss(0, 1, u); sz = RUN * (TALL / RUN) ** (u ** 1.25); at = np.array([a[0] + (b[0] - a[0]) * e, y, a[2] + (b[2] - a[2]) * e]); J, L_ = act('fall_back_1', .30 + .55 * u, at=(0, 0, 0), size=sz, yaw=math.pi / 2 * (1 - e)); J = np.array(J[0], float); c = J[HIPS].copy(); w = 2.4 * math.sin(math.pi * min(u, 1.)); R = rot(-.9 * w * .4, 0, -w * .5)[0].astype(float); J = (J - c) @ R.T + c + at; return J.astype(F), np.asarray(L_, F), sz, blend(INKY, HRP, float(ss(.25, .9, u)))
def strum(t):
    """where the wrist of the giant is, and how far the blow has gone"""
    Y_, Z_, D_ = [(78.2, 2.0, 0)], [(78.2, -4.6, 0)], [(78.2, BACK[0], 0)]
    for h, b in zip(HN, BACK): Y_ += [(h - .17, 5.2, 0), (h - .05, 2.5, 1.8), (h + .05, 1.5, 0), (h + .17, 4.6, 0)]; Z_ += [(h - .17, -4.6, 0), (h - .05, -4.2, 0), (h + .05, 3.6, 1.2), (h + .17, 2.2, 0)]; D_ += [(h - .10, b, 0), (h + .06, b, 0)]
    Y_ = sorted(k for k in Y_ if k[0] > 78.17) + [(SNAP - .17, 9., 0), (SNAP, 1.9, 2.2), (SNAP + .05, 1.7, 0), (SNAP + .22, 12., 0)]; Z_ = sorted(k for k in Z_ if k[0] > 78.17) + [(SNAP - .17, -4., 0), (SNAP, .4, 0), (SNAP + .22, -7., 0)]; D_ = D_[1:] + [(SNAP - .05, 0., 0), (SNAP + .1, 0., 0)]
    return np.array([xrun(min(t, SNAP)) - keys(t, D_), keys(t, Y_), keys(t, Z_)])
GS = 52.
def giant(t, x0, f):
    """whose guitar it is"""
    tip = strum(t); slap = ss(SNAP - .20, SNAP - .06, t); fd = nz(np.array([.42, -.80, .42]) * (1 - slap) + np.array([.62, -.45, .64]) * slap); pm = nz(np.array([.20, -.42, -.88]) * (1 - slap) + np.array([.1, -1., -.1]) * slap); H_ = tip - fd * LH * GS * .80 + np.array([0, .3, 0]); S_ = H_ + nz(np.array([-.52, .70, -.48])) * (LU + LF) * GS * .95; A, (pa, Rh) = arm(S_, H_, pole=(-1, -.2, .3), fdir=fd, palm=pm, hand='pinch' if slap < .5 else 'open', size=GS, C=BLOOD, seed=7, lvl=9, light=(.1, .8, .55), only='fore'); O = [A]
    if slap < .5: n = 7; v = np.linspace(-1, 1, n); w = np.cross(fd, pm); a = tip + fd * -.75 + w * (v * .80)[:, None] + fd * (-.35 * (1 - v * v))[:, None]; b = tip + fd * (1.05 - .95 * np.abs(v) ** 1.6)[:, None] + w * (v * .34)[:, None]; O.append(pull_(a, b, .17, seed=12, m=5, face=-pm, col=rgb('#f4f0e4'), col2=LE, h=.3))      # what he plucks with
    b_ = beat(t); nod = abs(math.sin(math.pi * b_)) ** 1.5; O.append(fig('stand_shift_1', .4 + t * .25, (x0 + 3.9, -36.2 - 2.6 * (1 - nod), -23. + 2.2 * (1 - nod)), 46., BLOOD, 'lion_head', yaw=.30 + .10 * math.sin(math.pi * b_), chin=nz(np.array([.40, .50 - .52 * (1 - nod), 1.])), hs=1.6, hC=GOLD, seed=2, lvl=9, light=(.35, .75, .5), k=1.05, streak=.3)); return O      # he looks at what runs there, and nods
def below(t):
    """what is at the bottom of it"""
    return [turn(k, None, (XH, -VH, 0)) for k in [well(), skin0()] + souls(min(t, CH[0] - .01))[1:]]
@scene(78.33, 81.48, wet=False)
class wires:
    def frame(t, c, p):
        x0 = xcam(t); q, i = last(HN + [SNAP], t); f = math.exp(-q / .10) if i >= 0 else 0.; w = ss(80.86, SNAP + .02, t); v = ss(SNAP - .02, SNAP + .20, t); lift = .42 * hop(t)[0]
        E = path(t, [(78.33, (6.3, 2.15, 9.0)), (79.3, (7.0, 2.7, 10.2)), (80.2, (7.9, 3.1, 10.8)), (81.0, (8.6, 4.4, 10.4)), (81.48, (9., 6., 9.))]) + np.array([x0, lift, 0]); A = np.array([x0 + 8.5 + .5 * ss(79, 80.6, t), 3.05 + lift, 0]); E2 = path(t, [(80.9, (XH - 1.6, 11.5, 7.0)), (SNAP, (XH - .5, 10.6, 3.6)), (SNAP + .13, (XH - .1, 6.2, 1.0)), (81.484, (XH, VH * (.93 - 1), .02))]); A2 = np.array([XH, -VH * v, 0]); E = E * (1 - w) + E2 * w; A = A * (1 - w) + A2 * w + np.array([0, 5.2 * w * (1 - w), 0]); u2 = ss(80.92, SNAP + .10, t); up_ = nz(np.array([0, 1 - u2, -u2 - 1e-3])); K = [neckwood(), frets()] + strings(t, x0)
        if t < SNAP: J, L_ = runner(t); him = MAN(J, L_, RUN, INKY, head='horsehead', hC=BONE, hs=1.6, seed=3, lvl=1, light=(.2, .7, .65), k=1.2, hR=HORSE); neck = J[NECK]
        else: J, L_, sz, C_i = drops(t); him = MAN(J, L_, sz, C_i, head='horsehead', hC=blend(BONE, HRP, float(ss(.25, .9, (t - SNAP) / (CH[0] - SNAP)))), hs=1.6, seed=3, lvl=1, light=(.2, .7, .65), k=1.2, hR=HORSE); neck = J[NECK]
        K += [him, ribbon(t, lambda b: (np.array([xrun(b) + .1, foot(b) + .80 * RUN, ZS[KZ]]) if b < SNAP else drops(b)[0][NECK].astype(float)) + (neck - (np.array([xrun(t) + .1, foot(t) + .80 * RUN, ZS[KZ]]) if t < SNAP else neck)), 1.9, .20 if t < SNAP else .20 * drops(t)[2] / RUN + .02, RD, E)]; K[-1]['w'] = K[-1]['w'] * np.clip((np.linalg.norm(K[-1]['P'] - np.asarray(E, F), axis=-1) - 1.4) / 2.4, .02, 1).astype(F)
        if t > 79.7: K.append(body_()); K += below(t)
        if t < SNAP + .24: K += giant(t, x0, f)
        if w < .97: K += [turn(k, None, (x0 * .86 + 10.5, -9., -14.), 6.4) for k in hall(f)] + [turn(wall_(t, f), None, (x0 * .86 + 10.5, -9., -14.), 6.4)]
        for j, h in enumerate(HN + [SNAP]):
            e = t - h
            if 0 < e < 1.1: r = rng(int(h * 100)); m = 170 if j < 6 else 420; xh = strike(h) if j < 6 else xrun(SNAP); k = r.integers(6, size=m); P0 = np.stack([xh + r.normal(size=m) * (2.6 if j < 6 else 1.4), np.array(YS)[k] + .1, np.array(ZS)[k] + r.normal(size=m) * .05], 1); V = np.stack([r.normal(size=m) * 2.2 + 2., 3 + 7 * r.random(m) ** 1.6, r.normal(size=m) * 1.6], 1) * (1 if j < 6 else 1.8); K_ = streak(thrown(P0, V, 13., .5), e, r.uniform(.04, .10, m), E, r.uniform(.03, .13, m), a=any_of(np.stack([LE, WH, PK, MG]), m, r), seed=j, h=.4); K_['w'] = K_['w'] * np.clip((np.linalg.norm(K_['P'] - np.asarray(E, F), axis=-1).min(1) - 1.2) / 1.2, 0, 1)[:, None].astype(F); K.append(K_)
        o = 1 - v; g = 1 - ss(80.95, SNAP, t); inn = ss(79.9, 80.6, t); T_ = np.array([XH, -VH, 0.]); L = [key(T_ + (-2.6, VH * .80, 2.4), T_, 430 * .75 * inn, .4)] if inn > 0 else []
        if o > .01: L += [key((x0 + 7., 10.5, 10.), (x0 + 8.8, 1.5, 0), 560 * (.75 + .8 * f) * o, .4), lamp((x0 + 17, 4.5, -7.), to=(x0 + 8.5, 2.5, 0), w=.5, h=2.4, e=np.array([.9, 1., .15]) * 190 * o, mir=0, hard=1)]
        if g > .01: L += [lamp((x0 + 9., 17., -3.), to=(x0 + 4., 6., -22.), w=2., h=2., e=np.array([1., .80, .60]) * 58 * g * (1 + .5 * f), mir=0, hard=1), lamp((x0 + 12, -9., -12.), to=(x0 + 6, 10, -40), w=6., h=4., e=np.array([1., .30, .48]) * 17 * g * (1 + .8 * f), mir=0), bar((x0 + 6, 9., -3.), (x0 + 8, 0, 0), 6., .25, 7. * g)]
        if v > .01: L += [lamp(T_ + (2.6, 2.3, 1.9), to=T_ + (0, .4, -.3), w=.5, h=1.2, e=np.array([1., .42, .60]) * 15 * v, mir=0, hard=1), lamp(T_ + (-2.7, 1.2, -1.6), to=T_ + (0, .4, 0), w=.4, h=1.0, e=np.array([1., .72, .30]) * 16 * v, mir=0, hard=1), lamp(T_ + (0, VH * 1.3, 0), to=T_, w=5., h=5., e=.7 * v, mir=0), bar(T_ + (2.4, 6., -2.), T_, .25, 3., 7. * v), bar(T_ + (-2.6, 4., 1.), T_, .2, 3., 6. * v)]
        fd = float(np.linalg.norm(E - np.array([xrun(min(t, SNAP)), 3., 0]))) * (1 - v) + float(np.linalg.norm(E - A)) * v
        return dict(cam=shook(rolled(look(E, A, up=tuple(up_), fov=(47. - 3 * f) * (1 - w) + (56. - 2.5 * v) * w, ap=.05 * (1 - w) + .004 * w, fd=fd), (3.5 * math.sin(t * 1.4) - 2.) * (1 - w)), shake(t, HN + [SNAP], a=.07)), lamps=L, ink=[k for k in K if k is not None], bg=(.05 - .03 * v, .004, .015 - .005 * v, .7 - .2 * v), far=(120. - 60 * v, 14.), vig=.25 - .05 * v)
def ribbon(t, src, L=1.8, w=.1, C=RD, eye=(0, 0, 9), n=2, lag=.42, seed=0):
    """something red that is still tied to him"""
    s = np.linspace(0, 1, 9); O = []
    for k in range(n): B = np.array([src(t - lag * u) for u in s]); B[:, 1] += .10 * k * s + .16 * np.sin(s * 7 - t * 9 + k * 2) * s; B[:, 2] += .20 * np.sin(s * 5 - t * 7 + k) * s; O.append(B)
    P = np.stack(O).astype(F); return ink(P, facing(P, eye), np.full(n, w)[:, None] * np.linspace(1.1, .55, 9)[None], h=.22, a=C, b=rgb('#ff4a1a'), seed=4 + seed)
# ---- the floor of the vat is the skin of a drum. nobody here jumps: it is the floor that jumps, and it knows where everybody has to come down
CH = [81.484, 82.015, 82.532, 82.945, 83.325, 83.596, 84.119]; NC = 6400; RD_ = 3.0; FLOOR = 83.0
HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4')
def mode(k, x, y):
    """how the skin swings: whatever lies on it ends where it stands still"""
    r = np.sqrt(x * x + y * y); a = np.arctan2(y, x); c = np.cos; pi = np.pi; pl = lambda m, n, s=-1: c(m * pi * x) * c(n * pi * y) + s * c(n * pi * x) * c(m * pi * y)
    return [lambda: pl(2, 5), lambda: pl(1, 6) + .55 * pl(4, 5), lambda: pl(3, 7) + .25 * pl(5, 1), lambda: pl(2, 4, 1) + .3 * pl(1, 5), lambda: c(3 * pi * x) * c(3 * pi * y), lambda: pl(1, 4), lambda: np.sin(5.0 * pi * r + .6)][k % 7]()
@hold
def sand(k):
    """where every grain comes to rest when the skin swings like that"""
    r = rng(k + 500); N_ = 260000; a = r.random(N_) * 6.283; q = np.sqrt(r.random(N_)) * .975; x, y = np.cos(a) * q, np.sin(a) * q; e = 1e-3; f = mode(k, x, y); gx, gy = (mode(k, x + e, y) - f) / e, (mode(k, x, y + e) - f) / e; g = np.sqrt(gx * gx + gy * gy) + 1.; d = np.abs(f) / g; i = np.nonzero(d < .0125 * (1 + .7 * r.random(N_) ** 4))[0]; i = r.choice(i, NC, replace=len(i) < NC); x, y, tx, ty = x[i], y[i], -gy[i] / g[i], gx[i] / g[i]; l = r.uniform(.020, .062, NC); d = nz(np.stack([tx, 0 * tx, ty], 1) + r.normal(size=(NC, 3)) * np.array([.55, .22, .55])) * l[:, None]; o = np.stack([x * RD_, .025 + r.random(NC) ** 2 * .13, y * RD_], 1); K = pull_(o - d, o + d, r.uniform(.020, .046, NC), seed=500, m=3, face=nz(np.stack([r.normal(size=NC) * .5, np.ones(NC), r.normal(size=NC) * .5], 1)), col=K0, h=.7); a = np.arctan2(y, x); return pick(K, np.lexsort((np.sqrt(x * x + y * y), np.round(a * 14))))
@hold
def sandC():
    """the sand is dry dye: each pigment has its own slice of the skin, and every blow mixes them further"""
    r = rng(499); C = np.stack([WH, PK, MG, YE, RD, rgb('#ff7a12')]); n = NC; k = (np.arange(n) * 6 / n + r.normal(size=n) * .32).astype(int) % 6; return C[k], np.where(r.random((n, 1)) < .3, WH, C[k])
SV_ = RD_ * 1.17 / (9. * .955 * float(rad(0.))); VH = 15.5 * SV_      # a vat that has this skin for a floor
@hold
def skin0():
    """black skin, a hoop, nails"""
    r = rng(503); n = 520; q = np.sqrt((np.arange(n) + .5) / n) * RD_ * .99; a = np.arange(n) * 2.39996; o = np.stack([np.cos(a) * q, 0 * a + .012 * r.random(n), np.sin(a) * q], 1); d = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1) * r.uniform(.25, .7, n)[:, None]; return cat(finer(drum((0, 0, 0), RD_ * 1.03, 1.0, skin=rgb('#08070a'), shell=RD, rim=np.stack([GOLD[4], GOLD[5]]), seed=9, n=17), 5), pull_(o - d, o + d, r.uniform(.10, .19, n), seed=503, m=5, face=(0, 1, 0), col=any_of(rgb('#070608', '#0c0a0d', '#120f13'), n, r), col2=rgb('#1c191e'), h=.25, g=.05), *[finer(ball((RD_ * 1.10 * math.cos(a), .02, RD_ * 1.10 * math.sin(a)), .13, np.stack([GOLD[4], GOLD[5]]), 14, i), 5) for i, a in enumerate(np.arange(12) / 12 * 6.2832)])
@hold
def well():
    K = coil(9. * .955, 15.5, 17, np.stack([RD, MG, OR, PK, K0, VI, rgb('#a00a58')]), -1, 8, 5, C2=np.stack([YE, RD, MG, WH, K0, PK]), h=.45); y = mid(K)[:, 1] / 15.5; k = (.10 + .90 * np.clip((y - .10) / .55, 0, 1) ** 1.3)[:, None].astype(F); K = new(K, a=K['a'] * k + rgb('#1a0418') * (1 - k) * .8, b=K['b'] * k + rgb('#4a0820') * (1 - k) * .8); return turn(cat(K, lip(9., .66, MILK, 15.5, seed=3, C2=rgb('#cfc9bc', '#f4efe4'))), None, (0, -.05, 0), SV_)      # deep down there the colours are dark
AT_ = [(-1.3, -.9), (1.5, .3), (-.4, 1.0), (1.35, -1.0), (-1.5, .2), (.55, -1.3), (-.75, -.35), (0., 0.)]      # where the sticks come down
def dent(P, t):
    """the skin goes down under the blow and the blow runs out to the hoop"""
    y = 0 * P[..., 0]
    for j, h in enumerate(CH):
        q = t - h
        if 0 < q < .5: d = np.hypot(P[..., 0] - AT_[j][0], P[..., 2] - AT_[j][1]); y = y - .30 * math.exp(-q / .07) * np.exp(-(d / .8) ** 2) + .10 * math.exp(-q / .16) * np.sin(6. * d - 46. * q) * np.exp(-np.maximum(d - 14. * q, 0) * 4)
    return y * np.clip((RD_ - np.hypot(P[..., 0], P[..., 2])) / .5, 0, 1)
SOUL = [('horsehead', HRP), ('lion_head', FIRE), ('skull2', BONE), ('bull_head', BLOOD), ('Television_01', LEMON), ('horned', GOLD), ('goat', PINK), ('old_gas_mask', MOSS), ('david', ACID), ('theodoric', FIRE), ('zenobia', PINK), ('lion_head', GOLD), ('skull2', PINK), ('bull_head', INKY), ('Television_01', PINK), ('horned', BLOOD), ('goat', BONE), ('old_gas_mask', LEMON), ('david', BONE), ('theodoric', ACID), ('zenobia', LEMON), ('horsehead', INKY), ('lion_head', BLOOD), ('skull2', BONE), ('bull_head', FIRE), ('horned', ACID), ('goat', FIRE), ('old_gas_mask', PINK), ('david', BLOOD), ('theodoric', BONE), ('zenobia', GOLD), ('Television_01', BLOOD)]; SOUL = SOUL[:24]; NS = len(SOUL); TALL = 1.02
@hold
def posts(i):
    """on your marks: the place of everybody when the skin swings like that"""
    P = mid(sand(i))[:, [0, 2]]; r = rng(i + 60); ok = np.hypot(P[:, 0], P[:, 1]) < 2.66
    if i >= 2: ok &= ~((P[:, 1] > .75) & (np.abs(P[:, 0]) < .75 + .55 * (P[:, 1] - .75)))      # nobody stands in front of the eye
    P = P[ok]; k = int(r.integers(len(P))); c = [k]; d = np.linalg.norm(P - P[k], axis=1)
    for _ in range(NS - 1): k = int(d.argmax()); c.append(k); d = np.minimum(d, np.linalg.norm(P - P[k], axis=1))
    Q = P[c]
    if i == 0: return Q
    A = posts(i - 1); free = list(range(NS)); o = np.zeros_like(Q)
    for j in r.permutation(NS): k = min(free, key=lambda f: float(np.sum((Q[f] - A[j]) ** 2))); free.remove(k); o[j] = Q[k]
    return o
LIMP = ['fall_back_1', 'fall_hit_1', 'flip_dive_1', 'swim_fly_1', 'fall_back_1', 'leap_run_1']
def souls(t):
    """thrown up all together, every one another way; down all together, every one the same way"""
    q, i = last(CH, t); O = []
    if i < 0: i, q = 0, 9.
    T = (CH[i + 1] if i + 1 < len(CH) else 84.64) - CH[i]; x = clamp(q / (T * .64)); A, B = posts(max(i - 1, 0)), posts(i); e = x * x * (3 - 2 * x)
    for j, (h, C) in enumerate(SOUL):
        r = rng([i, j, 9]); p = A[j] * (1 - e) + B[j] * e; d = float(np.hypot(*(A[j] - np.array(AT_[i])))); H = min(5.0 * T * T, 1.15) * r.uniform(.6, 1.2) * (1.25 - .13 * d); y = 4 * x * (1 - x) * H; up = 0 < x < .95; w = math.sin(math.pi * min(x / .95, 1.)) if up else 0.
        if up: s = r.normal(size=2); cl, ct = LIMP[(i * 5 + j) % 6], .35 + r.random() * .5 + 1.0 * x; K = fig(cl, ct, (0, -.52 * TALL, 0), TALL, C, h, yaw=r.uniform(-1, 1) * 2.6 * w, seed=j, hs=1.9, hC=C, lvl=1); K = turn(K, rot(0, float(s[0]) * 1.2 * w, float(s[1]) * 1.3 * w)[0], (0, .52 * TALL, 0))
        else: K = fig('cheer_raise_1', 1.12, (0, -.07 * math.exp(-max(q - T * .64, 0) / .05), 0), TALL, C, h, yaw=0., seed=j, hs=1.9, hC=C, lvl=1)
        O.append(turn(K, None, (float(p[0]), y + float(dent(np.array([[p[0], 0, p[1]]]), t)[0]) * (y < .1) + .03, float(p[1]))))
    return O
@scene(81.48, 84.64, wet=False)
class skin_:
    def frame(t, c, p):
        q, i = last(CH, t); i = max(i, 0); T_ = (CH[i + 1] if i + 1 < len(CH) else 84.64) - CH[i]; f = math.exp(-q / .09); B = sand(i); A = sand(i - 1) if i else each(sand(0), t=np.array([0, 0, 0]), s=.01); n = NC; r = rng(i + 40); T = r.uniform(.40, .72, n) * min(T_, .50); x = np.clip(q / T, 0, 1); K_ = lerp(A, B, x * x * (3 - 2 * x)); h = 4 * x * (1 - x) * (r.uniform(.12, 1.9, n) ** 2.0 * 1.15 if t < 82.9 else .05 + .5 * r.random(n) ** 7); a, b = sandC(); K_ = new(K_, a=a, b=b, e=np.full(n, .22 + .55 * f, F)); jit = .03 * math.exp(-q / .2) + .008; K_ = each(K_, v=r.normal(size=(n, 3)) * (x * (1 - x) * 9)[:, None], t=np.stack([r.normal(size=n) * jit * math.sin(t * 91), h + jit * abs(math.sin(t * 77)) * r.random(n) + dent(mid(K_), t), r.normal(size=n) * jit * math.sin(t * 83)], 1)); sk = skin0(); sk = new(sk, P=(sk['P'] + np.stack([0 * sk['P'][..., 0], dent(sk['P'], t), 0 * sk['P'][..., 0]], -1)).astype(F)); u = t - CH[0]
        K = []
        for j, h_ in enumerate(CH + [84.639]):      # bones come down on it like pillars
            e = t - h_
            if not -.12 < e < .24: continue
            sd = 1 if j % 2 else -1; up = (-e / .12) ** 1.2 if e < 0 else (e / .24) ** .8; hit = np.array([AT_[j][0], .22, AT_[j][1]]); d = nz(np.array([.42 * sd, 1.25, -.30])); o = hit + np.array([.5 * sd * up, 2.6 * up, 0]); K += [pull_(o, o + d * 9., .19, seed=j, m=9, col=rgb('#fff6e0'), col2=rgb('#c8b890'), h=.45, face=(0, 0, 1)), pull_(o, o + d * 9., .19, seed=j + 20, m=9, col=rgb('#e8dcc0'), col2=rgb('#a89870'), h=.45, face=(sd, 0, .2)), ball(o, .36, rgb('#fff6e0', '#e0d0aa', '#ffffff'), 60, j)]
        E = path(t, [(81.48, (.0, VH * .93, .02)), (82.015, (.25, 7.9, .5)), (82.532, (.45, 5.6, 1.6)), (82.80, (.30, 3.2, 2.5)), (FLOOR, (.10, 1.30, 2.82)), (83.325, (-.05, .62, 2.78)), (83.9, (-.32, .46, 2.62)), (84.64, (-.62, .40, 2.40))]); A_ = path(t, [(81.48, (0, 0, 0)), (82.015, (.05, 0, 0)), (82.532, (.05, .1, .0)), (82.80, (.0, .2, -.1)), (FLOOR, (0, .38, -.3)), (83.325, (0, .52, -.6)), (83.9, (.05, .56, -.6)), (84.64, (.1, .62, -.6))]); low = ss(82.4, FLOOR, t); K = [well(), sk, pick(K_, np.linalg.norm(mid(K_) - E.astype(F), axis=1) > 1.05)] + K + souls(t); up_ = nz(np.array([0, low, -(1 - low) - 1e-3]))
        return dict(cam=shook(rolled(look(E, A_, up=tuple(up_), fov=56. + 4 * low - 2.5 * f, ap=.004 + .008 * low, fd=float(np.linalg.norm(E - A_)) * (1 - .45 * low)), 26 * u * (1 - low) - 4 * low), shake(t, CH, a=.05 + .02 * low)), lamps=[key((-2.6, VH * .80, 2.4), (0, 0, 0), 430 * (.75 + .6 * f), .4), lamp((2.6, 2.3, 1.9), to=(0, .4, -.3), w=.5, h=1.2, e=np.array([1., .42, .60]) * 15 * (1 + f), mir=0, hard=1), lamp((-2.7, 1.2, -1.6), to=(0, .4, 0), w=.4, h=1.0, e=np.array([1., .72, .30]) * 16 * (1 + f), mir=0, hard=1), lamp((0, VH * 1.3, 0), to=(0, 0, 0), w=5., h=5., e=.7, mir=0), bar((2.4, 6., -2.), (0, 0, 0), .25, 3., 7.), bar((-2.6, 4., 1.), (0, 0, 0), .2, 3., 6.)], ink=K, bg=(.02, .004, .01, .5), far=(60., 14.), vig=.2, shut=.5)
# ---- louder than the beast can bear
@scene(84.64, 86.75, wet=False)
class shout:
    def frame(t, c, p):
        H_ = [h for h in ALL if 84.6 < h < 86.7]; q, i = last(ALL, t); f = math.exp(-q / .10); u = t - 84.64; back = 4.3 + 1.1 * u + sum(.55 * (1 - math.exp(-(t - h) / .10)) for h in H_ if h <= t); E = np.array([.55 * math.sin(u * 1.6), 2.35 + .1 * math.sin(t * 3), -.75 + back]); aim = nz(E - np.array([0, 2.75, -.7]) + np.array([.1, -.05, 0])); Sg, mth = singer(t, f, aim=aim); K = hall(f * 1.5) + [stage_(), amps(), wall_(t, f)] + screens(t, f) + band(t, f, E) + Sg + hands_(t, f, E) + acid(t, E); X_, _ = frame((0, 0, 0), aim)[0], 0
        for j, h in enumerate([h_ for h_ in ALL if 84.2 < h_ < 86.75]):      # what he shouts comes at us
            e = t - h
            if not 0 <= e < .85: continue
            r = rng(int(h * 100)); n = 260; a = r.random(n) * 6.283; rr = (.12 + .9 * r.random(n) ** .6); d = (X_ @ np.stack([np.cos(a) * rr * .62, np.sin(a) * rr * .62, 0 * a + 1.], 0)).T; V = d * r.uniform(6., 13., n)[:, None]; K.append(streak(thrown(mth + aim * .5 + (X_ @ np.stack([np.cos(a) * rr, np.sin(a) * rr, 0 * a], 0)).T * .35, V, 1.2, .8), e, r.uniform(.05, .10, n), E, r.uniform(.02, .085, n), a=any_of(SPLASH, n, r), b=any_of(SPLASH, n, r), seed=j, h=.4))
        return dict(cam=shook(rolled(look(E, (0, 2.62, -1.5), fov=60. + 6 * f, ap=.02, fd=float(E[2] + .4)), 5 * math.sin(u * 3)), shake(t, ALL, a=.09)), lamps=shine(t, f, 1.1), ink=K, bg=(.05, .004, .015, .7), far=(90., 14.), vig=.3)
PU = [86.75, 87.15, 87.28, 87.41, 87.67, 87.93, 88.06]
def zup(t): q = t - 86.75; return -(3.2 * q + sum(3.0 * (1 - math.exp(-(t - h) / .09)) for h in PU if h <= t) + 26 * max(t - 88.06, 0) ** 1.5)
@hold
def fangs(up):
    r = rng([up, 45]); n = 13; a = np.linspace(.12, math.pi - .12, n) + r.normal(size=n) * .03; l = r.uniform(.8, 1.5, n); s = np.linspace(0, 1, 9); O = []
    for k in range(3): c, d = np.cos(a), np.sin(a) * (1 if up else -1); R_ = 2.75; P = np.stack([(c * R_)[:, None] * (1 - s * .42) + (k - 1) * .08 * (1 - s), (d * R_)[:, None] * (1 - s * (l / R_)[:, None] * .9), 0 * c[:, None] + .1 * (k == 1) - .25 * s], -1); O.append(ink(P.astype(F), (0, .0, 1.), .23 * (1 - s ** 1.6 * .97)[None] * np.ones((n, 1)) * (1 if k == 1 else .8), h=.14, a=rgb(['#6a5a3a', '#e8dcb4', '#a8986a'][k]), seed=k + 3, g=.06))
    return cat(*O)
@scene(86.75, 88.29, wet=False)
class up_:      # and out
    def frame(t, c, p):
        q, i = last(PU, t); f = math.exp(-q / .08); z = zup(t); ze = zup(88.29) - 2.2; zs = z + 1.5 - 14 * q; sq = lambda zz: .42 * np.exp(-((zz - zs) / 1.7) ** 2) * math.exp(-q / .22); o = ss(87.90, 88.12, t); K = [gullet(z, sq, zend=ze, R0=2.6), bile(z, t, sq, zend=ze, R0=3.48, run=2.)] + tumble(t * 1.4, z, seed=9, fast=1.6, far=3.6, gap=.85, R=1.35) + [turn(fangs(1), None, (0, .5 + 1.5 * o - 1.2 * (1 - o), ze)), turn(fangs(0), None, (0, -.5 - 1.5 * o + 1.2 * (1 - o), ze))]; r = rng(7); n = 330; a = r.random(n) * 6.283; rr = 2.3 * np.sqrt(r.random(n)); src = np.stack([np.cos(a) * rr, np.sin(a) * rr, z + 2. - (r.random(n) * 26 + t * 14 * r.uniform(.5, 1.2, n)) % 26], 1); K.append(pull_(src + np.array([0, 0, .5]), src - np.array([0, 0, .5]), r.uniform(.03, .13, n), seed=7, m=5, face=nz(np.stack([-np.cos(a), -np.sin(a), .4 + 0 * a], 1)), col=any_of(np.stack([LE, LE, WH, PK, RD, K0]), n, r), h=.4)); w = ss(87.93, 88.25, t); E = np.array([.3 * math.sin(t * 5), .3 * math.cos(t * 4), z])
        return dict(cam=shook(rolled(look(E, (0, 0, z - 6), fov=80. + 12 * f, ap=.006, fd=4.), 24 * math.sin(t * 3.4)), shake(t, PU, a=.12)), lamps=[lamp((-1.1, 1.2, z + .6), to=(.3, 0, z - 6), w=.35, h=.35, e=np.array([1., .9, .8]) * 95 * (1 + 1.4 * f), mir=0, hard=1), lamp((0, 0, ze - 3.), to=(0, 0, z), w=2.6, h=2.6, e=np.array([1., .98, .92]) * (4 + 40 * w), mir=0), bar((0, 1.9, z - 2.), (0, -1, z - 5), 1.2, .08, 6.)], ink=K, bg=(*(np.array([.86, .84, .80]) * (.02 + .98 * o)), .35), far=(70., 14.), vig=.3 * (1 - w))
