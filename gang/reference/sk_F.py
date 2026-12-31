# -*- coding: utf-8 -*-
"""53.83 - 72.01: shut in the box; a fall through a whole house of rooms; something hangs a light in the deep"""
from stage import *
from moves import bt, pump, swing, squash, voice, lin
from rig import bow_, limb, keys, ARM, LEG
import props      # the screen on the set, the candles on the cake
from rooms import eye, cake, clock, telly, hold_up, carousel
S = begin(); T8 = [at_(8, i) for i in range(8)]; T9 = [at_(9, i) for i in range(7)]; HORSE = rot(math.pi / 2)[0]
HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4')      # his colour in the whole film
def fig(clip, tt, at, size, C, head=None, yaw=0., hs=1.35, seed=0, lvl=1, **k): J, L = act(clip, tt, at=at, size=size, yaw=yaw, **{q: k.pop(q) for q in ('pitch', 'roll', 'pivot') if q in k}); return MAN(J, L, size, C, head=head, hs=hs, seed=seed, lvl=lvl, hR=HORSE if head == 'horsehead' else None, **k)
def chunks(t, t0, at, n, seed, col, v=(1., 4.), g=2.2, drag=.9, ax=(0, -1, .3), spread=1., l=(.10, .34), w=(.04, .13), wide=(.5, .1, .5), eye=None):
    """what breaks off: pieces that tumble slowly"""
    q = t - t0
    if q < 0: return None
    r = rng([seed, 9]); V = cone(n, r, ax, spread, v); P0 = np.asarray(at, F) + r.normal(size=(n, 3)) * np.array(wide); d = nz(r.normal(size=(n, 3))) * r.uniform(*l, n)[:, None]; K = pull_(-d, d, r.uniform(*w, n), seed=seed, m=5, col=any_of(col, n, r), col2=any_of(col, n, r), h=.35); return each(K, v=r.normal(size=(n, 3)) * F(q * 2.2 + .3), t=thrown(P0, V, g, drag)(np.full((n, 1), q))[:, 0])
# ---- in the box: one, two, three cracks of light
@hold
def lid_(): y = np.linspace(-2.7, 2.7, 10); r = rng(3); return pull_(np.stack([np.full(10, -5.2), y, 0 * y], 1), np.stack([np.full(10, 5.2), y + r.normal(size=10) * .05, 0 * y], 1), .33, seed=3, m=9, col=rgb('#0a090c'), col2=rgb('#2c0a0c'), h=.20, wob=.004)
@hold
def crack(i): return finer(glyph(word(8, i), 200 + i, a=rgb('#fff6cc'), b=rgb('#ffd860'), h=.10, wild=.6, fat=.82), 9)
CX = [-2.05, 0., 2.0]
@scene(T8[0], T8[3], wet=False)
class box:
    def frame(t, c, p):
        k = int(np.searchsorted(T8[:3], t + 1e-6)) - 1; q = t - T8[max(k, 0)]; f = math.exp(-q / .07); r = rng(k + 5); out = ss(54.40, 54.60, t); K0_ = lid_(); K = [each(K0_, v=r.normal(size=(10, 3)) * np.array([.0, .0, .018]) * f, t=np.stack([0 * mid(K0_)[:, 0], 0 * mid(K0_)[:, 0], (r.random(10) * .16 * f + out * .25 * r.random(10))], 1))]; L = []
        for i in range(3):
            if t < T8[i] - .01: continue
            qi = t - T8[i]; e = 1.1 + 2.2 * math.exp(-qi / .06) + 1.2 * out; G = crack(i); K.append(turn(new(G, e=np.full(len(G['P']), e, F)), None, (CX[i], .05, .13), 1.9)); L.append(lamp((CX[i], .1, .55), to=(CX[i], 0, 0), w=.9, h=.5, e=np.array([1., .72, .30]) * (5. + 22 * math.exp(-qi / .06)), mir=0, hard=0))
        return dict(cam=shook(rolled(look((.15 * math.sin(t * 9), -.1, 4.9 - .5 * out), (0, 0, 0), fov=44., ap=.01, fd=4.8), [-3, 2, -1][max(k, 0)]), shake(t, T8[:3], a=.05)), lamps=L + [bar((0, 3.4, 1.6), (0, 0, 0), 6., .1, 1.5)], ink=K, bg=(.004, .003, .003, 1.), far=(60., 12.), vig=.35)
# ---- the house
G0 = 54.60; VY = 3.9
def Y(t): q = np.maximum(np.asarray(t, float) - G0, 0); return -(VY * q - .55 * (1 - np.exp(-q * 3)) + 7.5 * np.maximum(np.asarray(t, float) - 61.25, 0) ** 2)
TK = [55.17, 56.22, 57.27, T8[4], 59.37, 61.49]; YF = [float(Y(q)) - 1.0 for q in TK]; YW = float(Y(62.01)) - .7; XC = [-7.8, -2.6, 2.6, 7.8]; ZB = -3.3
CK = float(np.interp(-(float(Y(TK[2])) - 1.0 + 2.55), -Y(np.arange(55.5, 57.5, .01)), np.arange(55.5, 57.5, .01)))      # when he gets to the cake
LAND = [59.91, 60.43, 60.96]; XS, YC8 = 2.62, .5 * (YF[4] + YF[5])      # the last word is a diving board. he comes down on the end of it; it goes; the lower one goes too
BAR = lambda x: YC8 + .32 + (x - .04) / 3.37 * 1.34 + .38
LOW = lambda x: YC8 - 3.30 + (x + .43) / 4.83 * 1.21 + .42
Yo = Y
def sag(t): q = t - LAND[0]; return .30 * (1 - math.exp(-q / .08) * math.cos(q * 21.)) + .30 * ss(.16, .52, q) ** 2 if q > 0 else 0.
def low_(t): q = t - LAND[2]; return .32 * (1 - math.exp(-q / .035)) if q > 0 else 0.
HIP = 1.72
def Y(t):
    """how high his hips are"""
    if t < 59.5: return float(Yo(t))
    a, b, c = LAND; top = BAR(XS) + HIP
    if t < a: x = (t - 59.5) / (a - 59.5); y0 = float(Yo(59.5)); return y0 + (top - y0) * (.72 * x + .28 * x * x)
    if t < b: q = t - a; return top - sag(t) - .66 * (1 - math.exp(-q / .035)) * math.exp(-max(q - .06, 0) / .11) + .05 * math.sin(q * 9.) * ss(.1, .3, q)
    yb = Y(b - 1e-6); y2 = LOW(2.4) + HIP
    if t < c: q = t - b; return yb + (y2 - yb) * (.10 * q / (c - b) + .90 * (q / (c - b)) ** 2)
    if t < c + .09: return y2 - .86 * (1 - (1 - (t - c) / .09) ** 2)
    if t < TK[5]: x = (t - c - .09) / (TK[5] - c - .09); ye = YF[5] + 1.0; return y2 - .86 + (ye - y2 + .86) * (.25 * x + .75 * x * x)
    q = t - TK[5]; return YF[5] + 1.0 - 7.5 * q - 7.5 * q * q
WALL = [['#d40a12', '#ffd000', '#0c8f50'], ['#efe8d6', '#d8106c', '#ff6a00'], ['#4a1478', '#efe8d6', '#ffcf00'], ['#efe8d6', '#d40a12', '#0a0a0c'], ['#ffd000'] * 3]
def Xo(t): return .55 * math.sin((t - G0) * 1.1) + .15 + 1.55 * float(ss(57.7, 58.5, t)) * (1 - float(ss(59.3, 60.2, t)))
def Xb(t): return Xo(t) if t < 59.42 else keys(t, [(59.42, Xo(59.42), 0), (LAND[0], XS, 0), (LAND[1], XS + .07, 0), (LAND[2], 2.40, 0), (LAND[2] + .09, 2.36, 0), (TK[5], .95, -1.4), (62.01, .68, 0)])
def Zb(t): return keys(t, [(59.6, -.15, 0), (59.88, -1.0, 0), (LAND[2] + .09, -.95, 0), (61.35, -.15, 0)])
@hold
def cell(f, c):
    """a room: back wall, side walls, floor, all pulls of the brush"""
    r = rng([f, c, 4]); x0, x1 = (XC[c], XC[c + 1]) if f < 4 else (XC[0], XC[3]); y1, y0 = YF[f], YF[f + 1]; C = rgb(WALL[f][c]); n = max(int((y1 - y0) / .46), 2); y = np.linspace(y0 + .2, y1 - .2, n); j = lambda s: r.normal(size=n) * s; O = [pull_(np.stack([np.full(n, x0) + j(.04), y + j(.02), ZB + j(.02)], 1), np.stack([np.full(n, x1) + j(.04), y + j(.02), ZB + j(.02)], 1), .30, seed=f * 7 + c, m=5, col=C, col2=C * F(.72), h=.14, wob=.006)]
    for x, s in ((x0, 1), (x1, -1)): O.append(pull_(np.stack([np.full(n, x + s * .05), y, np.full(n, ZB)], 1), np.stack([np.full(n, x + s * .05), y, np.full(n, 0.)], 1), .29, seed=f * 7 + c + 50, m=5, face=(s, 0, 0), col=C * F(.55), col2=C * F(.75), h=.14))
    if f < 5: z = np.linspace(ZB + .2, -.1, 7); a = np.stack([np.full(7, x0), np.full(7, y0 + .06), z], 1); b = a + np.array([x1 - x0, 0, 0]); O.append(pull_(a, b, .26, seed=f + 90 + c, m=5, face=(0, 1, 0), col=rgb('#17161a'), col2=rgb('#2a282e'), h=.12)) if c != 1 else None
    return cat(*O)
@hold
def frame_():
    """what is cut by the saw is white"""
    a, b = [], []; H = [y for y in YF]
    for i, y in enumerate(H): [(a.append((XC[c] - .15, y, .08)), b.append((XC[c + 1] + .15, y, .08))) for c in (0, 2)]
    for f in range(4): [(a.append((x, YF[f] + .2, .10)), b.append((x, YF[f + 1] - .2, .10))) for x in XC]
    for x in (XC[0], XC[3]): a.append((x, YF[4] + .2, .10)); b.append((x, YF[5] - .2, .10))
    return pull_(np.array(a), np.array(b), .17, seed=77, m=9, col=WH, col2=rgb('#d8d0be'), h=.16, wob=.004)
@hold
def slab(f):
    """the middle of a floor, in pieces"""
    r = rng([f, 6]); n = 12; x = np.linspace(-2.6, 2.6, n + 1)[:-1] + 2.6 / n; A, W, C, N = [], [], [], []
    for z, w, col, fc in [(.08, .17, WH, (0, 0, 1))] + [(z_, .27, rgb('#1c1a20'), (0, 1, 0)) for z_ in (-.3, -.85, -1.4, -1.95, -2.5, -3.05)]: A.append(np.stack([x, np.full(n, YF[f] + (0 if z > 0 else .06)), np.full(n, z)], 1)); W.append(np.full(n, w)); C.append(np.tile(col, (n, 1))); N.append(np.tile(np.array(fc, F), (n, 1)))
    A, W, C, N = map(np.concatenate, (A, W, C, N)); d = np.array([2.6 / n * 1.15, 0, 0]); return pull_(A - d, A + d, W, seed=f, m=5, face=N, col=C, col2=C * F(.8), h=.18)
def slab_(f, t):
    K = slab(f); q = t - TK[f]
    if q < 0: return K
    c = mid(K); d = c - np.array([Xb(TK[f]), YF[f], -.8]); l = np.linalg.norm(d * np.array([1, 0, .7]), axis=1); r = rng([f, 8]); n = len(l); m = np.clip((1.75 - l) / .8, 0, 1); u = nz(d + r.normal(size=(n, 3)) * .3); s = 1.6 * (1 - math.exp(-q * 1.5)); tw = m * 1.6 * min(q * 2, 2.5); dn = m * (1.6 * q + 1.1 * q * q)
    if f == 4:      # the last ceiling is heavy: it overtakes him, hits the floor and lies there until that goes as well
        V = 1.6 + 2.2 * r.random(n); G = 9.6 + 2. * r.random(n); H = YF[4] - YF[5] - .12 - .10 * r.random(n); T = (-V + np.sqrt(V * V + 4 * G * H)) / (2 * G); go = m > .02; bo = np.clip((q - T) / .16, 0, 1); y5 = np.maximum(t - TK[5] - .06 - .30 * r.random(n), 0) * (np.abs(c[:, 0] - Xb(TK[5])) < 1.5); dn = np.where(go, np.where(q < T, V * q + G * q * q, H - .30 * np.sin(np.pi * bo) + 3. * y5 + 8. * y5 * y5), 0); tw = np.where(go, 1.9 * np.minimum(q * 2, 2.) * (1 - np.clip((q - T + .10) / .14, 0, 1)), 0) + y5 * 2.; m = np.maximum(m, .5 * go)
    return each(K, v=r.normal(size=(n, 3)) * tw[:, None], t=(u * np.array([1.2, .5 * (f != 4), 1.]) * (m * s * 1.3)[:, None] + np.array([0, -1, 0]) * dn[:, None]).astype(F))
GOODS = [('Television_01', LEMON, 1.35, 55.75, (-1.5, 2.6, -.3)), ('chinese_armchair', BLOOD, 1.8, 56.0, (1.7, 3.3, -.9)), ('rubber_duck_toy', rgb('#5a3a00', '#c88a00', '#ffc400', '#ffe23a'), 1.0, 56.4, (.5, 2.2, .4)), ('strawberry_chocolate_cake', PINK, 1.2, 56.9, (-2.4, 4.0, .2)), ('alarm_clock_01', FIRE, 1.1, 57.1, (-.5, 4.3, .3)), ('bottle1', None, 1.3, 57.4, (2.5, 1.9, .6)), ('boombox', PINK, 1.5, 57.9, (1.0, 5.0, -.6)), ('food_apple_01', BLOOD, .8, 58.3, (-2.0, 1.3, .7)), ('Ukulele_01', FIRE, 1.6, 58.7, (-3.0, 2.9, -.2)), ('pocket_watch', GOLD, 1.0, 59.2, (1.9, .7, .6)), ('lightbulb_01', LEMON, 1.1, 59.6, (3.2, 3.6, .2))]
WINE = rgb('#010302', '#04140c', '#0a3a20', '#1f7a3e', '#a8e08a')
@hold
def good(i): n, C, s, *_ = GOODS[i]; return thing(n, WINE if C is None else C, light=(-.5, .5, .7), s=s, seed=i, lvl=1, streak=.25)
@hold
def up_(): J = act('stand_calm_1', .5, size=1.)[0][0]; return np.array(J - J[HIPS], float)
def swims(t): x, y = Xb(t), float(Y(t)); a = .75 * (t - G0) - .5; return act('swim_free_2', .9 + .95 * (t - G0), at=(x, y, Zb(t)), size=2.95, yaw=.5 + .6 * math.sin(t * 1.3), pitch=a + .25 * math.sin(t * 2.6), roll=.55 * math.sin(t * 1.7))
def lands(t):
    """he did not jump. he comes down on the end of a plank, the plank gives, he rows with his arms, it holds, it goes; the next one the same; then there is only the floor. -> joints, look, hR"""
    a, b, c = LAND; q, q1, q2 = t - a, t - b, t - c; sz = 2.95; hip = np.array([Xb(t), Y(t), Zb(t)]); up = ss(59.60, 59.87, t); on = 0 <= q and q1 < 0; row = ss(.10, .22, q) * (1 - ss(0, .08, q1)); w = q * 15.5
    ph = math.radians(keys(t, [(59.58, 94., 0), (59.88, 3., 0), (a + .10, -9., 0), (a + .30, 10., 0), (b, -7., 0), (b + .22, 17., 0), (c, 24., 0), (c + .10, 34., -2), (c + .32, -12., 0), (TK[5], -6., 0), (62.01, 4., 0)])); yaw = keys(t, [(59.58, .5, 0), (59.88, 1.15, 0), (b, 1.10, 0), (c, .60, 0), (62.01, .30, 0)])
    Ry = np.array([[math.cos(yaw), 0, math.sin(yaw)], [0, 1., 0], [-math.sin(yaw), 0, math.cos(yaw)]]); Rz = np.array([[math.cos(ph), -math.sin(ph), 0], [math.sin(ph), math.cos(ph), 0], [0, 0, 1.]]); R = Rz @ Ry; J = np.array(up_())
    hit = math.exp(-q / .10) * (q > 0) + 1.1 * math.exp(-q2 / .11) * (q2 > 0); J = bow_(J, np.array([1., 0, 0]) * (.95 * hit * (1 - math.exp(-max(q, 0) / .02)) - .30 * ss(0, .15, q1) * (1 - ss(-.02, .02, q2)) + .10 * row * math.sin(w * .5)))
    for l in (1, 0):
        s = 1. if l else -1.; k = w + (0 if l else 2.4); air = np.array([s * (.24 + .03 * math.sin(t * 11 + l)), .50 + .05 * math.sin(t * 13 + 2 * l), -.02]); H = air * (1 - ss(-.01, .07, q)) + np.array([s * .30, -.06, .20]) * ss(-.01, .07, q); H = H * (1 - row) + np.array([s * (.40 + .05 * math.cos(k)), .20 + .20 * math.sin(k), .12 * math.cos(k)]) * row
        if q1 > 0: g = ss(0, .16, q1) * (1 - ss(-.01, .05, q2)) + ss(.10, .26, q2); H = H * (1 - g) + air * g; H = H * (1 - ss(-.01, .05, q2) * (1 - ss(.10, .26, q2))) + np.array([s * .33, .02, .18]) * ss(-.01, .05, q2) * (1 - ss(.10, .26, q2))
        J = limb(J, ARM[l], H, (s, -.5 + .9 * (q1 > .1), -.2), 1.)
        kick = np.array([s * .07, -.565 + (.05 if l else .0), -.03 + .10 * math.sin(t * 12 + l * math.pi)]); fx = (.34 if l else -.30); A = kick
        if -.05 < q and q1 < .03: P = np.array([Xb(t) + fx, BAR(Xb(t) + fx) - sag(t) * clamp((Xb(t) + fx - 1.75) / (XS - 1.75)) ** 1.2 + .10, -1.06]); m_ = ss(-.05, 0, q) * (1 - ss(-.005, .03, q1)); A = A * (1 - m_) + ((P - hip) / sz @ R) * m_
        if -.03 < q2 < .16: P = np.array([Xb(t) + fx * .8, LOW(Xb(t) + fx * .8) - low_(t) + .10, -1.04]); m_ = ss(-.03, 0, q2) * (1 - ss(.08, .16, q2)); A = A * (1 - m_) + ((P - hip) / sz @ R) * m_
        J = limb(J, LEG[l], A, (s * .35, 0, 1.), 1.)
    W = J @ R.T * sz + hip; hd = nz(W[NECK] - W[CHEST]); hd = nz(hd * .6 + np.array([0, 1., 0]) * .5 * up + hd * .5 * (1 - up)); W[HEAD] = W[NECK] + hd * .075 * sz; W[CROWN] = W[HEAD] + hd * .07 * sz; L_ = nz(np.array([math.sin(yaw + .25), .0, math.cos(yaw + .25)])); nod = -math.radians(keys(t, [(59.6, 60., 0), (a, 66., 0), (a + .09, 22., 0), (a + .30, 58., 0), (b, 50., 0), (b + .14, 100., 0), (c, 88., 0), (c + .08, 30., 0), (c + .30, 84., 0), (62.01, 70., 0)]))
    return W.astype(F), L_.astype(F), np.array([[1., 0, 0], [0, math.cos(nod), -math.sin(nod)], [0, math.sin(nod), math.cos(nod)]], F) @ HORSE
HRY = rgb('#12000a', '#5b0030', '#c00060', '#ea3a84', '#ffb4d0')      # in the yellow room he has to be darker than the wall
def him(t):
    C = HRP + (HRY - HRP) * F(ss(59.25, 59.6, t) * (1 - ss(61.5, 61.8, t)))
    if t < 59.60: J, L = swims(t); return MAN(J, L, 2.95, C, head='horsehead', hs=1.55, seed=3, lvl=1, hR=HORSE, hC=C, light=(-.4, .5, .75))
    W, L, hR = lands(t); x = ss(59.60, 59.74, t)
    if x < 1: J, L0 = swims(t); W = (J[0] + (W - J[0]) * F(x)).astype(F); L = nz(L0[0] + (L - L0[0]) * F(x)); hR = nz(HORSE + (hR - HORSE) * F(x))
    return MAN(W[None], L[None], 2.95, C, head='horsehead', hs=1.70, seed=3, lvl=1, hR=hR, hC=C, light=(-.75, .35, .55), k=1.0)
def tie(t):
    """something red still tied to him"""
    s = np.linspace(0, 1, 9); O = []; v = keys(t, [(LAND[0], 1., 0), (LAND[0] + .22, -.62, 0), (LAND[1] + .02, -.60, 0), (LAND[1] + .20, .95, 0), (LAND[2] + .04, .95, 0), (LAND[2] + .14, .35, 0), (LAND[2] + .34, 1., 0)]); h = 1 - ss(-.1, .5, v); n0 = lands(t)[0][NECK] if t > 59.74 else np.array([Xb(t), float(Y(t)) + .55, .1])      # up behind him as long as he falls; when he stands it hangs
    for k in range(3): x = n0[0] + (np.array([Xb(t - .55 * u) for u in s]) - Xb(t)) * (1 - h) + (.10 * k - .1) * (1 + 1.2 * h * s) + .22 * np.sin(s * 7 - t * 5 + k) * s * (1 - .6 * h) - .55 * h * s; y = n0[1] + 2.7 * v * s * (1 - .12 * k); z = n0[2] + .3 * np.sin(s * 5 - t * 4 + k * 2) * s + .55 * h * np.minimum(s * 3, 1); O.append(np.stack([x, y, z], 1))
    P = np.stack(O).astype(F); return ink(P, facing(P, (0, float(Y(t)), 10)), np.full(3, .105)[:, None] * np.linspace(1.1, .6, 9)[None], h=.22, a=RD, b=rgb('#ff4a1a'), seed=4)
def jolt(O, q, f):
    """he comes through the ceiling: everything in these rooms leaves the floor for a moment, and lands"""
    if not 0 < q < .75: return O
    r = rng(70 + f); out = []
    for K in O:
        h, d = r.uniform(.35, .75), r.uniform(0, .04); e = q - d; T1 = .30 + .16 * h; y = h * 4 * (e / T1) * (1 - e / T1) if 0 < e < T1 else .22 * h * 4 * ((e - T1) / .16) * (1 - (e - T1) / .16) if T1 <= e < T1 + .16 else 0.
        out.append(K if K is None or y <= 0 else turn(K, None, (0, y, 0)))
    return out
def floor0(t):
    """red: two before a set. yellow: an eye, half asleep until the ceiling comes in, then it does not let him go. green: a merry-go-round"""
    y = YF[1]; yb = float(Y(t)); O = [fig('sit_chair_1', 1.2 + .3 * t, (-6.6, y + .05, -1.7), 2.3, BONE, 'skull2', yaw=1.45, seed=1, hs=1.6), statue('chinese_armchair', LEMON, light=(-.4, .6, .6), R=rot(1.45)[0], t=(-6.75, y + 1.05, -1.85), s=2.1, seed=2, lvl=1), fig('sit_chair_1', .4 + .3 * t, (-5.45, y + .05, -2.3), 2.3, MOSS, 'horned', yaw=1.3, seed=2, hs=1.6), telly(t, INKY, rot(-.62)[0], (-3.62, y + 1.35 + .06 * pump(t, 3.), -2.1), 2.1, 1, 2.2)]
    q = t - TK[0]; w = ss(-.02, .10, q); lid = .78 * (1 - w) + .95 * math.exp(-((t - 56.02) / .055) ** 2) + .25 * ss(56.3, 56.7, t); pu = .40 * (1 - w) + w * (.20 + .14 * ss(.1, .8, q) + .05 * pump(t, 3.)); O += eye((0, y + 2.02, -1.95), 1.52 * (1 + .05 * math.exp(-max(q, 0) / .12) * w), (Xb(t) * .55 * w, (yb - y - 2.05) * .50 * w - .5 * (1 - w), 2.0), min(lid, 1.), pu, .68)
    for i, (x, C) in enumerate(((3.95, rgb('#3a0010', '#c01048', '#ff6a9a', '#fff0f4')), (6.45, rgb('#3a2a10', '#c8b080', '#fff0c8', '#ffffff')))): O += carousel(t, x, y + .1, YF[0] - .15, -1.7 - .5 * i, 2.75, C, seed=3 + i, ph=.5 * i)
    return O
def floor1(t):
    """white: held up by the scruff of the neck. pink: somebody's birthday. orange: it is late"""
    y = YF[2]; A, tip = hold_up(t, -5.2, y); O = [A, fig('climb_hang_1', t * 1.7, (tip[0] + .1, tip[1] - 1.72, tip[2] - .1), 1.95, INKY, 'Television_01', yaw=.35 + .5 * swing(t, 4), seed=8, hs=1.6, lvl=1)] + cake(t, (-.05, y + .08, -1.85), 1.08, hit=(CK, Xb(CK) / 1.08))
    for i, (x, yy, s, C) in enumerate(((3.6, .85, 1.7, INKY), (5.25, 1.25, 2.5, BONE), (6.95, .80, 1.6, MOSS), (3.95, 2.65, 1.5, LEMON), (6.55, 2.75, 1.8, BLOOD), (5.25, 3.25, 1.05, PINK))): O.append(clock(C, rot(.2 * math.sin(i * 3), 0, .30 * math.sin(t * 43 + i) * pump(t, 1.6, 1, .5 * (i % 2)) + .10 * swing(t, 2, i * .3))[0], (x + .05 * math.sin(t * 51 + i) * pump(t, 1.6, 1, .5 * (i % 2)), y + yy + .22 * s * .5 * abs(math.sin(math.pi * (bt(t) + .5 * (i % 2)))), -2.0 + .1 * i), s, t * (.9 + .2 * i) + i, t * (5. + .7 * i)))
    return O
def floor2(t):
    """violet: a duck for a bath that is not there. white: the elephant that nobody mentions. yellow: three and their music"""
    y = YF[3]; b = abs(math.sin(math.pi * bt(t))); O = [squash(statue('rubber_duck_toy', rgb('#5a3000', '#e09000', '#ffd000', '#fff08a'), light=(-.4, .6, .7), R=rot(.62 + .22 * swing(t, 4), 0, .13 * swing(t, 2))[0], t=(-5.2, y + 1.93 + .12 * b, -1.75), s=3.75, seed=6, ao=.8, cav=.4), .16 * (1 - b) ** 3 - .03, (-5.2, y + .1, -1.75)), squash(statue('carved_wooden_elephant', rgb('#120006', '#6a0320', '#e01020', '#ff5a30', '#ffc0a0'), light=(-.4, .5, .7), R=rot(.18 + .14 * math.sin(t * 2), 0, .10 * swing(t, 2))[0], t=(-.55, y + 1.55 + .26 * b, -1.95), s=3.5, seed=7), .12 * (1 - b) ** 3, (-.55, y + .1, -1.95))]
    O.append(statue('boombox', PINK, light=(-.4, .5, .7), R=rot(-.05 * swing(t, 2), 0, .05 * swing(t, 1))[0], t=(5.2, y + 1.62 + .16 * pump(t, 3.5), -2.6), s=4.5 * (1 + .05 * pump(t, 3.5)), seed=4)); return O + [fig('dance_headbang_1', t * 1.35 + .23 * i, (3.75 + 1.45 * i, y + .05, -1.0 - .35 * (i % 2)), 2.15, [INKY, MOSS, BLOOD][i], ['lion_head', 'grotesque', 'skull2'][i], yaw=[.4, 0, -.4][i], seed=i, hs=1.7) for i in range(3)]
@hold
def big8(i):
    if i == 6: return mosaic(word(8, 6), 620, 12, ln=.17, w=.034, fat=1.15, col=np.stack([RD, OR, YE, MG, GR, PK, WH]), thick=.06)
    return finer(glyph(word(8, i), 210 + i, a=[RD, None, WH][i - 3] if i < 6 else K0, b=[rgb('#ff5a1a'), None, rgb('#ffd8a0')][i - 3] if i < 6 else K0, h=.24, wild=.5, fat=1.15), 13)
@hold
def jump8(): return finer(glyph(word(8, 4), 214, a=RD, b=rgb('#7a040a'), h=.24, wild=.5, fat=1.15), 13)
def dyed(K, t):
    """one dye runs through it after the other"""
    c = mid(K); D = np.stack([RD, OR, YE, GR, PK, WH, MG]); k = (c[:, 1] - .35 * c[:, 0]) * 2.6 + 2.3 * t + .22 * np.sin(np.arange(len(c)) * 2.4); i = np.floor(k).astype(int) % 7; return new(K, a=D[i].astype(F), b=D[(i + (k % 1 > .7)) % 7].astype(F))
@hold
def vat8(): return mosaic(word(8, 7), 1700, 13, ln=.11, w=.021, fat=1.08, col=np.stack([K0, K0, K0, rgb('#16040a'), rgb('#2a060c')]), thick=.06, loose=.25)
@hold
def beam8():
    """which beam every splinter belongs to"""
    m = mid(vat8())[:, :2]; D = []
    for p, w, k in hand.swipes(word(8, 7), 13, .5, 1.08): p = np.asarray(p, float) * [1, -1]; q = np.stack([np.interp(np.linspace(0, len(p) - 1, 40), np.arange(len(p)), p[:, a]) for a in (0, 1)], 1); D.append(np.sqrt(((m[:, None] - q[None]) ** 2).sum(-1)).min(1))
    return np.argmin(D, 0)
def wreck(K, m, t):
    """a diving board. its end bends under him, snaps off on the next beat and turns over in the air; then the lower beam; and then nothing holds the rest. m: where every splinter stands"""
    n = len(m); r = rng(17); B8 = beam8(); x, y = m[:, 0], m[:, 1] - YC8; T = np.zeros((n, 3)); V = r.normal(size=(n, 3)); rag = r.normal(size=n) * .16; rv = r.normal(size=(n, 3)); a, b, c = LAND; th, fall, loose = np.zeros(n), np.zeros(n), np.zeros(n); P = np.zeros((n, 2)); mv = np.zeros((n, 2))
    e7 = (B8 == 7) & (x > 1.75 + rag); s7 = (B8 == 7) & ~e7; e9 = (B8 == 9) & (x > 1.7 + rag); q, q1, q2 = t - a, t - b, t - c - .08
    P[e7] = (1.75, 1.0); th[e7] = (-math.atan(sag(min(t, b)) / (XS - 1.75)) * np.clip((x - 1.75) / (XS - 1.75), 0, 1.5) ** .6)[e7]
    if q1 > 0: th[e7] = th[e7] * math.exp(-q1 / .05) - 1.05 * (1 - math.exp(-q1 / .05)) * .6 - 5.5 * q1 - 4 * q1 * q1; mv[e7] = (1.1 * q1, 1.1 * q1); fall[e7] = q1; loose[e7] = max(q1 - .05, 0) * 1.4; P[s7] = (.04, .32); th[s7] = .13 * math.exp(-q1 / .22) * math.sin(q1 * 27)
    if t > c: P[e9] = (1.7, -2.76); th[e9] = -math.atan(low_(t) / .7) * np.clip((x[e9] - 1.7) / .7, 0, 1.6) ** .6 - (4.5 * max(q2, 0) + 9 * max(q2, 0) ** 2); fall[e9] = max(q2, 0); loose[e9] = max(q2, 0) * 1.4
    if q2 > 0:
        L_ = B8 <= 6; R_ = (B8 == 8) | s7 | ((B8 == 9) & ~e9); P[L_] = (-3.3, -4.5); th[L_] = min(4.2 * q2 * q2 + .25 * q2, .62); P[R_] = (.9, -3.3); th[R_] = -min(5.0 * q2 * q2 + .5 * q2, 1.2); d = .10 + .055 * (y + 4.6) * r.uniform(.6, 1.4, n); u = np.maximum(q2 - d, 0); k = L_ | R_; fall[k] = u[k]; loose[k] = (u * 1.7)[k]
    sh = sum(math.exp(-(t - h) / .11) * math.sin((t - h) * 58) for h in LAND if t > h) * .10; ca, sa = np.cos(th), np.sin(th); dx, dy = x - P[:, 0], y - P[:, 1]; T[:, 0] = dx * ca - dy * sa - dx + mv[:, 0] + sh * (y + 4.6) / 8 + rv[:, 0] * loose * 1.6; T[:, 1] = dx * sa + dy * ca - dy + mv[:, 1] - 11. * fall ** 2 + rv[:, 1] * loose * .9; T[:, 2] = np.abs(rv[:, 2]) * loose * 1.9; T[:, 2] = np.minimum(T[:, 2], 2.0)
    cr = ss(.05, .52, q) * (q1 < 0); near = np.exp(-((x - 1.85) / .55) ** 2) * (B8 == 7); T += rv * (near * cr * .07)[:, None] * (1 + .6 * math.sin(t * 70))      # it creaks where it is going to break
    fl = YF[5] + .12 + .5 * r.random(n) ** 2; yy = m[:, 1] + T[:, 1]; low = yy < fl; hole = np.abs(x + T[:, 0] - .9) < 1.5 * r.uniform(.6, 1.3, n); q5 = np.maximum(t - TK[5] - .05 - .30 * r.random(n), 0); sd = np.where(x + T[:, 0] - .9 < 0, -1., 1.); near = hole * ss(-.30, .02, t - TK[5]) * np.clip(1.1 - np.abs(x + T[:, 0] - .9), 0, 1); T[:, 0] += sd * near * .95; T[:, 2] -= near * .5; T[:, 1] = np.where(low, fl, yy) - m[:, 1] - np.where(low & hole, 8 * q5 ** 2 + 3. * q5, 0);      # he goes first, the wreck after him
    v = V * (np.minimum(loose, .5) * 4.5)[:, None]; v[:, 2] += th; return each(K, v=v, t=T.astype(F))
@scene(T8[3], 62.01, wet=False)
class house:
    def frame(t, c, p):
        yb = float(Y(t)); xb = Xb(t); lead = ss(59.2, 59.75, t) * (1 - ss(60.95, 61.6, t)); cy = (yb - .75) * (1 - lead) + (.5 * (YF[4] + YF[5]) + .15) * lead; d = 9.4 + 2.9 * lead + .5 * ss(61.4, 61.95, t) + .5 * ss(56, 58, t); cx = .35 * xb * (1 - lead); K = [frame_(), him(t), tie(t)]; nr = ss(LAND[0] + .04, LAND[1] - .04, t) * (1 - ss(LAND[1] + .06, LAND[2] + .10, t)); dn = ss(LAND[1] + .02, LAND[2] - .02, t) * (1 - ss(LAND[2] + .10, TK[5], t)); d -= 4.3 * nr + 2.6 * dn; cx += 1.55 * nr + 1.15 * dn; cy += 1.95 * nr - 1.15 * dn
        for h, at_h, n_, sd in ((LAND[0], (XS, BAR(XS) - .1, -1.1), 46, 61), (LAND[1], (1.9, BAR(1.9) - .3, -1.2), 130, 62), (LAND[2] + .08, (2.0, LOW(2.0) - .2, -1.2), 150, 63)):      # splinters, at every landing
            if 0 <= t - h < 1.2: K.append(chunks(t, h, at_h, n_, sd, rgb('#120e12', '#16040a', '#2a060c', '#3a1218', '#d9a800'), v=(1.5, 7.), g=6., drag=1.2, ax=(0, .8, .7), spread=1.2, l=(.05, .22), w=(.02, .07), wide=(.35, .12, .2)))
        # the lid flies apart
        q = t - G0
        if q < .6: L_ = lid_(); A = finer(L_, 9); r = rng(4); K += [chunks(t, G0, (0, yb * 0 + .2, 5.), 170, 5, np.stack([K0, rgb('#1c1a20'), RD]), v=(3., 13.), g=3., drag=1.6, ax=(0, .1, .3), spread=1.3, wide=(2.2, 1.4, .2), l=(.15, .5), w=(.06, .2))]
        if t < 56.2: s = spring(q + .04, 24., .42); K.append(turn(finer(glyph(word(8, 3), 203, a=RD, b=rgb('#ff5a1a'), h=.26, wild=.55, fat=1.2), 13), None, (-3.3, YF[0] + 2.95 + .8 * (1 - s), -1.0), 5.4 * (1.3 - .3 * s))); K.append(pull_(np.array([(-5.6, YF[0], -1.6), (-1.2, YF[0], -1.6), (-5.9, YF[0] + 1.6, -1.6), (-5.9, YF[0] + 4.0, -1.6)]), np.array([(-5.2, YF[0] + 5.4, -1.6), (-1.5, YF[0] + 5.4, -1.6), (-.8, YF[0] + 1.5, -1.6), (-.8, YF[0] + 4.1, -1.6)]), .06, seed=6, m=5, col=WH))
        lit = [ss(0, .06, t - TK[f] + (.03 if f else .5)) for f in range(5)]
        for f in range(5):
            if not (YF[f + 1] - 6.5 < cy < YF[f] + 7.5): continue
            for cc in range(3 if f < 4 else 1): K.append(cell(f, cc))
            if f < 3: K += jolt([floor0, floor1, floor2][f](t), t - TK[f], f)
        for f in range(6):
            if abs(YF[f] - cy) < 8: K += [slab_(f, t)] + ([chunks(t, TK[f], (Xb(TK[f]), YF[f], -.7), 90, 20 + f, np.stack([WH if f != 3 else rgb('#1c1a20'), rgb('#1c1a20'), rgb('#1c1a20'), rgb(WALL[min(f, 4)][1]), RD]), v=(1.2, 6.5), g=5. if f != 4 else 26., drag=1.3 if f != 4 else .5, ax=(0, -.35, .35), spread=1.1, l=(.06, .24), w=(.03, .09))] if t < TK[f] + 1.5 else [])
        for i, (j, tt) in enumerate(((4, T8[4]), (5, T8[5]), (6, T8[6]))):      # three windows, three words
            if abs(YF[3] - 2 - cy) < 9: qq = t - tt; on = t > TK[2] + .1; s = spring(qq + .04, 26., .42) if qq > -.04 else 0; G = jump8() if j == 4 else big8(j); st = ss(.25, .6, qq); fl = .90 + .05 * float(ss(-.26, -.05, qq)) + .02 * math.sin(t * 57) * float(ss(-.30, -.10, qq)) - .10 * pump(t, 5.) * (qq < -.3); fl = fl * (1 - s) if qq > -.04 else fl; hp = (.42 * abs(math.sin(math.pi * bt(t))) if i == 0 else 0.) * st; G = squash(G, (.16 * (1 - abs(math.sin(math.pi * bt(t)))) ** 3 if i == 0 else .05 * swing(t, 1)) * st, (0, -.45, 0), sh=(.05 * swing(t, 2, .2 * i) * st, 0)); G = dyed(G, t) if j == 6 else G; G = lin(G, np.diag([1 + .16 * fl, 1 - fl, 1 + .5 * fl]).astype(F), (0, -.5, 0)) if abs(fl) > 1e-4 else G; K.append(turn(G, rot(0, 0, .05 * swing(t, 2, .25 * i) * st)[0], ((-5.2, 0, 5.2)[i], .5 * (YF[3] + YF[4]) + .05 - .10 * (i == 1) + hp, (-2.2 + .6 * min(s, 1.)) if i != 1 else (1.6 - .75 * min(s, 1.))), 3.7 if i != 1 else 3.15)) if on else None      # the middle one stands before the hole he makes
        if abs(.5 * (YF[4] + YF[5]) - cy) < 9 and t > T8[7] - .28:      # the last one: he comes down on the end of it
            G = vat8(); yc = .5 * (YF[4] + YF[5]); s = spring(t - T8[7] - .02, 30., .35); m8 = mid(G); n = len(m8); r = rng(18); u = np.clip((t - T8[7] + .24 - .17 * r.random(n) - .05 * (m8[:, 1] + .5)) / .17, 0, 1) ** 1.7; W8 = each(turn(G, None, (0, yc, -1.6), 7.9), v=r.normal(size=(n, 3)) * (3.4 * (1 - u))[:, None], t=np.stack([r.normal(size=n) * 1.6, r.uniform(3., 8., n), r.uniform(.5, 4., n)], 1) * (1 - u)[:, None], s=np.clip(u * 4, .02, 1)); K.append(wreck(squash(W8, .07 * (1 - s) if t > T8[7] + .02 else 0., (0, YF[5] + .3, -1.6)), m8 * 7.9 + np.array([0, yc, -1.6]), t))      # it is nailed together out of what came down with him
        for i, (_, _, _, tj, off) in enumerate(GOODS):      # his things come along
            if t < tj: continue
            tt = min(t, LAND[0] - .12); e = 1 - math.exp(-(tt - tj) * 1.6); r = rng(i + 60); w_ = .85 * (tt - tj) * (1 if i % 3 else -1); R_ = math.hypot(off[0], off[2] * 2); f0 = math.atan2(off[2] * 2, off[0]); o = np.array([R_ * math.cos(f0 + w_), off[1] + .45 * math.sin(tt * 2.1 + i * 1.9), .5 * R_ * math.sin(f0 + w_)]); at = np.array([Xb(tt), float(Y(tt)), -.2]) + o * (.4 + .6 * e) + np.array([0, 2.4 * (1 - e), 0]); ta = tt; qg = t - LAND[0] + .12
            if qg > 0:      # they go on down past him and land all over the room
                fl = YF[5] + .10 + .42 * GOODS[i][2]; x1 = np.clip(at[0] + (1.6 if at[0] > XS else -2.4) + r.normal() * .4, -6.5, 6.5); z1 = float(np.clip(at[2], -2.2, 1.0)); h0 = max(at[1] - fl, .1); g = 13.; v0 = 7.5; T1 = (-v0 + math.sqrt(v0 * v0 + 4 * g * h0)) / (2 * g); u = min(qg, T1); y_ = at[1] - v0 * u - g * u * u; bo = qg - T1; y_ = fl + .55 * abs(math.sin(min(bo * 8.5, math.pi))) + .16 * abs(math.sin(clamp((bo - .37) / .22) * math.pi)) if bo > 0 else y_; ta = tt + min(qg, T1 + .35); at = np.array([at[0] + (x1 - at[0]) * min(qg / 1.0, 1), y_, at[2] + (z1 - at[2]) * min(qg, 1)]); q5 = t - TK[5] - .10 - .035 * i
                if q5 > -.3 and i % 5 < 3: at = at + (np.array([xb + (1.15 + .35 * abs(off[0])) * (1 if off[0] > 0 else -1), at[1], -.9]) - at) * ss(-.30, .05, q5) + np.array([0, -4. * max(q5, 0) - 11. * max(q5, 0) ** 2, 0])      # and some come through the floor after him
            K.append(turn(good(i), rot(ta * r.normal() * 1.9 + i, ta * r.normal() * 1.5, ta * r.normal() * 1.7)[0], at, min(1, .3 + e * 1.4)))
        L = []; vis = sorted(range(5), key=lambda f: abs(.5 * (YF[f] + YF[f + 1]) - cy))[:3]
        for f in vis: q_ = t - TK[f]; k = lit[f] * (1 + (.9 if f < 4 else 0.) * math.exp(-max(q_, 0) / .10)) * (1. if f < 4 else .62 + .38 * ss(59.42, 59.80, t)); ym = .5 * (YF[f] + YF[f + 1]) if f < 4 else yb * .4 + .6 * .5 * (YF[4] + YF[5]); L.append(lamp((-3.4, ym + .9, 5.4), to=(0, ym - .1, -2.), w=.9, h=.5, e=np.array([1., .93, .82]) * (150 if f < 4 else 250) * k, mir=0, hard=1)) if k > 0 else None
        if t < 56.4: L.append(lamp((-4., YF[0] + 6.5, 5.5), to=(-1, YF[0] + 1, -1), w=.6, h=.6, e=np.array([1., .9, .75]) * 190 * (1 + 1.4 * math.exp(-q / .08)), mir=0, hard=1))
        L += [bar((cx + 5.5, cy + 1.5, 4.5), (0, cy, -1), .15, 3.2, 3.), lamp((cx + 5.6, cy + 1.6, 6.2), to=(5.2, cy - .2, -2), w=.8, h=.8, e=np.array([1., .93, .80]) * 75, mir=0, hard=1)]
        if t > 61.2: L.append(lamp((-2.5, YW + 6., 4.), to=(0, YW, 0), w=.8, h=.8, e=np.array([.5, 1., .7]) * 260 * ss(61.2, 61.5, t), mir=0, hard=1))
        E = np.array([cx + .25 * math.sin(t * .7), cy + .25, d]); return dict(cam=shook(rolled(look(E, (cx, cy, -1.), fov=44., ap=.02, fd=float(d + .4)), 3.2 * math.sin((t - G0) * .55) * (1 - lead)), shake(t, [G0] + TK, a=.05) + shake(t, LAND, a=.09)), lamps=L, ink=[k for k in K if k is not None], bg=(.0035, .012, .009, .8), far=(90., 14.), floor=(YW, 1., 1., 0., (.004, .016, .012)), vig=.2)
# ---- the deep
KICK = [62.01, 62.54, 63.06, 63.58, 64.64, 65.70, 66.75, 67.80, 68.85, 69.91, 70.17]
SWIM = [('horsehead', HRP, HRP, 62.01, 3.0, .15, 0.), ('lion_head', INKY, GOLD, 62.54, 1.2, 1.9, -1.7), ('skull2', BLOOD, BONE, 62.54, -.6, -1.7, .9), ('bull_head', INKY, FIRE, 63.06, -2.3, .7, -.6), ('horned', MOSS, BLOOD, 63.06, 1.5, -2.6, -2.2), ('Television_01', INKY, LEMON, 63.58, -4.1, 2.6, -2.6), ('goat', BLOOD, BONE, 63.58, -4.4, -1.1, 1.3), ('grotesque', INKY, PINK, 63.58, -6.2, .9, .4), ('david', MOSS, MOSS, 64.2, -6.8, -2.7, -1.9), ('old_gas_mask', INKY, MOSS, 64.2, -8.2, 1.8, -3.)]
CLIPS = ['swim_free_1', 'swim_fly_1', 'swim_free_2', 'swim_breast_1']
def X(t): return 4.0 * (t - 62.) + sum(.45 * (1 - math.exp(-(t - h) / .25)) for h in KICK if t > h) + 0.
XM = X(72.0) + 5.2      # where it waits
def bulbx(t):
    q, i = last(KICK, t); run = X(t) + 6.9 + 1.7 * (math.exp(-max(q, 0) / .30) - math.exp(-max(q, 0) / .045)) * (1 if i >= 0 else 0) + .3 * math.sin(t * 3); g = ss(66.8, 68.0, t); return run * (1 - g) + (XM - 5.4) * g
def bulbp(t): g = ss(66.8, 68., t); return np.array([bulbx(t), (.55 + .35 * math.sin(t * 2.3)) * (1 - g) + g * (.95 + .12 * math.sin(t * 2)), .3 * math.sin(t * 1.7) * (1 - g)])
def bub(t, src, rate, life, eye, seed=0, r_=(.02, .11), up=1.8, sp=.5):
    """rings that rise"""
    r = rng(seed); i0, i1 = int(np.floor((t - life) * rate)), int(np.floor(t * rate)); k = np.arange(max(i0, 0), i1); n = len(k)
    if n < 2: return None
    tb = k / rate; q = t - tb; u = np.stack([rng([seed, int(i)]).random(6) for i in k]); P = src(tb) + (u[:, :3] - .5) * sp * (1 + q[:, None]) + np.array([0, 1, 0]) * (up * q)[:, None] + np.stack([.12 * np.sin(q * 9 + u[:, 3] * 6), 0 * q, 0 * q], 1); R = (r_[0] + (r_[1] - r_[0]) * u[:, 4] ** 2.5) * np.minimum(1, q * 8) * np.minimum(1, (life - q) * 6); z = nz(np.asarray(eye, F) - P); x = nz(np.cross(np.tile([0, 1., 0], (n, 1)), z)); y = np.cross(z, x); a = np.linspace(0, 6.6, 9)[None] + u[:, 5:6] * 6; Q = P[:, None] + (np.cos(a)[..., None] * x[:, None] + np.sin(a)[..., None] * y[:, None]) * R[:, None, None]; return ink(Q.astype(F), np.repeat(z[:, None], 9, 1).astype(F), np.maximum(R * .24, 1e-4)[:, None] * np.ones(9)[None], h=.3, a=rgb('#e8fff0'), b=rgb('#7adfae'), seed=seed, L=np.array(list(LOAD))[(k * 7919 + seed) % len(LOAD)], i=k)
RACE = {1: ((64.46, 1.9, .30, .75), (66.10, 1.3, .22, .6)), 2: ((65.02, 2.7, .30, .62), (66.30, 1.2, .2, .5)), 3: ((64.90, 1.6, .3, .8),), 4: ((65.56, 1.9, .28, .7),), 6: ((64.60, 2.0, .35, .9), (65.80, 1.6, .3, .7)), 7: ((65.3, 2.0, .4, .8),), 5: ((65.0, 1.5, .4, .9),), 0: ((65.62, .9, .16, .8),)}
WIDE = {1: 3.35, 2: -3.05, 3: 3.0, 4: -3.95, 5: 4.2, 6: -2.95, 7: 2.7, 8: -3.6, 9: 3.4}      # they come in from everywhere and close in on the lamp
def spurt(i, t): return sum(a * float(ss(h, h + up, t) * (1 - ss(h + up, h + up + dn, t))) for h, a, up, dn in RACE.get(i, ()))      # nobody stays in front for long
def pos(i, t):
    _, _, _, tp, dx, y, z = SWIM[i]; y = y + (WIDE.get(i, y) - y) * (1 - float(ss(64.35, 65.9, t))); q = t - tp; e = 1 - math.exp(-max(q, 0) / .28); g = ss(66.9, 71.6, t); s = 1 - .55 * g; surge = (.55 * math.sin(t * .9 + i * 1.7) + spurt(i, t)) * (1 - g)
    if t >= 67.9: u = ss(67.9, 71.7, t); ang = i * 2.399 + .5 + .5 * u - 1.15 * (i == 1); rr = (2.2 + .42 * i) * (1 - .52 * u) if i else .55; return np.array([XM - (12.6 + .42 * i) * (1 - u) - (5.9 + .18 * i) * u if i else XM - 11.0 * (1 - u) - 6.0 * u, -.2 + rr * math.sin(ang) * .62 + .10 * math.sin(t * 5 + i) - (.55 if not i else 0), rr * math.cos(ang) * 1.25]), 1.
    return np.array([X(t) + dx + surge - 1.2 * (1 - e), y * s + 7.5 * (1 - e) + .10 * math.sin(t * 5 + i) + .55 * g * (1 if i else .6), z * s * (1 + .5 * g)]), e
def swimmer(i, t):
    hd, C, hC, tp, *_ = SWIM[i]
    if t < tp - .01: return None
    at, e = pos(i, t); size = 3.1; pit = 1.45 * (1 - e) - .03; J, L = act(CLIPS[i % 4], i * .7 + t * [1.9, 1.5, 1.8, 1.7][i % 4], at=at, size=size, yaw=math.pi / 2, pitch=pit); J = chin_up(J, (math.cos(pit), -math.sin(pit) + .12, 0), size); lt = nz(bulbp(t) - at); return MAN(J, (math.cos(pit), .12 - math.sin(pit), 0), size, C, light=lt * np.array([.9, .7, .6]) + np.array([0, .35, .2]), head=hd, hC=hC, hs=1.75, hR=HORSE if hd == 'horsehead' else None, seed=i, lvl=1 if i < 7 else 0, hup=.02, k=1.2)
GLOW = np.stack([rgb('#d8ff5a'), rgb('#8dff6a'), rgb('#ffffff'), rgb('#fff06a')])
@hold
def plank(n, i, m): return mosaic(word(n, i), m, 30 + i, ln=.085, w=.017, fat=1.05, col=GLOW, thick=.10, loose=.6)
def shy(C, E, t, w=.40):
    """a shoal makes way for a body: it opens in front of the head, runs along the flanks and closes behind the feet. what has been stirred up glows. -> shift, glow"""
    E = np.asarray(E, float); D = np.zeros_like(C); gl = np.zeros(len(C)); z = C[:, 2].mean()
    for i in range(len(SWIM)):
        if t < SWIM[i][3]: continue
        a, e_ = pos(i, t); k = (E[2] - z) / max(E[2] - a[2], .5); c = E + (a - E) * k; L = 1.55 * k; R = w * k * e_; x, y = C[:, 0] - c[0], C[:, 1] - c[1]; r_ = R * np.clip(1 + (x + L) / (2.4 * k), 0, 1); dx = np.where(x > L, x - L, 0.); d = np.sqrt(dx * dx + y * y) + 1e-6; f = np.cbrt(d ** 3 + r_ ** 3) - d; D[:, 0] += f * dx / d; D[:, 1] += f * y / d; gl = np.maximum(gl, np.clip(f / max(R, .01), 0, 1))
    return D, gl
def swarm(n, i, m, t, t0, t1, at, size, R=None, e=1., E=None, eat=None, bend=0., dash=0.):
    """small lights that find each other, say it, and lose each other. eat=(from, to): or swim into the lamp, one after the other"""
    q = t - t0
    if q < -.30 or t > (t1 + 1.2 if eat is None else eat[1] + .02): return None
    G = turn(plank(n, i, m), R, at, size); k = len(G['P']); r = rng([n, i]); u = np.clip((q + .24) / (.24 * r.uniform(.6, 1.05, k)), 0, 1); u = u * u * (3 - 2 * u); o = r.normal(size=(k, 3)) * size * np.array([.34, .30, .24]); out = max(t - t1, 0) * r.uniform(.4, 1.3, k) * (eat is None); f = 1 + 1.6 * math.exp(-max(q, 0) / .10) if q > 0 else .8; mg = plank(n, i, m)['P'][:, 2, :2]; ph = r.uniform(0, 6.28, k); wv = np.stack([.012 * np.sin(4.1 * t + ph), .030 * np.sin(5.5 * mg[:, 0] - 6.2 * t + 1.5 * mg[:, 1]) + .010 * np.sin(5.3 * t + ph), .035 * np.sin(4.0 * mg[:, 0] - 5. * t)], 1) * size; T = o * (1 - u)[:, None] + wv @ (np.eye(3) if R is None else np.asarray(R, float).reshape(3, 3).T) * u[:, None]; V = r.normal(size=(k, 3)) * (1 - u + out)[:, None] + np.stack([0 * ph, 0 * ph, .28 * np.sin(5.5 * mg[:, 0] - 6.2 * t + 1.5 * mg[:, 1] + 1.4)], 1); S_ = np.clip(.5 + .5 * u, 0, 1) * np.clip(1.25 - .8 * out, .02, 1); gl = (1 + .30 * np.sin(9 * mg[:, 0] - 8. * t + 2 * ph))
    if eat is not None:
        C0 = np.asarray(mid(G), float); go = min(dash / 1.5, 1.); T = T + np.stack([dash + .24 * go * size * mg[:, 1], .040 * go * size * np.sin(6.5 * mg[:, 0] + 17 * t) * np.clip(.62 - mg[:, 0], 0, 1.1), 0 * ph], 1); D, w = shy(C0 + T, E, t, .40 if m > 1000 else .30); T = T + D * u[:, None]; gl = gl * (1 + 1.0 * w * u); L0 = bulbp(eat[0]); d0 = np.linalg.norm((C0 - L0) * np.array([1, 1, .5]), axis=1); rank = np.argsort(np.argsort(d0 + r.normal(size=k) * size * .045)) / max(k - 1, 1); dur = .40 + .0 * rank; g = np.clip((t - eat[0] - (eat[1] - eat[0] - .40) * rank) / dur, 0, 1); g = g ** 1.7
        P0 = C0 + T; B = bulbp(t) + r.normal(size=(k, 3)) * .10; M = .5 * (P0 + B) + np.stack([0 * ph, bend + r.normal(size=k) * (.5 + .09 * abs(bend)), 1.2 * r.normal(size=k)], 1); way = lambda g: P0 * ((1 - g) ** 2)[:, None] + M * (2 * g * (1 - g))[:, None] + B * (g * g)[:, None]; W = way(g); dr = way(np.minimum(g + .04, 1.)) - way(np.maximum(g - .04, 0.)); p = np.asarray(G['P'], float); s0 = p[:, -1] - p[:, 0]; al = np.arctan2(dr[:, 1], dr[:, 0]) - np.arctan2(s0[:, 1], s0[:, 0]); al = (al + np.pi / 2) % np.pi - np.pi / 2; V[:, 2] += al * np.clip(g * 6, 0, 1); T = W - C0; S_ = S_ * np.clip(1 - .62 * g, 0, 1) * np.clip((1 - g) * 12, .001, 1) * (1 - .45 * (bend != 0) * np.clip(g * 5, 0, 1)); gl = gl * (1 + 1.6 * g) * (1 - .5 * (bend != 0) * float(ss(64.34, 64.62, t)))      # the old words go dim when the new one is there
        G = pick(G, g < .995); ok = g < .995; V, T, S_, gl, k = V[ok], T[ok], S_[ok], gl[ok], int(ok.sum())
        if k < 2: return None
        return each(new(G, e=np.full(k, .62 * f * e, F) * gl.astype(F)), v=V, t=T.astype(F), s=S_)
    return each(new(G, e=np.full(k, .62 * f * e * math.exp(-max(t - t1, 0) * 2.2), F) * gl.astype(F)), v=V, t=(T + (r.normal(size=(k, 3)) * .8 + np.array([-1.6, .2, .4])) * out[:, None]).astype(F), s=S_)
def dust_(E, t, n=520): r = rng(44); B = np.array([26., 15., 22.]); P = (r.random((n, 3)) * B - np.asarray(E) + np.stack([0 * r.random(n), .25 * t * r.random(n), 0 * r.random(n)], 1)) % B - B / 2 + np.asarray(E); d = nz(r.normal(size=(n, 3))) * r.uniform(.02, .06, n)[:, None]; return new(pull_(P - d, P + d, r.uniform(.006, .02, n), seed=2, m=3, face=nz(np.asarray(E, F) - P), col=any_of(rgb('#1f6a48', '#4ab87a', '#a8f0a0'), n, r), h=.3), e=np.full(n, .10, F))
def lamp_(t, on=1.):
    B = statue('lightbulb_01', rgb('#ffcf50', '#ffe88a', '#fff8d0', '#ffffff'), t=(0, 0, 0), s=1.25, k=1.3, seed=3, lvl=1); yb = mid(B)[:, 1] > 9; at = bulbp(t); B = turn(new(B, e=np.full(len(B['P']), 2.4 * on, F)), rot(0, math.pi, .25 * math.sin(t * 2.3))[0], at, 1 + .34 * gulp(t) * (1 + .10 * math.sin(t * 41))); g = ss(66.8, 68., t); s = np.linspace(0, 1, 9); A0 = at + np.array([0, .62, 0]); A2 = (np.array([X(t) + 15., 7.5, -1.5])) * (1 - g) + np.array([XM + .8, 9.6, 0]) * g; A1 = A0 + np.array([.2, 4.6, 0]); P = (A0 * ((1 - s) ** 2)[:, None] + A1 * (2 * s * (1 - s))[:, None] + A2 * (s * s)[:, None])[None].astype(F); St = ink(np.concatenate([P, P + np.array([.02, .03, .10], F)]), facing(np.concatenate([P, P]), (at[0] - 4, 2, 9)), np.array([.11, .06])[:, None] * np.linspace(.6, 2.2, 9)[None], h=.25, a=np.stack([rgb('#0c3a26'), rgb('#3a9a5a')]), b=rgb('#041a10'), seed=8, e=np.array([.03, .08], F)); r = rng(15); n = 130; a = r.random(n) * 6.283; ri = .75 + .5 * r.random(n); l = r.uniform(.3, 1.5, n); return [B, St], at
def halo2(at, eye, t, on, n=150): r = rng(15); a = r.random(n) * 6.283; ri = .85 + .4 * r.random(n); l = r.uniform(.25, 1.7, n) * (1 + .15 * np.sin(t * 8 + a * 3)); z = nz(np.asarray(eye, F) - at); x = nz(np.cross(np.array([0, 1., 0]), z)); y = np.cross(z, x); u = np.cos(a)[:, None] * x + np.sin(a)[:, None] * y; return new(pull_(at + u * ri[:, None] - z * .3, at + u * (ri + l)[:, None] - z * .3, r.uniform(.010, .035, n), seed=15, m=5, face=z, col=rgb('#fff0a0'), col2=rgb('#ffb020'), h=.2), e=np.full(n, .55 * on, F))
def gulp(t): return .45 * float(ss(65.0, 65.6, t) * (1 - ss(66.78, 67.0, t))) + .75 * float(ss(66.2, 66.72, t) * (1 - ss(66.76, 66.95, t)))      # it swells with what it eats
def flare(t): return .8 + .9 * max(math.exp(-(t - h) / .12) if t >= h else 0 for h in KICK) + gulp(t)
def plunge(t, E):
    q = t - 62.01
    if q > 2.6: return []
    r = rng(91); n = 620; a = r.random(n) * 6.283; rad = .25 + 2.6 * r.random(n) ** 1.3; V = np.stack([np.cos(a) * (2 + 9 * r.random(n)), r.uniform(-9., 5., n), np.sin(a) * (2 + 7 * r.random(n))], 1); P0 = np.stack([X(62.01) + 2.6 + np.cos(a) * rad * .5, 1.5 + 4.5 * r.random(n), np.sin(a) * rad * .5], 1); O = [streak(thrown(P0, V, -3.2, 3.0), q + .02, r.uniform(.03, .11, n), E, r.uniform(.02, .11, n) * clamp(1.3 - q / 1.7) + 1e-4, a=rgb('#f4fff8'), b=rgb('#9af0c0'), h=.45, seed=91)]
    for i in range(0, len(GOODS)):
        off = np.array(GOODS[i][4]); g = 1 - math.exp(-q / .30); at = np.array([X(62.01) + 2.6 + off[0] * (1.2 + .5 * g), 7.5 - off[1] * .4 - g * (5.4 + .25 * off[1]) - .55 * q, off[2] * 2.5 - 1.8 * (i % 2)]); O.append(turn(good(i), rot(i + q * .5, q * .4 + i, .5 * q)[0], at, 1.))
    return O
@scene(62.01, 67.9, wet=False)
class hunt:
    def frame(t, c, p):
        x = X(t); g = ss(66.9, 67.9, t); q = t - 62.01; a = math.radians(-90 * g * .999); cx = x + 1.7 + 1.2 * g; D = 10.2 + 1.2 * math.exp(-q / .35) - .8 * ss(64.4, 66.5, t); E = np.array([cx + D * math.sin(a) * 1.0, .1 + 1.4 * g + .25 * math.sin(t), D * math.cos(a)]); A = np.array([cx + 1.5 * g, .15 + .5 * g, 0]); on = flare(t); B, at = lamp_(t, on); K = B + [halo2(at, E, t, on), dust_(E, t)] + plunge(t, E) + [swimmer(i, t) for i in range(len(SWIM))]
        for i in range(len(SWIM)):
            tp = SWIM[i][3]; q_ = t - tp
            if q_ < 0: continue
            src = lambda tb, i=i: np.stack([pos(i, b)[0] for b in tb]) + np.array([.9, .25, .1]); K.append(bub(t, src, 22, 1.5, E, seed=i))
            if q_ < 1.6: at0 = pos(i, tp + .35)[0]; r = rng(i + 3); n = 90; V = cone(n, r, (0, 1, 0), .35, (1., 7.)); yy = r.random(n) * 6; P0 = np.stack([at0[0] + r.normal(size=n) * .35, at0[1] - 1 + yy, at0[2] + r.normal(size=n) * .35], 1); K.append(streak(thrown(P0, V, -2.5, 2.2), q_, r.uniform(.05, .16, n), E, r.uniform(.012, .06, n) * max(1 - q_ / 1.6, .02), a=rgb('#f0fff4'), b=rgb('#8ae0b0'), h=.4, seed=i))
        cz = lambda q0: X(q0) + 1.7
        # they are asked who will go first. the word goes first: it overtakes all of them and is swallowed
        K += [swarm(9, 0, 760, t, T9[0], 64.7, (cz(63.4) - 5.6, .5, -7.), 7.2, E=E, eat=(64.50, 65.75), bend=-12.5), swarm(9, 1, 760, t, T9[1], 65.2, (cz(63.4) + 2.7, .3, -7.), 7.2, E=E, eat=(64.66, 65.95), bend=12.5), swarm(9, 2, 1250, t, T9[2], 66.75, (cz(65.4) + .8, .2, -7.5), 11.8, E=E, eat=(65.98, 66.78), dash=4.1 * max(t - 65.42, 0) + 3.4 * float(ss(65.50, 66.25, t)))]
        L = [lamp(at + np.array([0, 0, .0]), to=at + np.array([-1, 0, 0]), w=.5, h=.5, e=np.array([1., .74, .30]) * 95 * on, mir=0, hard=0), lamp((x + 1, 9., 2.5), to=(x, 0, 0), w=2.5, h=2.5, e=np.array([.22, 1., .55]) * 16, mir=0), lamp((x - 6, 3., 7.), to=(x, 0, 0), w=.8, h=.8, e=np.array([.6, 1., .8]) * 90, mir=0, hard=1), bar((x - 3, 4., 5.), (x, 0, 0), 4., .2, 3.)]; return dict(cam=shook(rolled(look(E, A, fov=44., ap=.02, fd=float(D)), 4 * math.sin(t * .9) + 9 * math.exp(-q / .3)), shake(t, KICK[:4] + [T9[2]], a=.045)), lamps=L, ink=[k for k in K if k is not None], bg=(.0022, .013, .0095, 1.), far=(80., 14.), vig=.3)
# ---- what the lamp belongs to
A_ = 7.0
@hold
def teeth(up):
    r = rng([up, 5]); n = 25 if up else 21; x = (np.linspace(-1, 1, n) + r.normal(size=n) * .02) * A_ * .97; l = r.uniform(1.1, 2.4, n) * (1.0 + .9 * (r.random(n) < .33)) * (1 - .35 * np.abs(x / A_) ** 2); y = np.sqrt(np.maximum(1 - (x / A_) ** 2, 0)); z = .9 * (1 - (x / A_) ** 2) + r.normal(size=n) * .15; s = np.linspace(0, 1, 9); d = -1 if up else 1; O, N, W, C = [], [], [], []
    for k in range(3):
        P = np.stack([x[:, None] + (k - 1) * .055 * (1 - s) + (.12 * x / A_)[:, None] * s * -l[:, None] * .6, d * s * l[:, None], z[:, None] + .55 * np.sin(s * 2.2) * l[:, None] * .28 + (.05 if k == 1 else 0)], -1); O.append(P); N.append(np.tile(np.array([(k - 1) * .7, 0, 1.]), (n, 1))); W.append((.115 + .035 * l)[:, None] * (1 - s ** 1.6 * .97) * (1 if k == 1 else .8)); C.append(np.tile([rgb('#8a7a3a'), rgb('#fff6d0'), rgb('#d8c88a')][k], (n, 1)))
    P = np.concatenate(O).astype(F); C = np.concatenate(C); return ink(P, facing(P, (0, 0, 30)), np.concatenate(W).astype(F), h=.12, a=C, b=np.minimum(C * F(1.15), 1), seed=5 + up, g=.05), np.tile(y, 3), n
@hold
def skin():
    r = rng(51); n = 1500; a = r.random(n) * 6.283; u = r.random(n) ** .8; rx = A_ * 1.02 + 8.5 * u; ry = 1.; l = r.uniform(.4, 1.5, n); return a, u, l, r.uniform(.07, .24, n), any_of(rgb('#04140e', '#072419', '#0c3a26', '#1a0a10', '#3a0a14', '#0a0c0e', '#1f6a44'), n, r, [.24, .22, .16, .12, .08, .13, .05]), r.normal(size=n), r.normal(size=n)
@hold
def throat(): r = rng(52); n = 700; return r.random(n) * 6.283, r.random(n), r.uniform(.5, 2.2, n), r.uniform(.08, .26, n), any_of(rgb('#2a0208', '#5a0410', '#8a0818', '#c01020', '#14040a', '#ff3a3a'), n, r, [.26, .26, .2, .12, .12, .04])
def beast(t, b, eyes, lum):
    """its face, looking at us along +z: b: half the height of the open mouth"""
    O = []; yl = -.8
    for up in (1, 0): K, y, n = teeth(up); d = 1 if up else -1; O.append(each(K, t=np.stack([0 * y, yl + d * (y * b + .10 * np.sin(np.arange(len(y)) * 1.7)), 0 * y], 1)))
    a, u, l, w, C, j, j2 = skin(); a = a + (.055 * np.sin(1.9 * t + 6. * u + .8 * j) + .02 * np.sin(7 * t + 9 * u)) * (.4 + u); u = np.clip(u + .022 * np.sin(2.4 * t - 5 * u + a) + .030 * pump(t, 3.) * u, 0, 1.2); co, si = np.cos(a), np.sin(a); rx = A_ * 1.02 + 8.5 * u; ry = b + .25 + 7.5 * u; P = np.stack([co * rx, yl + si * ry, .7 - 5.5 * u ** 1.5 + .25 * j], 1); T = np.stack([-si * rx, co * ry, 0 * a], 1); T = nz(T + .35 * np.stack([co, si, 0 * a], 1) * j2[:, None] * rx[:, None]); O.append(pull_(P - T * l[:, None], P + T * l[:, None], w, seed=51, m=5, bow=.05, face=nz(np.stack([co * .4, si * .4, 1 + 0 * a], 1)), col=C, col2=np.minimum(C * F(1.7), 1), h=.4))
    a, u, l, w, C = throat(); u = (u + .42 * t) % 1.; a = a + .9 * u + .25 * t; w = w * np.clip(u / .08, .03, 1) * np.clip((1 - u) / .08, .03, 1); co, si = np.cos(a), np.sin(a); s = 1 - .75 * u; P = np.stack([co * A_ * s, yl + si * b * s, -.3 - 13. * u], 1); Q = np.stack([co * A_ * s * .82, yl + si * b * s * .82, -.3 - 13. * u - l * 1.6], 1); K = pull_(P, Q, w * (1.1 - .5 * u), seed=52, m=5, face=nz(np.stack([-co, -si, .5 + 0 * a], 1)), col=C, col2=C * F(.6), h=.4); O.append(new(K, e=np.full(len(a), .05 * lum, F)))
    s = np.linspace(-1, 1, 25); x = s * A_; y = np.sqrt(np.maximum(1 - s * s, 0)) * b; z = .9 * (1 - s * s)
    for d in (1, -1):
        for k in range(3): P = np.stack([x[:-1:2], yl + d * (y[:-1:2] + .12 * k), z[:-1:2] + .1 - .1 * k], 1); Q = np.stack([x[2::2], yl + d * (y[2::2] + .12 * k), z[2::2] + .1 - .1 * k], 1); O.append(pull_(P, Q, .17 - .02 * k, seed=60 + k + d, m=5, col=[rgb('#c01028'), rgb('#7a0818'), rgb('#3a0610')][k], col2=rgb('#ff4a5a') if k == 0 else rgb('#5a0612'), h=.3, bow=0.))
    for i, x in enumerate((-6.0, 6.0)):      # its eyes are the word
        o = eyes[i]
        if o <= .01: continue
        r = rng(i + 70); at = np.array([x, 5.9 + max(b - 2, 0) * .75, .3]); n = 90; aa = np.arange(n) / n * 6.283 + r.normal(size=n) * .03 + (.55 if i else -.55) * t; r0 = 2.25 + r.normal(size=n) * .05; r1 = r0 + r.uniform(.5, 1.25, n) * (1 + .30 * np.sin(4 * aa - 7 * t) + .35 * pump(t, 3.)); q = np.stack([np.cos(aa), np.sin(aa) * o, 0 * aa], 1); O.append(new(pull_(at + q * r0[:, None], at + q * r1[:, None] - np.array([0, 0, .5]), r.uniform(.05, .13, n), seed=70 + i, m=5, col=any_of(rgb('#ffd800', '#ff8a00', '#c8ff3a', '#e3120b'), n, r), col2=any_of(rgb('#ff6a00', '#7a0410', '#2a6a1a'), n, r), h=.3), e=np.full(n, .28 * o * lum, F))); G = finer(glyph(word(9, 5 + i), 95 + i, a=rgb('#f4ff8a'), b=rgb('#c8ff3a'), h=.22, wild=.35, fat=1.15), 13); G = turn(new(G, e=np.full(len(G['P']), 1.0 * lum, F)), None, at + np.array([0, 0, .25]), 4.0); G = warp(G, lambda P: np.stack([P[..., 0], at[1] + (P[..., 1] - at[1]) * o, P[..., 2]], -1)); O.append(G)
    return O
@scene(67.9, 72.01, wet=False)
class maw:
    def frame(t, c, p):
        x = X(t); on = flare(t) * (1 + .8 * math.exp(-max(t - 69.91, 0) / .2) * (t > 69.91)); shut_ = ss(71.62, 71.97, t) ** 2.2; b = (1.5 + .25 * math.sin(t * 1.5) + 1.1 * spring(t - 69.91, 10., .6) * (t > 69.91) + 2.4 * (spring(t - 70.43, 9., .5) if t > 70.43 else 0)) * (1 - shut_) + .04; ey = [spring(t - T9[5] + .04, 20., .45) if t > T9[5] - .04 else 0, spring(t - T9[6] + .04, 20., .45) if t > T9[6] - .04 else 0]; ey = [e * (1 - .75 * math.exp(-((t - 70.75) / .05) ** 2)) for e in ey]; lum = 1 + .9 * math.exp(-max(t - 70.43, 0) / .15) * (t > 70.43); R, o = frame((XM, 0, 0), (-1, 0, 0)); K = [turn(k, R, o) for k in beast(t, b, ey, lum)]; B, at = lamp_(t, on)
        D = path(t, [(67.9, (24., 0, 0)), (68.7, (21.5, 0, 0)), (69.1, (18.5, 0, 0)), (70.4, (17.2, 0, 0)), (71.5, (14.5, 0, 0)), (72.0, (8.5, 0, 0))])[0]; E = np.array([XM - D, 1.3 + .2 * math.sin(t), .5 * math.sin(t * 1.3)]); K += B + [halo2(at, E, t, on, 90), dust_(E, t)] + [swimmer(i, t) for i in range(len(SWIM))]
        K += [swarm(9, 3, 620, t, T9[3], T9[5] - .05, (XM - 3.5, .8, -5.4), 5.6, R), swarm(9, 4, 620, t, T9[4], T9[5] - .02, (XM - 3.5, .8, 5.4), 5.6, R)]
        for i in range(len(SWIM)): src = lambda tb, i=i: np.stack([pos(i, b_)[0] for b_ in tb]) + np.array([.9, .25, .1]); K.append(bub(t, src, 14, 1.4, E, seed=i))
        see = .03 + .97 * ss(69.0, 69.25, t); L = [lamp(at + np.array([-.1, 0, 0]), to=at + np.array([5., -.5, 0]), w=.6, h=.6, e=np.array([1., .74, .30]) * 190 * on * see, mir=0, hard=0), lamp((XM - 7., 12., 0), to=(XM, 0, 0), w=3., h=3., e=np.array([.25, 1., .55]) * 60 * see, mir=0), lamp((XM - 14., -7., -6.), to=(XM, 0, 0), w=1., h=1., e=np.array([.5, 1., .7]) * 170 * see, mir=0, hard=1), lamp((XM - .5, 5.5, -9.5), to=(XM - 2, 5, 0), w=.4, h=2., e=np.array([1., .15, .1]) * 60 * see, mir=0, hard=1)]
        return dict(cam=shook(rolled(look(E, (XM, 1.75 + .5 * max(b - 2, 0) * .4 - 1.4 * shut_, 0), fov=50., ap=.03, fd=float(D - 1.)), 3 * math.sin(t * 1.1)), shake(t, [T9[5], T9[6], 69.91, 70.43, 71.97], a=.07)), lamps=L, ink=[k for k in K if k is not None], bg=(.0018, .0095, .007, 1.), far=(120., 14.), vig=.3)
