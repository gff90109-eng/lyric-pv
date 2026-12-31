# -*- coding: utf-8 -*-
"""96.51 - 104.97: the vat is cut open. upstairs what they dream: a cheap sign, every letter another colour, one of them will not stay lit, and everything it promises hangs under it on strings. downstairs, under an office tube, what it cost. then somebody pulls"""
import sk_H as HH
from gang import *
from moves import *
import props      # screens, dials, candles
S = begin(); T12 = [at_(12, i) for i in range(10)]; YANK = 104.13; R0, H0, YL = 9., 15.5, 7.0
GUM = rgb('#5a0a2e', '#c8245e', '#ff6a98', '#ffb3c4', '#ffe6dc', '#ffffff'); LEMN = rgb('#8a5a00', '#ffc400', '#ffe94a', '#fff9b0', '#ffffff'); MINT = rgb('#04321c', '#1f9a58', '#7fe0a0', '#d8f8d0', '#ffffff'); PEACH = rgb('#6a1408', '#f0502a', '#ff9a70', '#ffd2b4', '#fff6ea'); LILA = rgb('#2a0a3a', '#9a3ab0', '#e08ae0', '#ffd0f0', '#ffffff')
WALL = rgb('#040304', '#0a070b', '#120a14', '#4a0c34', '#e02a74', '#ff5a9a', '#d8308e', '#94208a', '#5a1678', '#341058')
def half(K, z=.75):
    """what is left of it behind the cut; every stroke ends there"""
    Z = K['P'][..., 2]; n, m = Z.shape; x = np.linspace(0, 1, m); i = np.arange(n); c = Z < z; k = c.any(1); a = c.argmax(1); b = m - 1 - c[:, ::-1].argmax(1); f = lambda i0, i1, j: x[i0] + (x[i1] - x[i0]) * np.clip((z - Z[j, i0]) / (Z[j, i1] - Z[j, i0] + 1e-9), 0, 1); v = np.where(a > 0, f(a, np.maximum(a - 1, 0), i), 0.); u = np.where(b < m - 1, f(b, np.minimum(b + 1, m - 1), i), 1.); K = pick(K, k); return grow(K, u[k], np.minimum(v[k], u[k] - .01))
def hued(K, C, f, seed=0, jit=.05, mixb=.12): r = rng([seed, 5]); v = f(mid(K)); n = len(v); return new(K, a=ramp(C, v + r.normal(size=n) * jit), b=ramp(C, v + r.normal(size=n) * mixb))
@hold
def inside(): K = half(cat(coil(R0 * .955, H0, 15, MILK, -1, 8, 5, h=.45), coil(R0 * .985, H0 * 1.02, 15, MILK, -1, 7, 6, h=.3, fat=1.5, y0=-.5, spin=.4))); return hued(K, WALL, lambda c: np.clip(c[:, 1] / H0, 0, 1) * .92 + .04)
@hold
def edge_():
    """where the knife went through: black, thick as an arm"""
    q = np.linspace(0, 1, 9); O = [half(lip(R0, .66, rgb('#e8e2d6', '#f4efe4', '#fffdf6'), H0, seed=3, C2=rgb('#cfc9bc', '#f4efe4')), .9)]
    for sg in (-1, 1):
        rr = R0 * rad(q); P = np.stack([sg * (rr + .10), q * H0, 0 * q + .85], -1)[None]; O.append(ink(P, (0, 0, 1), np.full((1, 9), .62), h=.45, a=K0, b=rgb('#4a474f'), L=np.array([3 if sg > 0 else 7]), seed=2)); O.append(ink(P + np.array([sg * .46, 0, .05]), (0, 0, 1), np.full((1, 9), .16), h=.5, a=WH, b=rgb('#cfc9bc'), L=np.array([5]), seed=4)); O.append(finer(ball((sg * R0, H0 + .02, .95), .74, rgb('#f4efe4', '#fffdf6', '#e8e2d6'), 40, 3), 9))
    O.append(pull_((-R0 * .66, -.35, .85), (R0 * .66, -.35, .85), .60, seed=6, col=K0, col2=rgb('#4a474f'), h=.4)); zz = np.linspace(-5.4, .6, 9); hw = np.sqrt(np.maximum(5.7 ** 2 - zz ** 2, .1)); O.append(pull_(np.stack([-hw, 0 * zz - .02, zz], 1), np.stack([hw, 0 * zz - .02, zz], 1), .46, seed=8, m=9, face=(0, 1, 0), col=K0, col2=rgb('#2c2a30'), h=.3)); return cat(*O)
@hold
def cream():
    """the floor of the dream; it drips"""
    r = rng(31); n = 150; z = r.uniform(-8.2, .7, n); hw = np.sqrt(np.maximum(8.3 ** 2 - z * z, .2)); x = r.uniform(-1, 1, n) * hw * .86; l = r.uniform(.8, 2.6, n); a = np.stack([np.maximum(x - l, -hw), 0 * x + YL + r.normal(size=n) * .05, z], 1); b = np.stack([np.minimum(x + l, hw), 0 * x + YL + r.normal(size=n) * .05, z + r.normal(size=n) * .3], 1); A = pull_(a, b, r.uniform(.18, .42, n), seed=31, m=9, face=(0, 1, .1), col=ramp(GUM, r.uniform(.45, 1., n)), col2=ramp(GUM, r.uniform(.4, 1., n)), h=.4, bow=r.normal(size=n) * .05)
    m = 74; x = np.linspace(-8.0, 8.0, m) + r.normal(size=m) * .07; z = np.where(r.random(m) < .5, .85, r.uniform(-7, .5, m)); l = (.25 + 2.6 * r.random(m) ** 2.6) * np.where(z > .6, .40, 1.); B = pull_(np.stack([x, 0 * x + YL + .10, z], 1), np.stack([x + r.normal(size=m) * .05, YL - l, z + .03], 1), r.uniform(.06, .21, m), seed=32, m=9, col=ramp(GUM, r.uniform(.4, 1., m)), col2=ramp(GUM, r.uniform(.5, 1., m)), h=.7, wob=.006)
    C = pull_(np.linspace((-8.35, YL + .02, .92), (4.6, YL + .02, .92), 4), np.linspace((-4.4, YL - .03, .92), (8.35, YL + .05, .92), 4), .30, seed=33, m=9, col=rgb('#ff8fae'), col2=rgb('#ffe6dc'), h=.5); return cat(A, B, C)
# ---- what is dreamt: name, paints, size, place, how it is turned, how fast it spins
DR = [('dutch_ship_large_01', rgb('#5a0030', '#d8104e', '#ff5a8a', '#ffc0d0', '#ffffff', '#ffffff'), 7.4, (.7, 9.75, -4.0), (.5, 0, 0), .10), ('horse_statue_01', GUM, 3.3, (-5.5, 9.9, -2.4), (.9, 0, .12), -.5), ('Ukulele_01', LEMN, 3.0, (5.3, 9.4, -1.6), (0, 0, .35), .7), ('bronze_whale_statue', MINT, 3.6, (4.6, 11.0, -5.4), (-.5, .2, .1), .3), ('strawberry_chocolate_cake', GUM, 1.9, (-2.9, 8.7, -1.0), (0, .25, 0), .9), ('Television_01', LILA, 1.9, (7.1, 10.7, -3.4), (-.3, 0, -.1), -.35), ('diodon', LEMN, 1.6, (-3.1, 11.0, -4.4), (.6, 0, 0), .5), ('pocket_watch', LEMN, 1.3, (2.6, 8.4, -.6), (0, 0, 0), 1.6), ('boombox', MINT, 1.8, (-7.3, 10.9, -3.4), (.4, 0, .1), -.6), ('goblet', GUM, 1.5, (3.7, 7.95, -2.6), (0, 0, .2), 1.1), ('food_pomegranate_01', GUM, 1.2, (-7.0, 8.2, -1.6), (0, 0, 0), 1.2), ('Camera_01', LILA, 1.3, (2.4, 10.6, -2.2), (.3, 0, 0), .8)]
@hold
def dream(i): n, C, s, at, ang, sp = DR[i]; return statue(part(n) if n in PIECE else n, C, light=(-.4, .7, .6), seed=i, streak=.26, k=1.25, s=s)
LX = [(-6.35, 13.0, 1.3, 2.95), (-3.55, 12.85, 1.5, 2.85), (-.70, 13.05, 1.4, 2.85), (2.45, 12.85, 1.7, 3.4), (5.95, 12.95, 1.5, 3.4)]; BAD = 3; NEON = rgb('#ff2414', '#ff6a0c', '#ffcc10', '#ff2f92', '#a846ff')
@hold
def glass(i): c = NEON[i]; return finer(tube(word(12, i), .004, 60 + i, C=np.stack([c, c * F(.9) + F(.06), c * F(.8) + F(.16), c * F(.55) + F(.45)]), na=8, k=1.0, jit=.05, wild=.30, fat=.86), 9)
def lit(i, t):
    """how much of its light a letter gives. they catch like old tubes do, and one of them never quite does"""
    q = t - T12[i]
    if q < -.16 or t > YANK + .03: return 0.
    if q < 0: return .35 if (q * 1000) % 60 < 22 else 0.
    v = 1.9 * math.exp(-q / .05) + (.12 if .07 < q < .12 or .17 < q < .20 else 1.); k = int(t * 24)
    if i == BAD and q > .55: r = rng([k, 12]); v *= [.06, 1., .45, 1., .10, 1.][r.integers(6)] if (math.sin(t * 5.1) + math.sin(t * 3.3 + 1)) > -.35 else 1.
    return v * (1 + .04 * math.sin(t * 310 + i))
def sign(i, t): v = lit(i, t); G = glass(i); w = clamp(v); return new(G, a=G['a'] * F(w) + rgb('#2a2024') * F(1 - w), b=G['b'] * F(w) + rgb('#4a3c40') * F(1 - w), e=np.full(len(G['P']), 1.05 * v, F))
def wires():
    A = [np.array([x + .42 * s * (.5 if k else -.5) * 2, y - .1, z - .25]) for x, y, z, s in LX for k in (0, 1)]; P = np.array(A); a, b = P[1:-1:2], P[2::2]; return pull_(a, b, .035, seed=5, m=9, col=K0, col2=rgb('#5a0a14'), h=.6, bow=-.22, wob=0.)
# ---- what it cost
LEDG = rgb('#050506', '#141316', '#3a383e', '#a8a49a', '#f0ebde', '#ffffff')
@hold
def heap_():
    """the tills, the skulls (each in two halves, so that it can talk), and what else lies there"""
    r = rng(44); A, B, O = [], [], []
    for i in range(5): R = rot([.35, .15, 0, -.2, -.4][i], .05, r.normal() * .08)[0]; at = (-4.3 + 2.15 * i, 1.05 + .15 * abs(i - 2) + r.normal() * .08, -1.55 + .28 * abs(i - 2)); A.append((finer(statue('CashRegister_01', [BLOOD, LEDG, rgb('#04110a', '#0b4a30', '#1aa05a', '#a0f0b0', '#ffffff'), LEDG, BLOOD][i], light=(-.3, .8, .6), seed=i, s=2.45, R=R, k=1.2), 9), at))
    for i in range(9):
        sz = r.uniform(.95, 1.35); R = rot(r.normal() * .9, r.normal() * .3 - .1, r.normal() * .4)[0]; at = (-4.9 + 1.2 * i + r.normal() * .2, .42 + r.random() * .25, .35 + r.normal() * .35); K = finer(statue('skull2', BONE, light=(-.3, .8, .6), seed=i, s=sz, R=R, lvl=1), 9); c = mid(K) @ R / sz; j = (c[:, 1] < -.20 + .10 * np.clip(-c[:, 2] - .05, 0, 1)) & (c[:, 2] > -.10); B.append((pick(K, ~j), pick(K, j), R[:, 0].copy(), R @ np.array([0, -.10, -.10], F) * sz, at, sz))
    for i, (n, C, s, at) in enumerate((('treasure_chest', BLOOD, 2.2, (-1.2, .9, -.35)), ('pistol', INKY, 1.6, (1.2, 1.05, .55)), ('goblet', BONE, 1.2, (3.3, .75, .75)), ('sledgehammer_01', INKY, 2.4, (-3.2, .65, .9)), ('pocket_watch', LEDG, 1.1, (4.6, .7, .5)), ('Megaphone_01', BLOOD, 1.5, (5.0, 1.5, -.6)))): O.append(statue(part(n) if n in PIECE else n, C, light=(-.3, .8, .6), seed=i, s=s, R=rot(r.normal() * .8, -.2, [0, 1.2, .9, 1.4, .2, .4][i])[0], t=at, lvl=1))
    n = 420; x = r.uniform(-5.6, 5.6, n); z = r.uniform(-4.5, 1.1, n); y = .12 + 1.5 * r.random(n) ** 2 * np.exp(-(x / 5.) ** 2) + np.maximum(-z, 0) * .25; a = r.random(n) * 6.28; d = np.stack([np.cos(a), r.normal(size=n) * .25, np.sin(a)], 1) * r.uniform(.10, .55, n)[:, None]; o = np.stack([x, y, z], 1); O.append(pull_(o - d, o + d, r.uniform(.05, .15, n), seed=45, m=9, face=nz(np.stack([r.normal(size=n) * .4, np.ones(n), .5 + 0 * x], 1)), col=any_of(rgb('#f4efe2', '#f4efe2', '#070608', '#e3120b', '#0c9c55', '#141316'), n, r), col2=any_of(rgb('#cfcabd', '#070608', '#2c2a30'), n, r), h=.4)); return A, B, cat(*[finer(k, 9) for k in O])
def heap(t):
    """it adds up, all night long: the tills jump, and the dead sing along with their teeth"""
    A, B, O = heap_(); L = [O]; g = 1 - ss(YANK + .5, YANK + .7, t); th = math.floor(bt(t) * 4) * .25; tick = math.exp(-(bt(t) * 4 % 1) * 2.2)
    for i, (K, at) in enumerate(A):
        q = t - T12[5 + i]; on = ss(0, .05, q) * g; k = .30 * math.exp(-max(q, 0) / .10) * math.cos(max(q, 0) * 26) * on + .045 * tick * on; L.append(turn(squash(K, k, (0, -1.2, 0)), rot(.02 * math.sin(th * 9. + i) * on, 0, (.05 * math.sin(t * 31 + i) * tick + .16 * math.exp(-max(q, 0) / .16) * math.sin(max(q, 0) * 21)) * on)[0], tuple(np.array(at) + [0, (.55 * math.sin(min(q / .22, 1) * math.pi) if 0 < q < .22 else 0) * g, 0]), at=(0, -1.1, 0)))
    for i, (K, J, ax, hg, at, sz) in enumerate(B):
        w = voice(t - .012 * i, 1.7) * (.35 + .65 * abs(math.sin(t * (17. + 1.7 * i) + i * 2.1))) * ss(100.6, 100.95, t) * g; b = abs(math.sin(math.pi * (bt(t) + .5 * (i % 2)))) * g * ss(100.3, 100.9, t); R = rot(.16 * swing(t, 4, i * .3) * g, -.24 * w, .10 * swing(t, 2, i * .37) * g)[0]; o = tuple(np.array(at) + [0, .13 * b * sz, 0]); L += [turn(K, R, o, at=(0, -.5 * sz, 0)), turn(turn(J, axis(ax * F(.62 * w))[0], at=tuple(hg)), R, o, at=(0, -.5 * sz, 0))]
    return L
BX = [(-4.25, -5.75, -.10), (-2.15, -2.90, .06), (0, .05, -.04), (2.15, 2.95, .05), (4.3, 5.80, .10)]; LEN = 6.3; HX = [4.05, 4.45, 3.95, 4.35, 4.05]; LEN = 5.9
@hold
def bill(i):
    """a till roll with one word on it"""
    r = rng([i, 66]); w = 1.62; y = np.linspace(0, LEN, 5); O = [pull_((0, -1.4, 0), (0, LEN, 0), w, seed=60 + i, m=9, col=rgb('#fbf7ec'), col2=rgb('#e2dccd'), h=.05, wob=.002, L=np.array([[1, 4, 8, 2, 6][i]]))]
    for j in range(26):
        yy = LEN - .30 - j * .27
        if abs(yy - HX[i]) < 1.28: continue
        for s0, s1 in ((-1.22, -.35 + .3 * r.random()), (.35 + .3 * r.random(), 1.22)): O.append(pull_((s0, yy, .09), (s1, yy + r.normal() * .01, .09), .052, seed=j, m=9, col=RD if r.random() < .22 else K0, h=.25))
    O.append(turn(finer(glyph(word(12, 5 + i), 70 + i, a=rgb('#e0040e') if i > 2 else rgb('#080608'), b=rgb('#8a0008') if i > 2 else rgb('#3a343c'), h=.24, wild=.3, fat=1.18), 9), None, (0, HX[i], .14), 2.22)); K = cat(*O)
    def bend(P): y = P[..., 1]; k = np.maximum(y - (LEN - .9), 0) / 1.5; return np.stack([P[..., 0], np.where(k > 0, LEN - .9 + 1.0 * np.sin(np.minimum(k * 1.5, 3)), y), P[..., 2] + np.where(k > 0, 1.0 * (1 - np.cos(np.minimum(k * 1.5, 3))), .10 * np.sin(y * 1.1 + i))], -1)
    return warp(K, bend, 2e-3)
def snake(K, i, t):
    """it stands up out of the till and sways"""
    k = ss(0, .5, t - T12[5 + i]) * (1 - ss(YANK + .5, YANK + .8, t))
    def f(P): y = np.clip(P[..., 1] / LEN, 0, 1.2); a = y ** 1.6 * k; h = 6.2832 * (bt(t) / 2 + i * .21); return np.stack([P[..., 0] + a * (.30 * np.sin(h - 2.2 * y) + .05 * np.sin(5 * y - 9 * t + i)), P[..., 1], P[..., 2] + a * (.34 * np.sin(h * .5 - 2.8 * y + 1.) + .06 * np.sin(8 * y - 11 * t + i))], -1)
    return warp(K, f, 2e-3)
def puppet(i, t):
    """each hangs by its own string, and each has its own idea of dancing: (what it does to itself, how it is turned, where it is carried)"""
    K = dream(i); b = bt(t); h = lambda n=1., p=0.: abs(math.sin(math.pi * (b / n + p))); a, o = (0., 0., 0.), (0., 0., 0.)
    if i == 0: a, o = (.22 * swing(t, 8), .12 * swing(t, 4, .1), .22 * swing(t, 4)), (.8 * swing(t, 8, .2), .34 * swing(t, 2, .1), 0)                       # she is at sea
    elif i == 1: a, o = (0, 0, .36 * swing(t, 1, .1)), (.35 * swing(t, 1, .35), .62 * h(1), 0)                                                         # a rocking horse, off its rockers
    elif i == 2: a, o = (.5 * swing(t, 4), 0, .42 * swing(t, 2)), (0, .5 * h(1, .5), 0)
    elif i == 3: K = warp(K, lambda P: np.stack([P[..., 0], P[..., 1] + .30 * np.sin(1.5 * P[..., 2] - math.pi * b) * (.35 + .65 * np.abs(P[..., 2]) / 1.8), P[..., 2]], -1), 2e-3); a, o = (.45 * swing(t, 8, .1), .16 * swing(t, 2, .2), .1 * swing(t, 4)), (.7 * swing(t, 8), .45 * swing(t, 2), 0)
    elif i == 4: K = squash(K, .34 * pump(t, 3.) - .08, (0, -.3, 0)); o = (0, .55 * h(1), 0)
    elif i == 5: K = squash(K, .14 * pump(t, 4., 1, .5)); a, o = (0, 0, .20 * swing(t, 2, .25)), (0, .5 * h(1, .5), 0)
    elif i == 6: x = pump(t, 1.5, 2); K = turn(K, None, s=.85 + .62 * x); a, o = (.3 * swing(t, 4), 0, .2 * swing(t, 2)), (.4 * swing(t, 4, .3), .25 * swing(t, 2, .3), 0)                              # it blows itself up
    elif i == 7: f = .52 * swing(t, 2); a, o = (0, 0, f), (2.6 * math.sin(f), 2.6 * (1 - math.cos(f)), 0)                                              # you are getting sleepy
    elif i == 8: K = squash(K, .36 * pump(t, 3.5) - .10); a, o = (0, 0, .16 * swing(t, 2)), (0, .45 * h(1), 0)
    elif i == 9: a, o = (0, 0, .55 * swing(t, 4)), (0, .4 * h(1, .5), 0)
    elif i == 10: K = squash(K, .30 * math.exp(-((b % 1) if b % 1 < .5 else 1 - b % 1) * 9)); o = (0, 1.7 * h(1) - .55, 0)                              # up and down, up and down
    elif i == 11: a, o = (.4 * swing(t, 4), 0, .35 * swing(t, 2, .1)), (0, .45 * h(1), 0)
    return K, a, np.array(o)
def leaks(t):
    """what they dream up there drips on the books"""
    r = rng(38); n = 34; T = r.uniform(.8, 1.7, n); q = ((t / T + r.random(n)) % 1.) * T; x = r.uniform(-7.2, 7.2, n); z = np.where(r.random(n) < .6, .86, r.uniform(-5, .4, n)); y0 = YL - r.uniform(.25, 1.1, n); v = 15. * np.maximum(q - .25, 0); y = y0 - .5 * 15. * np.maximum(q - .25, 0) ** 2; e = np.clip(q / .2, .01, 1) * (y > .5); l = .07 + .055 * v; c = ramp(GUM, r.uniform(.4, 1., n)); return pull_(np.stack([x, y + l, z], 1), np.stack([x, y - .05, z], 1), np.maximum(r.uniform(.05, .11, n) * e, 1e-4), seed=38, m=9, col=c, col2=ramp(GUM, r.uniform(.6, 1., n)), h=.8, wob=0.)
IN_ = 96.40; TB = 96.389      # where the last picture of the face ends
@hold
def runs():
    """what the face left on the wall when it fell (sk_H): seen through that lens, so that it can be put before this one stroke by stroke"""
    K = HH.left_(TB); c = HH.lens_(TB); d = K['P'] - np.asarray(c['ro'], F); z = d @ np.asarray(c['cz'], F); f = c['fov']; order = np.argsort((d @ np.asarray(c['cx'], F) / z).mean(1)); K = pick(K, order); U = np.stack([(d @ np.asarray(c['cx'], F)) / (z * f), (d @ np.asarray(c['cy'], F)) / (z * f)], -1)[order]; return K, U.astype(F), (K['w'] / (z[order] * f)).astype(F)
def hung(t, cam, P):
    """every one of them is drawn out thin and becomes the thread something hangs on, in the colour it had"""
    K, U, W = runs(); n = len(U); m = U.shape[1]; k = len(P); j = whose()[0]; r = rng(17); e = np.clip((t - IN_ - .10 * r.random(n)) / .40, 0, 1); e = (e * e * (3 - 2 * e))[:, None]; D = 7.; f = cam['fov']; A = np.asarray(cam['ro'], F) + D * (np.asarray(cam['cz'], F) + U[..., :1] * f * np.asarray(cam['cx'], F) + U[..., 1:] * f * np.asarray(cam['cy'], F))
    B = np.array([(x * .92, 27., z * .9) for x, y, z in P], F)[j]; C = np.array(P, F)[j]; s = np.linspace(.38, 1, m)[None, :, None]; T = B[:, None] * (1 - s) + C[:, None] * s; s_ = clamp((t - IN_) / .16); top = 1 - np.linspace(0, 1, m)[None]; A = A + (top * (.9 * D * f * s_ ** 2) - (1 - top) * (1.1 * D * f * s_))[..., None] * np.asarray(cam['cy'], F)      # it goes on running, and above they are pulled out of the picture
    return new(K, P=(A * (1 - e[..., None]) + T * e[..., None]).astype(F), N=np.broadcast_to(nz(np.asarray(cam['cx'], F) * .42 + np.asarray(cam['cy'], F) * .26 - np.asarray(cam['cz'], F)), K['P'].shape).astype(F), w=np.maximum((W * D * f * (1 - e) + .022 * e) * (1 - ss(IN_ + .42, IN_ + .56, t)), 1e-4).astype(F))
@hold
def whose():
    """(which thread each run goes into, from left to right; the colour each thread has from it)"""
    K, U, W = runs(); n = len(U); X = [d[3][0] for d in DR] + [l[0] for l in LX]; k = len(X); j = np.argsort(X)[np.minimum((np.arange(n) * k) // n, k - 1)]; r = rng(18); return j, np.stack([K['a'][r.choice(np.nonzero(j == m)[0])] for m in range(k)])
def strings(t, q, P):
    """from the ceiling to the thing, and on down to the till"""
    n = len(P); a, b, c = [], [], []
    for i, (x, y, z) in enumerate(P): tx = BX[i % 5][0] + .5 * math.sin(i * 7.); a += [(x * .92, 27., z * .9), (x, y, z)]; b += [(x, y, z), (tx, 1.6, -1.6)]
    pl = 1. if q < 0 else 0.; r = rng(8); w = np.tile([.036, .034], n); w[::2] *= max(ss(IN_ + .36, IN_ + .50, t), .003); C = whose()[1]; ca = np.tile(rgb('#e3120b'), (2 * n, 1)); cb = np.tile(rgb('#ff6a4a'), (2 * n, 1)); ca[::2] = C; cb[::2] = np.clip(C * 1.3 + .05, 0, 1); K = pull_(np.array(a), np.array(b), w, seed=9, m=9, col=ca, col2=cb, h=.5, wob=.0, bow=(.010 * np.sin(t * 47 + np.arange(2 * n) * 1.9) * (pump(t, 2.) + .3)) if q < 0 else 0.)
    if q > 0: top = np.arange(2 * n) % 2 == 0; K = grow(K, np.where(top, np.clip(1 - q / .10, 0, 1), 1.)); K = pick(K, np.ones(len(K['P']), bool))      # they part above, and the red ends run down
    return K
GR_ = 74.
def falls(K, at, q, seed, spin=1.):
    """let go at q = 0; breaks on what lies there"""
    r = rng([seed, 55]); y1 = 1.0 + 1.5 * r.random(); th = math.sqrt(max(2 * (at[1] - y1) / GR_, .01)); u = min(q, th); o = np.array([at[0] * (1 - .10 * u), at[1] - .5 * GR_ * u * u, at[2] + 1.0 * u]); R = rot(spin * u * r.normal() * 5, u * r.normal() * 5, u * r.normal() * 5)[0]; G = turn(K, R, o)
    if q <= th: return G
    e = q - th; n = len(G['P']); c = mid(G) - o; x = 1 - math.exp(-e / .16); return each(G, v=r.normal(size=(n, 3)) * x * 5, t=(nz(c + r.normal(size=(n, 3)) * .6 + np.array([0, .6, .5])) * r.uniform(.6, 7.5, n)[:, None]) * F(x) + np.array([0, -7. * e * e, 0], F), s=max(1 - e / 1.3, .05))
def grey(K, u): g = (K['a'] @ F([.3, .6, .1]))[:, None]; h = (K['b'] @ F([.3, .6, .1]))[:, None]; return K if u <= 0 else new(K, a=K['a'] * (1 - u) + g * u * F(.55), b=K['b'] * (1 - u) + h * u * F(.55))
@scene(IN_, at_(13, 0), wet=False)
class cut:
    def frame(t, c, p):
        q = t - YANK; q_, k = last(T12, t); f = math.exp(-q_ / .08) if k >= 0 else 0.; k = max(k, 0); fy = math.exp(-q / .10) if q > 0 else 0.; pull = ss(YANK - .22, YANK - .02, t); K = [inside(), edge_()] + heap(t); P = []; g_ = ss(0, .35, q)
        cr = warp(cream(), lambda Q: np.stack([Q[..., 0], Q[..., 1] + (.13 * np.sin(.85 * Q[..., 0] - 2.6 * t + .7 * Q[..., 2]) + .07 * np.sin(1.9 * Q[..., 0] + 3.7 * t)) * np.clip(1 - (Q[..., 0] / 8.3) ** 2, 0, 1), Q[..., 2]], -1), 2e-3); K.append(cr if q <= 0 else each(cr, v=rng(2).normal(size=(len(cr['P']), 3)) * F(q * 4), t=np.stack([0 * mid(cr)[:, 0], np.maximum(-.5 * GR_ * np.maximum(q - rng(3).random(len(cr['P'])) * .16, 0) ** 2, .6 - mid(cr)[:, 1]), 0 * mid(cr)[:, 0]], 1)))
        for i, (n, C, s, at, ang, sp) in enumerate(DR):
            sw = .10 * math.sin(t * 1.3 + i * 1.7); D, da, do = puppet(i, min(t, YANK)); o = np.array(at) + do + np.array([sw * 1.6, -.35 * pull, .3 * math.sin(t * 1.1 + i)]); D = turn(D, rot(ang[0] + sp * (t - 100.) + da[0], ang[1] + da[1], ang[2] + sw * .6 + da[2])[0]); P.append(o + [0, .32 * s, 0]); K.append(falls(grey(D, g_), o, q - .012 * i, i) if q > 0 else turn(D, None, o))
        for i in range(5):
            x, y, z, s = LX[i]; qi = t - T12[i]; hit = .22 * math.exp(-max(qi, 0) / .35) * math.sin(max(qi, 0) * 14); sw = .05 * math.sin(t * 1.5 + i * 2.1) + hit; jg = pump(min(t, YANK), 4., 2, .5 * (i % 2)) * ss(.2, .6, qi); o = np.array([x + .06 * math.sin(t + i), y - .4 * pull + .05 * math.sin(t * 1.1 + i) + .24 * jg - .05, z + .12 * swing(t, 4, i * .3)]); D = turn(sign(i, t), rot(sw + .10 * swing(t, 4, i * .23), .4 * hit, .045 * swing(t, 2, i * .5) + .05 * jg * (-1) ** i)[0], (0, 0, 0), s); P.append(o + [0, .42 * s, 0]); K.append(falls(D, o, q - .02 - .02 * i, 40 + i, .6) if q > 0 else turn(D, None, o))
            for t0 in ([T12[i]] + ([98.98, 99.62, 100.02, 103.80] if i == BAD else [])):
                if 0 < t - t0 < .9: sp = chunks(t, t0, (x + .2 * s, y - .3 * s, z + .1), 16, 90 + i, np.stack([NEON[i], rgb('#ffe8c0')]), v=(.6, 3.6), g=11., drag=.6, ax=(.1, .5, .5), spread=1.3, l=(.05, .16), w=(.012, .03), wide=(.6, .1, .1), life=.8); K.append(None if sp is None else new(sp, e=np.full(len(sp['P']), 2.6, F)))
        if q <= 0: K.append(wires())
        for i in range(5):
            qi = t - T12[5 + i]
            if qi < -.04: continue
            u = spring(qi + .04, 26., .52); x0, x1, a = BX[i]; more = .10 * max(qi - .2, 0); B = snake(bill(i), i, t); e4 = bt(t) * 4 - bt(T12[5 + i]) * 4; fed = .038 * (math.floor(max(e4, 0)) + snap(max(e4, 0) % 1., .5, 3.)) * (qi > .2); R = rot(.10 * math.sin(t * 2. + i), .10 + .04 * math.sin(t * 3 + i * 2), -a * 1.2 + .02 * math.sin(t * 2.4 + i))[0]; o = np.array([x0 + (x1 - x0) * .30, .75 - (LEN - .3) * (1 - u) + min(fed, .55), -1.95 + .28 * abs(i - 2)]); K.append(turn(B, R, o))
        for i in range(5): K.append(chunks(t, T12[5 + i], (BX[i][0], 2.3, -1.1), 46, 120 + i, np.stack([YE, rgb('#ffc400'), rgb('#fff9b0'), GR, WH]), v=(3., 9.5), g=17., drag=.5, ax=(0, 1, .35), spread=.55, l=(.05, .11), w=(.07, .13), wide=(.5, .1, .3), life=1.15, spin=9.))      # paid out
        if q < 0: K.append(leaks(t))
        y = YL + .30 + .16 * math.sin(t * 2.6); hx = -2.6 + .62 * (t - 96.5)      # he floats in it on his back
        if q < .02: K.append(fig('swim_back_1', (t - 96.5) * .95, (hx, y, .55), 4.6, rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4'), 'horsehead', yaw=1.57, seed=0, hs=1.7, light=(-.4, .7, .6)))
        else: K.append(fig('fall_back_1', .3 + q, (hx, y - .5 * GR_ * q * q if y - .5 * GR_ * q * q > 1.2 else 1.2, .9), 4.6, rgb('#0a0004', '#2a1020', '#6a4a56', '#b0a0a4', '#f0e8ea'), 'horsehead', yaw=1.2 + q * 3, pitch=q * 4, seed=0, hs=1.7))
        K.append(strings(t, q, P))
        if q > .30: K += [chunks(t, YANK + .34 + .05 * j, (-5 + 2.5 * j, 1.6, .2), 120, 70 + j, np.stack([RD, WH, PK, K0, YE, GR]), v=(3., 17.), g=20., drag=.8, ax=(0, 1, .5), spread=.7, l=(.10, .40), w=(.05, .15), wide=(1.2, .5, .5), life=1.2) for j in range(5)]
        E = path(t, [(96.45, (-3.6, 13.9, 11.8)), (97.5, (-2.2, 12.6, 14.6)), (98.75, (.2, 11.2, 17.0)), (99.35, (1.0, 10.9, 14.4)), (100.05, (1.9, 9.9, 8.8)), (100.50, (.4, 6.9, 7.6)), (101.0, (-2.0, 4.0, 10.6)), (102.2, (-.1, 3.7, 11.9)), (103.30, (1.9, 3.9, 12.0)), (103.86, (0, 9.4, 28.6)), (104.13, (0, 9.0, 27.6)), (105.0, (0, 6.4, 24.))]); A = path(t, [(96.45, (-4.1, 12.7, 0)), (97.5, (-2.4, 11.6, 0)), (98.75, (0, 10.9, 0)), (99.35, (.2, 10.7, 0)), (100.05, (.5, 9.7, -2)), (100.50, (-.5, 5.9, -1)), (101.0, (-1.9, 3.5, 0)), (102.2, (-.2, 3.6, 0)), (103.30, (1.6, 3.7, 0)), (103.86, (0, 8.1, 0)), (104.13, (0, 7.9, 0)), (105.0, (0, 5.6, 0))]); dn = ss(100.2, 100.9, t) * (1 - ss(103.33, 103.86, t)); bl = 1 + .8 * f * (t > T12[5] - .05)
        s_ = clamp((t - IN_) / .145); e_ = t - IN_ - .145; dy = np.array([0, 13. * (1 - s_) ** 2 - (.55 * math.exp(-e_ / .10) * math.sin(e_ * 22) if e_ > 0 else 0), 0]); E, A = E + dy, A + dy      # one comes down along the paint and there it stands
        gulp = clamp((t - 104.60) / .36) ** 2.3; E = E + (np.array([.4, 1.9, 2.6]) - E) * gulp; A = A + (np.array([0, 1.1, -1.6]) - A) * gulp; off = ss(104.74, 104.94, t)      # and in the end into the heap, and there the light goes out
        li = [lit(i, t) * (.90 + .32 * pump(t, 3.)) for i in range(5)]; tube_ = (1. if t > 100.62 or (t > 100.50 and (t * 1000) % 70 < 30) else .0) * (1 + .05 * math.sin(t * 260)) * (1. if q < .42 else (.25 if int(t * 26) % 2 else .9) * (q < .72)); wh = ss(103.0, 103.5, t)
        if tube_ > 0 or q > 0: tb = pull_((-3.3, 6.35, .55), (3.3, 6.35, .55), .10, seed=3, m=9, col=rgb('#e8fff0'), h=.9, wob=0.); tb['e'][:] = 3.2 * tube_; K.append(tb if q < .1 else turn(tb, rot(0, 0, min(q - .1, .5) * 1.1)[0], (0, -9 * max(q - .1, 0) ** 2, 0), at=(-3.3, 6.35, .55)))
        n1 = (li[0] + li[1] + li[2]) / 3; n2 = (li[3] + li[4]) / 2
        L = [lamp((-3.6, 14.4, 2.6), to=(-3.0, 9.0, -3.2), w=4.4, h=1.1, e=np.array([1., .38, .07]) * 20 * n1, mir=0), lamp((4.2, 14.4, 2.6), to=(3.4, 9.0, -3.2), w=3.0, h=1.1, e=np.array([1., .20, .74]) * 26 * n2, mir=0), lamp((0, 12.6, 4.6), to=(0, 6.8, 1.), w=6., h=.6, e=np.array([1., .62, .60]) * 7 * (n1 * .6 + n2 * .4), mir=0),
             lamp((0, 6.15, .9), to=(0, 1.0, -.6), w=3.3, h=.25, e=np.array([.86, 1., .80]) * 46 * tube_ * (1 + .25 * f * (t > T12[5] - .05)), mir=0), lamp((0, 5.4, 7.), to=(0, 3.2, 0), w=2.6, h=.3, e=np.array([.90, 1., .84]) * 15 * tube_, mir=0), lamp((0, 5.6, -5.5), to=(0, 3, 0), w=3., h=.6, e=np.array([1., .10, .10]) * 24 * bl * tube_, mir=0),
             key((-10., 21., 15.), (0, 10, -2), 400 * (1 - .97 * off) * (1 - .45 * dn) * (1 - .35 * g_) * (1 + 1.2 * fy), .8), lamp((9., 13., 13.), to=(0, 9, -2), w=2.2, h=2.2, e=np.array([1., .86, .88]) * 2.6 * (1 - .5 * dn), mir=0)]
        d = float(np.linalg.norm(E - A)); cam = shook(rolled(look(E, A, fov=42., ap=.03 * (1 - .8 * gulp), fd=max(d - 1., 1.2)), -7 * (1 - ss(96.4, 98.6, t)) + 24 * gulp), shake(t, [YANK, YANK + .42], a=.35) + shake(t, T12[5:], a=.05))
        if t < IN_ + .57: K.append(hung(t, cam, P))
        return dict(cam=cam, lamps=L, ink=[k_ for k_ in K if k_ is not None and len(k_['P'])], bg=(.80 * (1 - off), .79 * (1 - off), .77 * (1 - off), .16), far=(160., 14.), vig=.18, halo=(.26, .20, 0.))
