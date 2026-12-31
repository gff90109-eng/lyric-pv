# -*- coding: utf-8 -*-
"""18.85 - 35.62: the riff. one head that is somebody else after every blow, then five, nine, a vat full of them; then nine boxes that go off one by one"""
from gang import *
from moves import bt, pump, swing, squash
from puffer import fish
import props
S = begin(); a0, a1 = 18.85, 35.62; H = [h for h in C_.snare if 19 < h < 35]; KK = [k for k in C_.kick if 19 < k < 35]; TM = [34.11, 34.52, 34.64, 34.78, 34.92, 35.04, 35.30, 35.42]; NH = 3000
def lit_(at, f=1., C=(1., 1., 1.), rim=(1., .1, .06), s=1.): at = np.asarray(at, float); return [key(at + np.array([-3.6, 4.2, 5.2]) * s, at, np.array(C) * 430 * f * s * s, .35 * s), lamp(at + np.array([4.2, 1.6, -3.4]) * s, to=at, w=.3 * s, h=1.5 * s, e=np.array(rim) * 110 * f, mir=0, hard=1), lamp(at + np.array([-4.4, .6, -3.]) * s, to=at, w=.3 * s, h=1.5 * s, e=np.array(rim) * 70 * f, mir=0, hard=1), bar(at + np.array([0, 4.6, 2.]) * s, at, 3. * s, .25 * s, 6.), bar(at + np.array([-5., .4, 2.5]) * s, at, .2 * s, 2.6 * s, 6.)]
# ---- one head, somebody else after every blow
ONE = ['lion_head', 'skull2', 'goethe', 'david', 'horned']; BG = [rgb('#050506'), rgb('#f01a08'), rgb('#ffd400'), rgb('#f2eee4'), rgb('#e8107a')]; HR_ = [np.stack([RD, OR, K0]), np.stack([K0, K0, WH]), np.stack([K0, RD, K0]), np.stack([K0, GR, K0, WH]), np.stack([K0, K0, VI])]
P1 = H[:5]
@scene(a0, H[4], wet=False)
class one:
    def frame(t, c, p):
        q, i = last(H, t); k = i + 1; th, f = bang(t, H, small=KK); N0 = ONE[max(i, 0)] if i >= 0 else 'lion_head'; at = np.array([0, 0, 0.])
        def pose(x): a, g = bang(x, H, small=KK); return head_at(a, (0, .15 - .20 * a, .55 * max(a, 0)), yaw=.16 * math.sin(x * 2.98 + 1), roll=.10 * math.sin(x * 2.98))
        R, o = pose(t)
        if i < 0:      # out of the dark, stroke by stroke
            B = who('lion_head'); n = len(B['P']); r = rng(5); u = np.clip((t - a0 + .1) / .55 * 1.7 - r.random(n) * .7, 0, 1); u = 1 - (1 - u) ** 3; c0 = mid(B); G = each(B, v=r.normal(size=(n, 3)) * (1 - u)[:, None] * 2.4, t=np.stack([r.normal(size=n) * 2.4, -2.6 - 2. * r.random(n), r.normal(size=n) * 1.5 + 1.], 1) * (1 - u)[:, None], s=.4 + .6 * u)
        else: G = who(ONE[i]) if i == 0 else shatter(who(ONE[i - 1]), who(ONE[i]), q, seed=i, out=1.0)
        E = np.array([.35 * math.sin(t * .9), -.28, 3.65 - .55 * f + .12 * math.sin(t)]); K = [turn(G, R, o, 2.0)]; K.append(hair(pose, t, 2.0, E, HR_[max(i, 0)], 380 if i >= 0 else 1, 1.35, seed=7)); K.append(pow_((0, .3, .4), q, np.vstack([LOOKS[ONE[max(i, 0)]][0][2:5], [WH]]), 330, seed=i + 3, s=1., eye=E) if i >= 0 else None); b = BG[i] if i >= 0 else BG[0]
        cam = look(E, (0, .02, 0), fov=44., ap=.018, fd=3.0); return dict(cam=shook(rolled(cam, (-1) ** k * 4. * math.exp(-q / .3) if i >= 0 else 0), shake(t, H, a=.07)), lamps=lit_((0, 0, 0), (1. + 1.0 * f) if i >= 0 else .8 * ss(a0, a0 + .5, t), rim=[(1., .1, .06), (1., .95, .9), (1., .2, .1), (.2, 1., .5), (1., .8, .1)][max(i, 0)]), ink=[k for k in K if k is not None], bg=(*b, .55), far=(60., 12.), vig=.25)
# ---- round and round it, in the dark
TWO = ['horned', 'grotesque', 'Television_01', 'marble_bust_01', 'lion_head']
TC = [np.stack([RD, RD, WH, K0]), np.stack([WH, WH, K0, RD]), np.stack([YE, OR, OR, K0]), np.stack([MG, PK, WH, VI])]
def turned(x):
    a = 0.
    for m, h in enumerate(H[4:8]): a += (-1) ** m * 3.0 * (1 - math.exp(-max(x - h, 0) / .30)) + (-1) ** m * .9 * max(x - h, 0) * (x < (H[4:8] + [99])[m + 1]) + ((-1) ** m * .9 * ((H[4:8] + [99])[m + 1] - h) if x >= (H[4:8] + [99])[m + 1] else 0)
    return a
@scene(H[4], H[8], wet=False)
class two:
    def frame(t, c, p):
        q, i = last(H[:8], t); j = i - 4; q0 = t - H[4]; f = math.exp(-q / .09); sg = (-1) ** j; E = np.array([.25 * math.sin(q0 * 1.7), .15 * math.cos(q0 * 1.3), 5.1 - 1.35 * ss(0, 4.2, q0) - .6 * f]); roll_ = sg * (.62 * math.exp(-q / .30) * math.cos(q * 6.) + .10 * math.sin(q * 5)); R = rot(.18 * math.sin(q0 * 2.1), -.12 + .25 * f)[0] @ rot(0., 0., roll_)[0]; at = np.array([0, 0, .28 + .55 * f]); G = shatter(who(TWO[j]), who(TWO[j + 1]), q, seed=i, out=.75)
        K = [turn(G, R, at, 1.85), swirl(turned, t, 2.0, (0, 0, -.1), TC[j], 640, (.8, 2.5), lag=.036, seed=5, w=.034), swirl(turned, t, 2.0, (0, 0, -.55), np.stack([K0, K0, rgb('#26262c')]), 260, (1.4, 3.0), lag=.044, seed=6, w=.05), pow_((0, 0, .5), q, TC[j], 420, seed=i + 20, v=(2, 12), eye=E, up=0.)]; ang = [(-4.2, 3.4, 4.6), (4.4, 2.6, 4.4), (-3.8, -2.8, 4.8), (4.0, 3.6, 4.)][j % 4]
        L = [key(ang, (0, 0, 0), 560 * (.8 + 1.5 * f), .35), lamp((0, 4.6, -2.2), to=(0, 0, 0), w=2., h=.3, e=np.array([1., .12, .06]) * 90 * (.8 + f), mir=0, hard=1), bar((-5, 1, 3.5), (0, 0, 0), .2, 3., 7.), bar((5, 1, 3.5), (0, 0, 0), .2, 3., 7.), bar((0, 5., 3.), (0, 0, 0), 3., .2, 6.)]; return dict(cam=shook(rolled(look(E, (0, 0, 0), fov=50., ap=.02, fd=float(E[2] - .5)), -sg * 9 * math.exp(-q / .4)), shake(t, H, a=.07)), lamps=L, ink=[k for k in K if k is not None], bg=(.004, .004, .005, 1.), far=(60., 12.), vig=.3)
# ---- a whole row of them, all different
ROW = [('skull2', 0., 0., 0.), ('lion_head', -2.25, -1.3, .2), ('bull_head', 2.25, -1.3, .2), ('Television_01', -1.35, -3.2, 2.3), ('david', 1.35, -3.2, 2.3), ('horned', -4.6, -3.0, .9), ('goethe', 4.6, -3.0, .9), ('grotesque', -3.9, -5.4, 3.6), ('old_gas_mask', 3.9, -5.4, 3.6)]
@scene(H[8], H[11], wet=False)
class many_:
    def frame(t, c, p):
        q, i = last(H, t); j = min(i - 8, 4); q0 = t - H[8]; back = [0., 1.9, 3.0, 3.1, 3.1, 3.1]; z = back[j] + (back[min(j + 1, 5)] - back[j]) * 0 ; zp = back[max(j - 1, 0)]; z = zp + (z - zp) * spring(q, 16., .7); E = np.array([.4 * math.sin(t * .8), -.35 + .05 * z, 3.5 + z]); show = [1, 5, 9][min(j, 2)]; K = []; f = math.exp(-q / .09)
        for m, (n, x, zz, yy) in enumerate(ROW[:show]):
            new_ = m >= ([1, 5, 9][j - 1] if j else 0); u = snap(q, .16, 3.) if new_ and j else 1.; ph = 0.
            def pose(x_, x=x, zz=zz, m=m, u=u, yy=yy): a, g = bang(x_, H, dn=.72, small=KK); return head_at(a, (x, yy + .15 - .2 * a - 3.2 * (1 - u), zz + .5 * max(a, 0)), yaw=-x * .045 + .13 * math.sin(x_ * 2.98 + m), roll=.12 * math.sin(x_ * 2.98 + m) * (-1) ** m)
            R, o = pose(t); K.append(turn(who(n) if m < 3 else pick(who(n), slice(0, None, 2)) if False else who(n, 2000), R, o, 2.05)); K.append(hair(pose, t, 2.05, E, np.stack([K0, K0, RD]) if m % 2 == 0 else np.stack([K0, WH, K0]), 260 if m < 3 else 150, 1.15, seed=20 + m, w=.03 if m < 3 else .04)); K.append(pow_((x, yy + .3, zz + .5), q, np.stack([RD, K0, WH, OR]), 120, seed=i * 9 + m, eye=E))
        b = [rgb('#ffcf00'), rgb('#f4f0e6'), rgb('#f01a08'), rgb('#ffcf00'), rgb('#f4f0e6')][min(j, 4)]; return dict(cam=shook(rolled(look(E, (0, .10 + .30 * z, -1.5), fov=50., ap=.02, fd=3.2 + z), (-1) ** j * 3 * math.exp(-q / .3)), shake(t, H, a=.08)), lamps=lit_((0, 0, -1.), .62 * (1 + .7 * f), s=1.7, rim=np.array((1., .3, .1)) * 2.2), ink=[k for k in K if k is not None], bg=(*b, .5), far=(80., 14.), vig=.22)
# ---- and where they are standing: a vat full of them. nobody can get out, everybody is having the time of his life
R0, H0 = 9., 15.5; YN = H0 - .55; CROWD = ['skull2', 'lion_head', 'goethe', 'horned', 'david', 'bull_head', 'Television_01', 'marble_bust_01', 'grotesque', 'old_gas_mask']
MANE = [np.stack([RD, K0, OR]), np.stack([YE, YE, OR]), np.stack([WH, WH, K0]), np.stack([MG, PK, MG]), np.stack([GR, K0, YE]), np.stack([OR, RD, YE]), np.stack([VI, PK, VI]), np.stack([K0, K0, WH]), np.stack([RD, RD, PK]), np.stack([GR, WH, GR])]
def seats():
    r = rng(12); O = [(0., 0., 'horsehead', 0)]; k = 0
    for m, rr, o in ((6, 2.55, .3), (12, 4.95, 0.), (17, 7.25, .1)):
        for j in range(m): a = (j + o) / m * 6.2832 + r.normal() * .05; q = rr + r.normal() * .14; O.append((math.cos(a) * q, math.sin(a) * q, CROWD[(k * 7 + m) % 10], (k * 3 + m) % 10)); k += 1
    return O
SEAT = seats()
@hold
def vat_(): return cat(finer(coil(R0, H0, 17, BLK, 1, 7, 3, C2=rgb('#0a090c', '#1c1a20', '#3a383e', '#060507'), h=.55), 9), finer(coil(R0 * .955, H0, 15, VIVID, -1, 8, 5, C2=VIVID, h=.45), 9), finer(lip(R0, .62, MILK, H0, seed=3, C2=rgb('#cfc9bc', '#f4efe4')), 9))
def soup(t, lvl):
    """what they stand in"""
    n = 260; r = rng(61); rr = R0 * .93 * np.sqrt(np.linspace(.001, 1, n)); a = np.arange(n) * 2.39996 + t * 1.1 * (1.5 - rr / R0); s = np.linspace(-.5, .5, 9)[None] * (3.4 / (rr + 1.2))[:, None]; aa = a[:, None] + s; y = lvl + .16 * np.sin(aa * 3 + rr[:, None] * 1.7 - t * 8) + .1 * np.sin(rr[:, None] * 3 - t * 11); return ink(np.stack([np.cos(aa) * rr[:, None], y, np.sin(aa) * rr[:, None]], -1).astype(F), (0, 1, 0), r.uniform(.22, .46, n), h=.4, a=any_of(VIVID, n, r), b=any_of(VIVID, n, r), seed=62, g=.08)
def wave_(t, x, z):
    """and it goes round: up, and down again, one behind the other"""
    q = t - H[12]; r = math.hypot(x, z)
    return 0. if q <= 0 else (.9 + .16 * r) * ss(0, .22, q) * max(math.sin(math.atan2(z, x) - 6.6 * q + .25 * r), 0.) ** 2 * (1 - ss(.80, .98, q) * .5)
@scene(H[11], H[13], wet=False)
class pit:
    def frame(t, c, p):
        q, i = last(H, t); q0 = t - H[11]; f = math.exp(-q / .09); j = spring(t - H[12], 13., .72) if t > H[12] else 0.; K = [vat_(), soup(t, H0 - 2.4)]
        E = np.array([1.5 * math.sin(q0 * 1.1 + .3), H0 + 3.7 + .5 * q0 + 7.3 * j, 10.2 + .35 * q0 + 8.0 * j]) - np.array([0, .5, .8]) * f; A = np.array([0, H0 - .5 - 2.6 * j, .5 - .5 * j]); qw = max(t - H[12], 0); yo = .80 * qw; E = np.array([E[0] * math.cos(yo) + E[2] * math.sin(yo), E[1], E[2] * math.cos(yo) - E[0] * math.sin(yo)])
        for m, (x, z, n, cc) in enumerate(SEAT):
            r = rng(m + 300); ph = r.uniform(-.03, .05); yw = r.normal() * .32 - x * .03
            def pose(x_, x=x, z=z, m=m, ph=ph, yw=yw): a, k = bang(x_ - ph, H, dn=.80, up=1.05, small=KK); return head_at(a, (x, YN + .18 - .25 * a + .10 * math.sin(x_ * 6 + m) + wave_(x_, x, z), z + .3 * max(a, 0)), yaw=yw + .5 * max(x_ - H[12], 0) + .2 * math.sin(x_ * 2.98 + m * 2), roll=.16 * math.sin(x_ * 2.98 + m))
            R, o = pose(t)
            if float(np.linalg.norm(E - o)) < 1.6: continue
            K.append(turn(who(n, 1500 if m == 0 or z > 2. else 1000), R, o, 2.15 if m else 2.4)); K.append(hair(pose, t, 2.05, E, MANE[cc] if m else np.stack([rgb('#ff2f92'), rgb('#ff6aa8'), rgb('#d8006e')]), 60 if m else 120, 1.0, seed=40 + m, w=.038))
        if q < .6: K.append(pow_((0, H0 - .6, 0), q, VIVID, 420, seed=i + 7, eye=E, v=(4, 17), up=1.7, w=(.03, .14), s=1.))
        K.append(runs(R0, H0, VIVID, 70, 14, l=(.10, .95), w=(.012, .040), off_=.05, C2=VIVID, grown=.35 + .20 * q0))
        L = [key((-13., 33., 9.), (0, H0, 0), 560 * (1 + 1.0 * f), 1.0), key((14., 24., 17.), (0, H0 - 2, 0), 250 * (1 + 1.0 * f), .9), lamp((0, H0 + 5., -17.), to=(0, H0, 0), w=8., h=1., e=np.array([1., .95, .9]) * 26, mir=0), bar((-15., 12., 12.), (0, 9, 0), .4, 7., 7.), bar((15., 10., 12.), (0, 8, 0), .4, 7., 4.)]; b = rgb('#ffcf00') if t < H[12] else rgb('#f0187c')
        return dict(cam=shook(rolled(look(E, A, fov=48., ap=.02, fd=float(np.linalg.norm(E - A))), 3. * math.sin(q0 * 1.7)), shake(t, H[11:13], a=.16)), lamps=L, ink=[k for k in K if k is not None and len(k['P'])], bg=(*b, .45), far=(140., 14.), vig=.22)
# ---- a wall of nine, and they go one by one
WALL = [('skull2', '#e3120b', 0), ('horsehead', '#ffd800', 0), ('bull_head', '#0c9c55', 0), ('david', '#ff6a00', 0), ('diodon', '#c9c3b4', 0), ('horned', '#5b1a8c', 0), ('Television_01', '#e0107e', 0), ('lion_head', '#121216', 0), ('grotesque', '#ffd800', 0)]; OUT = [0, 8, 2, 6, 1, 7, 3, 5]
@hold
def panel(m, cl=None): r = rng(m + 70); n = 26; y = np.linspace(-.93, .93, n) + r.normal(size=n) * .03; d = r.choice([-1, 1], n); a = np.stack([-1.64 * d + r.normal(size=n) * .06, y, r.random(n) * .06], 1); b = np.stack([1.64 * d + r.normal(size=n) * .06, y + r.normal(size=n) * .05, r.random(n) * .06], 1); c = rgb(WALL[m if cl is None else cl][1]); return pull_(a, b, r.uniform(.07, .12, n), seed=m + 70, m=5, col=c, col2=np.clip(c * 1.5 + .02, 0, 1), h=.2)
BEAT = [float(h) for h in C_.beats if H[13] - .02 < h < TM[0]]
FRIGHT = [.035, .035, .035, .04, .05, .06, .09, .11]      # how much bigger it gets every time somebody next to it goes off
def nbr(j): m = OUT[j]; return np.array([m % 3 - 1., 1. - m // 3, 0.])
def girth(t): return .60 + .085 * pump(t, 1.7) + sum(v * spring(t - h + .02, 24., .34) for v, h in zip(FRIGHT, TM))
def puffy(t, E, s=1., at=(0, 0, .1), sp_=1.):
    """in the middle sits one who is afraid. eight times somebody goes off beside it, eight times it swells, then it is the last one, as round as it can get, and looks at us"""
    tq, ti = last(TM, t); k = ti + 1; f = math.exp(-tq / .13) if k else 0.; b = pump(t, 1.7); r = girth(t); sp = min(.16 + .26 * b + .085 * k + .5 * f, 1.08) * sp_
    look_ = np.array([.45 * math.sin(int(bt(t) * 2) * 2.4), .30 * math.sin(int(bt(t) * 2) * 1.7 + 1), 1.]); d = nbr(ti) if k else np.zeros(3); d0 = nbr(ti - 1) if ti > 0 else np.zeros(3)
    if k: u = snap(tq - .03, .07, 3.) if tq > .03 else 0.; z = np.array([0, 0, .95]); look_ = (d0 * .62 + z) * (1 - u) + (d * .62 + z) * u
    if k == len(TM): look_ = look_ * (1 - ss(.07, .13, tq)) + np.array([0, .02, 1.]) * ss(.07, .13, tq)
    calm = 1 - ss(0, 1, k / 4.); fr = ss(0, .10, tq) if k == len(TM) else 0.; R = rot((.62 * swing(t, 4) * calm + .16 * swing(t, 2)) * (1 - fr) + .22 * d[0] * f, (.10 * swing(t, 2, .25) - .15 * d[1] * f) * (1 - fr), .15 * swing(t, 2) * (.5 + .5 * calm) + .05 * math.sin(t * 47) * (1 - calm))[0]
    o = np.asarray(at, float) + s * np.array([.05 * swing(t, 4, .1) * (1 - fr) - .17 * d[0] * f + .012 * math.sin(t * 61) * (1 - calm), .07 * swing(t, 2, .2) * (1 - fr) - .12 * d[1] * f, 0]); return [squash(q, .13 * pump(t, 2.2) * calm - .05 * f, o) for q in fish(t, r * s, sp, E, R=R, at=o, look_=look_, wake=min(.12 + .06 * k + .75 * f, 1.), gawp=.05 * k + .9 * f, flush=min(k / 7., 1.))]
def aside(K, a, blow=0.):
    """whatever is in the air leaves the middle free for the fish. blow: and in the end it is all swept out of the picture"""
    if K is None or a <= 0 and blow <= 0: return K
    c = mid(K); d = np.sqrt(c[:, 0] ** 2 + c[:, 1] ** 2) + 1e-4; e = np.sqrt(d * d + a * a) + blow; return new(K, P=(K['P'] + (c * np.array([1, 1, 0], F) * ((e - d) / d)[:, None])[:, None]).astype(F))
def boxes(t, E, rest=True, blow=0.):
    """the nine of them. rest False: only what is still in the air (for the scene after this one)"""
    HW = [h for h in H if h < 34.2] + [99.]; K = []; tq, ti = last(TM, t); done = OUT[:ti + 1]; hole = 1.22 * min(girth(t), 1.15) * ss(34.80, 35.10, t)
    for m in range(9):
        x, y = (m % 3 - 1) * 3.32, (1 - m // 3) * 1.90; n = WALL[m][0]; gone = m in done or not rest; tg = t - (TM[OUT.index(m)] if m in done else a1 - .02) if gone else -1.; air = lambda k: aside(k, hole, blow)
        if gone and tg > .75: continue
        nb = [h for h in BEAT if h < min(t, TM[0])]; k_ = len(nb); qb = t - nb[-1] if nb else 9.; w_ = np.clip(qb / .15 - rng(m + 5).random(26) * .5, 0, 1); sl = lambda K: turn(new(K, P=(K['P'] + np.stack([.05 * np.sin(2.3 * t + np.arange(26) * 1.7), 0 * w_, 0 * w_], 1)[:, None]).astype(F)), None, (x, y, -.70)); now_, old_ = panel(m, (m + 4 * k_) % 9), panel(m, (m + 4 * (k_ - 1)) % 9); pn = sl(now_ if not k_ or qb > .25 or gone else now_ if False else old_)
        if k_ and qb <= .25 and not gone: K.append(turn(grow(sl(now_), np.maximum(w_, .01)), None, (0, 0, .07)))      # with every beat a new coat
        if gone: r = rng(m); k = len(pn['P']); e = tg; K.append(air(each(pn, v=r.normal(size=(k, 3)) * e * 6, t=nz(mid(pn) - np.array([x, y, 0]) + r.normal(size=(k, 3)) * .3) * F(3.4 * (1 - math.exp(-e / .16))) + np.array([0, -9 * e * e, 5 * e], F), s=max(1 - e / .75, .01))))
        else: K.append(pn)
        if n == 'diodon': K += puffy(t, E) if rest else []; continue
        def pose(x_, x=x, y=y, m=m): a, g = bang(x_, HW, dn=.6, small=KK); return head_at(a, (x, y + .02 - .1 * a, .1 + .25 * max(a, 0)), yaw=(6.28318 * ss(.15, .85, ((bt(x_) / 4 + .13 * m) % 1.)) if m in (3, 7) else (.55 if m % 2 else .34) * swing(x_, [4, 2, 4, 4, 2, 8, 2, 4, 2][m], m * .29)), roll=(.24 if m % 2 else .15) * swing(x_, [2, 4, 2, 4, 4, 2, 4, 2, 4][m], m * .37))
        R, o = pose(t); G = who(n, 1800)
        if gone: r = rng(m + 9); k = len(G['P']); c0 = mid(G); e = 1 - math.exp(-tg / .15); G = each(G, v=r.normal(size=(k, 3)) * e * 5, t=nz(c0 + r.normal(size=(k, 3)) * .3) * (r.uniform(.3, 2.6, k) * e)[:, None] + np.array([0, -4.5 * tg * tg, 3. * tg], F), s=1 - .8 * ss(.2, .75, tg))
        K.append(air(turn(G, R, o, 1.66)) if gone else turn(G, R, o, 1.66)); K.append(hair(pose, t, 1.66, E, np.stack([K0, K0, WH]) if m not in (1, 5) else np.stack([RD, K0]) if m == 5 else np.stack([K0, K0, rgb('#5b0030')]), 46 if m in (2, 5, 8) else 130, .62 if m in (2, 5, 8) else .80, seed=40 + m, w=.034)) if not gone else K.append(air(pow_((x, y, .3), tg, np.vstack([LOOKS[n][0][2:5], [WH], [K0]]), 260, seed=m + 80, eye=E, v=(2, 8))))
        if n == 'Television_01' and not gone: T_ = props.tube_on(t, 1, 1.5); T_['P'] = T_['P'] + np.array([0, 0, .014], F); K.append(turn(T_, R, o, 1.66))      # and its picture jumps
    return [k for k in K if k is not None]
@scene(H[13], a1, wet=False)
class wall:
    def frame(t, c, p):
        q, i = last(H, t); K = []; q0 = t - H[13]; f = math.exp(-q / .09); tq, ti = last(TM, t); done = OUT[:ti + 1]; E = np.array([.5 * math.sin(q0 * 1.3), .25 * math.cos(q0 * 1.1), 8.1 - .8 * ss(0, 3.2, q0) + .5 * math.exp(-q / .1)]); K = boxes(t, E)
        w = len(done) / 8.; pal_ = np.array([.82, .80, .76]) * (w ** 1.6) + np.array([.01, .01, .012]); return dict(cam=shook(look(E, (0, 0, 0), fov=40. - 14 * ss(34.9, 35.6, t), ap=.012, fd=7.4), shake(t, H[13:16] + TM, a=.10)), lamps=lit_((0, 0, 0), .40 * (1 + .45 * max(f, math.exp(-tq / .06) if ti >= 0 else 0)), s=2., rim=(1., .9, .8)), ink=[k for k in K if k is not None], bg=(*pal_, .5), far=(80., 14.), vig=.22)
