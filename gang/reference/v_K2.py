# -*- coding: utf-8 -*-
"""123.96 - 133.06: three words stand on one another in the vat and everybody climbs them, over everybody else. the words go down as fast as they climb. whoever touches them leaves his colour on them. round the wall runs the ramp on which the rest are racing. up there is a slit of light, that is what it is all about. it is a mouth; it opens, it says what everybody wants, and then one sees whose mouth it is"""
import v_K as VK, splash as SP
from gang import *
import props      # screens, dials, candles
from rooms import iris_
S = begin(); T16 = [at_(16, i) for i in range(7)]; R0, H0 = VK.R0, VK.H0; DARK = VK.DARK; HOT = np.array([1., .74, .10]); UP_, END = T16[3], 133.06
HB = sorted(float(h) for h in list(C_.kick) + list(C_.snare) if T16[0] - .02 <= h < END); HB = [h for i, h in enumerate(HB) if i == 0 or h - HB[i - 1] > .06]; FALLS = [124.65, 125.71, 126.76, 128.36]
HRP = VK.HRP; PAL_ = dict(skull2=BONE, bull_head=BLOOD, lion_head=FIRE, horned=GOLD, goat=PINK, david=LEMON, old_gas_mask=MOSS, theodoric=ACID, zenobia=PINK, Television_01=LEMON, horsehead=HRP)
def lipline(x):
    """how a shut mouth runs, from corner (-1) to corner (1)"""
    a = np.abs(x); return -.13 * np.exp(-(x / .13) ** 2) + .15 * np.exp(-((a - .30) / .22) ** 2) - .50 * a ** 2.4
# ---- up there: boards, and one place where they do not meet
YS, SL = 14.2, 4.7
gap_c = lambda x: lipline(x / SL) * .62 + .12
gap_w = lambda x: .025 + .125 * np.clip(1 - np.abs(x / SL) ** 2.2, 0, 1) ** .7
@hold
def slit():
    g = np.linspace(-SL, SL, 1400); c, w = gap_c(g), gap_w(g); A = []; r = rng(37)
    for b, z0 in enumerate(np.arange(-10.6, 10.5, VK.ZP)):
        for z in z0 + .06 + np.arange(18) * .0885:
            if abs(z) < 10.8 and not -1.0 < z < 1.0: l = math.sqrt(10.9 ** 2 - z * z); A.append((-l, l, z, b))
    O = [VK.planks(np.array(A), np.zeros((0, 4)), 6)]; X0, X1, Z = [], [], []
    for k, z in enumerate(np.arange(-1.06, 1.06, .030)):      # the two that nearly meet, fibre by fibre
        u = -9.; p_, q_ = runs_of(np.abs(z - c) < w)
        for a, b in [(g[p] + r.normal() * .10, g[min(q, len(g) - 1)] + r.normal() * .10) for p, q in zip(p_, q_)] + [(9., 9.)]:
            if b - a < .06 and a < 8.9: continue
            n = max(1, int(round((a - u) / 3.6))); e = np.linspace(u, a, n + 1); e[1:-1] += r.normal(size=n - 1) * .8
            for j in range(n): X0.append(e[j] - (.3 if j else 0)); X1.append(e[j + 1] + (.3 if j < n - 1 else 0)); Z.append(z)
            u = b
    X0, X1, Z = map(np.array, (X0, X1, Z)); n = len(Z)
    for k, (dy, w_, sd) in enumerate(((0, .026, 1), (.05, .030, 2))): y = VK.YL + dy + .05 * np.sin(Z * 21.); O.append(pull_(np.stack([X0, y, Z + .01 * k], 1), np.stack([X1, y, Z + .01 * k], 1), w_ * r.uniform(.8, 1.3, n), seed=40 + sd, m=9, face=(0, -1, 0), col=any_of(VK.WOOD, n, r), col2=any_of(VK.GRAIN, n, r), h=.4, wob=.0006, g=.10))
    return [turn(o, None, (0, YS - VK.YL, 0)) for o in O]
def parted(K, d):
    """the boards give way like lips"""
    if d <= 0: return K
    return warp(K, lambda P: P + np.stack([0 * P[..., 0], -.25 * d * np.exp(-np.abs(P[..., 2] - gap_c(P[..., 0])) / .5) * np.clip(1 - np.abs(P[..., 0] / SL) ** 2, 0, 1) ** .6, np.sign(P[..., 2] - gap_c(P[..., 0])) * d * np.clip(1 - np.abs(P[..., 0] / SL) ** 2.2, 0, 1) ** .6 * np.exp(-np.abs(P[..., 2] - gap_c(P[..., 0])) / 2.2)], -1), 2e-3)
@hold
def shell(): return cat(coil(R0 * .955, H0, 15, rgb('#8c0a1a', '#a00a58', '#4a1478', '#0a5230', '#b83200', '#120e16', '#6a0a2a'), -1, 8, 5, C2=rgb('#d0141c', '#5b1a8c', '#e04a00', '#2a0a30', '#0a7a44', '#1a0a12'), h=.45), coil(R0 * 1.01, H0, 9, DARK, -1, 8, 15, h=.4, fat=1.7))
def clear_(K):
    """without the pulls that lie right behind whoever is looking: they flinch with the drum and would close over the lens"""
    T = np.linspace(T16[0], UP_, 90); E = np.array([[.35 * math.sin((t - 124.) * 1.3) * (1 - ss(128.24, 128.70, t)), mix(yc(t) - .35, YS - 7.7, ss(128.24, 128.70, t)), mix(6.5 - .35 * ss(125.6, 128.2, t), 2.9, ss(128.24, 128.70, t))] for t in T]); P = finer(K, 33)['P']; d = np.full(len(P), 99.)
    for e in E: d = np.minimum(d, np.linalg.norm(P - e, axis=-1).min(1))
    return pick(K, d > 2.3 * K['w'].max(1) + .3)
@hold
def shell_back(): return clear_(shell())
@hold
def ramp_far(): return clear_(ramp_())
RR, PIT, TURNS_ = 7.55, 4.4, 3.4      # the ramp: how far out, how much higher after one round, how many rounds
ry = lambda a: PIT * a / 6.2832 - .4
@hold
def ramp_():
    """it goes round and up, in all colours"""
    r = rng(29); O = []; n = 150
    for k, (dr, w) in enumerate(((-.62, .26), (-.22, .26), (.18, .26), (.58, .26))): a0 = np.arange(n) / n * TURNS_ * 6.2832 + r.random(n) * .05; a = a0[:, None] + np.linspace(-.02, .24, 9)[None]; rr = RR + dr + r.normal(size=(n, 1)) * .04; O.append(ink(np.stack([np.cos(a) * rr, ry(a) + .03 * r.random((n, 1)), np.sin(a) * rr], -1).astype(F), np.broadcast_to(np.array([0, 1., 0], F), a.shape + (3,)), w * r.uniform(.8, 1.2, n), h=.5, a=any_of(np.stack([RD, YE, MG, WH, OR, GR, PK, VI]), n, r), b=any_of(np.stack([YE, RD, PK, WH]), n, r), seed=29 + k, g=.06))
    a0 = np.arange(n) / n * TURNS_ * 6.2832; a = a0[:, None] + np.linspace(-.02, .24, 9)[None]; rr = RR - .90; O.append(ink(np.stack([np.cos(a) * rr, ry(a) - .16, np.sin(a) * rr], -1).astype(F), nz(np.stack([-np.cos(a), .2 + 0 * a, -np.sin(a)], -1)).astype(F), .20 * r.uniform(.8, 1.2, n), h=.5, a=any_of(np.stack([RD, MG, K0, VI]), n, r), b=any_of(np.stack([OR, PK]), n, r), seed=33, g=.06)); return cat(*O)
RUN = [('Television_01', LEMON, 2.3), ('goat', PINK, 2.2), ('horned', GOLD, 2.4), ('skull2', BONE, 2.3), ('old_gas_mask', MOSS, 2.2), ('bull_head', BLOOD, 2.5), ('david', ACID, 2.2), ('lion_head', FIRE, 2.4)]
@hold
def beast_(i): n, C = [('horse_statue_01', PINK), ('boar', BLOOD), ('panther', INKY), ('lion', GOLD)][i]; return statue(n, C, light=(-.4, .7, .6), seed=i, streak=.28, s=1., t=(0, .46, 0), lvl=1)
def race(t):
    """they run up it. it leads round and round"""
    O = []; y = yc(t); base = 1.5 * math.pi + 6.2832 * math.floor((y + .4) / PIT)
    for j in range(12):
        a = (-1.15 * (t - 124.) * 1. + 0) * -1. + j * 1.31; a = a % (TURNS_ * 6.2832); h = float(ry(a))
        if abs(h - y) > 6.5: continue
        d = np.array([-math.sin(a), PIT / 6.2832 / RR, math.cos(a)]); yaw = math.atan2(d[0], d[2]); rr = RR + .35 * math.sin(j * 2.4); at = (math.cos(a) * rr, h + .06, math.sin(a) * rr)
        if j % 3 == 2: b = math.sin(t * 11.92 + j); O.append(turn(turn(beast_(j // 3), rot(0, .20 * b)[0], (0, .08 * abs(b), 0)), rot(yaw)[0], at, 2.6))
        else: n, C, s = RUN[(j * 2 + j // 3) % 8]; O.append(fig(['run_sprint_1', 'run_1'][j % 2], t * [1.2, 1.6][j % 2] + j * .31, at, s, C, n, yaw=yaw, seed=j, hs=1.8, hC=C, light=(-.35, .75, .45)))
    return O
# ---- the words, and who is on them
WS, ZW = 5.5, -2.7; HI = [0., 5.75, 11.5]
YC = [(123.9, (3.4,)), (124.45, (4.1,)), (124.80, (5.6,)), (125.32, (6.4,)), (125.62, (8.0,)), (126.3, (8.6,)), (127.3, (9.0,)), (128.3, (9.2,)), (129.1, (9.2,))]      # how high we are
FC = [(123.9, (-.10,)), (124.45, (.75,)), (124.80, (5.0,)), (125.32, (6.35,)), (125.62, (10.75,)), (126.3, (11.60,)), (127.3, (13.2,)), (128.3, (14.9,)), (129.1, (16.2,))]      # which part of the tower is there
yc = lambda t: float(path(t, YC)[0]); down_ = lambda t: yc(t) - float(path(t, FC)[0])      # how high its foot is
@hold
def ways(i): return [np.asarray(p, float) * [1, -1] for p, w, k in hand.swipes(word(16, i), 320 + i, .5, 1.15)]
def at_stroke(i, k, u): p = ways(i)[k]; x = clamp(u) * (len(p) - 1); a = min(int(x), len(p) - 2); return p[a] + (p[a + 1] - p[a]) * (x - a)
ON = [  # who, how big, what he does, which word, stroke, from where to where on it, when, which way he looks
    ('skull2', 2.2, 'stand', 0, 2, (.08, .16), (123.9, 124.9), 1.0), ('bull_head', 2.3, 'hang', 0, 2, (.92, .86), (123.9, 124.9), -2.2), ('old_gas_mask', 2.0, 'climb', 0, 3, (.80, .55), (123.9, 124.9), 2.2), ('goat', 2.0, 'stand', 0, 1, (.02, .12), (123.9, 125.0), .8),
    ('lion_head', 2.2, 'hang', 1, 1, (.0, .03), (124.3, 125.7), 2.3), ('david', 2.1, 'stand', 1, 11, (.95, .85), (124.3, 125.8), -1.1), ('theodoric', 2.0, 'climb', 1, 4, (.70, .15), (124.4, 125.7), 2.3), ('horned', 2.1, 'hang', 1, 7, (.95, .9), (124.4, 125.7), -2.4), ('zenobia', 1.9, 'stand', 1, 1, (.1, .3), (124.3, 125.8), 1.2),
    ('lion_head', 2.2, 'climb', 2, 4, (.95, .10), (125.2, 127.9), 2.2), ('skull2', 2.2, 'stand', 2, 3, (.05, .20), (125.2, 128.9), 1.0), ('bull_head', 2.3, 'hang', 2, 3, (.96, .84), (125.2, 128.9), -2.3), ('goat', 2.0, 'climb', 2, 6, (.05, .95), (125.2, 127.6), -2.2), ('horned', 2.2, 'climb', 2, 0, (.95, .05), (125.4, 128.2), 2.1), ('Television_01', 2.0, 'stand', 2, 1, (.98, .72), (125.4, 128.9), -1.0), ('old_gas_mask', 2.1, 'climb', 2, 5, (.42, .05), (125.4, 128.0), -2.3), ('david', 2.1, 'climb', 2, 2, (.95, .42), (126.3, 128.4), 2.5)]
ME = [(123.9, 0, .33, -.42), (124.2, 0, .30, .02), (124.55, 0, .20, .52), (124.85, 1, .36, -.16), (125.25, 1, .22, .20), (125.55, 1, .16, .62), (125.85, 2, .30, -.10), (126.3, 2, .24, .16), (126.76, 2, .16, .42), (127.3, 2, .04, .66), (127.75, 2, -.01, .76), (128.36, 2, -.01, .77), (129.2, 2, -.01, .77)]      # he: when, which word, where on it (hips)
def me(t): q = last(HB, t)[0]; p = path(t, [(a, (x * WS, HI[i] + y * WS)) for a, i, x, y in ME]); return np.array([p[0], p[1] + down_(t) + .14 * math.exp(-q / .15), ZW + .62])
def grips(J, at, s, yaw, t, P, ph, up=1.):
    """hand over hand"""
    hd = {}; f = np.array([math.sin(yaw), 0, math.cos(yaw)])
    for sg, h, sh in ((1, 'l', LSH), (-1, 'r', RSH)): q = (t / P + (.5 if sg > 0 else 0.) + ph) % 1.; k = ss(0, .28, q) if q < .28 else 1 - (q - .28) / .72; S_ = J[0, sh] + at; hd[h] = (S_ + np.array([0, .30 * s * (k * 1.05 - .08) * up, 0]) + f * (.05 + .05 * (1 - k)) * s, tuple(np.array([math.cos(yaw), 0, -math.sin(yaw)]) * sg + np.array([0, -.5, 0])))
    return hd
def tri(t, a, b, sp=1., ph=0.): T = b - a; u = (t * sp + ph) % (2 * T); return a + (u if u < T else 2 * T - u)
def one(j, t):
    n, s, how, i, k, (u0, u1), (t0, t1), yaw = ON[j]; u = u0 + (u1 - u0) * clamp((t - t0) / (t1 - t0)); q = last(HB, t + .02 * math.sin(j * 2.))[0]; b = math.exp(-q / .13); p = at_stroke(i, k, u); o = np.array([p[0] * WS, HI[i] + p[1] * WS + down_(t), ZW]); y = o[1]
    if abs(y - yc(t)) > 5.6 or y < -.6: return None
    C = PAL_[n]; kw = dict(yaw=yaw + .12 * math.sin(t * 1.7 + j), seed=j + 30, hs=1.85, hC=C, light=(-.35, .75, .45), spice=VIVID, much=.06)
    if how == 'climb': J, L = act('climb_ladder_1', tri(t, .3, 1.9, 1.2, j * .4), at=(0, 0, 0), size=s, yaw=kw['yaw']); at = o + np.array([-.14 * s * math.sin(yaw), .10 * b - float(J[0, HIPS, 1]), .24 + .12 * s]); return fig('climb_ladder_1', tri(t, .3, 1.9, 1.2, j * .4), tuple(at), s, C, n, hands=grips(J, at, s, kw['yaw'], t, .46 + .05 * (j % 3), j * .23), **kw)
    if how == 'hang': J, L = act('climb_hang_1', 1. + t * 1.3 + j, at=(0, 0, 0), size=s, yaw=kw['yaw']); at = o + np.array([0, -float(J[0, LHA, 1] + J[0, RHA, 1]) / 2 + .06, .30]); return fig('climb_hang_1', 1. + t * 1.3 + j, tuple(at), s, C, n, pitch=.18 * math.sin(t * 3.1 + j), **kw)
    c = ['cheer_raise_1', 'jump_up_1', 'cheer_raise_1'][j % 3]; ct = tri(t, .7, 1.7, 1.25, j * .5) if j % 3 != 1 else tri(t, .8, 1.5, 1.2, j * .3); return fig(c, ct, tuple(o + np.array([0, .30 + .16 * b, .12])), s, C, n, **kw)
def hero(t):
    s = 2.7; p = me(t); yaw = -1.9 + .25 * math.sin(t * 2.3) + 3.7 * ss(126.9, 127.4, t)
    if t > 128.36: q = t - 128.36; return fig('fall_back_1', .25 + q * 1.1, p + np.array([.3 * q, -.55 * s - 1.2 * q - 13. * q * q, 1. + 3.2 * q]), s, HRP, 'horsehead', yaw=yaw - .8 * q, pitch=-2.2 * q, roll=1.2 * q, seed=0, hs=1.9, hC=HRP, light=(-.35, .75, .45))
    top = ss(127.35, 127.75, t); c, ct = ('climb_rope_1', tri(t, 1.2, 4.2, 2.2)) if top < .5 else ('cheer_raise_1', tri(t, .75, 1.3, 1.)); J, L = act(c, ct, at=(0, 0, 0), size=s, yaw=yaw); at = p - np.array([0, float(J[0, HIPS, 1]), 0]); hd = grips(J, at, s, yaw, t, .42, 0.)
    if t > 127.35: S_ = J[0, RSH] + at; k = ss(127.5, 128.0, t); hd = {'r': (S_ + np.array([.03 * s, (.10 + .21 * k + .012 * math.sin(t * 40)) * s, .02 * s]), (1., .1, .3)), 'l': (J[0, LSH] + at + np.array([-.10 * s, .16 * s * k, .03]), (-1., -.4, .2))}
    return fig(c, ct, tuple(at), s, HRP, 'horsehead', yaw=yaw, seed=0, hs=1.9, hC=HRP, light=(-.35, .75, .45), hands=hd)
DYES = dict(skull2=WH, bull_head=RD, lion_head=OR, horned=YE, goat=PK, david=YE, old_gas_mask=GR, theodoric=VI, zenobia=MG, Television_01=YE, horsehead=MG)
@hold
def smears():
    """every place on the tower where somebody has had his hands: when, x, how high up on it, and his colour"""
    o = []
    for h in np.arange(123.4, 128.3, .10):
        r = rng(int(h * 100)); p = me(h); o += [(h, p[0] + sg * r.uniform(.1, .4), p[1] - down_(h) + r.uniform(-.6, 1.1), *DYES['horsehead']) for sg in (-1, 1)]
        for n, s, how, i, k, (u0, u1), (t0, t1), yaw in ON:
            if t0 - .6 < h < t1: p = at_stroke(i, k, u0 + (u1 - u0) * clamp((h - t0) / (t1 - t0))); o.append((h, p[0] * WS + r.normal() * .30, HI[i] + p[1] * WS + r.normal() * .30 + (.5 if how == 'climb' else 0), *DYES[n]))
    return np.array(o)
@hold
def beam(i):
    q = dict(wild=.5, h=.34, a=rgb('#f6f1e6'), b=rgb('#d2cbbd')); w = word(16, i); F_ = VK.cut(finer(glyph(w, 320 + i, fat=1.15, **q), 9), 30); B = VK.cut(turn(finer(glyph(w, 320 + i, fat=1.12, **q), 9), None, (.0, .0, -.085)), 30); K = cat(B, F_); K['a'][:len(B['P'])] *= .35; K['b'][:len(B['P'])] *= .30; r = rng([i, 13]); n = len(K['P']) // 30; return turn(K, None, (0, HI[i], ZW), WS), np.repeat(r.normal(size=n) * .10, 30) + r.normal(size=n * 30) * .012
def tower(t):
    """white when it stands there; everybody leaves his colour on it; where all of them have been it is mud"""
    O = []; M = smears(); M = M[M[:, 0] < t]; D = down_(t); q = last(HB, t)[0]
    for i in range(3):
        K, j = beam(i); P = mid(K); y = P[:, 1] + D; k = (y > -1.) & (np.abs(y - yc(t)) < 7.); K, P, j, y = pick(K, k), P[k], j[k], y[k]
        if not len(P): continue
        sh = K['a'][:, :1] / F(.88); W_ = rgb('#f6f1e6')
        if len(M): d = np.sqrt((P[:, None, 0] - M[None, :, 1]) ** 2 + (P[:, None, 1] - M[None, :, 2]) ** 2); a = np.clip(1.15 - d / .52 + j[:, None] * 2, 0, 1) * np.clip((t - M[:, 0]) / .15, 0, 1); al = a * np.exp(-(t - M[:, 0]) / 1.4)[None] + 1e-9 * a; tot = a.sum(1); hue = (al @ M[:, 3:6]) / (al.sum(1)[:, None] + 1e-6); m = np.clip(a.max(1) * 1.1, 0, 1)[:, None]; mud = np.clip((tot - 7.) / 16., 0, .85)[:, None]
        else: hue, m, mud = np.zeros((len(P), 3)), np.zeros((len(P), 1)), np.zeros((len(P), 1))
        c = (W_ * (1 - m) + hue * m) * (1 - mud) + rgb('#160a10') * mud; g = np.clip((1.15 + j * 2.5 - y) / .9, 0, 1)[:, None]; c = (c * (1 - g) + rgb('#0a0708') * g) * sh; O.append(turn(new(K, a=c.astype(F), b=(c * F(.78)).astype(F)), rot(.05 * (-1) ** i, 0, [.03, -.035, .02][i] + .010 * math.sin(t * 3 + i) + .014 * math.exp(-q / .1) * (-1) ** i)[0], (0, D, 0), at=(0, HI[i], ZW)))
    return O
def faller(k, t):
    h = FALLS[k]; q = t - h + .10
    if not 0 < q < .75 or k == 3: return None
    n, x, C = [('old_gas_mask', -2.3, MOSS), ('goat', 2.5, PINK), ('theodoric', -1.7, ACID)][k]; return fig(['fall_back_1', 'fall_hit_1', 'fall_back_1'][k], .3 + q * .9, (x, yc(t) + 4.4 - 5.0 * q - 13. * q * q, 1.7 + .4 * k), 3.1, C, n, yaw=.6 + k * 2 + q * 2, pitch=[-2.2, 1.9, -1.7][k] * q * 1.6, roll=[1., -1.4, .9][k] * q, seed=20 + k, hs=1.85, hC=C, light=(-.35, .75, .45))
@scene(T16[0], UP_, wet=False)
class climb:
    def frame(t, c, p):
        q, i = last(HB, t); f = math.exp(-q / .07); cq, _ = last(FALLS, t); fc = math.exp(-cq / .10); y = yc(t); tilt = ss(128.24, 128.70, t); gape = .42 * ss(128.80, 129.07, t) ** 2 + .05 * f * tilt
        off_ = lambda k: k if t > 124.5 else pick(k, (k['P'][..., 2] < 3.2).all(1))      # nothing of it may stand before the lens when the black is torn open
        K = [shell_back(), off_(ramp_far())] + [k for k in race(t) if tilt < .9 and float(np.linalg.norm(k['P'] - np.array([.35 * math.sin((t - 124.) * 1.3), y - .35, 6.5 - .35 * ss(125.6, 128.2, t)], F), axis=-1).min()) > (2.6 if t < 124.45 else 1.3)] + [parted(k, gape) for k in slit()] + [VK.dust(t, 300, y0=max(0., y - 6), y1=y + 7)] + tower(t) + [one(j, t) for j in range(len(ON))] + [hero(t)] + [faller(k, t) for k in range(4)]
        for j, h in enumerate(FALLS): K.append(chunks(t, h - .02, (0, yc(h) + 4.5, -1.2), 60, 80 + j, np.concatenate([VK.WOOD, rgb('#d9d2c6', '#8a0a10')]), v=(1., 6.), g=20., drag=.5, ax=(0, -1, .3), spread=.8, l=(.05, .35), w=(.02, .08), wide=(2.6, .3, .8), life=1.1, spin=6.))
        E0 = np.array([.35 * math.sin((t - 124.) * 1.3), y - .35, 6.5 - .35 * ss(125.6, 128.2, t)]); A0 = np.array([.05, y + .35 + .25 * ss(126.4, 128.2, t), ZW]); E1 = np.array([0., YS - 7.7, 2.9]); A1 = np.array([0., YS, .02]); E = E0 + (E1 - E0) * tilt; A = A0 + (A1 - A0) * tilt; Lz = [lamp((0., YS - .55, -.6), to=(0, 0, -1.4), w=9., h=.5, e=HOT * (17 + 34 * f), mir=0, hard=0), key((-6.2, y + 4.6, 4.2), (0, y - .3, ZW), 420 * (1 + .5 * fc) * (1 - .94 * tilt), .5), lamp((0., y - 6.5, 2.4), to=(0, y, ZW), w=4., h=2., e=np.array([1., .62, .70]) * (3.0 + 2.5 * f) * (1 - tilt), mir=0), bar((4.5, y + 3., 5.), (0, y, ZW), .4, 4., 5.), bar((-4.5, y - 2., 5.), (0, y, ZW), .3, 4., 4.)]
        cam = shook(rolled(look(E, A, fov=43. + 3 * tilt, ap=.012, fd=float(np.linalg.norm(E - A)) - .5 * (1 - tilt)), (3.5 * math.sin((t - 124.) * 1.7) + 1.5) * (1 - tilt)), shake(t, FALLS, a=.13) + shake(t, HB, a=.035, tau=.08)); w_ = SP.wash(cam, t, **VK.SHUT)
        if w_ is not None: K.append(w_); Lz.append(SP.glow(cam, 7. * (1 - .8 * ss(123.98, 124.15, t))))
        return dict(cam=cam, lamps=Lz, ink=[x for x in K if x is not None and len(x['P'])], bg=(*(np.array([1.5, 1.05, .08]) * (1 + 1.2 * f + 1.6 * ss(128.7, 129.05, t))), 0.), floor=(.25, 1., 1., 0., BLACK), far=(200., 12.), vig=.30, shut=.5)

# ---- what it was
MW = 6.2; LIPS = rgb('#0a0102', '#260206', '#58040a', '#8f080e', '#be1414', '#d83426'); TOOTH = rgb('#fbf7ee', '#efe9dd', '#e4dccd', '#f6f1e6'); SHOW = [T16[3], T16[4], T16[5], T16[6]]; BITE = 132.54; BACK = 130.575
OPEN = [(129.0, (.05, .03, 0.)), (129.075, (.07, .05, .02)), (129.105, (.22, .16, .10)), (129.155, (.82, .64, .62)), (129.21, (.76, .56, .52)), (129.28, (.96, .90, .90)), (129.48, (.92, .82, .80)), (129.72, (.70, .44, .36)), (129.80, (.70, .42, .34)), (129.89, (1.02, 1.0, 1.0)), (130.02, (.96, .86, .84)), (130.09, (.86, .62, .58)), (130.20, (1.08, 1.12, 1.12)), (130.55, (1.0, 1.0, 1.0)), (131.3, (1.02, 1.04, 1.03)), (132.20, (1.0, .98, .96)), (132.29, (1.06, 1.12, 1.12)), (132.36, (1.02, 1.0, 1.0)), (132.42, (1.08, 1.18, 1.2)), (132.455, (1.05, 1.1, 1.1)), (132.495, (1.12, 1.28, 1.34)), (BITE, (1.06, .56, .0)), (132.60, (1.08, .60, .03)), (132.66, (1.06, .57, .0)), (133.2, (1.06, .57, .0))]      # the lip above, the lip below, the jaw
def jaw(t):
    u, l, g = path(t, OPEN); v = C_.e('voc_rms', t) * ss(130.2, 130.5, t) * (t < 132.25); w = .030 * math.sin(t * 44.) * v; return max(u + w * .4, 0), max(l + w, 0), max(g + w, 0)
def shape(x, o):
    a = np.clip(1 - np.abs(x) ** 2.3, 0, 1); z = lipline(x) * 1.15; U = z + o[0] * 1.72 * a ** .6; D = z - o[1] * 4.35 * a ** .55; cu = 1 + .22 * np.exp(-((np.abs(x) - .20) / .12) ** 2) - .22 * np.exp(-(x / .085) ** 2); tu = 1.50 * (1 - .12 * o[0]) * a ** .60 * cu + .10; tl = 1.95 * (1 - .10 * o[1]) * a ** .60 + .10; return U, D, U + tu, D - tl
def flesh(x, f, o, up):
    """a point on a lip. x along it, f round it: 0 where the lips meet, pi where the face begins, below 0 it goes inside"""
    U, D, Uo, Do = shape(x, o); i, e = (U, Uo) if up else (D, Do); m, h = (i + e) / 2, (e - i) / 2; a = np.clip(1 - np.abs(x) ** 2.6, 0, 1) ** .5; return np.stack([x * (MW - .45 * o[1]), m - np.cos(f) * h, -1.45 * x ** 2 + np.sin(f) * (1.10 if up else 1.35) * a + .30 * a], -1)
def lay_(x, f, o, up, w, C, seed, jit=.07, h=.36, lift=0., g=.05, light=(-.45, .75, .6), dark=0.):
    """strokes over the lips; the light is painted in"""
    e = 1e-3; P = flesh(x, f, o, up); A = (flesh(x + e, f, o, up) - P) / e; B = (flesh(x, f + e, o, up) - P) / e; N = nz(np.cross(A, B)) * (1 if up else -1); N = np.where((N[..., 2:] < 0) & (np.sin(f) > .25)[..., None], -N, N); r = rng([seed, 88]); n = len(P); k = P.shape[1] // 2; v = (.5 + .5 * N[:, k] @ nz(F(light))) ** 1.5 * 1.02 - dark + r.normal(size=n) * jit; v = v - .55 * np.clip(.35 - f[:, k], 0, 1); return ink((P + N * lift).astype(F), N.astype(F), w, h=h, a=ramp(C, v), b=ramp(C, v + r.normal(size=n) * .16), seed=seed, g=g, kind=range(0, 8))
def lips_(o):
    O = []; m = 13; nf = 10
    for up in (1, 0):
        r = rng([up, 91]); F0 = np.linspace(-.28 * math.pi, .98 * math.pi, nf); X, Q, W = [], [], []
        for j, f in enumerate(F0):
            k = 7; c = -1 + (np.arange(k) + .5 + r.uniform(-.3, .3, k)) * 2 / k; l = r.uniform(.17, .25, k); X.append(np.clip(c[:, None] + l[:, None] * np.linspace(-1, 1, m)[None], -.998, .998)); Q.append(np.full((k, m), f) + r.normal(size=(k, 1)) * .05 + .05 * np.sin(np.linspace(0, 5, m)[None] + r.random((k, 1)) * 6)); W.append(np.full(k, .175 if up else .185 + .05 * min(o[1], 1.)) * r.uniform(.85, 1.25, k))
        X, Q, W = np.concatenate(X), np.concatenate(Q), np.concatenate(W); fb = np.linspace(-.25, .95, 7)[:, None] * math.pi; O += [lay_(np.linspace(a, b, m)[None] + 0 * fb, fb + 0 * np.linspace(a, b, m)[None], o, up, (.36 if up else .50) * (.3 + .7 * np.clip(1 - np.abs(np.linspace(a, b, m)) ** 2.3, .02, 1) ** .55)[None] * np.ones((7, 1)), LIPS, 191 + up, lift=-.07, dark=.22) for a, b in ((-.995, -.25), (-.45, .45), (.25, .995))]; th = np.clip(1 - np.abs(X) ** 2.3, .02, 1) ** .55; O.append(lay_(X, Q, o, up, W[:, None] * (.25 + .75 * th), LIPS, 91 + up))
        k = 64; c = np.sort(r.uniform(-.93, .93, k)); f0, f1 = r.uniform(.02, .30, k) * math.pi, r.uniform(.45, .92, k) * math.pi; s = np.linspace(0, 1, m)[None]; O.append(lay_((c[:, None] * (1 + .05 * s)) + .012 * np.sin(s * 5 + c[:, None] * 40), f0[:, None] + (f1 - f0)[:, None] * s, o, up, (r.uniform(.018, .060, k)[:, None] * np.sin(np.pi * np.clip(s, .05, .95)) + .006), LIPS, 95 + up, lift=.035, dark=.30, jit=.12, h=.5))
    return O
@hold
def tooth_(j, w, h, up=1):
    """a tooth, its root at 0, hanging down"""
    r = rng([j, up, 67]); n = 7; x = np.linspace(-w / 2 + w / n * .5, w / 2 - w / n * .5, n); q = np.linspace(0, 1, 9)[None]; e = np.abs(x / (w / 2)); L_ = h * (1 - .10 * e ** 2.5) + r.normal(size=n) * .03; X = x[:, None] * (.86 + .14 * np.sin(q * 2.2)); Y = -L_[:, None] * q; Z = .30 * np.sin(np.clip(q * 1.15, 0, 1) * math.pi) ** .6 * (1 - .75 * e[:, None] ** 2.2) - .26 * q ** 6; N = nz(np.stack([.55 * (x / w * 2)[:, None] ** 3 + 0 * Z, -.25 * q ** 4 + 0 * Z, 0 * Z + 1], -1)); a = any_of(TOOTH, n, r) * (1 - .10 * e[:, None] ** 3).astype(F); K = ink(np.stack([X, Y, Z], -1), N, w / n * .5 * 1.55, h=.30, a=a, b=a * F(.80), seed=j + 7 * up, g=.05, kind=range(0, 6), uv=(.03, .80)); s = [pull_((sg * (w / 2 - .02), -.05, -.30), (sg * (w / 2 - .06), -h * .93, -.26), .30, m=9, face=(sg, 0, .15), col=rgb('#8f867a'), col2=rgb('#5a5048'), h=.2, seed=j) for sg in (-1, 1)]
    st = pull_(np.stack([x, 0 * x - .02, 0 * x + .16], 1), np.stack([x + r.normal(size=n) * .04, -r.uniform(.14, .42, n), 0 * x + .30], 1), w / n * .36, m=9, seed=j + 50, col=rgb('#7a1a16', '#5a0c0c', '#a8483a')[r.integers(3, size=n)], h=.3, g=.06); return cat(K, *s, st)
@hold
def says(j): return turn(finer(glyph(word(16, 3 + j), 340 + j, a=K0, b=rgb('#2a282e'), h=.30, wild=.45, fat=1.22), 9), None, [(.24, -1.84, .40), (0, -1.50, .40), (0, -1.50, .40), (-.24, -1.86, .40)][j], [1.70, 2.04, 2.04, 1.70][j])
TEETH = [(-3.42, 2.20, 2.85), (-1.16, 2.34, 3.05), (1.16, 2.34, 3.05), (3.42, 2.20, 2.85), (-5.05, 1.10, 2.7), (5.05, 1.10, 2.7)]; LOWER = [(x, 1.36, 1.9) for x in (-4.05, -2.72, -1.36, 0, 1.36, 2.72, 4.05)]
arc_ = lambda x: -.055 * x * x + .12
def tuck(K, o):
    """what is in the mouth stays behind the lips"""
    P = K['P']; x = np.clip(P[..., 0] / (MW - .45 * o[1]), -.985, .985); U, D, Uo, Do = shape(x, o); return new(K, P=np.stack([np.clip(P[..., 0], -.95 * MW, .95 * MW), np.clip(P[..., 1], D - .55 * (D - Do), U + .55 * (Uo - U)), np.minimum(P[..., 2], -1.45 * x ** 2 + .42)], -1).astype(F))
def bite_(t, o):
    O = []; G = 2.02; tip = G - 3.0 - 3.05 * o[2]
    for j, (x, w, h) in enumerate(TEETH):
        r_ = rot(.045 * x, 0, -.012 * x)[0]; T_ = tooth_(j, w, h); e = t - (SHOW[j] if j < 4 else 0); pop = .30 * math.exp(-e / .06) if 0 < e < .5 else 0.; O.append(tuck(turn(T_, r_, (x, G, arc_(x) + pop * .5)), o))
        if j < 4 and e > -.03: O.append(turn(writes(says(j), t, SHOW[j], .13), r_, (x, G, arc_(x) + pop * .5)))
    for j, (x, w, h) in enumerate(LOWER): O.append(tuck(turn(tooth_(j + 10, w, h, 0), rot(.12 * x, 0, math.pi + .02 * x)[0], (x * .98, tip - h + .04 * math.sin(j * 5.), arc_(x) - .30)), o))
    n = 34; r = rng(77); X = np.linspace(-5.6, 5.6, n)
    for sg, y in ((1, G), (-1, tip - 1.75)): O.append(tuck(pull_(np.stack([X, 0 * X + y + 1.5 * sg, arc_(X) - .35 + .1 * r.random(n)], 1), np.stack([X + r.normal(size=n) * .08, y - sg * (.10 + .22 * np.abs(np.sin(X * 1.36 + .2))), arc_(X) + .10], 1), .24, m=9, seed=78 + sg, col=any_of(rgb('#5a0410', '#7e0a14', '#46030a', '#951620'), n, r), col2=rgb('#2a0206'), h=.45, g=.05), o))      # gums
    return O
def gullet(t, o, f):
    """the inside is the inside of a vat"""
    tip = 2.02 - 3.0 - 3.05 * o[2]; cy, ry = (1.5 + tip) / 2 - .15, (1.9 - tip) / 2 + .5; r = rng(79); O = []; k = 9; nr = 12; j = np.repeat(np.arange(nr), k); a = (np.tile(np.arange(k), nr) + r.random(nr * k))[:, None] / k * 6.2832 + np.linspace(-.1, .85, 13)[None]; d = (j / (nr - 1))[:, None]; s = 1.05 - .62 * d ** .8; q = .05 * math.sin(t * 9.) * d; X, Y, Z = np.cos(a) * 5.0 * s, cy + np.sin(a) * ry * s * (1 + q) - .35 * d, -1.0 - 7.5 * d + .15 * np.sin(a * 5 + j[:, None]); v = .75 * (1 - d[:, 0]) ** .8 + .12 + r.normal(size=len(j)) * .10; O.append(ink(np.stack([X, Y, Z + 0 * a], -1), nz(np.stack([-np.cos(a), -np.sin(a), 0 * a + .55], -1)), .40 * (1.1 - .45 * d) * np.ones_like(a), h=.5, a=(any_of(np.stack([RD, MG, VI, OR, RD, GR, MG]), len(j), r) * (.10 + 1.05 * np.clip(v, 0, 1))[:, None]).astype(F), b=(any_of(np.stack([RD, MG, YE, VI]), len(j), r) * (.08 + .8 * np.clip(v, 0, 1))[:, None]).astype(F), seed=79, g=.05)); u = np.linspace(-1, 1, 5); sw = .16 * math.sin(t * 13.) + .10 * f; O.append(pull_(np.stack([u * .30, 0 * u + 1.35, 0 * u - 3.9], 1), np.stack([u * .16 + sw, 0 * u - .05 - .15 * f - .25 * (1 - np.abs(u)), 0 * u - 3.7 + .15 * (1 - u * u)], 1), .15, m=9, seed=80, col=rgb('#8a0c14'), col2=rgb('#d8301e'), h=.6, g=.04)); return O
TZ_ = np.array([-6.5, -5., -3.4, -2.0, -1.05, -.62]); TH_ = np.array([-.9, -.25, .32, .25, -.35, -1.2]); TW2 = np.array([1.5, 2.2, 2.7, 2.7, 2.2, 1.2])
def tongue_y(x, z, t, tip): h = np.interp(z, TZ_, TH_); w = np.interp(z, TZ_, TW2); u = np.clip(x / w, -1, 1); return tip + h + .40 * (1 - u * u) - .32 * np.exp(-(u / .13) ** 2) + .07 * np.sin(t * 8 + z * 1.6)
def tongue_(t, o):
    tip = 2.02 - 3.0 - 3.05 * o[2]; n = 25; r = rng(81); u = np.linspace(-1, 1, n)[:, None]; O = []
    for a, b in ((-6.4, -3.5), (-4.0, -1.6), (-2.2, -.62)): z = np.linspace(a, b, 9)[None]; w = np.interp(z, TZ_, TW2); X = u * w; Y = tongue_y(X, z, t, tip); e = .02; gx = (tongue_y(X + e, z, t, tip) - Y) / e; gz = (tongue_y(X, z + e, t, tip) - Y) / e; N = nz(np.stack([-gx, 1 + 0 * X, -gz], -1)); v = .60 + r.normal(size=n) * .10 - .30 * np.exp(-(u[:, 0] / .14) ** 2); O.append(ink(np.stack([X, Y, z + 0 * X], -1), N, w / n * 1.5 + 0 * X, h=.45, a=ramp(PINK, v * .8), b=ramp(PINK, v * .8 + .14), seed=82 + int(a), g=.05))
    return O
SUN = rgb('#8a1000', '#e04000', '#ff8a00', '#ffbe00', '#ffdc10', '#fff25a'); FX, FY, FO = 9.6, 9.3, 1.35      # the face: half as wide, half as high, its middle
def dome(X, Y): return -4.6 + 4.7 * np.sqrt(np.clip(1.06 - (X / FX) ** 2 - ((Y - FO) / FY) ** 2, 0, 2))
def around(o):
    """the face is wound round it like the wall of a vat"""
    r = rng(83); k = 14; nr = 15; j = np.repeat(np.arange(nr), k); a = (np.tile(np.arange(k), nr) + r.random(nr * k))[:, None] / k * 6.2832 + np.linspace(-.05, .56, 13)[None]; d = 1. + (j[:, None] + .6) * .080; x = np.cos(a) * .999; U, D, Uo, Do = shape(x, o); s = np.clip(np.sin(a) * 5, -1, 1) * .5 + .5; Y = Uo * s + Do * (1 - s); cy = -.9 * o[1]; X = x * (MW - .45 * o[1]) * d; Y = cy + (Y - cy) * (1 + (d - 1) * 1.45) + np.sin(a) * (d - 1) * 3.2; near = np.exp(-(d - 1.05) / .16); Z = (-1.45 * x ** 2 + .05 - .30 * np.exp(-((d - 1.06) / .05) ** 2)) * near + dome(X, Y) * (1 - near); e = .05; gx, gy = (dome(X + e, Y) - dome(X - e, Y)) / (2 * e), (dome(X, Y + e) - dome(X, Y - e)) / (2 * e); N = nz(np.stack([-gx * (1 - near) + x * .5 * near, -gy * (1 - near) + np.sin(a) * .35 * near, 0 * a + 1], -1)); m = N.shape[1] // 2; v = (.5 + .5 * N[:, m] @ nz(F([-.45, .75, .6]))) ** 1.3 * 1.02 + r.normal(size=len(j)) * .07 - .30 * near[:, 0]; ok = ((X[:, m] / FX) ** 2 + ((Y[:, m] - FO) / FY) ** 2) < .97; return pick(ink(np.stack([X, Y, Z], -1), N, (.40 + .20 * (d - 1)) * np.ones_like(a), h=.42, a=ramp(SUN, v), b=ramp(SUN, v + r.normal(size=len(j)) * .2), seed=84, g=.09), ok)
def drops_by(x, o, y):
    """how far the face below the mouth has gone down with the jaw"""
    return 0.
@hold
def stuff_(): return turn(rays((0, 0, 0), (0, 0, 1), 9.0, 15.2, 170, np.stack([YE, OR, RD, YE, MG]), seed=70, w=.78, l=(1.9, 5.4)), None, (0, FO, -5.2))
ARMS = np.stack([RD, WH, YE, K0, RD, PK, WH, OR, K0, MG, YE, GR])
@hold
def fl_(n=2600): r = rng(51); return r.random(n) * 6.283, r.random(n), r.uniform(.6, 1.5, n), r.uniform(.7, 1.3, n), r.normal(size=n), r.integers(0, 99, n), np.array(list(LOAD) + list(DRY)[:4])[r.integers(16, size=n)]
def mane(t):
    """behind it goes round everything there is"""
    a, u, l, w, j, ci, Lk = fl_(); R1, r1 = 34., 8.; ph = (u + .10 * t) % 1.; rr = R1 * (r1 / R1) ** (ph ** .82); al = a - 1.5 * t; s = np.linspace(-.5, .5, 5)[None]; ln = (.13 + .30 * l) * 1.25; aa = al[:, None] + s * ln[:, None]; q = rr[:, None] * np.exp(-s * ln[:, None] * .42); an = aa + 2.35 * np.log(R1 / q); k = np.floor(a / 6.2832 * len(ARMS) + j * .16).astype(int) % len(ARMS); X, Y = np.cos(an) * q, np.sin(an) * q + FO; Z = -7.5 - .10 * (34. - q) + .1 * j[:, None]; f = np.clip(ph / .04, 0, 1) * np.clip((1 - ph) / .03, 0, 1); c = ARMS[k]; return ink(np.stack([X, Y, Z], -1).astype(F), nz(np.stack([.3 * np.cos(an), .3 * np.sin(an), 0 * q + 1], -1)).astype(F), (rr * .062 * w * f + 1e-4), h=.34, a=c, b=np.clip(c * F(.72) + ARMS[ci % len(ARMS)] * F(.10), 0, 1), L=Lk, g=.07)
def sunny(t, f, o):
    """whose mouth it is: eyes that go each their own way, brows, cheeks, a fire all round"""
    O = []; lk = np.array([.42 * math.sin(t * 2.6), -.25 + .25 * math.sin(t * 3.7), 1.])
    for sg in (-1, 1): z = float(dome(np.float64(3.3 * sg), np.float64(6.0))); R_ = 1.95 * (1 + .09 * f + (.05 if sg < 0 else -.04)); ce = np.array([3.25 * sg, 5.95, z + .55], F); O.append(ball(ce, R_, rgb('#fffaf0', '#fff0e4', '#ffe6da', '#ffffff'), 190, 5 + sg)); O += iris_(ce, R_, lk * F([1, 1, 1]) + F([-.16 * sg, 0, 0]) * (1 + 1.6 * math.sin(t * 1.3)), .27 + .10 * f, .58, (GR, rgb('#0a5a34'), rgb('#7fe08a'), YE) if sg < 0 else (MG, rgb('#ff8fb4'), rgb('#7a0440'), OR), 51 + sg)[0]; O.append(pull_((1.35 * sg, 8.35 + .5 * f, z + 1.2), (5.3 * sg, 7.75 + .8 * f, z + .2), .40, seed=8 + sg, m=9, bow=.24 * sg, col=K0, col2=rgb('#3a1a10'), h=.8)); X, Y = 7.35 * sg, .9; O.append(rays((X, Y, float(dome(np.float64(X), np.float64(Y))) + .25), (.55 * sg, 0, 1), .03, 1.05, 46, np.stack([RD, MG, PK]), seed=50 + sg, w=.18, l=(.22, .6)))
    return O
SWIM = [('goat', PINK), ('lion_head', FIRE), ('skull2', BONE), ('bull_head', BLOOD), ('Television_01', LEMON), ('horned', GOLD)]
def comers(t):      # from BACK on
    """and from all sides they swim to it"""
    O = []
    for j, (n, C) in enumerate(SWIM):
        v = ((t - 130.4) * .36 + j * .1667) % 1.; a0 = [-2.75, -.35, -2.2, -.85, -1.75, -1.25][j]; far_ = np.array([math.cos(a0) * 22., math.sin(a0) * 15. - 1., 10.]); inn_ = np.array([2.2 * math.sin(j * 2.), -4.4, 2.6]); o = far_ * (1 - v) ** 1.4 + inn_ * (1 - (1 - v) ** 1.4); d = nz(inn_ - far_ * F([1, 1, .6])); x = nz(np.cross(np.array([0, .2, 1.]), d)); B = fig(['swim_free_1', 'swim_fly_1', 'swim_free_2'][j % 3], t * 1.5 + j * .4, (0, 0, 0), 4.3 * (1 - .45 * v), C, n, seed=j, hs=1.8, hC=C)
        if v < .94: O.append(turn(B, np.stack([x, np.cross(d, x), d], 1), o))
    return O
IN = [('horsehead', HRP, 129.35, .5, 2.6), ('skull2', BONE, 129.70, -2.3, 2.3), ('bull_head', BLOOD, 130.05, 2.6, 2.4), ('lion_head', FIRE, 130.40, -1.1, 2.3), ('goat', PINK, 130.75, 1.6, 2.1), ('old_gas_mask', MOSS, 131.05, -3.0, 2.2), ('horned', GOLD, 131.40, .2, 2.3)]
def goes_in(j, t, o):
    """over the lip, over the teeth, up the tongue"""
    n, C, t0, x, s = IN[j]; q = (t - t0) / 2.9
    if not 0 < q < 1: return None
    tip = 2.02 - 3.0 - 3.05 * o[2]; D0 = float(shape(np.array([x / MW]), o)[1][0]); Do = float(shape(np.array([x / MW]), o)[3][0]); K = [(0., (x * 1.15, Do - 1.4, 2.3)), (.14, (x * 1.1, Do + .5, 2.35)), (.27, (x, D0 + .15, 1.55)), (.40, (x * .92, max(tip + .40, D0 + .3), .35)), (.52, (x * .75, tip + .75, -.9)), (.70, (x * .5, tip + 1.05, -2.6)), (.86, (x * .3, tip + .75, -4.6)), (1., (x * .15, tip + .1, -6.8))]; p = path(q, K); d = path(min(q + .03, 1.), K) - path(max(q - .03, 0.), K); d = d / (np.linalg.norm(d) + 1e-6); up = nz(np.array([0, 1., .55 if q < .3 else .1])); xx = nz(np.cross(up, d)); R = np.stack([xx, nz(np.cross(d, xx)), d], 1); cl, ct = ('crawl_1', t * 2.1 + j * .3) if q < .46 else (['swim_free_1', 'swim_fly_1', 'swim_free_2'][j % 3], t * 2.0 + j * .4); k = 1 if cl != 'crawl_1' else 1; B = fig(cl, ct, (0, 0, 0) if cl != 'crawl_1' else (0, -.18 * s, 0), s, C, n, yaw=0., seed=j, hs=1.8, hC=C, light=(-.4, .8, .3), spice=VIVID, much=.08); return turn(B, R, tuple(p))
def drool(t, o):
    """threads between the teeth"""
    tip = 2.02 - 3.0 - 3.05 * o[2]; O = []
    for j, (x, t0, t1) in enumerate([(-2.35, 129.1, 130.9), (2.45, 129.1, 131.6), (-4.3, 129.1, 132.4), (.15, 129.86, 130.7), (4.35, 129.1, 132.5), (-3.3, 130.15, 131.9), (1.2, 130.15, 131.2)]):
        if not t0 < t < BITE: continue
        y1 = -1.0 + .15 * math.sin(j * 7); y0 = tip + .02; b = ss(t1 - .02, t1 + .25, t); q = np.linspace(0, 1, 9); sag = .10 * np.sin(q * 3.14) * math.sin(t * 6 + j); L_ = y1 - y0
        for a0, a1 in (((0., 1.),) if b == 0 else ((0., .5 * (1 - b)), (1 - .4 * (1 - b), 1.))):
            if a1 - a0 < .03: continue
            z = a0 + (a1 - a0) * q; P = np.stack([x + .12 * z * math.sin(j) + sag, y1 - L_ * z, arc_(x) + .12 - .30 * z + 0 * z], -1)[None]; O.append(ink(P, np.array([[0, 0, 1.]]), (.020 + .035 * np.abs(2 * z - 1) ** 2.5)[None] * (1 if j % 2 else .7), h=.9, a=rgb('#d8cdc4'), b=rgb('#ffffff'), seed=j, g=.02))
    return O
@scene(UP_, END, wet=False)
class mouth:
    def frame(t, c, p):
        u = t - UP_; o = jaw(t); q, i = last(HB, t); f = math.exp(-q / .08); w, _ = last(SHOW, t); fw = math.exp(-w / .10); e = t - BITE; hit = math.exp(-e / .10) if e > 0 else 0.; K = lips_(o) + bite_(t, o) + [around(o)] + sunny(t, f, o) + [stuff_(), mane(t)]; pb = 1 - (1 - clamp((t - BACK) / .60)) ** 3; pb = pb + .05 * math.sin(clamp((t - BACK) / 1.0) * math.pi) * (t > BACK); dv = sum(snap(t - h + .02, .075, 2.) for h in (132.283, 132.41, 132.479)) / 3.
        if e < .02: K += gullet(t, o, f) + tongue_(t, o) + drool(t, o) + [goes_in(j, t, o) for j in range(len(IN))]
        if t > BACK - .05 and e < .02: K += comers(t)
        K.append(chunks(t, BITE - .01, (0, -1.05, .5), 420, 90, VIVID, v=(3., 17.), g=20., drag=.8, ax=(0, .1, 1.), spread=1.0, l=(.04, .40), w=(.03, .12), wide=(3.4, .08, .2), life=1.0, spin=6.))
        for j in range(4): K.append(chunks(t, SHOW[j] - .01, (TEETH[j][0], .3, .6), 26, 92 + j, np.stack([K0, WH, RD, YE]), v=(1., 7.), g=16., drag=.8, ax=(0, -.2, 1.), spread=.9, l=(.03, .18), w=(.02, .06), wide=(.7, .7, .1), life=.8, spin=6.))
        d0 = 10.7 - .8 * ss(129.1, 130.6, t) - .35 * f * (e < 0) - 1.0 * hit; d1 = 28.5 - 1.2 * ss(131.2, 132.3, t) - .6 * f; d = d0 + (d1 - d0) * pb; d = d + (11.2 - 1.0 * hit - d) * dv; E = np.array([.55 * math.sin(u * 1.2) * (1 + pb), -.35 - .45 * ss(129.07, 129.3, t) + .25 * math.sin(u * 1.7) + 1.6 * pb * (1 - dv), d]); A = np.array([.10 * math.sin(u * 2.1), (-.02 - .98 * ss(129.05, 129.25, t)) * (1 - pb * (1 - dv)) + 1.25 * pb * (1 - dv) + .10 * ss(BITE - .04, BITE + .02, t), 0.]); out = 1. if e < 0 else math.exp(-max(e - .02, 0) / .5) * .8 + .2; warm = np.array([1., .45, .40]); k_ = (d / 13.) ** 1.7 * (1 - .50 * pb * (1 - dv))      # further away the key would burn the yellow to cream
        L = [key((-4.6 - 5 * pb, 4.4 + 5 * pb, 12.5 + 6 * pb), (.4, -.6 + 1.5 * pb, 0), 470 * k_ * (.55 + .45 * ss(129.05, 129.15, t)) * (1 + .35 * fw + .9 * hit) * out, .5 + .6 * pb), lamp((0., -1.6, -8.6), to=(0, -1.2, 0), w=1.6, h=1.2, e=np.array([1., .72, .25]) * (22 + 60 * f) * (e < 0) * ss(128.9, 129.15, t), mir=0, hard=0), lamp((0., -.6, -2.4), to=(0, -2.6, -3.4), w=2.4, h=.6, e=warm * (6 + 10 * f) * (e < 0), mir=0, hard=0), lamp((9., -5., 8. + 8 * pb), to=(0, -2, 0), w=1.2 + pb, h=3., e=warm * (7 + 6 * f), mir=0), bar((-4.5, 7.5, 9.), (0, 0, 0), 3.2, .28, 8. * out), bar((5.5, 3.5, 10.), (0, -1, 0), .22, 3.6, 6. * out), bar((0., -8.5, 9.), (0, -3, 0), 3.4, .22, 4. * out)]
        return dict(cam=shook(rolled(look(E, A, fov=43.5, ap=.02, fd=d - .4), 3.0 * math.sin(u * 1.5) * ss(129.1, 129.6, t) + 9 * math.sin(clamp((t - BACK) / .9) * math.pi) - 3 * pb), shake(t, SHOW, a=.10) + shake(t, HB, a=.05, tau=.08) + shake(t, [BITE], a=.26, tau=.12) + shake(t, [BACK, 131.496], a=.14)), lamps=L, ink=[x for x in K if x is not None and len(x['P'])], bg=(.004, .001, .002, .3), far=(120., 14.), vig=.24, shut=.45, fade=0. if t > 132.93 else 1.)
