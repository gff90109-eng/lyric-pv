# -*- coding: utf-8 -*-
"""10.4 - 18.83: a race through the paint towards what everybody wants"""
from stage import *
import splash as SP
S = begin(); SEA = Sea(seed=2); T3 = [at_(3, i) for i in range(7)]; FILL = [17.27, 18.07, 18.33, 18.60]
WATER = rgb('#180430', '#560a62', '#b80a52', '#f0281c', '#ff8418', '#ffe070'); GLIT = np.stack([rgb('#fff0a0'), rgb('#ffd040'), rgb('#ffffff'), rgb('#ff9a20')]); SKY = rgb('#fff6c8', '#ffd22a', '#ff9410', '#f8480c', '#dc1428', '#9a0a4e', '#4a0a56')
HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4')
HD = ['david', 'lion_head', 'skull2', 'bull_head', 'horsehead', 'Television_01', 'grotesque', 'horned', 'old_gas_mask']; HR = {'horsehead': rot(math.pi / 2)[0], 'grotesque': rot(-.5)[0], 'david': rot(-.3)[0]}
@hold
def rays_(n=2300): r = rng(31); return r.random(n) * 6.283, r.random(n), r.uniform(.6, 1.4, n), r.normal(size=n), r.normal(size=n)
def sunny(t, at, eye, R, go=.10, k=1., far_=9., e0=1.0, hot=0.):
    """strokes that pour out of the sun and grow as they come (at: its middle, R: how big)"""
    a, u, l, j, j2 = rays_(); ph = (u + go * t) % 1.; rr = np.exp(ph * math.log(far_)) * R * .98; z = nz(np.asarray(eye, F) - np.asarray(at, F)); x = nz(np.cross(np.array([0, 1., 0]), z)); y = np.cross(z, x); a = a + .05 * j2 + .10 * np.sin(rr / R * 1.3 + t * .4); ln = rr * .46 * l; w = rr * .062 * l * (1 + .3 * hot); f = lambda s: (np.asarray(at, F) + (np.cos(a + s * .06)[:, None] * x + np.sin(a + s * .06)[:, None] * y) * (rr + s * ln)[:, None]); P = np.stack([f(s) for s in np.linspace(-.5, .5, 5)], 1) + z * (np.log(rr / R + 1e-6) * .10 * R + j * .02 * R)[:, None, None]; q = np.log(np.maximum(rr / R, 1)) / math.log(far_); A = ramp(SKY, q * 1.05 + j * .05 - hot * .22); B = ramp(SKY, q * 1.05 + j2 * .10 - hot * .22); fade = np.clip(ph / .06, 0, 1) * np.clip((1 - ph) / .05, 0, 1); return ink(P.astype(F), z, (w * fade + 1e-4)[:, None] * np.linspace(.75, 1.15, 5)[None], h=.26, a=A, b=B, seed=5, g=.35, e=np.clip(e0 * (1 - q * 1.05), .09, 9) * k)
def disc(at, eye, R, t, e=1.5, n=560):
    """the sun itself, stirred"""
    r = rng(6); rr = R * np.sqrt(np.linspace(.0004, 1, n)) * .97; a = np.arange(n) * 2.39996 + t * .5 * (1.3 - rr / R); z = nz(np.asarray(eye, F) - np.asarray(at, F)); x = nz(np.cross(np.array([0, 1., 0]), z)); y = np.cross(z, x); s = np.linspace(-.5, .5, 5)[None] * (R * .34 / (rr + .12 * R))[:, None]; aa = a[:, None] + s; P = np.asarray(at, F) + (np.cos(aa)[..., None] * x + np.sin(aa)[..., None] * y) * rr[:, None, None] + z * (r.random(n) * .05 * R)[:, None, None]; return ink(P.astype(F), z, R * r.uniform(.05, .10, n), h=.3, a=any_of(rgb('#fffbe0', '#fff0a0', '#ffe060', '#ffffff'), n, r), b=any_of(rgb('#ffd23a', '#ffb020', '#fff6c8'), n, r), seed=7, e=e, g=.4)
PET = [(6, 1.05, .62, ('#ffa030', '#ff6a14'), ('#ff3014', '#f0141e'), '#8a0420'), (7, 1.50, .74, ('#ff5a96', '#ff2f6e'), ('#e00a48', '#ff1c50'), '#6e0236'), (8, 1.95, .86, ('#ff48bc', '#f41c9c'), ('#b00a80', '#d40c66'), '#4c0452'), (10, 2.45, .92, ('#a824dc', '#7c16c0'), ('#420a7c', '#5e0c92'), '#1a0440')]      # how many, how long, how wide, tip, root, shade
def bloom(at, eye, R, o, t, e=.40):
    """what the sun is when it opens: petals like wet paper, and a hole for a heart (o: 0 shut, 1 wide open)"""
    z = nz(np.asarray(eye, F) - np.asarray(at, F)); x = nz(np.cross(np.array([0, 1., 0]), z)); y = np.cross(z, x); O = []
    for l, (n, ln, wd, tip, base, dk) in enumerate(PET):
        q = clamp(o * 1.8 - .20 * l); q = spring(q * .85, 5.5, .60) if q > 0 else 0.
        if q <= .01: continue
        r = rng(60 + l); m = 13; a = (np.arange(n) + .5 * (l % 2) + r.normal(size=n) * .12) / n * 6.283 + t * .05 * (-1) ** l; a = np.repeat(a, m); k = len(a); v = np.tile(np.linspace(-1, 1, m), n) + r.normal(size=k) * .05; L = np.repeat(R * ln * r.uniform(.88, 1.12, n), m) * (1 - .16 * np.abs(v) ** 2.4 + r.normal(size=k) * .05); th = (1.46 - .10 * l) * q + .06; ph = np.repeat(r.uniform(0, 6.28, n), m); br = 1 + .035 * math.sin(t * 5.2 + l)
        def f(s0, s1):
            s = s0 + (s1 - s0) * np.linspace(0, 1, 9)[None]; g_ = .70 * max(th, 1e-3); st = (math.cos(.30 * th) - np.cos(th * .30 + g_ * s)) / g_; ct = (np.sin(th * .30 + g_ * s) - math.sin(.30 * th)) / g_; w = wd * np.sin(np.pi * np.clip(.07 + .70 * s, 0, 1)) ** .75 * (.30 + .70 * q); u = np.cos(a)[:, None] * x + np.sin(a)[:, None] * y; sd = -np.sin(a)[:, None] * x + np.cos(a)[:, None] * y; cr = .055 * np.sin(v[:, None] * 7 + ph[:, None] + s * 3) * s + .16 * v[:, None] ** 2 * s
            P = np.asarray(at, F) + u[:, None] * (R * .16 + st * L[:, None] * br)[..., None] + sd[:, None] * (v[:, None] * w * R * ln * .62)[..., None] + z * ((ct * .42 + cr) * L[:, None] + R * (.42 - .11 * l))[..., None]; return P, u, sd
        for (s0, s1), C, ee in (((0., .52), base, .55), ((.40, 1.), tip, 1.)):
            P, u, sd = f(s0, s1); T = np.gradient(P, axis=1); N = nz(np.cross(np.broadcast_to(sd[:, None], T.shape), T)); N = N * np.sign((N @ z).mean() + 1e-9); sh = np.clip(.74 + .42 * (N[:, 4] @ y) + .24 * np.sin(v * 6 + ph), 0, 1.15)[:, None]; c0, c1, cd = rgb(C[0]), rgb(C[1]), rgb(dk); mx = r.random(k)[:, None]; edge = (np.abs(v) > .87)[:, None]; tone = lambda m: np.where(edge, cd * F(.42), cd + ((c0 * m + c1 * (1 - m)) - cd) * sh)      # shade changes the hue, it does not add black
            O.append(ink(P.astype(F), N.astype(F), np.full(k, R * ln * wd * .62 * 2 / m * .74)[:, None] * np.linspace(.85, 1.1, 9)[None], h=.24, a=tone(mx), b=tone(1 - mx), seed=70 + l, g=.22, e=e * ee * (1.35 - .16 * l)))
    h = ss(.42, 1.35, o)
    if h > 0:      # the heart
        rh = R * (.10 + .52 * h); n = 150; r = rng(91); rr = rh * np.sqrt(np.linspace(.0006, 1, n)); a = np.arange(n) * 2.39996 - t * 1.6 * (1.4 - rr / rh); s = np.linspace(-.5, .5, 9)[None] * (rh * .9 / (rr + .12 * rh))[:, None]; aa = a[:, None] + s; P = np.asarray(at, F) + (np.cos(aa)[..., None] * x + np.sin(aa)[..., None] * y) * rr[:, None, None] + z * (R * .46 + .02 * R * r.random(n))[:, None, None]; O.append(ink(P.astype(F), z, rh * r.uniform(.07, .13, n), h=.3, a=rgb('#030203'), b=rgb('#0e0508'), seed=92, g=.2, e=.0)); s = np.linspace(-1, 1, 9)[:, None] * rh * .30; O.append(pull_(np.asarray(at, F) + y * s - x * rh * .34 + z * R * .49, np.asarray(at, F) + y * s + x * rh * .34 + z * R * .49, rh * .06, seed=94, m=7, face=z, col=rgb('#030203'), h=.3))
        n = 170; a = np.arange(n) / n * 6.283 + r.normal(size=n) * .03 + t * .1; l0 = rh * r.uniform(.90, 1.04, n); l1 = l0 + R * (.10 + .30 * r.random(n) ** 2) * (.5 + .5 * h) * (1 + .12 * np.sin(t * 9 + a * 5)); d = np.cos(a)[:, None] * x + np.sin(a)[:, None] * y; lift = z * (R * .50); O.append(pull_(np.asarray(at, F) + d * l0[:, None] + lift, np.asarray(at, F) + d * l1[:, None] + lift * 1.12, R * r.uniform(.006, .016, n), seed=93, m=9, face=z, col=any_of(rgb('#fffaf0', '#fffaf0', '#ffb8a0'), n, r), h=.5, e=1.5))
    return O
# ---- the pack
@hold
def runner(i): r = rng([i, 3]); return dict(x=(i - 4) * 1.95 + r.normal() * .3, z0=r.uniform(-3.2, 3.2), v=r.uniform(-.4, .4), f=r.uniform(1.25, 1.7), ph=r.random() * 3.4, clip=['swim_free_1', 'swim_fly_1', 'swim_free_2'][i % 3], C=HRP if i == 4 else [BLOOD, BWR_, ACID, FIRE, INKY][i % 5])
BWR_ = rgb('#0a0405', '#2a1210', '#7a4a3a', '#e8d8c0', '#fff6e4', '#ffffff')
def zrun(i, t): q = runner(i); return q['z0'] + q['v'] * (t - 12.) * 1.0 + 1.3 * math.sin(.9 * t + i * 1.7)
def wake_(t, V, sgn):
    X = np.array([runner(i)['x'] for i in range(9)], F); Z = np.array([sgn * (V(t) + zrun(i, t)) for i in range(9)], F)
    def f(x, z):
        y = 0 * x; fo = 0 * x
        for a, b in zip(X, Z): dx = x - a; dz = (z - b) * -sgn; r2 = dx * dx + dz * dz; bow = np.exp(-r2 / .42); arm = np.exp(-((np.abs(dx) - .10 - .36 * np.maximum(dz, 0)) / .22) ** 2) * (dz > 0) * np.exp(-dz / 3.4); y = y + .20 * bow + .22 * arm; fo = np.maximum(fo, .55 * np.exp(-r2 / .5) + .45 * arm)
        return y, fo
    return f
V0 = 6.5
def pack(t, V, sgn, light, eye, who=range(9), size=2.9, lvl=1, deep=-.16):
    """everybody swimming towards sgn*z"""
    O = []
    for i in who:
        q = runner(i); at = np.array([q['x'], swell(WAVES, q['x'], sgn * (V(t) + zrun(i, t)), t) - deep, sgn * (V(t) + zrun(i, t))]); hd = HD[i]; bob = .10 * math.sin(t * 7 + i); J, L = act(q['clip'], q['ph'] + t * q['f'] * 1.7, at=at + [0, bob, 0], size=size, yaw=0. if sgn > 0 else math.pi, pitch=-.10); J = chin_up(J, (0, 0, sgn), size); L = (0, .12, sgn); O.append(MAN(J, L, size, q['C'], light=light, head=hd, hs=1.75, hR=HR.get(hd), seed=i, lvl=lvl, hup=.02)); hp = J[0, HEAD]
        src = lambda tb, i=i, q=q, hp=hp: np.stack([np.full(len(tb), q['x']) + .25 * np.sin(tb * 31), np.full(len(tb), hp[1] - .22), np.array([sgn * (V(b) + zrun(i, b)) for b in tb]) + sgn * .30], 1); O.append(spray_(src, t, eye, rate=95, life=.62, v=(.8, 3.4), up=(1.2, 4.6), w=(.012, .05), col=np.stack([WH, rgb('#ffe9b0'), rgb('#ff9a40'), rgb('#ffd0a0')]), seed=i, back=(0, 0, sgn * V0 * .45)))
    return O
SUNL = lambda at, k=1., c=(1., .52, .16): lamp(at, to=(0, 0, 0), w=1.2, h=1.2, e=np.array(c) * 900. * k, mir=0, hard=1)
@hold
def w3(i, C1, C2, h=.22, wild=.7): return finer(glyph(word(3, i), 41 + i, a=C1, b=C2, h=h, wild=wild), 9)
def rise(G, q, at, size, face, up0=1.0, seed=0, d=.26):
    """a character comes up out of the water, dripping into place"""
    R, o = frame(at, face); r = rng(seed); n = len(G['P']); u = np.clip((q + .05) / (d * r.uniform(.7, 1.25, n)), 0, 1); s = 1 - (1 - u) ** 3; k = np.sin(np.pi * np.clip(u, 0, 1)) * .10; return turn(each(G, t=np.stack([0 * s, -(1 - s) * up0 + k, 0 * s], 1)), R, o, size)
@scene(10.4, 11.8, wet=False)
class faces:      # what the vat threw at the glass runs off it, and behind it is the sea it was all along. they come at us, the sun is behind us
    def frame(t, c, p):
        V = lambda q: V0 * q; z = V(t) + 6.9 - 1.9 * ss(10.4, 11.8, t); q = t - 10.4; E = np.array([-1.4 + 1.9 * q, 0, z]); E[1] = 2.05 + 1. * float(swell(WAVES, np.array([E[0]]), np.array([z]), t)[0]); K = pack(t, V, 1, (.25, .55, .8), E) + [pick(k, (np.linalg.norm(k['P'] - E.astype(F), axis=2) - 1.5 * k['w']).min(1) > 1.0) for k in SEA(t, E, (0, -1), WATER, sun=(0, 1), wake=wake_(t, V, 1), lum=.34, W=WAVES)] + [dome(E, (0, -1), rgb('#ff7a1c', '#f0301e', '#c00c4a', '#6a0a62', '#2a0846'), seed=3, lum=lambda x, u: u * 1.15, slope=.22, e=.05, wide=260., n=1400)]
        for i, (x, s) in enumerate(((-3.7, 5.6), (3.6, 5.6))): qq = t - T3[i]; K.append(rise(w3(i, rgb('#ffe9a8'), rgb('#ffb030')), qq, (x, 4.3, V(t) - 6.0), s, (0, .0, 1), 1.4, i)) if qq > -.06 else 0
        op = ss(10.36, 10.62, t); f = 1 + .9 * max(math.exp(-(t - T3[0]) / .08) if t > T3[0] else 0, math.exp(-(t - T3[1]) / .08) if t > T3[1] else 0); L = [lamp((2.5, 5.5, z + 9), to=(0, 0, z - 6), w=.8, h=.8, e=np.array([1., .62, .26]) * 760 * (f * op + .015), mir=0, hard=1), bar((-6, 2.5, z), (0, 0, z - 6), .3, 3., 5. * op + .1), bar((0, 6., z - 2), (0, 0, z - 6), 6., .3, 4. * op + .1)]; cam = shook(rolled(look(E, (.25 * math.sin(2 * t), 1.95, V(t) - 1.), fov=56., ap=.014, fd=1.45 + 4.95 * ss(10.42, 10.66, t)), 5 * math.sin(1.4 * t)), shake(t, T3[:2], a=.07)); w_ = SP.wash(cam, t, WATER, open_=10.37, od=.32, src=(.05, -.30), n=150, seed=3, scale=1.0, since=9.60)
        if w_ is not None: g_ = F(.86 / (1 + 7. * op)); w_['a'] = w_['a'] * g_; w_['b'] = w_['b'] * g_; K.append(w_); L.append(SP.glow(cam, 1 - .55 * op))
        return dict(cam=cam, lamps=L, ink=K, bg=(.05, .005, .008, .8), far=(300., 14.), floor=(-1.7, 1., 1., 0., RED), pal=dict(p3=(.30, .012, .010)), ex=1.05, vig=.15 + .10 * op)
GATE = 11.8 + 2.75; ZG = lambda: 0.
@scene(11.8, T3[3], wet=False)
class gate:      # along the race, from the last to the first, and through
    def frame(t, c, p):
        V = lambda q: V0 * (q - GATE); q = t - 11.8; u = ss(0, 1.5, q); back = 5.6 - 2.2 * u; E = np.array([7.4 * (1 - u) ** 1.3 + .3, 0, -(V(t)) + back + 1.2]); E[1] = 1.15 + .7 * u + .6 * float(swell(WAVES, E[:1], E[2:], t)[0]); sun = np.array([0, 20., E[2] - 120.]); A = np.array([1.2 * (1 - u), 1.1 + 2.1 * u, -V(t) - 3. - 9 * u]); K = pack(t, V, -1, (0., .45, -.9), E) + SEA(t, E, (0, -1), WATER, sun=(0, -1), glit=GLIT, wake=wake_(t, V, -1), lum=.30) + [sunny(t, sun, E, 24., go=.13, far_=30.), disc(sun, E, 25., t)]
        qq = t - T3[2]; G = rise(w3(2, K0, rgb('#5a0610'), .2, .5), qq, (0, 5.0, -5.), 11.5, (0, 0, 1), 1.0, 3, .34); b = ss(.9, -.6, E[2] + 5. - 1.2)
        if b > 0: G = burst2(G, b, np.array([0, 2.2, -5.]))
        K.append(G); f = 1 + 1.0 * math.exp(-qq / .08); L = [lamp((0, 13., E[2] - 27), to=(0, 0, E[2] - 3), w=2., h=2., e=np.array([1., .56, .16]) * 1500 * f, mir=0, hard=1, cone=80), lamp((-3., 6., E[2] + 3), to=(0, 1, E[2] - 5), w=2., h=2., e=np.array([1., .35, .30]) * 7, mir=0), bar((5., 3., E[2] - 1), (0, 0, E[2] - 4), .2, 3., 5.)]; return dict(cam=shook(rolled(look(E, A, fov=58., ap=.012, fd=5.), -7 * (1 - u)), shake(t, [T3[2], GATE + .45], a=.07)), lamps=L, ink=K, bg=(.05, .004, .008, .8), far=(1400., 14.), floor=(-.75, 1., 1., 0., RED), pal=dict(p3=(.30, .012, .010)), ex=1., vig=.25)
def burst2(G, b, at): r = rng(3); c = mid(G) - np.asarray(at, F); n = len(c); d = c * np.array([1, 1, 0], F); d = d / (np.linalg.norm(d, axis=1, keepdims=True) + .3); return each(G, v=r.normal(size=(n, 3)) * F(1.4 * b), t=d * F(3.6 * b) + np.array([0, 0, 2.], F) * F(b))
@scene(T3[3], 18.85, wet=False)
class want:      # the thing itself
    def frame(t, c, p):
        V = lambda q: V0 * (q - T3[3]); q = t - T3[3]; H = T3[3:7] + FILL; push = sum(d * spring(t - f, 22., .6) for f, d in zip(FILL, (2.2, 2.6, 3.2, 5.))); fq, fi = last(FILL, t); E = np.array([0., 0, -V(t) + 6.2 - push * .55]); E[1] = 1.55 + .25 * ss(0, 1.2, q) + .12 * push + .5 * float(swell(WAVES, E[:1], E[2:], t)[0]); D = 62.; o = clamp((t - T3[6] + .03) / 1.55); R_ = 13.5 + 1.2 * q + 1.5 * push; sun = np.array([0, 13.5 + .15 * push, E[2] - D]); hot = .55 * o + (.35 * math.exp(-fq / .1) if fi >= 0 else 0) + .10 * push / 13; K = SEA(t, E, (0, -1), WATER, sun=(0, -1), glit=GLIT, wake=wake_(t, V, -1), lum=.30 + .1 * o) + pack(t, V, -1, (0., .45, -.9), E, who=[1, 2, 3, 4, 5, 6, 7]) + [sunny(t, sun, E, R_, go=.10 + .06 * o, hot=hot, far_=8.), disc(sun, E, R_ * 1.06, t)] + (bloom(sun + np.array([0, 0, 3.]), E, R_ * .80, o, t) if o > 0 else [])
        X = [(-6.6, 8.0, 8.6), (6.6, 8.2, 8.6), (-5.3, 9.6, 10.6), (5.4, 9.4, 10.6)]
        for i in range(4):
            qq = t - T3[3 + i]
            if qq < -.06: continue
            x, y, s = X[i]; bl = ss(18.33, 18.62, t); G = rise(w3(3 + i, K0, rgb('#3a0408'), .2, .45), qq, (x, y, E[2] - 20. + push * .5), s, (0, 0, 1), 1.2, 9 + i); G = suck(G, t - T3[5] + .10, sun, i, .34) if i < 2 else (G if t < FILL[0] else new(G, a=np.broadcast_to(rgb('#fffaf0'), G['a'].shape).copy(), b=np.broadcast_to(rgb('#e6d8e4'), G['b'].shape).copy(), e=np.full(len(G['P']), .42 + 1.0 * math.exp(-(t - FILL[0]) / .10), F))); K.append(burst2(G, bl, (0, 9., E[2] - 20)) if bl > 0 else G)
        f = 1 + (1.1 * math.exp(-fq / .08) if fi >= 0 else 0) + .5 * max([math.exp(-(t - h) / .07) if t >= h else 0 for h in T3[3:7]]); L = [lamp((0, 13., E[2] - 27), to=(0, 0, E[2] - 3), w=2., h=2., e=(np.array([1., .58, .17]) * (1 - ss(.25, .9, o)) + np.array([1., .20, .55]) * ss(.25, .9, o)) * 1500 * f, mir=0, hard=1, cone=80), lamp((-3., 6., E[2] + 3), to=(0, 1, E[2] - 5), w=2., h=2., e=np.array([1., .3, .32]) * 8, mir=0)]; end = ss(18.60, 18.80, t); return dict(cam=shook(look(E, np.array([0, 5.6 + 1.6 * o + .4 * push, E[2] - 20]) * (1 - ss(18.36, 18.68, t)) + (sun - (sun - E) * .68) * ss(18.36, 18.68, t), fov=62. - 10 * o - 1.4 * push - 20. * ss(18.52, 18.80, t) ** 1.6, ap=.01, fd=16.), shake(t, H, a=.05)), lamps=L, ink=K, bg=(.05, .004, .008, .8), far=(300., 14.), floor=(-.75, 1., 1., 0., RED), pal=dict(p3=(.30, .012, .010)), ex=1. - .5 * end, vig=.25, fade=1 - ss(18.76, 18.83, t))
