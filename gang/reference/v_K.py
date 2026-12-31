# -*- coding: utf-8 -*-
"""114.91 - 123.96: the lid is nailed down and it stays down. they count, they jump, and every beat of the bass drum is a head against the boards. with every number another colour comes through the cracks, and at the fourth everything there has been so far is poured on top of them. the vat drinks it, and in its wall are the people who want out. whoever stands outside takes it for a party. then all of it is stirred, and what comes of all the colours together is black"""
import v_A as VA, splash as SP
from gang import *
from moves import bt, pump, swing, squash
import props      # screens, dials, candles
S = begin(); T15 = [at_(15, i) for i in range(8)]; R0, H0 = 9., 15.5; BOOM = T15[3]; ALT = 117.04; END = T15[4]; YL = H0 + .75
DARK = rgb('#050406', '#0a080b', '#121014', '#1c181e'); WOOD = rgb('#0b090c', '#141116', '#1b171c', '#100d11'); GRAIN = rgb('#2c272d', '#0a080b', '#3f393f', '#1a161b'); HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4'); HOT = np.array([1., .10, .045])
HUE = [np.array([1., .10, .045]), np.array([1., .14, .52]), np.array([.92, .90, .05])]; SKY = [np.array([.82, .016, .008]), np.array([.95, .06, .36]), np.array([.95, .80, .015])]      # what comes through the cracks at one, two, three
@hold
def cave2(): return coil(R0 * .955, H0, 15, np.stack([RD, MG, OR, PK, K0, GR, VI]), -1, 8, 5, C2=np.stack([YE, RD, MG, WH, K0]), h=.45)
@hold
def cave(): return coil(R0 * .955, H0, 15, DARK, -1, 8, 5, C2=rgb('#0a080b', '#2a2630', '#3c3640', '#070608'), h=.5)
@hold
def rim_(): return lip(R0, .66, rgb('#1a181c', '#2c2a30', '#0a090c'), H0, seed=3)
# ---- the lid from below: boards, and where a word has been broken out of them the light comes through
CH = [15.5, 12.0, 11.6, 10.4]; FAT = [.62, .62, .60, .80]; ZP = 1.62
@hold
def broken(i):
    """what is left of the boards (from, to, z, which board) and where they are torn (x, z, board, which way the hole lies). wood breaks in bundles of fibres"""
    s = CH[i]; g, M = inside(word(15, i), 17, .42, FAT[i], n=420); A, E = [], []; r = rng([i, 31]); no = np.cumsum(r.normal(size=(2, 400)), 1); no = no - np.stack([np.convolve(np.pad(x, 6, 'edge'), np.ones(13) / 13, 'valid') for x in no]); k = 0
    for b, z0 in enumerate(np.arange(-10.6, 10.5, ZP)):
        for z in z0 + .06 + np.arange(18) * .0885:
            k += 1
            if abs(z) > 10.8: continue
            l = math.sqrt(10.9 ** 2 - z * z); v = -z / s; cut = []; j0, j1 = no[0, k % 400] * .085, no[1, k % 400] * .085
            if abs(v) < .6: p_, q_ = runs_of(M[int(np.clip(np.searchsorted(g, v), 0, len(g) - 1))]); cut = sorted((-g[min(q, len(g) - 1)] * s + j0 + (r.random() < .07) * r.uniform(.15, .8), -g[p] * s + j1 - (r.random() < .07) * r.uniform(.15, .8)) for p, q in zip(p_, q_) if (q - p) * (g[1] - g[0]) * s > .14)
            u = -l
            for x0, x1 in cut + [(l, l)]:
                if x0 - u > .05: A.append((u, x0, z, b))
                if x1 > x0: E += [(x0, z, b, 1), (x1, z, b, -1)]
                u = max(u, x1)
    return np.array(A), np.array(E)
@hold
def lid(i): return planks(*broken(i), i)
def planks(A, E, i=0):
    """boards seen from below. A: what is left of them (from, to, z, board), E: where they are torn"""
    r = rng([i, 5]); O = []; tn = .6 + .9 * rng(9).random(20); H_ = lambda b: YL + .13 * np.sin(b * 2.1)
    for lay_, (dz, dy, w) in enumerate(((0, 0, .060), (.03, .10, .075), (-.02, .20, .075))):
        X0, X1, Z, B = [], [], [], []
        for x0, x1, z, b in A:
            n = max(1, int(round((x1 - x0) / 4.2))); e = np.linspace(x0, x1, n + 1); e[1:-1] += r.normal(size=n - 1) * .9
            for k in range(n): X0.append(e[k] - (.4 if k else 0)); X1.append(e[k + 1] + (.4 if k < n - 1 else 0)); Z.append(z); B.append(int(b))
        X0, X1, Z, B = map(np.array, (X0, X1, Z, B)); n = len(B); y = H_(B) + dy; tl = .012 * np.sin(B * 3.7); tone = tn[B][:, None]; O.append(pull_(np.stack([X0, y + tl * X0, Z + dz], 1), np.stack([X1, y + tl * X1, Z + dz], 1), w, seed=i + 5 + 10 * lay_, m=5, face=(0, -1, 0), col=any_of(WOOD, n, r) * tone, col2=any_of(GRAIN, n, r) * tone, h=.4, wob=.0008, g=.10))
    E = E[r.random(len(E)) < .17]; m = len(E); L_ = r.uniform(.15, 1., m) ** 1.6 * 1.1; b = E[:, 2].astype(int); p = np.stack([E[:, 0] - E[:, 3] * .25, H_(b) - .02, E[:, 1]], 1); q = p + np.stack([E[:, 3] * (L_ + .25), -L_ * r.uniform(-.1, .8, m), r.normal(size=m) * .12], 1); O.append(pull_(p, q, r.uniform(.025, .075, m), seed=i + 25, m=5, face=(0, -1, 0), col=any_of(WOOD, m, r), col2=any_of(GRAIN, m, r), h=.5))
    return cat(*O)
def dust(t, n=260, seed=4, y0=4., y1=15., v=1.1):
    r = rng(seed); a = r.random(n) * 6.283; q = 6.5 * np.sqrt(r.random(n)); H = y1 - y0; y = y0 + (r.random(n) * H - t * v * r.uniform(.4, 1.4, n)) % H; o = np.stack([np.cos(a) * q + .3 * np.sin(t + a * 3), y, np.sin(a) * q], 1); d = r.normal(size=(n, 3)) * .05; return pull_(o - d, o + d, r.uniform(.006, .022, n), seed=seed, m=3, face=(0, -1, 0), col=rgb('#d9cfc0'), h=.4)
# ---- who is in there. they stand on others whom nobody sees; at every blow of the bass drum all their heads are at the boards
MOB = [('lion_head', FIRE, 'dance_headbang_1', 1.0, 30, 5.6, 6.4, 1), ('skull2', BONE, 'cheer_raise_1', .9, 74, 4.6, 6.0, 0), ('bull_head', BLOOD, 'dance_jump_1', 1.1, 116, 4.7, 6.6, 1), ('theodoric', ACID, 'dance_disco_1', 1., 156, 6.2, 6.0, 0), ('horned', GOLD, 'cheer_raise_1', 1.1, 194, 6.6, 6.2, 1), ('old_gas_mask', MOSS, 'dance_headbang_1', .9, 236, 4.8, 6.4, 0), ('goat', PINK, 'dance_jump_1', 1., 284, 4.6, 6.2, 1), ('david', LEMON, 'cheer_raise_1', 1.05, 322, 5.6, 6.0, 0), ('Television_01', PINK, 'dance_disco_1', .9, 352, 7.0, 5.8, 1)]
PALMS = [(12, 7.2, .4, 0, PINK), (52, 5.8, -.5, 1, BONE), (95, 6.0, .3, 0, BLOOD), (137, 6.0, -.3, 1, LEMON), (175, 7.4, .5, 0, ACID), (214, 6.4, -.4, 1, FIRE), (262, 5.7, .2, 0, BONE), (303, 5.9, -.4, 1, MOSS), (338, 7.6, .4, 0, BLOOD)]
def palms(t):
    """hands flat against the wood"""
    O = []
    for j, (a, r, tw, fl, C) in enumerate(PALMS):
        a = math.radians(a) + .03 * math.sin(t * 2 + j); u = np.array([math.cos(a), 0, math.sin(a)]); hq = last(HB_, t + .02 * math.sin(j * 1.9))[0] if t > BOOM else 9.; back = 1.3 * (1 - math.exp(-hq / .10)) * (.4 + .6 * math.exp(-max(hq - .1, 0) / .3)) if t > BOOM else .8 + .4 * math.sin(t * 5 + j) ; H = u * (r - .8) + np.array([0, YL - .32 - back, 0]); O.append(arm(H + u * 3.0 + np.array([0, -4.6, 0]), H, pole=tuple(u + np.array([0, -.6, 0])), fdir=tuple(-u + np.array([-u[2], 0, u[0]]) * tw + np.array([0, .55 * min(back, 1.), 0])), palm=(0, 1, 0), hand='open', size=6.4, C=C, flip=bool(fl), light=(.2, -.6, .5), seed=j, spice=np.stack([RD, K0]), much=.05)[0])
    return O
HB_ = sorted([BOOM] + [float(h) for h in C_.kick if BOOM + .1 < h < 117.5] + [float(h) for h in C_.snare if BOOM < h < 117.5])
def below_(t):
    """how far their heads are from the boards"""
    if t < BOOM: return 3.0 + 1.1 * ss(BOOM - .34, BOOM - .13, t) - 4.1 * ss(BOOM - .13, BOOM, t) ** 1.6
    q, i = last(HB_, t); T = HB_[min(i + 1, len(HB_) - 1)] - HB_[i] or .3; x = clamp(q / T); return 4 * min(2.2, 15. * T * T) * x * (1 - x)
def mob(t, who_=None):
    O = []
    for j, (h, C, cl, sp, a, r, s, up) in enumerate(MOB):
        if who_ is not None and j not in who_: continue
        a = math.radians(a) + .05 * math.sin(t * 1.3 + j); tj = t + .018 * math.sin(j * 2.3); x, z = math.cos(a) * r, math.sin(a) * r; yaw = math.atan2(-x, -z) + .5 * math.sin(j * 1.7 + t * .9); ct = t * sp * 1.5 + j * .47; J, L = act(cl, ct, at=(0, 0, 0), size=s, yaw=yaw); top = float(J[0, CROWN, 1]) + .13 * s; y = YL + .05 - top - below_(tj); hs = 1.75; hd = None
        if up: k = math.exp(-last(HB_, tj)[0] / .12) if tj > BOOM else 0.; hd = {q: (np.array([x + math.cos(yaw) * sg * .23 * s, min(YL - .15, y + s * (1.02 + .12 * k)), z - math.sin(yaw) * sg * .23 * s]), (sg * math.cos(yaw), -.4, -sg * math.sin(yaw))) for q, sg in (('l', 1), ('r', -1))}
        O.append(fig(cl, ct, (x, y, z), s, C, h, yaw=yaw, seed=j, hs=hs, hC=C, light=(.2, -.6, .5), hands=hd, spice=np.stack([RD, WH, K0]), much=.04))
    return O
@scene(T15[0], BOOM, wet=False)
class slits:
    def frame(t, c, p):
        T = T15[:3]; k = max(int(np.searchsorted(T, t + 1e-6)) - 1, 0); q = t - T[k]; f = math.exp(-q / .07); K = [cave2(), rim_(), turn(lid(k), None, (0, .45 * math.exp(-q / .05), 0)), dust(t)]; a, b = 0., 0.
        K += (mob(t) if k == 2 else mob(t, [(1, 3, 5, 8), (0, 1, 3, 5, 6, 8)][k])) + (palms(t) if k else [])
        K.append(chunks(t, T[k], (0, YL - .3, 0), 70, 20 + k, np.concatenate([WOOD, GRAIN]), v=(3., 14.), g=18., drag=.6, ax=(0, -1, 0), spread=.8, l=(.10, .55), w=(.03, .10), wide=(5., .1, [.5, 2.6, 3.6][k]), life=1.2))
        E = np.array([[.3, -.5, .8][k], [10.6, 9.8, 9.0][k] - 1.0 * q - .3 * f, [.5, .7, .9][k]]); L = [lamp((0., H0 + 34., 0.), to=(0, 0, 0), w=1.2, h=1.2, e=HUE[k] * 760 * (1 + 1.3 * f), mir=0, hard=0), lamp((0., 3., 0.), to=(0, 9, 0), w=3., h=3., e=(HUE[k] * .5 + .5) * (4.5 + 14. * f), mir=0)]
        return dict(cam=shook(rolled(look(E, (0, YL, 0), up=(0, 0, -1), fov=80., ap=0.), [-7., 5., -2.][k] * (1 - .5 * q / .3)), shake(t, T, a=.16, tau=.08)), lamps=L, ink=[x for x in K if x is not None], shut=.5, bg=(*(SKY[k] * (1 + 1.3 * f)), 0.), far=(200., 12.), vig=.30, haze=(.0045, 40., .7, .6), ex=1.1)
# ---- everything there has been
JK = [('dutch_ship_large_01', FIRE, 5.6), ('Television_01', LEMON, 2.6), ('CashRegister_01', BLOOD, 2.8), ('horse_statue_01', PINK, 3.8), ('bottle0', WINE, 3.4), ('skull2', BONE, 2.4), ('strawberry_chocolate_cake', PINK, 2.8), ('Ukulele_01', GOLD, 4.0), ('Megaphone_01', BLOOD, 2.8), ('buddha', GOLD, 3.8), ('lion_head', FIRE, 2.8), ('goethe', ACID, 3.0), ('bronze_whale_statue', MOSS, 5.0), ('bull_head', BLOOD, 2.8), ('ornate_mirror_01', GOLD, 3.4), ('boombox', PINK, 2.8), ('diodon', LEMON, 2.4), ('treasure_chest', FIRE, 2.8), ('wheelchair_01', BONE, 3.2) if False else ('chinese_armchair', BLOOD, 3.2), ('food_pomegranate_01', BLOOD, 1.9), ('david', MOSS, 3.0), ('alarm_clock_01', LEMON, 1.9), ('glykon', ACID, 3.4), ('centaur', FIRE, 3.8), ('pistol', INKY, 2.2), ('lightbulb_01', LEMON, 1.8), ('panther', INKY, 4.0), ('siren', PINK, 3.4), ('Camera_01', INKY, 1.8), ('rubber_duck_toy', LEMON, 2.0)]
@hold
def junk(i, far=0): n, C, s = JK[i % len(JK)]; return statue(part(n) if n in PIECE else n, C, light=(-.4, .8, .5), seed=i, streak=.28, s=s, lvl=1 if not far else 0, k=1.2, spice=np.stack([RD, YE, WH]), much=.05)
def tumble(i, t, sp=1.): r = rng([i, 71]); v = r.normal(size=3); return axis(nz(v) * F((r.uniform(1.5, 4.) * t * sp + r.random() * 6.28)))[0]
def rain(t, n, R, y0, y1, v, seed=9, w=(.03, .16), l=(1., 5.), cols=VIVID, r0=0.):
    """paint coming down in ropes"""
    r = rng(seed); a = r.random(n) * 6.283; q = r0 + np.sqrt(r.random(n)) * (R - r0); H = y1 - y0; y = y0 + ((r.random(n) * H - t * v * r.uniform(.8, 1.25, n)) % H); ln = r.uniform(*l, n); x, z = np.cos(a) * q, np.sin(a) * q; return pull_(np.stack([x, np.minimum(y + ln, y1), z], 1), np.stack([x + r.normal(size=n) * .08, y, z], 1), r.uniform(*w, n), seed=seed, m=5, face=np.stack([np.cos(a), 0 * a, np.sin(a)], 1), col=any_of(cols, n, r), col2=any_of(cols, n, r), h=.6, wob=.004)
@hold
def leapt(): return turn(finer(glyph(word(15, 3), 17, a=rgb('#040305'), b=rgb('#17151a'), h=.26, wild=.6, fat=1.2), 9), frame((0, 0, 0), (0, -1, 0), (0, 0, -1))[0], (0, 0, 0), 12.2)
RING = [('lion_head', FIRE, 'cheer_raise_1', 1.0, 10, 7.9, 6.4, .6), ('skull2', BONE, 'dance_headbang_1', .9, 52, 6.9, 6.0, .6), ('goat', PINK, 'cheer_raise_1', 1.1, 132, 7.3, 6.2, .5), ('bull_head', BLOOD, 'dance_jump_1', 1.05, 178, 8.1, 6.4, .6), ('david', LEMON, 'cheer_raise_1', .95, 226, 7.2, 6.2, .4), ('old_gas_mask', MOSS, 'dance_headbang_1', 1.0, 314, 7.2, 6.0, .6)]
def ring(t):
    """seen from the floor: they stand round us and jump for more"""
    O = []; q, _ = last(HB_, t)
    for j, (h, C, cl, sp, a, r, s, y) in enumerate(RING): a = math.radians(a) + .04 * math.sin(t * 1.5 + j); x, z = math.cos(a) * r, math.sin(a) * r; ct = t * sp * 1.6 + j * .47; yw = math.atan2(-x, -z) + .4 * math.sin(j * 1.7 + t); J, L = act(cl, ct, at=(0, 0, 0), size=s, yaw=yw); hx, hz = float(J[0, CROWN, 0]) * .8, float(J[0, CROWN, 2]) * .8; O.append(fig(cl, ct, (x - hx, y + .7 * abs(math.sin((t - BOOM) * 11.9 + j * .9)), z - hz), s, C, h, yaw=yw, seed=j, hs=1.75, hC=C, light=(.2, .6, .5), spice=VIVID, much=.10))
    return O
@scene(BOOM, ALT, wet=False)
class burst:
    def frame(t, c, p):
        q = t - BOOM; f = math.exp(-q / .07); HT = [BOOM, 115.70, 116.22, 116.48, 116.63]; fq, _ = last(HT, t); ff = math.exp(-fq / .08); K = [cave2(), lip(R0, .66, MILK, H0, seed=3)]; r = rng(6)
        G = turn(leapt(), rot(0)[0], (0, H0 - 2.6 - 1.3 * q, 0), (1.45 - .45 * spring(q + .03, 22., .5)) * (1 + .03 * ff)); K.append(G)
        if q < .8:      # the lid, in splinters
            n = 150; a = np.stack([r.uniform(-8, 8, n), np.full(n, H0 + .6), r.uniform(-8, 8, n)], 1); d = np.stack([r.uniform(.4, 2.6, n), 0 * a[:, 0], r.normal(size=n) * .2], 1); P = pull_(a - d, a + d, r.uniform(.12, .5, n), seed=6, m=5, face=(0, -1, 0), col=any_of(DARK, n, r), col2=rgb('#4a464e'), h=.3); V = np.stack([a[:, 0] * r.uniform(.2, 2., n), r.uniform(-26, 6, n), a[:, 2] * r.uniform(.2, 2., n)], 1); K.append(each(P, v=r.normal(size=(n, 3)) * F(q * 12), t=V * F(q)))
        for i in range(40):
            r = rng([i, 5]); a = i * 2.399; rr = 5.4 + 2.6 * r.random(); t0 = .04 + i * .031; e = q - t0
            if e < 0: continue
            y = H0 + 5. - (15. + 6 * r.random()) * e - 14. * e * e
            if y < 1.6: continue
            K.append(turn(junk(i), tumble(i, t, 1.2), (math.cos(a) * rr, y, math.sin(a) * rr), 1.2))
        K += ring(t)
        K.append(rain(t, 150, 8.3, -1., H0 + 6, 34., 9, r0=2.0)); E = np.array([.5 * math.sin(t * 5), .9 + .5 * q, .4 * math.cos(t * 4)]); return dict(cam=shook(rolled(look(E, (0, H0, 0), up=(0, 0, -1), fov=72. + 7 * q - 3 * ff, ap=0.), 26 * q), shake(t, HT, a=.24)), lamps=[lamp((0., H0 + 6., 0.), to=(0, 0, 0), w=7., h=7., e=4.6 * (1 + .8 * ff), mir=0), key((5., H0 + 10, 6.), (-3, 4, -3), 1700. * (1 + ff), .9), lamp((0, -1.5, 0), to=(0, 5, 0), w=1., h=1., e=20., mir=0)], ink=[x for x in K if x is not None and len(x['P'])], bg=(1.0, .72, .02, .30), far=(200., 12.), vig=.22)

# ---- and from outside. nobody is there; a vat stands in the dark and shakes, and in its wall are the people who want out
def tent(c, base, n=110, slope=1.25, box=.80):
    """cloth over something: how far it stands out over the box -box..box. c: points on the thing, the wall at base"""
    H = np.full((n, n), float(base)); i = ((c[:, :2] + box) / (2 * box) * (n - 1)).round().astype(int); k = ((i >= 0) & (i < n)).all(1); np.maximum.at(H, (i[k, 1], i[k, 0]), c[k, 2]); d = 2 * box / (n - 1) * slope
    for _ in range(3): M = np.maximum.reduce([np.roll(H, s, a) for s, a in ((0, 0), (1, 0), (-1, 0), (1, 1), (-1, 1))]); H = np.where(H <= base + 1e-6, M, H)
    for _ in range(45): H = np.maximum(H, np.maximum.reduce([np.roll(H, s, a) for s, a in ((1, 0), (-1, 0), (1, 1), (-1, 1))]) - d); H[0] = H[-1] = base; H[:, 0] = H[:, -1] = base
    H = np.maximum(H - base, 0)
    for _ in range(2): H = (H * 2 + np.roll(H, 1, 0) + np.roll(H, -1, 0) + np.roll(H, 1, 1) + np.roll(H, -1, 1)) / 6
    def f(x, y): u = np.clip((x + box) / (2 * box), 0, 1) * (n - 1.001); v = np.clip((y + box) / (2 * box), 0, 1) * (n - 1.001); a, b = u.astype(int), v.astype(int); p, q = u - a, v - b; return (H[b, a] * (1 - p) + H[b, a + 1] * p) * (1 - q) + (H[b + 1, a] * (1 - p) + H[b + 1, a + 1] * p) * q
    return f
@hold
def who_presses(n):
    """somebody or something against the wall from behind, about one high"""
    if n.startswith('hand'): sg = 1 if n[-1] == 'l' else -1; h = curl(.0, .02, .0, .02, .05, 2.4, t2=-25); K = arm((.3 * sg, -2.75, -.9), (.02 * sg, -.50, -.02), pole=(sg, 0, -.4), fdir=(.06 * sg, 1, .05), palm=(0, 0, 1), hand=h, size=9., C=BONE, flip=sg < 0, seed=1)[0]; c = K['P'].reshape(-1, 3); return tent(c, -.10, slope=2.6)
    if n == 'body': K = fig('cheer_raise_1', 1.1, (0, -.55, 0), .84, BONE, None, yaw=.15, seed=1, hands={'l': (np.array([.27, .33, .12]), (1, 0, 0)), 'r': (np.array([-.29, .28, .12]), (-1, 0, 0))}); c = K['P'].reshape(-1, 3); return tent(c, float(np.percentile(c[:, 2], 25)), slope=1.6)
    K = statue(n, BONE); K = turn(K, HORSE @ rot(.0)[0]) if n == 'horsehead' else K; c = K['P'].reshape(-1, 3); lo, hi = np.percentile(c, 1, 0), np.percentile(c, 99, 0); c = (c - (lo + hi) / 2) / float((hi - lo)[:2].max()); return tent(c, float(np.percentile(c[:, 2], 52)), slope=1.15)
def press(K, B):
    """the wall gives way to them. B: (who, angle, height, how big, how hard)"""
    def g(P):
        a = np.arctan2(P[..., 2], P[..., 0]); rr = np.hypot(P[..., 0], P[..., 2]); D = np.zeros_like(rr)
        for n, ph, y, s_, am in B:
            if am < .02: continue
            x = -((a - ph + np.pi) % (2 * np.pi) - np.pi) * rr / s_; v = (P[..., 1] - y) / s_; k = (np.abs(x) < .79) & (np.abs(v) < .79)
            if k.any(): D[k] = np.maximum(D[k], am * s_ * who_presses(n)(x[k], v[k]))
        return P + np.stack([np.cos(a) * D, 0 * D, np.sin(a) * D], -1)
    return warp(K, g, .03)
CLAY = rgb('#0f0e10', '#141316', '#0b0a0c', '#1a181c'); CLAY2 = rgb('#26242a', '#0c0b0d', '#3a373d', '#5a5550')
PAL_ = dict(goethe=ACID, david=PINK, skull2=BONE, lion_head=FIRE, marble_bust_01=LEMON, zenobia=MOSS, horsehead=HRP, theodoric=GOLD)
def shown(K, B):
    """where somebody stretches the glaze his own colours come through"""
    P = mid(K); a = np.arctan2(P[:, 2], P[:, 0]); rr = np.hypot(P[:, 0], P[:, 2]); A, C = K['a'].copy(), K['b'].copy(); r = rng(5); j_ = r.normal(size=len(P)); O = press(K, B)
    for n, ph, y, s_, am in B:
        if am < .02: continue
        x = -((a - ph + np.pi) % (2 * np.pi) - np.pi) * rr / s_; v = (P[:, 1] - y) / s_; k = np.nonzero((np.abs(x) < .79) & (np.abs(v) < .79))[0]
        if not len(k): continue
        g = who_presses(n); X, Y, e = x[k], v[k], .012; h = g(X, Y); N = nz(np.stack([-(g(X + e, Y) - g(X - e, Y)) / (2 * e) * 1.25, -(g(X, Y + e) - g(X, Y - e)) / (2 * e) * 1.25, 1 + 0 * h], 1)); w = (.5 + .5 * N @ nz(F([-.70, .55, .42]))) ** 2.1 * 1.12 - .02 + j_[k] * .05; m = (np.clip((h - .012) / .07, 0, 1) * min(am / .8, 1.))[:, None].astype(F); A[k] = A[k] * (1 - m) + ramp(PAL_[n], w) * m; C[k] = C[k] * (1 - m) + ramp(PAL_[n], w + .10 * np.abs(j_[k])) * m      # the light is painted in: from the left, low
    return new(O, a=A, b=C)
@hold
def skin_(rows, y0, y1, wide, ln, seed, C=CLAY, C2=CLAY2, mid_a=math.pi / 2, m=13):
    """the side of the vat that looks at us, in many pulls round and round"""
    r = rng([seed, 1]); pit = (y1 - y0) / rows; A, Y, D = [], [], []
    for j in range(rows): y = y0 + (j + .5) * pit; rr = R0 * float(rad(y / H0)); k = int(math.ceil(2 * wide * rr / ln)); A.append(mid_a - wide + (np.arange(k) + r.random()) / k * 2 * wide); Y.append(np.full(k, y) + r.normal(size=k) * pit * .06); D.append(ln * r.uniform(.62, .85, k) / rr)
    A, Y, D = map(np.concatenate, (A, Y, D)); n = len(A); th = A[:, None] + D[:, None] * np.linspace(-1, 1, m)[None]; y = Y[:, None] + pit * .14 * np.sin(th * 9 + A[:, None] * 40); v = y / H0; rr = R0 * rad(v) + r.random((n, 1)) * .05; P = np.stack([np.cos(th) * rr, y, np.sin(th) * rr], -1); N = nz(np.stack([np.cos(th), -R0 / H0 * drad(v), np.sin(th)], -1)); return ink(P.astype(F), N.astype(F), pit * .5 * 1.62 * r.uniform(.92, 1.12, n), h=.36, a=any_of(C, n, r), b=any_of(C2, n, r), seed=seed, g=.08, kind=range(0, 6))
KS = sorted(float(h) for h in list(C_.kick) + list(C_.snare) + list(C_.crash) if ALT - .03 <= h < END - .02); KS = [h for i, h in enumerate(KS) if i == 0 or h - KS[i - 1] > .04]; CUTS = [ALT, 118.09]
def hit_(t, js, tau=.16, lead=.05, rest=.34):
    """how hard somebody presses who strikes at every blow whose number is in js"""
    o = 0.
    for j in js:
        q = t - KS[j % len(KS)]
        if q > -lead: o = max(o, (1 + q / lead) if q < 0 else math.exp(-q / tau))
    return rest + (1 - rest) * o
CROWD = [('goethe', -.26, 9.9, 7.0, 1.45), ('skull2', .40, 7.0, 6.6, 1.35), ('lion_head', -.92, 5.6, 6.6, 1.25), ('david', 1.18, 11.0, 6.4, 1.3), ('theodoric', -1.36, 11.4, 6.0, 1.2), ('zenobia', .06, 3.2, 5.0, 1.3)]
WALL = [('goethe', .0, 9.3, 8.4, 1.45, 0.), ('david', -.98, 9.2, 7.2, 1.35, 118.21), ('skull2', .88, 8.2, 7.0, 1.35, 118.47), ('lion_head', -.48, 3.7, 6.6, 1.3, 118.60), ('marble_bust_01', .52, 3.0, 5.8, 1.3, 118.73), ('zenobia', -.56, 13.7, 5.4, 1.3, 118.86), ('horsehead', 1.40, 12.8, 6.6, 1.2, 118.93), ('theodoric', .44, 13.9, 5.2, 1.2, 118.93), ('skull2', -1.36, 4.2, 6.0, 1.3, 118.93)]
@hold
def rimw_(): return lip(R0, .70, MILK, H0, seed=3, C2=rgb('#cfc9bc', '#f4efe4'))
def who_is(t):
    """who is against the wall now, and how hard"""
    M = math.pi / 2
    if t < CUTS[1]: return [(n, M - a + .03 * math.sin(t * 7 + j), y + .12 * math.sin(t * 9 + j * 2), s, am * hit_(t, range(j % 3, 40, 3), rest=.30)) for j, (n, a, y, s, am) in enumerate(CROWD)]
    return [(n, M - a + .02 * math.sin(t * 8 + j), y + .10 * math.sin(t * 11 + j * 2), s, am * ((.45 + .55 * hit_(t, range(5, 20), rest=.4)) if j == 0 else spring(t - h + .04, 30., .45) * hit_(t, range(5 + j % 2, 20, 2), rest=.72))) for j, (n, a, y, s, am, h) in enumerate(WALL) if t > h - .04]
@hold
def drips(): return runs(R0, H0, VIVID, 120, 14, l=(.15, 1.05), w=(.012, .038), off_=.05, C2=VIVID)
GULP = [h for h in list(C_.kick) + [117.04, 118.09, 118.93] if ALT - .5 <= h < END]; GULP = sorted(set(round(float(x), 3) for x in GULP)); BIGH = [117.04, 118.09, 118.93]
BGS = [(.98, .70, .02), (.95, .16, .42), (.93, .06, .03)]
def swallow(K, t):
    """a lump goes down it; it stretches to meet the next one"""
    A = [(t - h, .30 if any(abs(h - b) < .03 for b in BIGH) else .13) for h in GULP if 0 < t - h < .75]; q, i = last(GULP, t); s = .06 * math.exp(-q / .09) * math.cos(q * 26); y1, x1 = 1 + s, 1 - s * .7
    def f(P): v = P[..., 1] / H0; k = 1. + 0 * v; [k.__iadd__(a * np.exp(-((v - (1.02 - 1.5 * e)) / .13) ** 2)) for e, a in A]; return np.stack([P[..., 0] * k * x1, P[..., 1] * y1, P[..., 2] * k * x1], -1)
    return warp(K, f, 2e-3)
@hold
def pool_(): r = rng(77); n = 210; a = r.random(n) * 6.283; q = 5. + 17. * r.random(n) ** 1.3; l = r.uniform(.6, 3.2, n); u = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); o = u * q[:, None] + np.array([0, .02, 0]) + np.stack([0 * a, r.random(n) * .25, 0 * a], 1); d = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1) * l[:, None]; return pull_(o - d, o + d, r.uniform(.25, .95, n), seed=77, m=9, face=(0, 1, 0), col=any_of(VIVID, n, r), col2=any_of(VIVID, n, r), h=.3, bow=.10), q
@scene(ALT, END, wet=False)
class drinks:
    def frame(t, c, p):
        q, i = last(BIGH, t); i = max(i, 0); f = math.exp(-q / .08); u = t - ALT; near = t >= CUTS[1]; W = who_is(t); sk = skin_(128, .1, H0 - .1, 1.6, .85, 2, m=17) if near else skin_(100, .05, H0 - .1, 1.75, 1.0, 1); K = [swallow(shown(sk, W), t), swallow(coil(R0 * .97, H0, 15, DARK, 1, 8, 5, h=.4), t), swallow(rimw_(), t), swallow(press(grow(drips(), np.clip((.25 + .35 * u if not near else .34 + .06 * (t - CUTS[1])) * rng(12).uniform(.6, 1.4, 120), .02, 1)), W), t)]; P, qq = pool_(); K.append(pick(P, qq < 6. + 9. * u))
        for j in range(64):
            r = rng([j, 15]); a = j * 2.399; rr = 5.6 * math.sqrt(r.random()); H = 44.; v = 27. + 5 * r.random(); y = H0 - 3. + ((j / 64. * H * 1.0 - u * v) % H)
            K.append(turn(junk(j, 1), tumble(j, t, 1.), (math.cos(a) * rr, y, math.sin(a) * rr), 1.55))
        K.append(rain(t, 300, 7.8, H0 - 1.5, H0 + 34, 46., 9, w=(.06, .42), l=(1.5, 9.)))
        for j, h in enumerate(BIGH):
            e = t - h + .02
            if 0 < e < 1.0:
                r = rng([j, 8]); n = 420; a = r.random(n) * 6.283; ud = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); V = ud * r.uniform(2, 17, n)[:, None] + np.stack([0 * a, r.uniform(5, 27, n), 0 * a], 1); K.append(streak(thrown(ud * (R0 * .9) + np.array([0, H0 + .4, 0]), V, 40., .8), e, r.uniform(.03, .09, n), (0, 12, 44), r.uniform(.06, .34, n) * (1 - e / 1.05), a=any_of(VIVID, n, r), b=any_of(VIVID, n, r), seed=j, h=.4))
        up = ss(118.80, 119.27, t) ** 2; d = 43. - 3.2 * f - 2.2 * u if not near else 25.5 + 7.5 * ss(118.09, 118.95, t) - 1.2 * f; E = np.array([3.5 * math.sin(u * .8 - .6), (13.5 if not near else 9.6) + 15 * up, d]); L = [key((-34, 26, 20), (0, 9, 0), 5200 * (1 + .6 * f), 1.0), lamp((22, 14, -20), to=(0, 9, 0), w=1.5, h=6., e=120., mir=0, hard=1), lamp((0, 20, 40), to=(0, 10, 0), w=6., h=6., e=1.0, mir=0), bar((-18, 10, 24), (0, 8, 0), .6, 10., 7.), bar((17, 10, 24), (0, 8, 0), .9, 9., 5.)]
        b = np.array(BGS[i]) * (1 + .25 * f); return dict(cam=shook(rolled(look(E, (0, (12.4 if not near else 9.4) + 4.5 * up, 0), fov=37., ap=.04, fd=d - 8), [2.5, -3., 2.][i]), shake(t, GULP, a=.12) + shake(t, BIGH, a=.45)), lamps=L, ink=[x for x in K if x is not None and len(x['P'])], bg=(*b, .13), far=(220., 14.), vig=.16)


# ---- all there has been, poured together and stirred. it does not become brighter. four white words fall in, and it climbs up them
RP = VA.RP; DYE = [at_(15, i) for i in range(4, 8)]; Y0 = 4.6; SV = RP / (R0 * .955 * float(rad(Y0 / H0))) * 1.015; MC = [119.93, 120.45, 122.55, 123.64]; EYE = (.25, -.95)
SPOT = [(-1.92, -.50, 1.20, .10), (-.90, -.16, 1.10, -.07), (.12, .12, 1.12, .05), (1.34, .40, 1.46, -.04)]; RISE = [.42, .42, .43, .52]      # x, z, how big, how it leans; how far they stand out of it
def cut(K, k):
    """every stroke in k pieces, so that each can have its own paint; the hairs of the brush run on"""
    K = finer(K, 2 * k + 1); n = len(K['P']); i = np.arange(k); ix = (2 * i[:, None] + np.arange(3)[None]); O = {q: np.repeat(K[q], k, 0) for q in ('h', 'a', 'b', 'L', 'g', 'e')}; ua = K['uv'][:, :1]; d = K['uv'][:, 1:] - ua; O['uv'] = np.stack([(ua + d * (i / k)[None]).ravel(), (ua + d * ((i + 1) / k)[None]).ravel()], 1).astype(F)
    for q in ('P', 'N'): O[q] = K[q][:, ix].reshape(n * k, 3, 3)
    O['w'] = K['w'][:, ix].reshape(n * k, 3); O['j'] = np.repeat(K['i'], k); O['i'] = O['j'] * np.int64(64) + np.tile(np.arange(k), n); return O      # i: every piece is somebody, j: but they belong to one stroke and creep together
@hold
def slab(i):
    """a white word, thick, in pieces; and which piece belongs to which stroke"""
    q = dict(wild=.5, h=.34, a=rgb('#f6f1e6'), b=rgb('#d2cbbd')); w = word(15, 4 + i); A = cut(finer(glyph(w, 300 + i, fat=1.22, **q), 9), 30); B = cut(turn(finer(glyph(w, 300 + i, fat=1.22, **q), 9), None, (.0, .0, -.07)), 30); K = cat(B, A); r = rng([i, 12]); n = len(K['P']) // 30; return K, np.repeat(r.normal(size=n) * .05, 30) + r.normal(size=n * 30) * .006
SOAK = [rgb('#f6f1e6', '#ffc2ae', '#ff5a36', '#e8140c', '#d01008', '#7a0a0c', '#1c0608', '#080607'), rgb('#f6f1e6', '#fff2b0', '#ffe000', '#ffc000', '#ff7a00', '#a03c04', '#1c0a06', '#080607'), rgb('#f6f1e6', '#ffc8da', '#ff6aa8', '#ee1a84', '#c00a78', '#5e0a5a', '#160614', '#080607'), rgb('#f6f1e6', '#ffe000', '#ff7a00', '#e8140c', '#e0107e', '#5b1a8c', '#0c5a34', '#080607')]      # the last one, the vat itself, gets every colour there is
def soaked(i, t):
    """what it stands in creeps up it"""
    K, j = slab(i); e = t - DYE[i] - [.35, .30, .02, .10][i]; P = mid(K); fr_ = -.50 + (.40 - RISE[i]) + (.16 if e < 0 else .16 + 1.62 * (e / [4.1, 3.6, 3.0, 2.9][i]) ** 1.1) + .05 * np.sin(P[:, 0] * 9 + i) + .03 * np.sin(P[:, 0] * 23 + i * 2); d = np.clip((fr_ + j - P[:, 1]) / 1.12, 0, 1); a = ramp(SOAK[i], d); b = ramp(SOAK[i], np.clip(d + .08 * (d > .01) - .03, 0, 1)) * F(.78); return new(K, a=a, b=b)
KW = sorted(set(round(float(h), 3) for h in list(C_.kick) + list(C_.snare) if END - .02 <= h < 123.96))
def weeps(j, t, G, down):
    """the dye that has climbed up them runs down again, drop by drop"""
    e = t - DYE[j] - .9
    if e <= 0 or down > .5: return None
    m = mid(G); r = rng([j, 91]); n = 22; T = r.uniform(.8, 1.7, n); v = e / T + r.random(n); k = np.floor(v).astype(int); q = v - k; o = m[(k * 7919 + r.integers(1, 1 << 20, n)) % len(m)] + np.array([0, 0, .06]); run_ = np.minimum(.25 * q + 1.9 * np.maximum(q - .35, 0) ** 2 * T, 9); y = o[:, 1] - run_; ok = (v >= 1) & (y > .02); l = .035 + .22 * np.maximum(q - .35, 0) * T; C = SOAK[j][2:6]; c = C[r.integers(len(C), size=n)]; a = np.stack([o[:, 0], y + l, o[:, 2]], 1); b = np.stack([o[:, 0], np.maximum(y - .02, .005), o[:, 2]], 1); w = r.uniform(.010, .022, n) * np.clip(q / .12, .02, 1); return pick(pull_(a, b, np.maximum(w, 1e-4), seed=j, m=9, face=(0, .2, 1), col=c, col2=c * F(.75), h=.9, wob=0.), ok) if ok.any() else None
LOST = [('lion_head', FIRE, 1.98, 3.72, 1.15, 'climb_rope_1'), ('skull2', BONE, 2.05, 4.36, 1.10, 'climb_ladder_1'), ('bull_head', BLOOD, 2.02, 5.02, 1.2, 'climb_rope_1'), ('goat', PINK, 2.02, 5.74, 1.10, 'cheer_raise_1'), ('Television_01', LEMON, 2.10, 4.70, 1.05, 'cheer_raise_1'), ('old_gas_mask', MOSS, 2.08, 5.42, 1.10, 'climb_ladder_1')]
@hold
def far_wall(): K = coil(R0 * .955, H0, 15, rgb('#8c0a1a', '#a00a58', '#4a1478', '#0a5230', '#b83200', '#120e16', '#6a0a2a'), -1, 8, 5, C2=rgb('#d0141c', '#5b1a8c', '#e04a00', '#2a0a30', '#0a7a44', '#1a0a12'), h=.45); return turn(pick(K, mid(K)[:, 2] < 3.2), None, (0, -Y0 * SV, 0), SV)
def pulled(t):
    """who else is in there, up to the chest"""
    O = []
    for j, (h, C, r, a0, s, cl) in enumerate(LOST): a = a0 - .24 * (t - 119.27) + .10 * math.sin(t * 1.6 + j); x, z = math.cos(a) * r, math.sin(a) * r; sink = .10 * math.sin(t * 2.6 + j * 1.7) + .60 * ss(122.3, 123.6, t + .2 * math.sin(j)); O.append(fig(cl, t * 1.6 + j * .7, (x, -s * (.50 + sink), z), s, C, h, yaw=math.atan2(-x, 3. - z) + .4 * math.sin(j + t * 1.3), seed=j, hs=1.8, hC=C, light=(-.4, .7, .5), spice=VIVID, much=.12)); K = O[-1]; y = mid(K)[:, 1]; m = np.clip((-.12 + 1.5 * ss(121.6, 123.7, t) + .10 * np.sin(mid(K)[:, 0] * 14) - y) / .35, 0, 1)[:, None].astype(F); O[-1] = new(K, a=K['a'] * (1 - m) + rgb('#0a0709') * m, b=K['b'] * (1 - m) + rgb('#1a1418') * m)
    return O
@hold
def skein_(n=54): r = rng(23); return r.random(n) * 6.2832, .34 + 1.95 * np.sqrt(r.random(n)), r.uniform(.5, 1.5, n), r.uniform(.022, .085, n), any_of(np.stack([MG, OR, PK, GR, VI, YE, MG, PK]), n, r), r.random(n), r.random(n)
def skeins(t):
    """magenta, orange, green, violet: they go round on top until they are pulled under"""
    a, q0, l, w, C, v, z = skein_(); u = t - 119.27; q = .16 + (q0 - .16) * np.exp(-u * .16 / (.3 + q0 * .4)); th = a + u * (.42 + .62 / (.3 + q)); s = np.linspace(-.5, .5, 9)[None]; aa = th[:, None] + s * (l / q)[:, None]; qq = q[:, None] * np.exp(-.52 * s * (l / q)[:, None]); X, Z = EYE[0] + np.cos(aa) * qq, EYE[1] + np.sin(aa) * qq; Y = .030 + .022 * z[:, None] + .012 * np.sin(s * 9 + a[:, None] * 5 + t * 3); k = np.clip((t - 121.9 - 1.3 * q / 2.3 - .3 * v) / .45, 0, 1); C = C * (1 - k[:, None]) + rgb('#0a0709') * k[:, None]; P = np.stack([X, Y, Z], -1).astype(F); ok = (np.hypot(X, Z) < RP * .985).all(1) & (k < .98); return pick(ink(P, np.broadcast_to(np.array([0, 1., 0], F), P.shape), (w * (1 - .6 * k))[:, None] * np.sin(np.pi * np.linspace(.12, .90, 9))[None] ** .7, h=.55, a=C.astype(F), b=(C * F(.8)).astype(F), seed=23, g=.05), ok)
SHUT = dict(cols=rgb('#0a0709', '#050406', '#1a1017', '#0a0709', '#0e080c', '#4a0a32', '#0a0709', '#050406', '#120b10', '#b0124e', '#0a0709', '#0c080b', '#050406', '#c4420a', '#0a0709', '#0a0709'), n=150, seed=8, spin=1.3, since=123.50, open_=123.81, od=.25, mid=.85, away=(.15, .1))      # black closes over whoever goes down there; it is torn open again on the other side (v_K2)
@scene(END, 123.96, hx=4.2)
class whirlpool:
    def make(p, c, air):
        p.coat(RED, seed=6); r = rng(17)
        for j in range(15):      # what was poured in lies there in thin arms
            a0 = j / 15 * 6.2832 + r.normal() * .1; q = np.linspace(3.2, .10, 26); th = a0 + 1.9 * np.log(3.2 / q); P = np.stack([EYE[0] + np.cos(th) * q, EYE[1] + np.sin(th) * q], 1); p.pull(P, np.interp(np.linspace(0, 1, 26), [0, .4, 1], [.17, .13, .03]) * r.uniform(.5, 1.35), None, .01, col=[YELLOW, BLACK, WHITE, RED, YELLOW, BLACK, WHITE, YELLOW, RED, BLACK, YELLOW, WHITE, BLACK, YELLOW, RED][j], seed=j, thick=.05, load=30., speed=.0)
        p.blow(*EYE, 2.6, -2.1, 119.0, 5.2, kind=1); p.blow(*EYE, 1.0, -2.6, 119.0, 5.2, kind=1)
        for j, h in enumerate(KW):
            big = any(abs(h - m) < .03 for m in MC); late = ss(120.4, 122.4, h)
            for k in range(22 if big else 9): a = r.random() * 6.2832; q = r.uniform(.3, 2.3); col = BLACK if r.random() < .35 + .65 * late else [RED, YELLOW, WHITE, YELLOW][int(r.integers(4))]; p.drop(math.cos(a) * q, math.sin(a) * q, r.uniform(.03, .12) * (1.3 if big else 1.) * (1 + 1.2 * late * (col == BLACK)), h + r.random() * .05, col, seed=k + j * 50)
            if big: p.hit(*EYE, 1.2, 1.0, h); p.blow(*EYE, 1.9, -3.4, h, .14, kind=1)
        for j in range(26):      # and all of it runs in black
            h = 121.7 + 1.75 * j / 26; a0 = j * 2.39996; q = np.linspace(2.7 - .4 * (j % 3), .04, 24); th = a0 + 1.9 * np.log(3.2 / q); P = np.stack([EYE[0] + np.cos(th) * q, EYE[1] + np.sin(th) * q], 1); p.pull(P, np.interp(np.linspace(0, 1, 24), [0, .35, 1], [.05, .17, .10]) * r.uniform(.7, 1.3), h, .42, col=BLACK, seed=300 + j, thick=.05, load=30., speed=.0)
        for j in range(60): a = r.random() * 6.2832; q = 1.1 * r.random() ** .7; p.drop(EYE[0] + math.cos(a) * q, EYE[1] + math.sin(a) * q, r.uniform(.05, .16), 122.5 + 1.2 * r.random(), BLACK, seed=700 + j)
        for j, h in enumerate(DYE): x, z, s_, _ = SPOT[j]; p.hit(x, z, .6, 1.2, h + .02); [air.fling(x + dx * s_ * .3, z, h + .02, n=[90, 80, 110, 170][j], v=2.4 + .5 * j * .4, up=3.0 + .25 * j, col=cl, r=.032, ring=.16, at=.22) for dx, cl in ((-1, YELLOW), (1, WHITE), (0, RED))]
    def frame(t, c, p):
        q, i = last(MC, t); f = math.exp(-q / .10) if i >= 0 else 0.; kq, _ = last(KW, t); fk = math.exp(-kq / .07); dq, dj = last(DYE, t); fd = math.exp(-dq / .10); K = []
        for j in range(4):
            u = t - DYE[j]; x, z, sz, a = SPOT[j]; y = 3.6 * (1 - clamp((u + .10) / .10) ** 1.6) if u < 0 else -.16 * math.exp(-u / .16) * math.cos(u * 17.)
            if u < -.10: continue
            down = ss(122.75, 123.75, t + .12 * j); a_ = a + (.10 * math.exp(-max(u, 0) / .3) * math.sin(u * 15 + j) if u > 0 else 0) + .02 * math.sin(t * 2.1 + j) + .5 * down * (-1) ** j; go = ss(.25, .9, u) * (1 - down); wd = swing(t, 2, .25 * j) * go; G = squash(soaked(j, t), (.10 * fk - .025) * go, (0, -.5, 0), sh=(.10 * wd, .05 * swing(t, 4, .2 * j) * go)); G = turn(G, rot(-.16 * x + .13 * math.sin(t * 1.5 + j) * go, -.10 - .5 * down, a_ + .055 * wd)[0], (x + .05 * swing(t, 4, .3 * j) * go, y + sz * (RISE[j] - 1.08 * down ** 1.3) - .035 * fk + .03 * math.sin(t * 2.7 + j * 1.3) * go, z + .05 * math.cos(t * 1.7 + j) * go), sz); K.append(pick(G, mid(G)[:, 1] > -.12)); K.append(weeps(j, t, G, down))
        u = (t - 119.30) / .63      # and one goes in head first
        if 0 < u < 1: K.append(fig('flip_dive_1', .55 + .85 * u, (EYE[0] + .75 - .1 * u, 3.6 - 3.9 * u ** 1.5, EYE[1] + .1), 1.75, HRP, 'horsehead', yaw=2.4, pitch=1.0 + .8 * u, seed=0, hs=1.8))
        K += pulled(t) + [skeins(t), far_wall(), turn(lid(2), rot(.35)[0], (0, -Y0 * SV, 0), SV)]
        for j, (h, x, z, n, v) in enumerate([(DYE[k] + .01, SPOT[k][0], SPOT[k][1], [150, 130, 170, 300][k], [2.6, 2.4, 3.0, 4.2][k]) for k in range(4)] + [(119.93, EYE[0] + .7, EYE[1] + .1, 260, 4.6), (122.55, EYE[0], EYE[1], 220, 4.8), (123.64, EYE[0], EYE[1], 200, 4.8)]):
            e = t - h
            if 0 < e < 1.1: r = rng([j, 4]); a = r.random(n) * 6.283; vv = .3 + v * .55 * r.random(n) ** 1.5; V = np.stack([np.cos(a) * vv, .8 + v * 1.05 * r.random(n) ** .8, np.sin(a) * vv * .8], 1); C = VIVID if h < 122. else np.stack([K0, K0, MG, K0, OR, K0]); K.append(streak(thrown(np.stack([x + np.cos(a) * .45 * r.random(n), 0 * a + .02, z + np.sin(a) * .16], 1), V, 9., .7), e, r.uniform(.04, .11, n), (0, 1, 5), r.uniform(.012, .055, n), a=any_of(C, n, r), b=any_of(C, n, r), seed=j, h=.55))
        dive = ss(123.10, 123.96, t) ** 2.0; E = path(t, [(119.0, (-1.75, .95, 2.15)), (119.40, (-1.55, .92, 2.35)), (119.75, (-1.05, .92, 2.75)), (120.2, (-.30, .95, 3.45)), (120.75, (-.70, 1.18, 4.42)), (121.9, (.30, 1.26, 4.30)), (123.0, (.95, 1.00, 3.85)), (124.2, (.16, 1.0, 3.95))]); A = path(t, [(119.0, (-1.95, .48, -.6)), (119.40, (-1.75, .48, -.6)), (119.75, (-1.10, .46, -.4)), (120.2, (-.20, .48, 0)), (120.75, (-.10, .60, 0)), (121.9, (0., .60, 0)), (123.0, (.06, .46, 0)), (124.2, (.02, .4, 0))]); X = np.array([EYE[0], 0., EYE[1]]); E = E * (1 - dive) + (X + np.array([0, .75, .35])) * dive; A = A * (1 - dive) + (X + np.array([0, -.4, 0])) * dive
        L = [key((-2.0, 1.5, 1.75), (.3, .62, 0), 118 * (1 + .8 * fd + .5 * f), .24), lamp((0., 24. * SV, 0.), to=(0, 0, 0), w=.5, h=.5, e=np.array([1., .93, .84]) * 250 * (1 + .8 * fk), mir=0, hard=1), lamp((1.7, 1.9, -1.9), to=(.2, .3, 0), w=.5, h=.9, e=np.array([1., .45, .62]) * (26 + 40 * fk), mir=0), bar((2.0, 1.7, -1.5), (0, 0, 0), .10, 1.3, 6. + 6 * fk), bar((-2.1, 1.7, -1.1), (0, 0, 0), .08, 1.3, 6.), bar((0., 2.7, -1.7), (0, 0, .4), 1.6, .07, 7.)]
        cam = shook(rolled(look(E, A, up=(0, 1, 0) if dive < .55 else (0, .4, -1), fov=36. + 26 * dive, ap=.045 - .035 * ss(123.5, 123.8, t), fd=float(np.linalg.norm(E - np.array([.1, .4, .15])))), 3.0 * math.sin((t - 119.2) * 1.1) - 100 * dive ** 1.6), shake(t, MC + DYE, a=.055, tau=.13) + shake(t, KW, a=.018, tau=.07)); K.append(SP.wash(cam, t, t0=123.50, dur=.43, src=(.05, -.25), scale=.30, far_=9., **SHUT))
        if t > 123.52: L.append(SP.glow(cam, .7 * ss(123.55, 123.85, t), .30))
        return dict(cam=cam, lamps=L, ink=[k for k in K if k is not None and len(k['P'])], bg=(.0012, .0006, .0006, 1.), pool=(0., 0., RP), far=(80., 14.), vig=.24, top=.3, pal=None)
