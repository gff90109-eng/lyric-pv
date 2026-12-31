# -*- coding: utf-8 -*-
"""133.06 - 148.78: a feast on the round table that is the mouth of the vat. the colour goes out of it and it has been a skull all the time. then the race again, without a sun, and down, until the light is one star"""
import sk_B as SB
from moves import *
from gang import *
from rig import bow_, limb, ARM, LEG
S = begin(); T17 = [at_(17, i) for i in range(9)]; T18 = [at_(18, i) for i in range(8)]; R0 = 9.; TT0 = 133.06; ROT = 136.75; KK = [float(h) for h in C_.kick if 133. < h < 149.]
WSET = rgb('#8f8d88', '#d8d2c6', '#f4efe4', '#ffffff'); IV = rgb('#d6cfbf', '#efe9da', '#fffbf0', '#e2dac8')
# ---- the table
@hold
def cloth():
    r = rng(101); n = 520; q = np.sqrt((np.arange(n) + .5) / n) * 8.75; a = np.arange(n) * 2.39996; l = r.uniform(.45, 1.1, n); s = np.linspace(-1, 1, 9)[None]; th = a[:, None] + s * (l / (q + 1.2))[:, None]; X, Z = np.cos(th) * q[:, None], np.sin(th) * q[:, None]; Y = .05 * r.random(n)[:, None] + 0 * X; zz = np.linspace(-8.3, 8.3, 13); hw = np.sqrt(8.8 ** 2 - zz ** 2); b = finer(pull_(np.stack([-hw, 0 * zz - .22, zz], 1), np.stack([hw, 0 * zz - .22, zz], 1), .86, seed=102, m=9, face=(0, 1, 0), col=RD, col2=rgb('#9a0010'), h=.08), 9); return cat(b, ink(np.stack([X, Y, Z], -1), (0, 1, 0), r.uniform(.22, .44, n), h=.28, a=any_of(rgb('#d00a0c', '#b40612', '#e01810', '#c80a0c'), n, r), b=any_of(rgb('#7a000c', '#f03018', '#b40612'), n, r), seed=103, g=.08))
@hold
def plate(R, C, C2=None, seed=0, sz=1.):
    r = rng([seed, 104]); O = []; nr = max(3, int(R / .24))
    for j in range(nr): rr = (j + .55) / nr * R; k = max(3, int(rr * 2.2)); th = (np.arange(k)[:, None] + r.random() + np.linspace(-.10, 1.12, 9)[None]) / k * 6.2832; Y = .06 + .22 * (rr / R) ** 3; O.append(ink(np.stack([np.cos(th) * rr, 0 * th + Y, np.sin(th) * rr * sz], -1), nz(np.stack([-np.cos(th) * .35 * rr / R, 1 + 0 * th, -np.sin(th) * .35 * rr / R], -1)), R / nr * .66, h=.3, a=any_of(C, k, r), b=any_of(C if C2 is None else C2, k, r), seed=seed * 9 + j, g=.05))
    return cat(*O)
CH = [('食', 0)]; PL = [(3, (-3.35, -1.45), 2.62, rgb('#ffd800', '#ffb000', '#ffe94a'), K0, 3.7, .08), (4, (0., -5.75), 2.35, rgb('#f0287e', '#ff5aa0', '#e0107e'), WH, 3.3, -.03), (5, (3.35, -1.45), 2.62, rgb('#0c9c55', '#14b86a', '#0a7a44'), WH, 3.7, -.08)]
@hold
def dish_word(j): i, (x, z), R, C, col, s, a = PL[j]; Rf, o = frame((x, .42, z), (0, 1, 0), (0, 0, -1)); return turn(finer(glyph(word(17, i), 360 + i, a=col, b=col * F(.75) + F(.05), h=.30, wild=.5, fat=1.2), 13), Rf @ rot(0, 0, a)[0], o, s)
FOOD = [('strawberry_chocolate_cake', PINK, 2.9, (-6.1, -5.0), .4), ('boar', FIRE, 3.6, (6.0, -4.9), 2.2), ('food_apple_01', rgb('#3a0008', '#b00818', '#ff2a20', '#ff8a5a', '#fff0d0'), 1.8, (-7.4, 1.0), 0.), ('croissant', GOLD, 2.4, (7.3, 1.2), .7), ('food_pomegranate_01', rgb('#3a0014', '#a00830', '#ff2a5a', '#ff9ab0'), 1.9, (-2.9, -7.0), 0.), ('diodon', rgb('#0a2018', '#1f7a5a', '#7fe0b0', '#eafff0'), 3.6, (-5.9, 4.0), .9), ('goblet', GOLD, 2.0, (3.0, -7.2), 0.), ('bottle1', WINE, 4.2, (5.9, 4.3), -.7), ('food_apple_01', rgb('#0a3a10', '#2a9a2a', '#9ae04a', '#f0ffc0'), 1.5, (7.9, -1.7), 0.), ('croissant', GOLD, 2.1, (-7.8, -2.0), 1.4)]
@hold
def food(i): n, C, s, (x, z), a = FOOD[i]; K = statue(part(n) if n in PIECE else n, C, light=(-.4, .85, .3), seed=i, streak=.28, s=s, k=1.25, lvl=1); R = rot(a)[0] @ (rot(0, 0, 1.45)[0] if n.startswith('bottle') else rot(0, .55)[0]); return turn(K, R, (x, .30 * s, z))
@hold
def dumpling(j):
    """golden now; teeth later"""
    r = rng([j, 105]); up = j < 7; m = 7 if up else 6; i = j if up else j - 7; x = (i - (m - 1) / 2) * (.98 if up else .94); z = (4.55 if up else 5.85) - .11 * x * x * (1 if up else .9); K = ball((0, 0, 0), .52, rgb('#ffb020', '#ffd23a', '#ff8a10', '#fff0a0'), 54, j, g=.07); K['P'] = K['P'] * F([.96, .75, 1.22]); return turn(K, rot(r.normal() * .1)[0], (x, .52, z))
@hold
def platter(): K = plate(1., rgb('#0a0508', '#1a0a10', '#2a0810'), rgb('#5a0a14', '#1a0a10'), 9); return turn(new(K, P=K['P'] * F([4.35, 2., 2.05]), w=K['w'] * F(2.7)), None, (0, .05, 5.0))
@hold
def nose(): a = np.array([(-.10, 2.75), (-.22, 1.7), (.10, 2.75), (.22, 1.7)]); O = [pull_((-.16, .34, .55), (-.62, .34, 1.95), .40, seed=1, m=9, face=(0, 1, 0), bow=.10, col=MG, col2=rgb('#ff8ab8'), h=.4), pull_((.16, .34, .55), (.62, .34, 1.95), .40, seed=2, m=9, face=(0, 1, 0), bow=-.10, col=MG, col2=rgb('#ff8ab8'), h=.4), pull_((0, .36, .35), (0, .36, 1.75), .34, seed=3, m=9, face=(0, 1, 0), col=MG, col2=rgb('#ff8ab8'), h=.4)]; return cat(*O)
@hold
def shade_():
    """what makes a face out of a circle: the dark beside the jaw"""
    O = []; r = rng(106)
    for sg in (-1, 1):
        for j in range(15): q = j / 14.; a0 = .28 + .93 * q; o = np.array([math.cos(a0) * 8.9 * sg, .50 + .02 * j, math.sin(a0) * 8.9]); x1 = (5.15 - 1.15 * q ** 1.5) * sg; O.append(pull_(o, (x1 + r.normal() * .12, .50 + .02 * j, o[2] - .35 + .5 * q), .42, seed=int(j * 2 + (sg > 0)), m=9, face=(0, 1, 0), bow=.06 * sg, col=K0, col2=rgb('#1a181e'), h=.3))
        for j in range(5): O.append(pull_((6.9 * sg, .52, -3.9 + .62 * j), ((5.95 + .22 * abs(j - 2)) * sg, .52, -3.3 + .55 * j), .30, seed=70 + j, m=9, face=(0, 1, 0), col=rgb('#8a867c'), col2=K0, h=.3)) if False else None
    return cat(*O)
def drained(K, u, to=None):
    """u: how far the colour has gone out of every stroke; to: into which paint"""
    if np.max(u) <= 0: return K
    u = many(u, len(K['P']))[:, None]; g = lambda c: (F(.42) + F(.62) * np.sqrt(np.clip(c @ F([.3, .55, .15]), 0, 1)))[:, None] * IV[1] if to is None else np.broadcast_to(np.asarray(to, F), c.shape); return new(K, a=K['a'] * (1 - u) + g(K['a']) * u, b=K['b'] * (1 - u) + g(K['b']) * u)
TURNS = [h for h in KK if 133.3 < h < ROT + .02]
def susan(t):
    """how far the turntable still is from home: a notch on every kick, and on the last one it clicks into a face"""
    return -math.radians(30.) * sum(1 - (snap(t - h + .05, .13, 2.) if j < len(TURNS) - 1 else spring(t - h + .03, 26., .42)) for j, h in enumerate(TURNS))
@hold
def cracks():
    O = []
    for j, (a, l) in enumerate(((-2.0, 3.6), (-1.05, 3.1), (-1.62, 2.3))):
        r = rng([j, 107]); p = np.array([math.cos(a) * 8.6, .62, math.sin(a) * 8.6]); d = -p * F([1, 0, 1]); d = d / np.linalg.norm(d)
        for k in range(5): q = p + (d + np.array([-d[2], 0, d[0]]) * r.normal() * .75) * l / 5 * r.uniform(.8, 1.2); O.append(pull_(p, q, .20 - .030 * k, seed=j * 9 + k, m=5, face=(0, 1, 0), col=K0, h=.2)); p = q
    return cat(*O)
def ebb(K, t, seed=0): c = mid(K); d = np.hypot(c[:, 0], c[:, 2]); r = rng([seed, len(c)]); return np.clip((t - T17[7] - .62 * (1 - d / 9.) - r.random(len(c)) * .07) / .16, 0, 1)
def eater(i, t, u):
    a = [2.36, .78, 3.94, -.80, 1.90, 1.22, 4.40, 5.03][i]; dr = np.array([math.cos(a), 0, math.sin(a)]); mine = KK[i % 4::4]; q, k = last(mine, t); p = min([h - t for h in mine if h > t] or [9.]); go = (math.exp(-q / .24) if k >= 0 else 0.) - .28 * ss(.22, .03, p); go = go * (1 - ss(136.7, 137.1, t)); slump = ss(136.75, 137.3, t); r = 10.6 - 2.4 * go + 13. * snap(t - ROT, .55, 3.); H = dr * r + np.array([0, 2.7 - 1.3 * go + 2.5 * slump, 0]); S_ = dr * (21. + 12. * snap(t - ROT, .55, 3.)) + np.array([0, 4.5, 0]) + np.array([-dr[2], 0, dr[0]]) * 3.; C = [BLOOD, INKY, PINK, MOSS, GOLD, PINK, FIRE, LEMON][i]; A, (at, R) = arm(S_, H, pole=(0, 1, 0), fdir=-dr + np.array([0, -.35, 0]), palm=(0, -1, 0), hand='pinch' if slump < .5 else 'limp', size=23., C=C, seed=i, light=(-.4, .8, .3), flip=i % 2 == 0, lvl=1); A = new(A, a=A['a'] * F(.62), b=A['b'] * F(.62)); u_ = ss(136.2, 136.75, t); K = [drained(A, np.full(len(A['P']), u_))]; tip = H - dr * 4.6 + np.array([0, -1.0 - .6 * go, 0]) * (1 - slump) + np.array([0, -.2, 0]); s = np.array([-dr[2], 0, dr[0]])
    for j in (-1, 1): K.append(drained(pull_(np.asarray(at) + dr * 1.6 + s * .30 * j, tip + s * .20 * j * (1 + 2 * (1 - go)), .15, seed=i * 2 + j + 1, m=5, face=(0, 1, 0), col=[RD, WH, YE, RD, WH, YE, WH, RD][i], h=.9), np.array([u_])))
    return K
@hold
def side(j): i, x, z = [(0, -14.4, -6.0), (1, -14.4, 0.), (2, -14.4, 6.0), (6, 14.4, -6.0), (7, 14.4, 0.), (8, 14.4, 6.0)][j]; R, o = frame((x, 0, z), (0, 1, 0), (0, 0, -1)); return i, turn(finer(glyph(word(17, i), 370 + i, a=rgb('#fffaf0'), b=rgb('#cfc8b8'), h=.24, wild=.6, fat=1.12), 9), R @ rot(0, 0, .05 * (-1) ** j)[0], o, 5.4)
@scene(TT0, T18[0], wet=False)
class feast:
    def frame(t, c, p):
        u = t - TT0; H = [TT0] + T17 + [ROT]; q, i = last(sorted(H), t); f = math.exp(-q / .09); kq, _ = last(KK, t); kf = math.exp(-kq / .10); after = t - ROT; dead = ss(136.6, 136.95, t); th = susan(t); TB = rot(th)[0]; K = [lip(R0, .72, MILK, -.1, seed=3, C2=rgb('#cfc9bc', '#f4efe4'))]; cl = cloth(); K.append(drained(cl, ebb(cl, t))); shut = .55 * max([math.exp(-((t - h) / .13) ** 2) for h in (137.28, 137.81, 138.33, 138.86)] + [0]) if after > .2 else 0.; ch = -.55 * ss(136.75, 136.95, t) + shut
        for j, (n, (x, z), R, C, col, s, a) in enumerate(PL):
            pl = turn(plate(R, C, None, j), None, (x, 0, z)); w = ebb(pl, t, j); e = t - T17[n]; pop = 1 + .10 * math.exp(-max(e, 0) / .08) * (e > 0); eye_ = j != 1; pl = drained(pl, w * (dead if eye_ else 1.) if eye_ else w, rgb('#050406') if eye_ else None); K.append(turn(turn(pl, None, (0, 0, 0), 1 + .10 * dead * eye_, at=(x, 0, z)), TB)); x_, _, z_ = TB @ np.array([x, 0, z])
            if e > -.05: G = dish_word(j); G = writes(G, t, T17[n], .14, .03); g = ss(136.62, 137.0, t); G = turn(G, None, (0, .5 * (1 - snap(e + .05, .12, 2.)), 0), pop, at=(x, 0, z)); G = turn(G, None, (x_ - x, 0, z_ - z)); K.append(VAw(G, g, (x_, z_))) if g < 1 else None
        for j in range(len(FOOD)):
            G = food(j); w = ebb(G, t, j); g = ss(136.75, 137.15, t); hop = .30 * kf * abs(math.sin(j * 2.3)) * (1 - dead); G = turn(drained(G, w), TB, (0, hop, 0))
            if g < 1: c0 = mid(G); m = len(c0); r = rng(j); K.append(each(G, t=np.stack([0 * c0[:, 0], -(c0[:, 1] + .3) * g ** 2, 0 * c0[:, 0]], 1), s=1 - .6 * g))
        K.append(turn(drained(platter(), np.full(len(platter()['P']), dead), rgb('#050406')), TB))
        for j in range(13): D = dumpling(j); lo = j >= 7; K.append(turn(turn(drained(D, np.full(len(D['P']), ss(136.2 + .02 * j, 136.7, t)), None), None, (0, .14 * kf * (1 - dead), (-ch * 1.0 if lo else ch * .15) if after > 0 else 0)), TB))
        N_ = nose(); K.append(turn(drained(N_, np.full(len(N_['P']), dead), rgb('#050406')), TB))
        if after > -.10: sh = shade_(); r = rng(7); K.append(grow(sh, np.clip((after + .10 - r.random(len(sh['P'])) * .10) / .16, .001, 1))); cr = cracks(); K.append(grow(cr, np.clip((after - .02 - np.tile(np.arange(5), 3) * .05) / .06, .001, 1))) if after > 0 else None
        for j in range(8): K += eater(j, t, u)
        for j in range(6):
            n, G = side(j)
            if t > T17[n] - .03: e = t - T17[n]; K.append(turn(writes(G, t, T17[n], .13, .04), None, (0, 1.6 * math.exp(-max(e, 0) / .05), 0)))
        z_ = ss(138.35, 139.26, t) ** 2.4; sp = snap(u + .03, .34, 3.); E = np.array([-3.35 * z_, (29. + 46 * (1 - sp) - 1.1 * f - 1.2 * ss(136.8, 138.3, t)) * (1 - z_) + 1.0 * z_, .6 * (1 - z_) - 1.45 * z_]); A = np.array([-3.35 * z_, 0, -1.5 * z_]); dim = 1 - .35 * dead
        return dict(cam=shook(rolled(look(E, A, up=(0, 0, -1), fov=44., ap=.02, fd=float(E[1]) - .5), -70 * (1 - sp) + 7 * math.sin((t - 133.) * 1.1) * (1 - ss(136.1, 136.7, t))), shake(t, H, a=.12) + shake(t, [ROT], a=.45) + shake(t, KK, a=.05)), lamps=[key((-13., 22., -11.), (0, 0, 0), 2000 * (1 + .5 * f) * dim, 1.0), lamp((9., 26., 8.), to=(0, 0, 0), w=3., h=3., e=5. * dim, mir=0), bar((8., 20., -8.), (0, 0, 0), 1., 7., 4.), bar((-10., 18., 6.), (0, 0, 0), .5, 7., 4.)], ink=[k for k in K if k is not None and len(k['P'])], bg=(.006, .005, .007, 1.), far=(120., 14.), vig=.22, fade=1 - ss(139.10, 139.24, t))
def VAw(K, g, at):
    if g <= 0: return K
    c = mid(K); x, z = c[:, 0] - at[0], c[:, 2] - at[1]; d = np.hypot(x, z) + .05; a = g ** 2 * 5. / (.4 + d * .6); s = 1 - g ** 1.6; co, si = np.cos(a), np.sin(a); n = c * 1.; n[:, 0], n[:, 2] = at[0] + (x * co - z * si) * s, at[1] + (x * si + z * co) * s; v = np.zeros_like(c); v[:, 1] = -a; return each(K, v=v, t=n - c, s=1 - .8 * g)
# ---- the race once more. the sun has turned round: it is the mouth of the vat
COAL = rgb('#020203', '#070709', '#121116', '#2c2a31', '#8f8d8a', '#f0ece2'); V1 = 4.6; GONE = {1: 141.49, 6: 141.75, 3: 142.02, 5: 142.27, 2: 142.54, 7: 142.81}; HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4'); G22 = [(-1, 1), (1, 1), (-1, -1), (1, -1)]
ROOM = [(0., .012, .97), (.012, .030, .93), (0., 0., .98), (.022, -.052, .90)]      # so that none of the four touches another
@hold
def big(i, dark, sz=1.): return finer(glyph(word(18, i), 380 + i, a=rgb('#030304') if dark else rgb('#fffdf6'), b=rgb('#17151a') if dark else rgb('#cfc9bc'), h=.20, wild=.45, fat=1.16), 9)
def corona(t, at, eye, R, f, n=520):
    """what burns behind something black: white pulls all round, longer at every blow"""
    r = rng(108); a = np.arange(n) / n * 6.2832 + r.normal(size=n) * .02 + t * .06; k = r.random(n); l = R * (.07 + .42 * k ** 3.2) * (1 + (.35 + 1.3 * r.random(n)) * f) * (1 + .30 * np.sin(t * r.uniform(5, 14, n) + r.random(n) * 6)) * (1 + 1.15 * np.exp(-((np.mod(a - t * 1.5 + 3.1416, 6.2832) - 3.1416) / .34) ** 2) + .8 * np.exp(-((np.mod(a + t * 1.1, 6.2832) - 3.1416) / .28) ** 2)) * (.85 + .5 * voice(t)); z = nz(np.asarray(eye, F) - np.asarray(at, F)); x = nz(np.cross(np.array([0, 1., 0]), z)); y = np.cross(z, x); r0 = R * (1.0 + .05 * r.random(n) * (k > .5)); s = np.linspace(0, 1, 5)[None]; rr = r0[:, None] + l[:, None] * s; aa = a[:, None] + .10 * s ** 2 * l[:, None] / R; P = np.asarray(at, F) + (np.cos(aa)[..., None] * x + np.sin(aa)[..., None] * y) * rr[..., None] + z * (r.random(n) * .03 * R)[:, None, None]; far_ = k > .80; c = np.where(far_[:, None], rgb('#cfcac0'), rgb('#ffffff')); return ink(P.astype(F), z, (R * .014 * r.uniform(.7, 1.8, n))[:, None] * np.linspace(1.25, .55, 5)[None], h=.3, a=c, b=c * F(.8), seed=5, g=.3, e=np.where(far_, .55, 2.4) * (1 + .8 * f))
RACE = {1: (-5.4, 10.6), 2: (-3.3, 14.5), 3: (-6.9, 13.6), 4: (.9, 11.4), 5: (3.3, 14.8), 6: (4.9, 10.8), 7: (7.4, 13.8)}      # where in the water, how far ahead of us
def V_(t): return V1 * (t - T18[0])
def Z_(t): return -V_(t) + 6.0 - 1.2 * ss(0, 4, t - T18[0])
def ahead(i, t): return Z_(t) - RACE[i][1] - .45 * math.sin(.9 * t + i * 1.7) - .30 * (t - T18[0]) - (.9 if i == 4 else 0) * ss(141.3, 143., t)
def furrow(t):
    """what they leave in the water"""
    W = [(RACE[i][0], ahead(i, t)) for i in RACE if t < GONE.get(i, 1e9)]
    def f(x, z):
        y = 0 * x; fo = 0 * x
        for a, b in W: dx = x - a; dz = z - b; r2 = dx * dx + dz * dz; bow = np.exp(-r2 / .5); arm = np.exp(-((np.abs(dx) - .10 - .36 * np.maximum(dz, 0)) / .24) ** 2) * (dz > 0) * np.exp(-dz / 3.8); y = y + .22 * bow + .24 * arm; fo = np.maximum(fo, .6 * np.exp(-r2 / .6) + .55 * arm)
        return y, fo
    return f
def alive_(j, G, t, q):
    """what the word does while it stands there: swims, turns to the middle, hangs, grows heavy"""
    g = ss(.18, .7, q); b = pump(t, 3.6) * g
    if g <= 0: return G
    if j == 0: return flag(G, t, -.5, 0., 1., .050 * g, 8.5)
    if j == 1: return squash(G, .10 * b, (0, -.5, 0), sh=(-.13 * swing(t, 4, .1) * g, 0.))
    if j == 2: c = mid(G); a = .15 * swing(t, 4) * g; low = np.clip((.30 - c[:, 1]) / .7, 0, 1); G = each(G, t=np.stack([.16 * low ** 1.5 * swing(t, 4, -.12) * g, 0 * low, 0 * low], 1)); return turn(G, rot(0, 0, a)[0], at=(0, .46, 0))      # hanged by its own bar
    return turn(squash(G, .16 * b, (0, -.5, 0), sh=(.05 * swing(t, 4, .3) * g, 0.)), rot(0, 0, -.07 * swing(t, 4, .25) * g)[0], (0, -.045 * b, 0), at=(0, -.4, 0))
def tears(j, G, t, q, n=30):
    """the white runs out of the letters and falls into the sea"""
    if q < .35: return []
    m = mid(G); r = rng([j, 33]); T = r.uniform(.75, 1.5, n); v = (q - .35) / T + r.random(n); k = np.floor(v).astype(int); e = (v - k) * T; o = m[(k * 7919 + r.integers(1, 1 << 20, n)) % len(m)] + np.array([0, 0, .5]); go = .9 * np.minimum(e, .30) + 13. * np.maximum(e - .22, 0) ** 2; y = o[:, 1] - go; ok = (v >= 1) & (y > .1); l = .10 + 9. * np.maximum(e - .22, 0) * .13; w = r.uniform(.05, .13, n) * np.clip(np.minimum(e / .15, (1 - (v - k)) / .1), .02, 1); a = np.stack([o[:, 0], y + l, o[:, 2]], 1); b = np.stack([o[:, 0], y, o[:, 2]], 1); O = []
    if ok.any(): O.append(pick(pull_(a, b, w, seed=j, m=5, face=(0, 0, 1), col=rgb('#fffdf6'), col2=rgb('#cfc9bc'), h=.9, wob=0.), ok))
    return O
@scene(T18[0], T18[4], wet=False)
class sunless:
    def frame(t, c, p):
        V = V_; q = t - T18[0]; H = T18[:4]; hq, hi = last(H, t); f = math.exp(-hq / .13); kq, _ = last(KK, t); kf = math.exp(-kq / .12); dive = ss(143.0, 143.56, t); Z0 = Z_(t); E = np.array([0., 0, Z0 - 34. * dive ** 3]); E[1] = 1.9 + .75 * float(SB.swell(WAVES, E[:1], E[2:], t)[0]) + .16 * math.sin(t * 2.3) + 5.5 * dive ** 2; D = 60.; R_ = (22.5 + .7 * q) * (1 + .018 * kf); sun = np.array([0, 1.9 + (22.5 + .7 * q) * .985, Z0 - D]); K = SB.SEA(t, E, (0, -1), COAL[:5], sun=(0, -1), glit=np.stack([rgb('#ffffff'), rgb('#cfcac0'), rgb('#8f8d8a')]), wake=furrow(t), lum=.16, foam=rgb('#ffffff', '#cfcac0')); ds = SB.disc(sun, E, R_ * 1.05, t * 1.6, e=0.); ds['a'][:] = rgb('#020203'); ds['b'][:] = rgb('#0e0d11'); K.append(ds); K.append(corona(t, sun - np.array([0, 0, 1.]), E, R_ * 1.0, f + .62 * kf))
        for i in RACE:
            rn = SB.runner(i); lost = max(t - GONE.get(i, 1e9), 0); tf = t - lost; me = i == 4; x = RACE[i][0]; z = ahead(i, tf) + .25 * lost; y = float(SB.swell(WAVES, np.array([x]), np.array([z]), t)[0]) + .16 - .42 * lost ** 1.6; at = (x, y + .08 * math.sin(t * 7 + i) * (lost == 0), z)
            if lost > 1.3: continue
            K.append(fig(rn['clip'], rn['ph'] + tf * rn['f'] * 1.75, at, 3.1 if me else 2.9, HRP if me else BONE, 'horsehead' if me else 'skull2', yaw=math.pi, pitch=-.10 - .9 * min(lost, 1.), roll=lost * 1.2 * (-1) ** i, seed=i, hs=1.75, hC=HRP if me else BONE, light=(-.4, .7, .6)))
            if lost == 0: K.append(spray_(lambda tb, i=i, x=x: np.stack([np.full(len(tb), x) + .25 * np.sin(tb * 31), np.full(len(tb), .35), np.array([ahead(i, b) for b in tb]) - .3], 1), t, E, rate=90, life=.6, v=(.8, 3.), up=(1.2, 4.6), w=(.014, .055), col=np.stack([WH, rgb('#cfcac0')]), seed=i, back=(0, 0, -V1 * .45)))
            elif lost < .75: K.append(pow_((x, y + .42 * lost ** 1.6 + .1, z), lost, np.stack([WH, rgb('#cfcac0'), WH]), 70, seed=i, v=(1.5, 5.), s=.8, eye=E, w=(.02, .075), life=.75, up=1.5))      # and the water closes over him
            if me: K.append(ribbon_(t, lambda b: np.array([x + .1, .75, ahead(4, b) + .1]), E, 6.0, .20, lag=.62, k=1.5))
        zc = Z0 - 24.; k = 24. / D; yc = 1.9 + R_ * .985 * k; s_ = (22.5 + .7 * q) * k * .765
        for i in range(4):
            qq = t - T18[i] + .05
            if qq < 0: continue
            sx, sy = G22[i]; o = R_ * k * .405 * (1 - .035 * kf); w = math.exp(-qq / .045); G = turn(alive_(i, big(i, False), t, qq), rot(0, 0, .5 * w * sx)[0], (sx * o + ROOM[i][0] * R_ * k, yc + sy * o + ROOM[i][1] * R_ * k, zc + 9. * w), s_ * ROOM[i][2] * (1 + .5 * w)); K.append(G); K += tears(i, G, t, qq)
        L = [lamp((0, 13., Z0 - 27), to=(0, 0, Z0 - 3), w=2.4, h=2.4, e=np.array([.95, .97, 1.]) * 1050 * (1 + .6 * f + .4 * kf), mir=0, hard=1, cone=80), key((-7., 9., Z0 + 3), (0, .6, Z0 - 12), 330., 1.6), key((3., 10., Z0 - 3), (0, yc, zc), 760. * (1 + .5 * f), .8)]; return dict(cam=shook(rolled(look(E, (0, E[1] + (.275 + .07 * dive) * 24., Z0 - 24. - 30 * dive), fov=60. - 1.2 * q - 2 * f, ap=.008, fd=14.), 2.6 * math.sin(t * 1.55) * (1 - dive)), shake(t, H, a=.06) + shake(t, KK, a=.025)), lamps=L, ink=[k for k in K if k is not None and len(k['P'])], bg=(.004, .004, .005, .8), far=(300., 14.), floor=(-.75, 1., 1., 0., BLACK), ex=1., vig=.24, fade=ss(139.18, 139.32, t))
def ribbon_(t, src, eye, L=1.8, w=.1, C=RD, n=2, lag=.42, seed=0, k=1.):
    """what is still red"""
    s = np.linspace(0, 1, 9); O = []
    for j in range(n): B = np.array([src(t - lag * u) for u in s]); B[:, 1] += k * (.10 * j * s + .16 * np.sin(s * 7 - t * 9 + j * 2) * s + .35 * s); B[:, 0] += k * .20 * np.sin(s * 5 - t * 7 + j) * s; O.append(B)
    P = np.stack(O).astype(F); return ink(P, facing(P, eye), np.full(n, w)[:, None] * np.linspace(1.1, .55, 9)[None], h=.22, a=C, b=rgb('#ff4a1a'), seed=4 + seed, e=.10)
# ---- down
JMP = [147.27, 147.81, 148.31]; MR = 9.
STEP = [T18[4]] + [h for h in KK if T18[4] + .1 < h < JMP[0] - .1] + [JMP[0]]
def stair(t):
    """every kick pulls us one length further down; at the last one it is as deep as if we had sunk evenly"""
    if t <= STEP[0] or t >= STEP[-1]: return t - T18[4]
    k = int(np.searchsorted(STEP, t, side='right')) - 1; a, b = STEP[k], STEP[k + 1]; x = (t - a) / (b - a); return a - T18[4] + (b - a) * (.40 * x + .60 * (1 - math.exp(-(t - a) / .075)) / (1 - math.exp(-(b - a) / .075)))
def depth(t): return 18.5 * math.exp(.19 * stair(t)) * (1 + 1.0 * snap(t - JMP[0] + .03, .20, 3.)) * (1 + 1.2 * snap(t - JMP[1] + .03, .20, 3.)) * (1 + 1.6 * snap(t - JMP[2] + .03, .20, 3.))
@hold
def well(): return cat(coil(MR, 116., 104, rgb('#0a090c', '#141217', '#1c1a20', '#08070a'), -1, 7, 8, C2=rgb('#2c2a31', '#0c0b0e', '#3a383f'), h=.45, prof=lambda v: 1 + 0 * v, dprof=lambda v: 0 * v, y0=-116.), lip(MR, .5, rgb('#1a181c', '#0c0b0e'), 0., seed=3))
@hold
def day(e):
    z = np.linspace(-.96, .96, 15); l = np.sqrt(1 - z * z) * 1.03; K = pull_(np.stack([-l, 0 * z, z], 1) * MR * 1.03, np.stack([l, 0 * z, z], 1) * MR * 1.03, MR / 15 * 1.5, seed=6, m=5, face=(0, -1, 0), col=rgb('#ffffff'), col2=rgb('#f2efe6'), h=.10, wob=.004); K['e'][:] = e; return K
UPR = frame((0, 0, 0), (0, -1, 0), (0, 0, -1))[0]
BODY = [('lie_back_1', 'lion_head', .42, -1.0, .10), ('fall_back_1', 'skull2', .50, 1.02, -.35), ('swim_back_1', 'bull_head', .34, .95, .55), ('lie_back_1', 'horned', .60, .15, 1.05), ('fall_back_1', 'david', .46, -.55, -1.0), ('swim_back_2', 'old_gas_mask', .30, .55, -1.02), ('lie_back_1', 'goat', .38, -.75, .95)]
PALE_ = rgb('#0c0b0e', '#3a383f', '#a9a59c', '#f0ece2', '#ffffff')
FELL = dict(zip([5, 2, 4, 0, 3, 6, 1], STEP[1:8]))      # on every kick one of them lets go and falls past us; at last there is only one left
def surface(t, lit_):
    """the skin of the water from below: pale waves running over the only light there is"""
    r = rng(41); n = 46; z0 = r.uniform(-1, 1, n) * MR; sp = r.uniform(.5, 1.3, n); z = (z0 + t * sp + MR) % (2 * MR) - MR; ed = 1 - (np.abs(z) / MR) ** 6; L = np.sqrt(np.maximum(MR * MR - z * z, .02)); c = r.uniform(-.6, .6, n) * L; l = np.minimum(r.uniform(1.2, 4.5, n), L * .7); s_ = np.linspace(-1, 1, 9)[None]; X = c[:, None] + l[:, None] * s_; Zz = z[:, None] + .28 * np.sin(X * 1.5 + t * 3.1 + z0[:, None]) + .12 * np.sin(X * 3.7 - t * 4.3); X = X * np.minimum(1, L[:, None] / (np.abs(X) + .3)); Pm = np.stack([X, 0 * X + .45, Zz], -1).astype(F); K = ink(Pm, np.broadcast_to(np.array([0, -1., 0], F), Pm.shape), (r.uniform(.06, .17, n) * ed)[:, None] * np.sin(np.pi * np.linspace(.06, .94, 9))[None], h=.2, a=rgb('#ffffff'), seed=41, g=.4); K['e'][:] = .62 * lit_; return K
def through(K, t, k=1.):
    """seen through moving water; and every pull at us sends a ring across it"""
    q, _ = last(STEP + JMP[1:], t); R = 1.5 + 15. * q; a = .55 * math.exp(-q / .30)
    def g(Q): x, z = Q[..., 0], Q[..., 2]; rr = np.sqrt(x * x + z * z) + .1; b = a * np.exp(-((rr - R) / 1.5) ** 2) / rr; return np.stack([x + k * (.15 * np.sin(z * 1.35 + t * 4.1) + .07 * np.sin(z * 3.1 - t * 5.3)) + b * x, Q[..., 1], z + k * (.13 * np.sin(x * 1.2 - t * 3.6) + .06 * np.sin(x * 3.3 + t * 6.1)) + b * z], -1)
    return warp(K, g, 2e-3)
GIVE = [1., 1., .95, .85, .62, .34, .10]; LETGO = 147.03      # how much strength he has left for every stroke; and then he has none
@hold
def upright(): J = act('stand_calm_1', .5, size=1.)[0][0]; return J - J[NECK]
def lerp_(x, K):
    """[(x, vector)]: soft from one to the next"""
    v = np.asarray(K[0][1], float)
    for (a, p), (b, q) in zip(K[:-1], K[1:]):
        if x > a: u = min((x - a) / (b - a), 1.); u = u * u * (3 - 2 * u); v = np.asarray(p, float) + (np.asarray(q, float) - np.asarray(p, float)) * u
    return v
TIED = np.array([.55, 1.25, 1.95]); HRS = rgb('#12000a', '#5b0030', '#c00060', '#ea3a84', '#ffb4d0')      # it is held somewhere below us
def struggle(t):
    """he swims for the light, one stroke to a bar's quarter, and on every kick what he has round his neck hauls him back again. -> joints, look, neck, how hard he has just been pulled, hR. seen from where we are: we look up, x runs to the left of the picture, z down"""
    k = min(max(int(np.searchsorted(STEP, t, side='right')) - 1, 0), 6); a, b = STEP[k], STEP[k + 1]; q = t - a; x = clamp(q / (b - a)); w = GIVE[k]; w0 = GIVE[max(k - 1, 0)]; w = w0 + (w - w0) * ss(0, .25, x); sg = -[0, 1., 1.25, .9, 1.35, 1., .8][k]; hit = math.exp(-q / .11) * (k > 0)
    u = t - STEP[0]; am = 4.7 + .22 * u; lam = .475 - .02 * u; th = .20 + .10 * math.sin(u * 1.3) - .05 * u; pull = (1.05 * (1 - math.exp(-q / .035)) - .90 * ss(.30, .95, x) * (.35 + .65 * w)) * (k > 0) + .05 * k + .10 * max(k - 3, 0)
    n = np.array([lam * math.cos(th), 1., lam * math.sin(th)]) * am; n = n + nz(TIED - n) * pull; f = max(t - LETGO, 0.); fx = min(f / .30, 1.4) ** 2.1; n = n + (np.array([1.0, -2.8, 3.1]) - n) * fx
    Y = nz(np.array([-math.cos(th), .30, -math.sin(th)])); Z = nz(-np.array([.35 * math.cos(th), 1., .35 * math.sin(th)])); Z = nz(Z - Y * (Z @ Y)); R0 = np.stack([np.cross(Y, Z), Y, Z], 1)
    an = math.radians(sg * 52. * ((1 - math.exp(-q / .030)) * math.exp(-max(q - .05, 0) / .15)) * (k > 0) * (.5 + .5 * w) + 7. * math.sin(u * 2.9) + 24. * (1 - w) * math.sin(u * 1.7 + 1.) - 75. * min(fx, 1.)); tw = math.radians(20. * math.sin(u * 2.1 + .6) + 34. * (-1) ** k * hit)
    Rz = np.array([[math.cos(an), -math.sin(an), 0], [math.sin(an), math.cos(an), 0], [0, 0, 1.]]); Ry = np.array([[math.cos(tw), 0, math.sin(tw)], [0, 1., 0], [-math.sin(tw), 0, math.cos(tw)]]); R = R0 @ Rz @ Ry; J = np.array(upright(), float); J = bow_(J, np.array([1., 0, 0]) * (-.55 * hit + .22 * math.sin(6.28 * x) * w)); J = J - J[NECK]; lp = max(1 - w, min(fx * 2, 1.))
    for l in (1, 0):
        s = 1. if l else -1.; d = 0. if l else .06; H = lerp_(x - d * (k > 0), [(0., (s * .19, -.28, .06)), (.14, (s * .40, .22, -.10)), (.42, (s * .07, .47, .06)), (.55, (s * .20, .43, .05)), (.80, (s * .42, -.02, .12)), (1., (s * .19, -.28, .06))]); A = lerp_(x - d, [(0., (s * .05, -.85, 0)), (.14, (s * .30, -.62, .16 * s)), (.46, (s * .20, -.46, -.06)), (.66, (s * .36, -.70, .0)), (.86, (s * .06, -.85, .0)), (1., (s * .05, -.85, 0))])
        Hl = np.array([s * (.30 + .05 * math.sin(u * 2.3 + l)), .27 + .08 * math.sin(u * 1.9 + l * 2.), -.10]); Al = np.array([s * .12, -.78 + .05 * l, -.12 + .08 * math.sin(u * 2. + l * 2.6)]); H, A = H * (1 - lp) + Hl * lp, A * (1 - lp) + Al * lp; J = limb(J, ARM[l], H, (s, -.4, .2), 1.); J = limb(J, LEG[l], A, (s * .8, .1, .7), 1.)
    sz = 3.05; W = J @ R.T * sz + n; hd = nz(nz(W[NECK] - W[CHEST]) * .6 + R[:, 1] * .7); W[HEAD] = W[NECK] + hd * .075 * sz; W[CROWN] = W[HEAD] + hd * .07 * sz; L_ = nz(R0[:, 0] * .95 + R0[:, 2] * .30); nod_ = -math.radians(104. - 46. * hit - 40. * lp); return W.astype(F), L_.astype(F), n, hit * (.5 + .5 * w), np.array([[1., 0, 0], [0, math.cos(nod_), -math.sin(nod_)], [0, math.sin(nod_), math.cos(nod_)]], F) @ HORSE, sz, fx
def hauled(t, n, hit, fx, seed=5):
    """the same red that caught him the first time. it goes down past us into the dark, slack while he swims, and straight as a rod on the kick"""
    s = np.linspace(0, 1, 17); k = min(max(int(np.searchsorted(STEP, t, side='right')) - 1, 0), 6); q = t - STEP[k]; sl = 1 - math.exp(-q / .20) if k else 1.; Q = TIED + np.array([.45 * math.sin(t * 2.), 0, .25 * math.cos(t * 1.7)]) * sl; b = Q - n; ar = np.maximum(np.sin(s * np.pi), 0) ** .8; vb = .16 * math.exp(-q / .16) * math.sin(q * 70.) * (k > 0); P = []
    for j in range(2): o = n + b * s[:, None]; o[:, 0] += ar * (sl * (.50 + .14 * j) * np.sin(s * 7.0 + t * 5.2 + j * .7) + vb); o[:, 2] += ar * (sl * (.18 + .10 * j) * np.cos(s * 6.2 + t * 4.4 + j * .9)); P.append(o)
    tl = []
    for j in range(2): e = s * (2.1 - .5 * j) * (1 - .4 * min(fx, 1.)); tl.append(n + np.stack([-e * .16 + .30 * s * np.sin(s * 6. - t * 7. + j), e * .45, -e * .85 + .16 * s * np.cos(s * 5. - t * 6. + j * 1.6)], 1))
    P = np.stack(P + tl).astype(F); w = np.array([.23, .17, .25, .19])[:, None] * np.stack([np.linspace(1.1, .75, 17)] * 2 + [np.linspace(1.1, .5, 17)] * 2); return P, w
@scene(T18[4], at_(19, 0), wet=False)
class sink:
    def frame(t, c, p):
        u = t - T18[4]; us = stair(t); d = depth(t); H = T18[4:8]; q, i = last(H, t); f = math.exp(-q / .09); kq, _ = last(STEP + JMP[1:], t); fk = math.exp(-kq / .10); lit_ = 1 - ss(148.50, 148.60, t); E = np.array([0, -d, 0.]); m = min(1., 96. / d); wh = ss(0, .16, u); K = [turn(well(), rot(-.22 * u - .045 * u * u)[0]), turn(day(1.5 * lit_), None, (0, .7, 0)), surface(t, lit_)]
        for j in range(4):
            e = t - H[j] + .05
            if e < 0: continue
            sx, sy = G22[j]; y = -d * .22; k = MR * .78; w = math.exp(-e / .045); go = ss(.15, .6, e); K.append(through(turn(turn(big(j, True), UPR @ rot(0, 0., .07 * math.sin(t * 1.7 + j * 2) * go)[0], (0, 0, 0), k * .765 * ROOM[j][2] * (1 + .05 * fk * go)), None, (-sx * k * .405 - ROOM[j][0] * k, y - 7. * w, -sy * k * .405 - ROOM[j][1] * k)), t, go))
        for j, (cl, hd, dist, x, z) in enumerate(BODY):      # they come down with us, slower or faster
            ph = dist + .045 * us * (1 + .4 * math.sin(j * 3.)); a_ = d * ph; rr = MR / d * a_ * 1.12; fe = t - FELL[j]; sz = 3.0 * min(1., a_ / 8.)
            if fe > 0: d0 = depth(FELL[j]); a0 = d0 * (dist + .045 * stair(FELL[j]) * (1 + .4 * math.sin(j * 3.))); a_ = a0 * (1 - .10 * fe) - 26. * fe ** 2; rr = MR / d0 * a0 * 1.12 * (1 - .25 * ss(0, .6, fe)); sz = 3.0 * min(1., a0 / 8.)
            if d < 70 and a_ > -2.5: K.append(fig(cl, .6 + .30 * us + j * .3 + 1.5 * max(fe, 0), (x * rr, -d + a_, z * rr), sz, INKY if fe < 0 else PALE_, hd, yaw=j * 1.3 + .5 * u + 1.2 * max(fe, 0), pitch=.5 + .3 * math.sin(u * 1.4 + j) + 2.2 * max(fe, 0), roll=.4 * u * (-1) ** j, seed=j, hs=1.7, lvl=1))
        Jh, Lh, nk, hit, hR_, szh, fx = struggle(t); o_ = np.array([0, -d, 0.]); hp = nk + o_
        if t < LETGO + .40:
            K.append(MAN((Jh + o_)[None], Lh[None], szh, HRS, head='horsehead', hs=2.0, hR=hR_, light=(-.65, -.10, -.55), k=1.05, seed=0, lvl=1)); P, w_ = hauled(t, nk, hit, fx); P = (P + o_).astype(F); K.append(ink(P, facing(P, E), w_, h=.25, a=RD, b=rgb('#ff4a1a'), seed=5, e=.30)); K.append(turn(finer(hoop((0, 0, 0), .185 * 1.25, .085, np.stack([RD, RD * F(.7)]), 8, tuple((Jh[HEAD] - Jh[NECK]) / np.linalg.norm(Jh[HEAD] - Jh[NECK])), seed=2), 9), None, tuple(hp)))
        r = rng(11); n = 300; a = r.random(n) * 6.283 + .25 * u; rr = 8.4 * np.sqrt(.25 + .75 * r.random(n)); y = -d + ((r.random(n) * 60 + us * 14. * r.uniform(.4, 1., n) + t * 2.) % 60); w = r.uniform(.03, .13, n); P = np.stack([np.cos(a) * rr + .2 * np.sin(t * 3 + a * 5), y, np.sin(a) * rr], 1); K.append(pull_(P, P + np.stack([0 * a, w * (2.4 + 7. * fk), 0 * a], 1), w, seed=11, m=3, face=nz(E - P), col=any_of(rgb('#ffffff', '#cfcac0', '#8f8d8a'), n, r), h=.8)) if d < 90 else None
        if d < 90:      # his breath goes back up without him
            n = 44; r = rng(12); T = r.uniform(1.1, 2.2, n); v = u / T + r.random(n); k = np.floor(v); e = v - k; ok = v >= 1; w = r.uniform(.05, .17, n) * (1 + 1.2 * e) * np.clip(np.minimum(e / .05, (1 - e) / .1), .01, 1); hp = struggle(min(t, LETGO))[2] + o_; yb = np.minimum(hp[1] + 1.0 + e * T * 9., -.2); P = np.stack([hp[0] + .35 * np.sin(e * 9 + k * 5 + r.random(n) * 6) * (.3 + e), yb, hp[2] + .35 * np.cos(e * 8 + k * 3) * (.3 + e)], 1); K.append(pick(pull_(P, P + np.stack([0 * w, w * 1.5, 0 * w], 1), w, seed=12, m=3, face=nz(E - P), col=any_of(rgb('#ffffff', '#f4efe4', '#ff9ac0'), n, r), h=.9), ok)) if ok.any() else None
        sr = ss(148.20, 148.36, t) * lit_
        if sr > 0: l = MR * np.array([5.2, 5.2, 7.5, 7.5]) * sr * (1 + .2 * math.sin(t * 60)); dr = np.array([[1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1.]]); g = pull_(np.zeros((4, 3)), dr * l[:, None], MR * .20, seed=3, m=5, face=(0, -1, 0), col=rgb('#ffffff'), h=.2, wob=0.); g['e'][:] = 2.2; g['w'] = g['w'] * np.linspace(1.3, .10, 5)[None]; K.append(turn(g, None, (0, .5, 0)))
        fl = 1 + .14 * math.sin(t * 7.) * math.sin(t * 4.3); at = lambda P: tuple(E + (np.array(P) - E) * m); L = [lamp(at((0, 26., 0)), to=at((0, -10, 0)), w=4.5 * m, h=4.5 * m, e=np.array([.95, .98, 1.]) * 165 * fl * (1 + .5 * f + .35 * fk) * lit_, mir=0, hard=1), lamp(at((0, -1.0, 0)), to=at((0, -30, 0)), w=7. * m, h=7. * m, e=2.6 * lit_, mir=0)] + ([lamp(tuple(E + np.array([1.2, -.6, -1.5])), to=tuple(E + np.array([0, 9., 0])), w=1.2, h=1.2, e=np.array([.95, .97, 1.]) * 15., mir=0, lit=.25)] if d < 90 else []); K = [k for k in K if k is not None and len(k['P'])]
        return dict(cam=shook(rolled(look(E, (.9 * math.sin(u * 1.3) * wh, 0, .7 * math.sin(u * 1.7) * wh), up=(0, 0, -1), fov=60. - 3 * f + 3.5 * fk * (t < JMP[0]), ap=0.), 9 * u - 8), shake(t, H, a=.10) + shake(t, STEP[1:-1], a=.05) + shake(t, JMP, a=.04)), lamps=L, ink=K if m == 1 else [turn(k, None, (0, 0, 0), m, at=E) for k in K], bg=(.002, .002, .003, .3), far=(1200., 12.), vig=.30, haze=(.0075, 70., .5, .62) if d < 90 else None, ex=1.05 + 1.5 * (1 - wh))
