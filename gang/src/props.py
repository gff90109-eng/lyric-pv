# -*- coding: utf-8 -*-
"""what the scan of a thing does not show and what everybody knows it by: a screen, a dial, loudspeakers, candles, a beak.
import it (before S = begin()) and every statue() of these things has it. in black and white the additions are black and white too"""
from stage import *
import ink as _I
WHT, SOOT = rgb('#fffaf0'), rgb('#070608')
def gaudy(C): C = np.atleast_2d(C); k = C.max(1) > .02; return bool(k.any() and float(((C.max(1) - C.min(1)) / (C.max(1) + 1e-3))[k].max()) > .45)
def lum(K): g = lambda c: np.repeat((c @ np.array([.3, .55, .15], F))[:, None], 3, 1); return new(K, a=g(K['a']), b=g(K['b']))
def five(*Ks): return cat(*[finer(k, 5) for k in Ks])
# ---- television: the screen is x -.40 to .165, y -.155 to .285, and bulges to z .36
TEST = np.stack([WH, YE, GR, OR, MG, RD, VI]); SNOW = rgb('#f4efe2', '#8a867e', '#d8d2c4', '#2a282e', '#bdb7aa', '#5a5860', '#ffffff')
def tube_on(t=0., seed=0, e=1.3, rate=8., col=TEST):
    """colour bars that cannot make up their mind"""
    k = int(math.floor(t * rate + seed * 3.7)); r = rng([abs(k), seed, 12]); x0, x1, y0, y1 = -.40, .165, -.155, .285; n = 8; x = np.linspace(x0, x1, n + 1); xm = .5 * (x[1:] + x[:-1]) + .005 * np.sin(t * 60 + np.arange(n)); c = col[(np.arange(n) + r.integers(7)) % 7]; j = r.uniform(-.012, .012, (2, n)); a = np.stack([xm, y0 + j[0], np.full(n, .378)], 1); b = np.stack([xm, y1 + j[1], np.full(n, .378)], 1); ys = y0 + .03 + (y1 - y0 - .06) * ((t * 1.7 + seed * .3 + .4) % 1.)
    return cat(pull_(a, b, (x1 - x0) / n * .62, seed=seed + 3, m=5, col=c, col2=c * .75, h=.12, wob=.004, e=np.full(n, e * (.9 + .3 * r.random()), F)), pull_([(x0, ys, .392)], [(x1, ys, .392)], .016, seed=seed + 5, m=5, col=SOOT, h=.1, wob=0.))
# ---- a dial
@hold
def dial(cy, R, z, g=1):
    o = np.array([0, cy, z]); O = [hoop(tuple(o + [0, 0, .001 * j]), R * (j + .5) / 7 * .97, R * .20, WHT, n=4 + 2 * j, axis_=(0, 0, 1), seed=80 + j) for j in range(7)]; a = np.arange(12) / 12 * 6.2832; d = np.stack([np.sin(a), np.cos(a), 0 * a], 1); w = np.where(np.arange(12) % 3 == 0, .10, .055) * R; o = o + [0, 0, .022]; O.append(pull_(o + d * .66 * R, o + d * .96 * R, w, seed=85, m=5, col=SOOT, wob=0.)); O.append(hoop(tuple(o), R * 1.10, R * .085, SOOT, n=16, axis_=(0, 0, 1), seed=86)); return five(*O)
def pointers(cy, R, z, a, b, red=True): o = np.array([0, cy, z + .042]); d = lambda x: np.array([math.sin(x), math.cos(x), 0.]); return pull_([o - d(a) * .1 * R, o - d(b) * .15 * R], [o + d(a) * .55 * R, o + d(b) * .86 * R], [.135 * R, .085 * R], seed=88, m=5, col=np.stack([SOOT, RD if red else SOOT]), wob=0., h=.4)
ALARM, POCKET = (-.085, .30, .185), (-.095, .30, .088)
# ---- a cake, 2 high with its candles, 3.96 across, on y = 0
CAND = [(.72 * math.cos(a), .72 * math.sin(a)) for a in np.arange(7) / 7 * 6.2832 + .25]
@hold
def cake_():
    O = []; r = rng(31); m = 5
    def tier(R, y0, y1, seed, A, B): n = int(R * 26); a = np.arange(n) / n * 6.2832; y = np.linspace(y0, y1, m)[None] * np.ones((n, 1)); aa = a[:, None] + 0 * y; N = np.stack([np.cos(aa), 0 * y, np.sin(aa)], -1); c = np.where((np.arange(n) // 3 % 2 == 0)[:, None], A, B); return ink((N * R + np.stack([0 * y, y, 0 * y], -1)).astype(F), N.astype(F), 3.1416 * R / n * 1.25, h=.3, a=c, b=c * .8, seed=seed)
    def top(R, y, seed, C): k = max(int(R / .16), 2); return cat(*[hoop((0, y + .015 * j, 0), R * (j + .5) / k, .10, C, n=max(int(5 + 10 * j / k), 4), seed=seed + j) for j in range(k)])
    def drips(R, y, seed, C, n): a = np.arange(n) / n * 6.2832 + r.normal(size=n) * .05; l = r.uniform(.14, .50, n); q = np.linspace(0, 1, m)[None]; aa = a[:, None] + 0 * q; rr = R * (1.045 - .10 * (1 - q) ** 3); N = np.stack([np.cos(aa), .4 * (1 - q) + 0 * aa, np.sin(aa)], -1); P = np.stack([np.cos(aa) * rr, y + .07 - (l[:, None] + .10) * q ** 1.3, np.sin(aa) * rr], -1); return ink(P.astype(F), nz(N).astype(F), .085 * (1 + .35 * q) * r.uniform(.8, 1.3, n)[:, None], h=.55, a=C, b=C * .9, seed=seed)
    P1, P2 = rgb('#ff5f9c'), rgb('#ffc2dc'); O += [tier(1.70, 0, .95, 1, P1, P2), top(1.70, .97, 40, WHT), drips(1.70, .97, 2, WHT, 30), tier(1.05, .97, 1.70, 3, YE, rgb('#fff2b0')), top(1.05, 1.72, 60, P2), drips(1.05, 1.72, 4, P1, 20), hoop((0, .03, 0), 1.98, .16, WH, n=26, seed=70)]
    for j in range(11): a = j / 11 * 6.2832 + .2; O.append(ball((math.cos(a) * 1.42, 1.12, math.sin(a) * 1.42), .15, np.stack([RD, rgb('#ff4a3a')]), 26, j))
    return five(*O)
@hold
def sticks_():
    P, C = [], []
    for j, (x, z) in enumerate(CAND):
        for k in range(5): y0 = 1.74 + .15 * k; P.append(((x, y0, z), (x, y0 + .16, z))); C.append([WH, [RD, GR, OR, MG, VI][j % 5]][k % 2])
    P = np.array(P); return pull_(P[:, 0], P[:, 1], .065, seed=8, m=5, col=np.array(C), h=.5, wob=0.)
def flames(t=0.):
    O = []
    for j, (x, z) in enumerate(CAND):
        h = .34 + .06 * math.sin(t * 31 + j * 2.1) + .05 * math.sin(t * 47 + j); dx = .05 * math.sin(t * 17 + j * 1.3); O.append(pull_([(x, 2.50, z), (x, 2.52, z)], [(x + dx, 2.50 + h, z), (x + dx * .7, 2.52 + h * .6, z)], [.075, .04], seed=j, m=5, col=np.stack([OR, rgb('#fff0a0')]), h=.4, wob=0., e=np.array([3., 7.])))
    K = cat(*O); return new(K, w=(K['w'] * (1.15 - np.linspace(0, 1, 5)[None] ** 1.5)).astype(F))
@hold
def small_cake(): return turn(cat(cake_(), sticks_(), flames()), None, (0, -.36, 0), .26)
# ---- two loudspeakers and a cassette
@hold
def speakers(red=True):
    O = []
    for sg in (-1, 1): o = np.array([.295 * sg, -.105, .128]); O += [hoop(tuple(o), .155, .030, SOOT, n=14, axis_=(0, 0, 1), seed=20 + sg)] + [hoop(tuple(o + [0, 0, .003]), .035 + .05 * j, .034, [WHT, SOOT, rgb('#3a383e')][j], n=6 + 3 * j, axis_=(0, 0, 1), seed=30 + 5 * sg + j) for j in range(3)]
    O.append(pull_([(-.10, -.055, .132)], [(.10, -.055, .132)], .062, seed=41, m=5, col=SOOT, wob=0.)); O += [hoop((.045 * s, -.055, .145), .020, .012, WHT, n=6, axis_=(0, 0, 1), seed=43 + s) for s in (-1, 1)]; x = np.linspace(-.40, .40, 9); O.append(pull_(np.stack([x, 0 * x + .062, 0 * x + .125], 1), np.stack([x + .045, 0 * x + .062, 0 * x + .125], 1), .017, seed=46, m=5, col=np.stack([RD, WHT, YE] * 3) if red else np.stack([WHT, SOOT, WHT] * 3), wob=0.)); return five(*O)
# ---- eyes and a beak for the duck, a leaf for the apple
def duck(K, C):
    c = mid(K); b = (c[:, 2] > .33) & (c[:, 1] > .06) & (c[:, 1] < .33); col = OR if gaudy(C) else rgb('#8a867e'); a = K['a'].copy(); b_ = K['b'].copy(); a[b] = a[b] * .25 + col * .75; b_[b] = col * .7; O = [new(K, a=a, b=b_)]
    for sg in (-1, 1): d = nz(np.array([.62 * sg, .30, .73], F)); o = np.array([0, .275, .11], F) + d * F(.222); O += [ball(o, .044, SOOT, 14, 60 + sg), ball(o + d * F(.030) + np.array([-.012, .016, .008], F), .014, WHT, 6, 63 + sg)]
    return five(*O)
def apple(K, C): g = np.stack([GR, rgb('#3ad07a'), rgb('#0a5a34')]) if gaudy(C) else SNOW[[0, 2, 3]]; a = np.array([(.01, .40, -.05), (.02, .41, -.05), (.03, .42, -.04)]); b = np.array([(.30, .52, .02), (.33, .47, .06), (.29, .42, .08)]); st = pull_([(.0, .34, -.06)], [(.05, .52, -.10)], .020, seed=71, m=5, col=SOOT, wob=.05); L = pull_(a, b, .045, seed=70, m=5, bow=.10, col=g, h=.4); return five(K, L, st)
# ---- a till: rows of keys on the slope, red numbers that glow, coins in the drawer
SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
def digits(txt, x, y, z, w, h, d, e=6., col=RD, th=.016):
    q = {'a': ((0, 1), (1, 1)), 'b': ((1, 1), (1, .5)), 'c': ((1, .5), (1, 0)), 'd': ((0, 0), (1, 0)), 'e': ((0, .5), (0, 0)), 'f': ((0, 1), (0, .5)), 'g': ((0, .5), (1, .5))}; A, B = [], []
    for i, c in enumerate(txt):
        for g in SEG[c]: (x0, y0), (x1, y1) = q[g]; A.append((x + i * d + x0 * w, y + y0 * h, z)); B.append((x + i * d + x1 * w, y + y1 * h, z))
    return pull_(A, B, th, seed=91, m=5, col=col, h=.3, wob=0., e=np.full(len(A), e, F))
@hold
def keys_(red=True):
    r = rng(93); O = []; n, k = 7, 5; up = nz(np.array([0, .47, .88], F)); X = np.linspace(-.385, .185, n)
    x = np.linspace(-.41, .21, 13); O.append(pull_(np.stack([x, np.full(13, .30), np.full(13, -.045)], 1), np.stack([x, np.full(13, -.035), np.full(13, .125)], 1), .034, seed=92, m=5, face=up, col=np.stack([SOOT, rgb('#1c1a20')])[np.arange(13) % 2], col2=SOOT, h=.2, wob=.01))
    C = np.stack([WHT, WHT, YE, RD, GR]) if red else np.stack([WHT, WHT, rgb('#bdb7aa'), WHT, rgb('#8a867e')])
    for j in range(k):
        q = j / (k - 1); y, z = .262 - .262 * q, -.022 + .125 * q
        for i in range(n): c = C[(i * 3 + j) % 5] if i > n - 3 or j == k - 1 else WHT; o = np.array([X[i] + .012 * (j % 2), y, z]) + up * .022; O += [hoop(tuple(o), .016, .017, c, n=5, axis_=tuple(up), seed=100 + 9 * j + i), hoop(tuple(o + up * .002), .033, .007, SOOT, n=7, axis_=tuple(up), seed=200 + 9 * j + i)]
    return five(*O)
@hold
def coins_(red=True):
    r = rng(95); O = []; G = np.stack([YE, rgb('#ffb400'), rgb('#fff2b0')]) if red else np.stack([WHT, rgb('#bdb7aa')])
    for i in range(26): o = np.array([r.uniform(-.36, .20), -.285 + .05 * r.random(), r.uniform(.27, .44)]); O.append(hoop(tuple(o), .017, .020, G[r.integers(len(G))], n=6, axis_=tuple(nz(np.array([r.normal() * .5, 1., .5 + r.normal() * .4]))), seed=300 + i))
    x = np.linspace(-.34, .16, 5); O.append(pull_(np.stack([x, np.full(5, -.30), np.full(5, .40)], 1), np.stack([x + r.normal(size=5) * .06, np.full(5, -.13), np.full(5, .47)], 1), .045, seed=96, m=5, face=(0, .3, 1), col=(np.stack([GR, rgb('#7fe08a')]) if red else np.stack([WHT, SOOT]))[np.arange(5) % 2], bow=.12, h=.25)); return five(*O)
def till(K, C):
    g = gaudy(C) or np.atleast_2d(C)[:, 1].max() > np.atleast_2d(C)[:, 0].max() * 1.05; x = np.array([-.115]); O = [K, keys_(g), coins_(g), pull_([(-.40, y, -.176) for y in (.415, .452, .489)], [(.20, y, -.176) for y in (.415, .452, .489)], .024, seed=97, m=5, face=(0, 0, 1), col=SOOT, h=.15, wob=0.), digits('4444', -.350, .418, -.150, .070, .068, .140, 2.0 if g else 1.6, rgb('#ff2a10') if g else WHT)]; return five(*O)
_I.EXTRA.update({
    'Television_01': lambda K, C: five(K, tube_on(0., 0, 1.3 if gaudy(C) else .35, col=TEST if gaudy(C) else SNOW)),
    'alarm_clock_01': lambda K, C: five(K, dial(*ALARM), pointers(*ALARM, 5.2, 1.05, gaudy(C))),
    'pocket_watch': lambda K, C: five(K, dial(*POCKET), pointers(*POCKET, 5.2, 1.05, gaudy(C))),
    'strawberry_chocolate_cake': lambda K, C: small_cake() if gaudy(C) else lum(small_cake()),
    'boombox': lambda K, C: five(K, speakers(gaudy(C))),
    'rubber_duck_toy': duck, 'food_apple_01': apple, 'CashRegister_01': till})
def puff_(K, C):
    from puffer import fish
    return five(*fish(0., .33, .80, np.array([0, 0, 9.]), look_=(.25, -.1, 1), wake=.4, gawp=.3, BODY=np.stack([ramp(np.atleast_2d(C), np.array([x]))[0] for x in (0., .12, .35, .6, .85, 1.)])))
_I.EXTRA['diodon'] = puff_
