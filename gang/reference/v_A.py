# -*- coding: utf-8 -*-
"""0 - 10.4: fifteen strokes on the hi-hat wind up a vat. four take their places on its edge. they jump, and there is colour for the first time"""
from gang import *
import splash as SP
from rig import bow_, limb, keys, ARM, LEG
S = begin(); R0, H0, NT = 9., 15.5, 15; TK = [.04, .17, .31, .43, .57, .70, .83, .96, 1.09, 1.22, 1.36, 1.48, 1.62, 1.74, 1.88]; T1, T2 = [at_(1, i) for i in range(6)], [at_(2, i) for i in range(8)]; CAST = ['horsehead', 'lion_head', 'skull2', 'bull_head']; HR_ = {'horsehead': HORSE}
JETM = rgb('#030303', '#060606', '#0d0d0d', '#262527', '#a19d98', '#f4efe4'); PLAST = rgb('#050506', '#17161a', '#4a484e', '#a19d98', '#e6e1d6', '#ffffff'); CHA = dict(a=rgb('#eee8dc'), b=rgb('#a8a296'), h=.24, wild=.7)
def turns(t): return sum(1 - (1 - clamp((t - k) / .15)) ** 2 for k in TK)
@hold
def body_(): return coil(R0, H0, NT, rgb('#070707', '#0b0b0b', '#111011', '#1a191a'), 1, 6, 1, C2=rgb('#0c0c0c', '#242324', '#3e3c3d', '#060606', '#8d8a87'), h=.6, g=.10)
def body(t):
    u = turns(t); r = rng([1, 201]); K = body_()
    if u >= NT - .01: return K
    N_ = NT * 6; th0 = np.arange(N_) / 6 * 6.2832; return grow(K, np.clip((u * 6.2832 - th0) / (6.2832 / 6 * 1.3), 0, 1))
@hold
def edge(): return cat(lip(R0, .66, rgb('#e8e2d6', '#f4efe4', '#d6d0c4'), H0, seed=3, C2=rgb('#a9a398', '#cfc9bc', '#f4efe4')), runs(R0, H0, rgb('#e8e2d6', '#cfc9bc'), 64, 4, l=(.03, .30)))
def man_(i, phi, y, sz, clip='ready_low_1', tt=2.2, out=-1, **k): return fig(clip, tt, stands(R0, phi, H0 + y), sz, k.pop('C', PLAST), CAST[i % 4], yaw=faces(phi, out) + k.pop('dy', 0.), seed=i, hs=k.pop('hs', 1.65), **k)
def ribbon_(at, t, n=1): return None
# ---- wound up out of one stroke
@scene(0., T1[0] - .02, wet=False)
class wind:
    def frame(t, c, p):
        q, i = last(TK, t); i = max(i, 0); u = turns(t); yt = u * H0 / NT; pull = ss(1.36, 2.02, t) ** 1.5; a = [250, 40, 160, 300, 20, 120, 210, 330, 90][i % 9]; f = math.exp(-q / .07); d = 5.2 + 1.6 * u / NT + 19.5 * pull; y = max(yt * .92 + .4, 1.2) * (1 - pull) + 5. * pull; phi = 1.571 + .75 - .75 * ss(0, 2., t); rr = R0 * 1.0 + d; E = np.array([math.cos(phi) * rr, y + .7 * (1 - pull), math.sin(phi) * rr]); A = np.array([math.cos(phi) * 6 * (1 - pull), max(yt - 1.0, .4) * (1 - pull) + 8.8 * pull, math.sin(phi) * 6 * (1 - pull)]); K = [body(t)]
        if t > 1.86: K.append(grow(edge(), snap(t - 1.86, .12, 2.)))
        hd = u * 6.2832; pt = lambda s: np.stack([np.cos(turns_(s)) * (R0 * rad(yy(s)) + .25), yy(s) * H0, np.sin(turns_(s)) * (R0 * rad(yy(s)) + .25)], -1)
        for j, tk in enumerate(TK):
            qj = t - tk
            if 0 < qj < .5: r = rng([j, 3]); n = 46; s = r.random(n); th = (j + s) * 6.2832; P0 = np.stack([np.cos(th) * (R0 * rad(j / NT) + .3), np.full(n, (j + .5) / NT * H0), np.sin(th) * (R0 * rad(j / NT) + .3)], 1); tg = np.stack([-np.sin(th), 0 * th, np.cos(th)], 1); V = tg * r.uniform(8, 30, n)[:, None] + np.stack([np.cos(th), 0 * th + r.uniform(-.2, 1.2, n), np.sin(th)], 1) * r.uniform(1, 7, n)[:, None]; k = qj > s * .13; K.append(pick(streak(thrown(P0, V, 16., 1.5), np.maximum(qj - s * .13, .001), .05, E, r.uniform(.02, .10, n) * (1 - qj / .5), a=any_of(rgb('#e8e2d6', '#17161a', '#e8e2d6'), n, r), h=.4), k))
        ar = math.radians(a); w = np.array([math.cos(phi), 0, math.sin(phi)]); s_ = np.array([-w[2], 0, w[0]]); at = np.array([0, yt, 0]) + w * R0; L = [key(at + w * (4.5 + 10 * pull) + s_ * 7 * math.sin(ar) * (1 + pull) + np.array([0, 3 + 2.5 * math.cos(ar) + 8 * pull, 0]), at, (240 + 1500 * f) * (1 + 11 * pull), .5 + .6 * pull), bar(at + w * (7 + 12 * pull) - s_ * 6 * (1 + pull), at, .3 + .4 * pull, 5. + 6 * pull, 5. + 6 * f), bar(at + w * (8 + 12 * pull) + s_ * 8 * (1 + pull), at, .2 + .3 * pull, 5. + 6 * pull, 3. + 5 * f), lamp(at - w * 12 + s_ * 14 + np.array([0, 5, 0]), to=at, w=1., h=4., e=260., mir=0, hard=1)]
        return dict(cam=shook(rolled(look(E, A, fov=52. - 12 * pull, ap=.03, fd=d), 7 * (1 - pull) * math.cos(t * 3)), shake(t, TK, a=.03, tau=.05)), lamps=L, ink=[k for k in K if len(k['P'])], bg=(.004, .004, .005, 1.), far=(150., 12.), vig=.3)
def turns_(s): return np.asarray(s) * 6.2832
def yy(s): return np.asarray(s) / NT
# ---- six chambers: it clicks round, a word at a time
PHI = [1.571 + .47, 1.571 - .47]
@hold
def mark(i): return on(glyph(word(1, i), 3 + i, **CHA), R0, H0, PHI[i], 7.9, 8.0, .10)
def studio(k=1., f=0.): return [key((-24., 30., 27.), (0, 8, 0), 9500 * k * (1 + 1.6 * f), 1.0), lamp((23., 15., -20.), to=(0, 9, 0), w=1., h=5., e=np.array([1., .98, .95]) * 330 * k, mir=0, hard=1), lamp((-24., 12., -18.), to=(0, 9, 0), w=1., h=5., e=np.array([1., .98, .95]) * 160 * k, mir=0, hard=1), bar((-17., 9., 22.), (0, 8, 0), .45, 10., 9. * (1 + f)), bar((15., 9., 25.), (0, 8, 0), .9, 9., 4.5), bar((0, 34., 12.), (0, 10, 0), 12., .8, 7.)]
@scene(T1[0] - .02, T1[2], wet=False)
class ready:
    def frame(t, c, p):
        q0, q1 = t - T1[0], t - T1[1]; f = max(math.exp(-q0 / .07), math.exp(-q1 / .07) if q1 > 0 else 0); s = spring(q1 + .03, 17., .52); sp = -.47 * (1 - s) - .05 * (1 - ss(-.16, -.03, q1)) * 0 - .10 * ss(-.18, -.03, q1) * (1 - s); Rt = rot(-sp)[0]; K = [turn(k, Rt) for k in (body_(), edge())] + [turn(writes(mark(0), t, T1[0], .12, .05), Rt)]
        if q1 > -.05: K.append(turn(writes(mark(1), t, T1[1], .13, .05), Rt))
        for i, (qq, ph) in enumerate(((q0, 1.571 + .47), (q1, 1.571 - .47))):
            if qq > -.03: dr = (1 - snap(qq + .03, .10, 2.)) * 5.; K.append(turn(man_(i, ph, .62 + dr, 2.5, 'ready_low_1', 1.6 + min(qq, .8) * .8, 1), Rt))
        d = 25.5 + 1.2 * q0 + 9.5 * s; E = np.array([-3.0 + 3. * s, 4.6 - 1.2 * s, d]); return dict(cam=shook(rolled(look(E, (0, 9.6 - .7 * s, 0), fov=41., ap=.05, fd=d - 9), -4 + 4 * s), shake(t, T1[:2], a=.28)), lamps=studio(1., f), ink=[k for k in K if len(k['P'])], bg=(.004, .004, .005, 1.), far=(150., 12.), vig=.25)
# ---- on your marks
PH4 = [-1.571 + x for x in (-.495, -.165, .165, .495)]
@hold
def inner(): return coil(R0 * .955, H0, NT, rgb('#d8d2c6', '#efe9de', '#c4beb2', '#8f8b84'), -1, 8, 5, C2=rgb('#8a8680', '#cfcabd', '#f6f2e8', '#2a282c', '#0d0c10'), h=.45)
@hold
def call(i): return turn(finer(glyph(word(1, 2 + i), 11 + i, **CHA), 9), None, tuple(stands(R0 + .5, PH4[i], H0 + 5.0)), 2.55)
@scene(T1[2], T2[0], wet=False)
class marks:
    def frame(t, c, p):
        T = T1[2:]; out = ss(4.20, 4.29, t); K = [inner(), edge()]; L = []; q, k = last(T, t); k = max(k, 0)
        for i in range(4):
            qq = t - T[i]
            if qq < -.02: continue
            y = (1 - spring(qq + .02, 30., .55)) * 1.5; f = (.40 + 1.8 * math.exp(-max(qq, 0) / .06)) * (1 - .8 * out); K.append(each(call(i), t=(0, y, 0))); at = stands(R0, PH4[i], H0 + .6); K.append(man_(i, PH4[i], .60, 3.0, 'ready_low_1', 1.55 + min(qq, 1.) * .9, -1)); L += [key(at + np.array([-1.6, 7.2, 5.2]), at + [0, 1.6, 0], 520 * f, .3), lamp(at + np.array([.7, 5.2, -4.]), to=at + [0, 1., 0], w=.4, h=.4, e=330. * f, mir=0, hard=1)]
        L = L[-7:] + [bar((0, H0 + 8, -4.), (0, H0, -8), 7., .2, 4.)]; E = path(t, [(3.0, (-3.6, H0 + 1.6, -1.6)), (3.47, (-1.0, H0 + 1.8, .2)), (3.9, (0, H0 + 2.0, 2.4)), (4.4, (0, H0 + 2.2, 2.7))]); A = path(t, [(3.0, (-3.9, H0 + 2.6, -8)), (3.47, (-1.2, H0 + 2.7, -8.6)), (3.9, (0, H0 + 2.0, -9)), (4.4, (0, H0 + 1.8, -9))]); return dict(cam=shook(look(E, A, fov=49., ap=.03, fd=10.), shake(t, T, a=.07)), lamps=L, ink=K, bg=(.004, .004, .005, 1.), far=(120., 12.), vig=.3)
# ---- seen from the bottom: one, two, three
ZB = [(0.,), (-3.0, 3.1), (-4.7, .1, 4.6)]; WB = [1.75, 1.35, 1.12]
@hold
def plank(j, w): d = 1 if j % 2 == 0 else -1; return pull_((-10.4 * d, 0, -.25 * d), (10.4 * d, 0, .30 * d), w, seed=[2, 5, 9][j], m=9, face=(0, -1, 0), col=rgb('#070608'), col2=rgb('#34323a'), h=.22, L=np.array([[3, 7, 1][j]]), wob=.012)
def under(f=0., k=1., e=1.): return [lamp((0., H0 + 5., 0.), to=(0, 0, 0), w=6., h=6., e=5.5 * k * (1 + f), mir=0), key((5., H0 + 9, 6.), (-3, 4, -3), 1500. * k * (1 + f), .8), bar((3., H0 + 1., 3.), (0, 0, 0), 1., 1., 2.)]
SKY = (.90, .89, .86, .16)
def planks(t, T):
    k = max(int(np.searchsorted(T, t + 1e-6)) - 1, 0); O = []
    for j in range(k + 1): q = t - T[k]; z0 = ZB[k - 1][j] if j < k else ZB[k][j]; z = z0 + (ZB[k][j] - z0) * spring(q, 30., .5); w = WB[k] if j == k else WB[k - 1] + (WB[k] - WB[k - 1]) * snap(q, .1); O.append((j, z, w, snap(t - T[j] + .035, .085, 1.5)))
    return O, k
BM = [((0, -1.6, 0),), ((0, 2.6, 2), (1, -2.4, 1)), ((0, -4.4, 1), (1, .4, 0), (2, 3.8, 3), (2, -3.2, 2))]
@scene(T2[0], T2[3], wet=False)
class bars:
    def frame(t, c, p):
        T = T2[:3]; P, k = planks(t, T); q = t - T[k]; f = math.exp(-q / .06); D = [7.4, 10.6, 14.6]; d0 = D[max(k - 1, 0)] - (1.6 if k == 0 else 0); d = d0 + (D[k] - d0) * spring(q, 22., .6); K = [inner(), edge()]; TJ = T2[3]; ld = ss(TJ - .22, TJ - .02, t)
        for j, z, w, g in P: B = turn(plank(j, round(w, 3)), None, (0, H0 + .5 - ld * 0, z)); B['P'] = B['P'].copy(); B['P'][..., 1] -= ld * .9 * (1 - (B['P'][..., 0] / 10.) ** 2); K.append(grow(B, g))
        for j, x, ci in BM[k]:
            z = P[j][1]; qf = t - T[k]; drop = 0 if k and False else (1 - snap(qf + .01, .12, 2.)) * 2.; K.append(fig('ready_jump_1', .55 + .5 * ld, (x, H0 + .7 + drop - ld * .8, z + WB[k] * .5), 2.7, PLAST, CAST[ci], yaw=x * .3, seed=ci, hs=1.7))
        E = np.array([.5 * math.sin(t * 2), H0 - d, .4 * math.cos(t * 2.4)]); return dict(cam=shook(rolled(look(E, (0, H0, 0), up=(0, 0, -1), fov=66., ap=0.), [-7., 5., 0.][k] * math.exp(-q / .5)), shake(t, T, a=.22)), lamps=under(f), ink=K, bg=SKY, far=(200., 12.), vig=.22)
LEAP = [('jump_fwd_1', 1.30, 'lion_head'), ('flip_front_1', .84, 'Television_01'), ('jump_up_1', 1.15, 'bull_head'), ('leap_run_1', .55, 'horsehead'), ('jump_fwd_2', 1.15, 'skull2'), ('flip_handspring_1', 1.1, 'horned'), ('jump_up_2', .87, 'david'), ('dance_jump_1', .5, 'old_gas_mask')]
@hold
def big_(n, i, seed, s, wild=.7, C=('#070608', '#2b2930')): return turn(finer(glyph(word(n, i), seed, a=rgb(C[0]), b=rgb(C[1]), h=.24, wild=wild, fat=1.12), 9), frame((0, 0, 0), (0, -1, 0), (0, 0, -1))[0], (0, 0, 0), s)
@scene(T2[3], T2[4], wet=False)
class leap:
    def frame(t, c, p):
        q = t - T2[3]; K = [inner(), edge()]; f = math.exp(-q / .06); P, k = planks(t, T2[:3])
        for j, z, w, g in P:      # the boards snap
            B = turn(plank(j, WB[2]), None, (0, H0 + .5, z)); r = rng(j); n = 9; x = np.linspace(-9.5, 9.5, n + 1); a = np.stack([x[:-1], 0 * x[1:] + H0 + .5, 0 * x[1:] + z], 1); b = np.stack([x[1:], 0 * x[1:] + H0 + .5, 0 * x[1:] + z], 1); Kb = pull_(a, b, WB[2] * r.uniform(.6, 1., n), seed=j, m=5, face=(0, -1, 0), col=K0, col2=rgb('#34323a'), h=.25); K.append(each(Kb, v=r.normal(size=(n, 3)) * q * 9, t=r.normal(size=(n, 3)) * np.array([6., 9., 6.]) * q + np.array([0, -14 * q * q, 0])))
        G = turn(big_(2, 3, 5, 12.6), None, (0, H0 - 1.0 - 2.4 * q, 0), 1 + .35 * (1 - spring(q + .03, 26., .5))); K.append(G)
        for i, (n, t0, hd) in enumerate(LEAP):
            r = rng([i, 77]); a = i * 2.399 + .5; rr = 3.2 + .62 * i; s = .22 + 1.0 * q; at = np.array([math.cos(a) * rr, H0 + .8 + 2.2 * math.sin(min(s * 2.2, 3.14)) - 13. * s * s * r.uniform(.6, 1.25), math.sin(a) * rr]); K.append(fig(n, t0 + q * .9, at, 2.9, PLAST if i % 2 else INKY, hd, yaw=a * .7, pitch=-.4 + r.normal() * .5 + q * r.normal() * 2, roll=r.normal() * .4, seed=i, hs=1.6))
        E = np.array([0, .9 - 1.2 * q, 0]); return dict(cam=shook(rolled(look(E, (0, H0, 0), up=(0, 0, -1), fov=66. + 8 * q, ap=0.), 14 * q), shake(t, [T2[3]], a=.3)), lamps=under(f, 1.2), ink=K, bg=SKY, far=(200., 12.), vig=.22)
# ---- alongside: the wall runs up past us, and what is sung falls with him
TF = T2[4:8]
@hold
def beside(i): return turn(finer(glyph(word(2, 4 + i), [35, 32][i], a=rgb('#070608'), b=rgb('#2b2930'), h=.24, wild=.6, fat=1.12), 9), rot([.16, -.16][i])[0], ([-4.15, 4.2][i], [.35, -.1][i], [-1.2, -1.2][i]), [5.6, 5.4][i])
@hold
def tall(): return coil(R0 * .955, 60., 58, rgb('#d8d2c6', '#efe9de', '#c4beb2', '#8f8b84'), -1, 6, 8, C2=rgb('#8a8680', '#cfcabd', '#f6f2e8', '#2a282c', '#0d0c10'), h=.45, prof=lambda v: 1 + 0 * v, dprof=lambda v: 0 * v)
@hold
def past_(): r = rng(41); n = 120; a = r.uniform(-.15, 3.29, n) + math.pi; return n, a, r.uniform(4.2, 8.2, n), r.random(n), r.uniform(2., 7., n), r.uniform(.03, .17, n), any_of(rgb('#070608', '#070608', '#3a383e', '#ffffff', '#fffdf6'), n, r), r.uniform(.8, 1.25, n)
@scene(TF[0], TF[2], wet=False)
class along:
    def frame(t, c, p):
        q = t - TF[0]; q1 = t - TF[1]; f = math.exp(-q / .06) + (math.exp(-q1 / .06) if q1 > 0 else 0); fly = 46. * q + 34. * q * q; K = [turn(tall(), None, (0, -36. + fly * .5, 0))]; n, a, rr, y0, l, w, cl, sp = past_(); y = ((y0 * 44. + fly * sp) % 44.) - 22.; x, z = np.cos(a) * rr, np.sin(a) * rr; K.append(pull_(np.stack([x, y - l, z], 1), np.stack([x, y + l, z], 1), w, seed=3, m=5, face=np.stack([-np.cos(a), 0 * a, -np.sin(a)], 1), col=cl, h=.3))
        for i, qi in enumerate((q, q1)):
            if qi > -.03: u = spring(qi + .03, 24., .5); K.append(turn(beside(i), rot(0, 0, [.05, -.05][i] * q)[0], (0, 2.6 * (1 - u) - .9 * qi * [1., .6][i], 0)))
        sink = 1.4 * ss(.36, .54, q); K.append(fig('fall_back_1', .42 + q * .85, (.1, -3.1 - 1.6 * q - 5. * sink, 1.6), 5.6, JETM, 'horsehead', yaw=2.2 + q * .8, pitch=-1.0 + q * .5, roll=.25 - q * .6, seed=0, hs=1.8, light=(-.7, .6, .5))); K.append(fig('flip_front_1', .75 + q, (2.2, 4.0 - 2. * q, -4.5), 3.0, INKY, 'lion_head', yaw=-.8, pitch=.9 - q, seed=1, hs=1.6)); K.append(fig('jump_up_1', 1.1 + q, (-2.0, -4.3 + 1.5 * q, -4.0), 3.0, INKY, 'skull2', yaw=.6, pitch=-.7 + 2 * q, seed=2, hs=1.6))
        E = np.array([.25 * math.sin(q * 7), .2 - 1.2 * q, 8.0 - 1.1 * q]); return dict(cam=shook(rolled(look(E, (0, -.25 - 1.0 * q, 0), fov=60., ap=.02, fd=7.4), -9 + 20 * q), shake(t, TF[:2], a=.16)), lamps=[key((-5.4, 7.5, 5.5), (0, 0, 0), 620 * (1 + f), .6), lamp((0, 24., 2.), to=(0, 0, 0), w=5., h=5., e=7., mir=0), key((5.5, -5., 4.), (0, 0, 0), 150, .8), bar((3., 6., 7.), (0, 0, 0), .3, 4., 6.)], ink=K, bg=(.9, .89, .86, .2), far=(120., 14.), vig=.25)
# ---- the first colour
RP = 2.36; SC = RP / (R0 * .955); NC = 1500
@hold
def goal(): K = mosaic(word(2, 7), NC, 7, ln=.16, w=.031, fat=1.06, col=np.stack([RD, K0, MG, GR, OR, YE, VI, WH]), p=[.13, .36, .15, .11, .10, .07, .06, .02], thick=.05); R, o = frame((0, .03, .02), (0, 1, 0), (0, 0, -1)); return turn(K, R, o, 2.9)
@hold
def outside(): return [turn(k, None, (0, .10 - H0 * SC, 0), SC) for k in (body_(), cat(lip(R0, .66, rgb('#e8e2d6', '#f4efe4', '#d6d0c4'), H0, seed=3, C2=rgb('#a9a398', '#cfc9bc', '#f4efe4'))))]
@hold
def stain(): return turn(runs(R0, H0, VIVID, 90, 14, l=(.10, .85), w=(.012, .034), off_=.045, C2=VIVID), None, (0, .10 - H0 * SC, 0), SC)
@hold
def spots(): r = rng(33); n = 260; a = r.random(n) * 6.283; f = r.uniform(-.2, 1.1, n) * math.pi; rr = R0 + .70 * np.cos(f); P = np.stack([np.cos(a) * rr, H0 + .70 * np.sin(f), np.sin(a) * rr], 1); T = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1) * r.uniform(.12, .6, n)[:, None]; N = np.stack([np.cos(a) * np.cos(f), np.sin(f), np.sin(a) * np.cos(f)], 1); return turn(pull_(P - T, P + T, r.uniform(.06, .24, n), seed=33, m=5, face=N, col=any_of(VIVID, n, r), col2=any_of(VIVID, n, r), h=.4), None, (0, .10 - H0 * SC, 0), SC)
@hold
def spray():
    r = rng(21); n = 1250; a = r.random(n) * 6.283; v = 5.2 + 5.6 * r.random(n) ** 1.6; V = np.stack([np.cos(a) * v, 1.6 + 5.2 * r.random(n), np.sin(a) * v], 1); return n, V.astype(F), r.uniform(.018, .080, n), any_of(VIVID, n, r), any_of(VIVID, n, r), r.uniform(.05, .13, n)
TD, TG = T2[6], T2[7]
# ---- he goes in, and what splashes up is the word. for as long as it is sung it hangs there and runs on through its own strokes; then it comes down, and all of it goes over the edge
T0_, T1_, HANG = 6.74, 7.05, 8.86; TAU = SP.clock(T1_ + .02, HANG, .15); SEA_ = rgb('#180430', '#560a62', '#b80a52', '#f0281c', '#ff8418', '#ffe070'); GS, GAT = 3.05, (-.80, 1.92, 0.)
@hold
def vat_word(): return SP.Flow(word(2, 7), 2600, seed=7, wild=.45, fat=1.10, ln=.20, w=.027, thick=.11, cols=np.stack([RD, OR, MG, YE, GR, RD, VI, OR, MG, PK]) * F(.74), mix_=.13)
def run_(t): return 1.3 * (t - T0_) if t < T1_ else 1.3 * (T1_ - T0_) + 3.4 * TAU(t)
@hold
def crown(n=760): r = rng(27); a = r.random(n) * 6.283; v = 1.0 + 4.6 * r.random(n) ** 1.5; return np.stack([np.cos(a) * .3, 0 * a, np.sin(a) * .3], 1), np.stack([np.cos(a) * v, 2.6 + 5.6 * r.random(n) ** .8, np.sin(a) * v], 1).astype(F), .010 + .055 * r.random(n) ** 3, any_of(VIVID, n, r) * F(.75), any_of(VIVID, n, r) * F(.6), r.uniform(.03, .10, n)
@hold
def crash(n=900): r = rng(28); a = r.random(n) * 6.283; q = r.uniform(.5, 1.6, n); v = r.uniform(1.0, 5.2, n); return np.stack([np.cos(a) * q, 0 * a, np.sin(a) * q], 1), np.stack([np.cos(a) * v, r.uniform(1.4, 5.8, n), np.sin(a) * v], 1).astype(F), .014 + .060 * r.random(n) ** 2.4, any_of(np.concatenate([VIVID, SEA_[2:5], SEA_[2:5]]), n, r) * F(.75), any_of(SEA_[1:5], n, r) * F(.7), r.uniform(.03, .10, n), r.uniform(9.10, 9.52, n)
GRAB, BACK, SRC = 7.80, 8.86, np.array([.95, -.02, 1.0])      # what came up after him shuts; it fetches him back; where it comes from
@hold
def stand0(): J = act('stand_calm_1', .5, size=1.)[0][0]; return J - J[NECK]
def held_by(t):
    """where his neck is, and how far he has been turned about it: 0 upright, 180 head down"""
    up = 1 - (1 - clamp((t - T0_ - .05) / (T1_ + .14 - T0_ - .05))) ** 2.4; q = t - GRAB; n = np.array([1.05 + 1.62 * up, -.9 + 3.32 * up, .75 + .15 * up]) + np.array([.10, .16, 0]) * ss(T1_, GRAB, t); a = -26. * (1 - up) + 9. - 15. * ss(T1_, GRAB, t); d = nz(SRC - n)
    if q > 0:
        n = n + d * (.62 * (1 - math.exp(-q / .030)) - .16 * (1 - math.exp(-q / .16))) + d * .13 * math.exp(-max(q - .50, 0) / .10) * math.sin(max(q - .50, 0) * 24.) + np.array([.05 * math.sin(q * 5.1), .07 * math.sin(q * 6.3 + .6), 0]) * ss(.2, .6, q); a = a + 140. * spring(q - .02, 9.5, .50) * (q > .02) + 7. * math.sin(q * 6.6) * ss(.4, .7, q)
    f = max(t - BACK, 0.)
    if f > 0: x = min(f / .34, 1.6) ** 1.9; n = n + (SRC + np.array([.10, -1.3, 0]) - n) * x; a = a + 10. * min(x, 1.)
    return n, a, up
def he(t):
    """the one who jumped, thrown up with it, and he has taken the colour already: arms wide, as light as he will ever be. then what came up after him shuts round his neck, he is whipped round it and hangs there like a kite on its string, kicks, and is fetched back"""
    n, a, up = held_by(t); q = t - GRAB; J = np.array(stand0(), float); J = bow_(J, np.array([-1., 0, 0]) * (.55 * ss(T1_ - .1, T1_ + .3, t) * (1 - ss(-.02, .10, q)) - .75 * ss(-.02, .12, q) * (1 - .8 * ss(.12, .40, q)))); J = J - J[NECK]; op = spring(t - T1_ + .10, 11., .55) if t > T1_ - .10 else 0.; dr = ss(T1_, GRAB, t); go = ss(-.01, .13, q); f = max(t - BACK, 0.); k = q * 13.5
    for l in (1, 0):
        s = 1. if l else -1.; w = 1. if l else .82; H = np.array([s * .17, -.33, .02]) * (1 - op) + np.array([s * .43, (.075 if l else .035) + .05 * dr, .04]) * op; H = H * (1 - go) + (np.array([.055, .012, .085]) if l else np.array([-.40 + .05 * math.sin(k * .5), -.02 + .13 * math.sin(k * .5 + 1.), .12])) * go; fl = ss(.0, .16, f); H = H * (1 - fl) + np.array([s * .24, -.30, -.10]) * fl; J = limb(J, ARM[l], H, (s * 1., -.35 + 1.0 * go, .1 - .3 * go), 1.)
        A = np.array([s * .05, -.86, -.02]) * (1 - op) + (np.array([.29, -.77, .02]) if l else np.array([-.30, -.73, -.08])) * op; lag = ss(.02, .20, q) * (1 - ss(.18, .46, q)); ph = k + (0 if l else math.pi); B = np.array([s * .055, -.70 - .10 * math.cos(ph), -.10 + .20 * math.sin(ph)]); B = B * (1 - lag) + np.array([s * .08, -.46, .40]) * lag; g = ss(.0, .16, q); A = A * (1 - g) + B * g; A = A * (1 - fl) + np.array([s * (.05 + .05 * l), -.84 + .10 * (1 - l), -.05]) * fl; J = limb(J, LEG[l], A, (s * (.55 * (1 - g)), 0, 1.), 1.)
    tw = math.radians(8. + 58. * ss(.0, .30, q)); Ry = np.array([[math.cos(tw), 0, math.sin(tw)], [0, 1., 0], [-math.sin(tw), 0, math.cos(tw)]]); c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); R = np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1.]]) @ Ry; sz = 2.62; W = J @ R.T * sz + n; look_ = nz(np.array([.93, .16, .30]) * (1 - ss(.0, .16, q)) + np.array([-.78, .52, .42]) * ss(.0, .16, q)); hd = nz(W[NECK] - W[CHEST]); hd = nz(hd * .7 + (np.array([.18, 1., 0]) if q < 0 else nz(SRC - n)) * .6); W[HEAD] = W[NECK] + hd * .075 * sz; W[CROWN] = W[HEAD] + hd * .07 * sz; nod_ = -math.radians(keys(t, [(T1_, 50., 0), (GRAB - .02, 66., 0), (GRAB + .12, 22., 0), (GRAB + .5, 46., 0), (BACK, 40., 0), (BACK + .16, 108., 0)])); return W.astype(F), look_.astype(F), sz, up, np.array([[1., 0, 0], [0, math.cos(nod_), -math.sin(nod_)], [0, math.sin(nod_), math.cos(nod_)]], F) @ HORSE      # everywhere else in the film he hangs his head; here he throws it back
def necklace(t, J, C):
    """a tongue of red comes up out of the vat after him and lies down round his neck. he will not get it off again"""
    n0, hd = J[NECK].astype(float), J[HEAD].astype(float); d = nz(hd - n0); q0 = t - GRAB; u = snap(t - 7.12, .64, 1.7); O = []
    if u <= .01 or t > BACK + .42: return O
    q = np.linspace(0, 1, 17); w = t * 5.2; b = n0 - SRC; ln = float(np.linalg.norm(b)); slack = 1 - ss(-.05, .035, q0); tw = math.exp(-max(q0, 0) / .22) * math.sin(max(q0, 0) * 62.) * .16 * (q0 > 0) + .035 * math.sin(t * 9.) * (q0 > .3); sd = nz(np.cross(b, C - n0)); lift = np.sin(q * 3.1416); P = SRC + b * (q ** (1 + .25 * slack))[:, None] + slack * np.stack([.46 * lift * np.cos(q * 7. - w), .30 * lift, .40 * lift * np.sin(q * 7. - w)], 1) + sd * (lift * tw + .10 * np.sin(q * 6.283 * 2 - t * 11.) * math.exp(-max(q0, 0) / .4) * (q0 > 0) * lift)[:, None]
    for j in range(3): O.append(P + np.stack([.030 * np.sin(q * 9 + j * 2 + w), .02 * np.cos(q * 8 + j), .030 * np.cos(q * 7 + j * 2.4 + w)], 1) * (.4 + lift * (.35 + .65 * slack))[:, None])
    P = np.stack(O).astype(F); th = 1.15 - .28 * (1 - slack); feed = ink(P, facing(P, C), np.array([.066, .050, .038])[:, None] * (th * (1.05 - .35 * q))[None], h=.6, a=rgb('#7a0204', '#a00806', '#5c0103'), b=rgb('#b81408', '#6a0204', '#a00806'), seed=5); O = [grow(feed, u * 1.02)]; k = snap(q0 + .10, .15, 2.)
    if k > .01:
        for j in range(2): O.append(grow(finer(hoop(n0 + d * (.05 + .10 * j), .165 - .02 * j, .052, rgb('#7a0204', '#a00806'), 8, tuple(d), seed=2 + j), 9), k))
        v = q[:9] * 2; lg = np.array([held_by(t - .16 * x)[0] for x in v]); wd = nz(np.array([.95, .10, -.2]) * (1 - ss(.0, .3, q0)) + np.array([-.10, 1., .05]) * ss(.0, .3, q0)); wd = nz(wd * (1 - ss(BACK, BACK + .1, t)) + np.array([.35, 1., 0]) * ss(BACK, BACK + .1, t)); T_ = [lg + wd * (v * (1.45 - .40 * j))[:, None] + np.stack([.05 * v * np.sin(v * 5 - t * 13. + j), .13 * v * np.sin(v * 5.5 - t * 12. + j * 1.7), .10 * v * np.cos(v * 4 - t * 11. + j)], 1) for j in range(2)]; P = np.stack(T_).astype(F); O.append(grow(ink(P, facing(P, C), np.array([.120, .092])[:, None] * np.linspace(1.1, .55, 9)[None], h=.4, a=rgb('#7a0204', '#940a04'), b=rgb('#a00806', '#5c0103'), seed=6), k))
    if 0 < q0 < .8: r = rng(78); m = 90; a_ = r.random(m) * 6.283; V = np.stack([np.cos(a_) * r.uniform(.2, 1.5, m), r.uniform(1.0, 3.6, m), np.sin(a_) * r.uniform(.2, 1.5, m)], 1); O.append(streak(thrown(SRC + [0, .05, 0], V, 9., .5), q0, r.uniform(.03, .08, m), C, .012 + .04 * r.random(m) ** 2, a=any_of(rgb('#7a0204', '#c01408', '#940a04'), m, r), h=.6, seed=16))      # it comes out of the paint like a line out of water
    return O
@scene(TD, 10.4, hx=4.2)
class dye:
    def make(p, c, air): p.coat(WHITE, seed=5); slam(p, air, word(2, 6), TD + .03, 0, .02, 3.05, 2.75, RED, 3, dur=.07, each=.012, n=160, hit=0, thick=.06, speed=.0); p.blow(0, 0, 1.4, 5.0, TG - .22, .10, kind=1); r = rng(3); [p.blow(.95 * math.cos(j * 2.399 + .4) * (.35 + .75 * ((j * 7) % 11) / 11), .95 * math.sin(j * 2.399 + .4) * (.35 + .75 * ((j * 7) % 11) / 11), .34, 11. * (-1) ** j, TG - .16 + .008 * j, .12, kind=1) for j in range(11)]; p.blow(0, .05, 1.25, 9., T0_ + .02, .10); p.hit(0, 0, .7, 1.8, T0_ + .02); p.hit(.95, 1.0, .35, 1.3, GRAB - .01); [p.hit(.9 * math.cos(j * 2.2), .7 * math.sin(j * 2.2), .45, 1.5, 9.16 + .06 * j) for j in range(7)]; [p.blow(.8 * math.cos(j * 2.399), .8 * math.sin(j * 2.399), .5, 9. * (-1) ** j, 9.18 + .05 * j, .16, kind=1) for j in range(7)]; [air.fling(0, 0, TD, n=nn, v=4.6, up=4.4, col=cl, r=rr, ring=1.3, at=.5) for cl, nn, rr in ((BLACK, 320, .034), (RED, 520, .036), (YELLOW, 200, .028))]
    def frame(t, c, p):
        q = t - TD + .02; G = goal(); r = rng(8); n = len(G['P']); a = np.arctan2(mid(G)[:, 2], mid(G)[:, 0]) + r.normal(size=n) * .7; out = r.uniform(2.05, 3.35, n); r_h = rng(18).uniform(.5, 2.4, n); d_ = r.uniform(.40, .49, n)      # out in a ring round the first word, then drawn in to the middle and under
        def f(Q): X = np.clip(Q / .32, 0, 1); Y = np.clip((Q - d_[:, None]) / .20, 0, 1); rr = out[:, None] * (1 - (1 - X) ** 2.6) * (1 - Y ** 2.2); an = a[:, None] + 2.1 * Y ** 2; return np.stack([np.cos(an) * rr, r_h[:, None] * np.sin(np.pi * np.clip(Q / .44, 0, 1)) * (1 - Y) + .05 - .16 * Y, np.sin(an) * rr], -1)
        sw = ss(6.72, 7.10, t); sw = sw * sw * (3 - 2 * sw); off_ = ss(HANG - .05, 9.45, t); yaw = 4. - 28. * ss(6.74, 7.12, t) + 44. * (lambda x: x + .06 * math.sin(6.283 * x))(clamp((t - 7.02) / (HANG + .12 - 7.02))) - 9. * off_; el = 89. - 81. * sw + 3.0 * ss(7.1, 8.9, t) - 4.5 * off_; dd = 7.7 + .35 * math.exp(-q / .1) - .85 * sw - .75 * ss(7.05, 8.9, t) - 1.5 * off_; A = np.array([(.22 + .30 * ss(7.05, 7.7, t) * (1 - off_)) * sw, .05 + (1.72 + .16 * ss(7.8, 8.1, t) * (1 - off_)) * sw - .95 * off_, .05 * (1 - sw)]); y_, e_ = math.radians(yaw), math.radians(el); E = A + dd * np.array([math.sin(y_) * math.cos(e_), math.sin(e_), math.cos(y_) * math.cos(e_)]); up = (-math.sin(y_) * math.sin(e_), math.cos(e_), -math.cos(y_) * math.sin(e_)); K = []; eye = E
        fl = q < d_ + .20
        if fl.any(): k = np.nonzero(fl)[0]; A_ = pick(G, k); K.append(streak(lambda Q: f_sub(f, Q, k, n), q, rng(9).uniform(.05, .12, n)[k], eye, A_['w'][:, 2] * .95, a=A_['a'], b=A_['b'], L=A_['L'], h=.35, i=k))
        m, V, w, ca, cb, tl = spray(); ye = V[:, 1] / 4.5 * 1.15; kk = np.nonzero(q < np.minimum(ye * 1.1, 1.5))[0]
        if len(kk): K.append(streak(thrown(np.array([0, .05, 0]), V[kk], 9., .9), q, tl[kk], eye, w[kk], a=ca[kk], b=cb[kk], seed=4, h=.35, i=kk))
        if t > T0_:
            W_ = vat_word(); P, ff, un = SP.rising(W_, t, T0_, T1_, GS, GAT, (0, 0, 0), run=run_(t), foot=.34, fall=HANG, g=15., floor_=0.); K.append(SP.as_ink(W_, P, ff, GS, eye=E, face=.35, h=.6, g=.08)); qc = (t - T0_ if t < T1_ else T1_ - T0_ + TAU(t)) * 1. + max(t - HANG, 0) * .5; K.append(SP.crowned(qc, (-.12, .02, .05), 1.02, .62, 66, np.concatenate([rgb('#e8e2d6', '#ffffff', '#c8c2b8'), np.stack([RD, RD]) * F(.7)]), E, seed=2, w=.034, life=1.25)); K.append(SP.crowned(qc - .06, (-.12, .02, .05), .52, .80, 40, np.stack([RD, OR, MG, RD]) * F(.6), E, seed=3, w=.030, life=1.15, lean=.5)); st = ss(T1_ - .06, T1_ + .20, t) * (1 - ss(HANG - .05, HANG + .22, t))
            if st > .01: Q, w_, c_ = SP.threads(W_, P, (-.15, 0, 0), 56, 7.1 + TAU(t) * 3, 3, w=.0085, size=GS, sag=.07, foot=.70, low=.5); K.append(ink(Q, facing(Q, E), w_ * st, h=.8, a=c_, b=c_ * F(.6), seed=9))
            qs = (T1_ - T0_) + TAU(t) if t > T1_ else t - T0_; P0, V, w, ca, cb, tl = crown(); y = V[:, 1] * qs - 4.5 * qs * qs; k = np.nonzero(y > -.05)[0]; len(k) and K.append(streak(thrown(P0[k], V[k], 9., .5), qs, tl[k] * (.35 + .65 * (1 - ss(T1_, T1_ + .2, t) + ss(HANG, HANG + .15, t))), E, w[k], a=ca[k], b=cb[k], seed=14, h=.6, i=k)); J, lk, sz, u, hR_ = he(t)
            if .02 < u and J[NECK][1] > -2.2: K.append(MAN(J[None], lk[None], sz, HRP_, head='horsehead', hs=2.05, hC=HRP_, light=(-.5, .7, .5), seed=0, lvl=1, hR=hR_)); K += necklace(t, J, E)
        if t > 9.10:
            P0, V, w, ca, cb, tl, tb = crash(); qq = t - tb; k = np.nonzero((qq > 0) & (V[:, 1] * qq - 5.5 * qq * qq > -.1))[0]; len(k) and K.append(streak(thrown(P0[k], V[k], 11., .5), qq[k], tl[k], E, w[k], a=ca[k], b=cb[k], seed=15, h=.6, i=k))
        K += outside(); u = 1 - np.exp(-max(t - TD - .15, 0) / 1.4); K.append(grow(stain(), np.clip(u * rng(12).uniform(.7, 1.2, 90), .001, 1))); sp = spots(); K.append(pick(sp, rng(13).random(len(sp['P'])) < q / .5)); cam = shook(rolled(look(E, A, up=up, fov=38., ap=.012 + .022 * sw, fd=(float(np.linalg.norm(E - np.array([GAT[0], GAT[1], 0]))) if t > T0_ else 7.7) * (1 - .74 * ss(9.85, 10.15, t))), 16 * math.exp(-q / .45) - 7 * math.exp(-max(t - T1_, 0) / .3) * (t > T0_) * ss(T0_, T1_, t) + 3 * math.sin((t - 7) * 1.1) * sw), shake(t, [TD, T1_ - .03, GRAB, 9.14, 9.40], a=.10, tau=.16)); K.append(SP.wash(cam, t, SEA_, t0=9.60, dur=.68, src=(.05, -.30), n=150, seed=3, scale=1.0, far_=6.)); sd = sw * (1 - .75 * ss(9.95, 10.25, t)); gl_ = ss(9.70, 10.1, t)
        return dict(cam=cam, lamps=[key((-4.2, 6.6, -3.6), (0, 0, 0), 640 * (1 + 2.0 * math.exp(-q / .05)), .3), lamp((0, 8., 0), to=(0, 0, 0), w=3., h=3., e=1.1, mir=0), bar((5., 2.6, 1.5), (0, -1, 0), .25, 3.4, 7.), bar((-5.4, .5, 3.), (0, -1.5, 0), .2, 3.4, 6.), lamp((6., 1., -5.), to=(0, -1, 0), w=.4, h=2., e=70., mir=0, hard=1), key((-4.6, 5.2, 6.4), (0, 1.2, 0), 560 * sd + 1., .5), bar((5.6, 3.4, 4.6), (0, 1.4, 0), .5, 3.6, 5. * sd + .01)] + ([SP.glow(cam, gl_)] if gl_ > 0 else []), ink=[k for k in K if k is not None and len(k['P'])], bg=(.006, .006, .007, 1.), pool=(0., 0., RP), far=(80., 14.), vig=.15, top=.4, pal=None)
HRP_ = rgb('#0a0004', '#40001e', '#a00048', '#e01e74', '#ff7ab0') * F(.62)
def f_sub(f, Q, k, n): X = np.zeros((n, Q.shape[1]), F); X[k] = Q; return f(X)[k]
def whirl(K, g):
    c = mid(K); d = np.sqrt(c[:, 0] ** 2 + c[:, 2] ** 2) + .05; a = g ** 2 * 7. / (.5 + d); s = 1 - .92 * g ** 2.2; co, si = np.cos(a), np.sin(a); n = c * 1.; n[:, 0], n[:, 2] = (c[:, 0] * co - c[:, 2] * si) * s, (c[:, 0] * si + c[:, 2] * co) * s; v = np.zeros_like(c); v[:, 1] = -a; return each(K, v=v, t=n - c, s=1 - .55 * g ** 2)
