# -*- coding: utf-8 -*-
"""88.29 - 96.51: a face with its eyes shut is blown away, and what is blown away is the word for it, each time smaller and paler. then memory puts the face together again, and every piece of it is somebody else"""
from stage import *
from moves import *
import props      # screens, dials, candles
S = begin(); T10 = [at_(10, i) for i in range(7)]; T11 = [at_(11, i) for i in range(9)]; SZ = 3.6; YH = 1.6; END = 96.507
FACE_ = rgb('#120612', '#4a0f45', '#c01432', '#ff4a24', '#ff9d5c', '#ffd9b0', '#fff6e8'); SPICE = rgb('#00a878', '#e6d800', '#ff2e88')
SOOT = rgb('#030304', '#0a0a0c', '#19181c', '#3b383f', '#a8a39c'); RAW = rgb('#0a0102', '#3a050a', '#9a0c12', '#e0362a', '#ffb49c'); BLOOD = rgb('#0b0a0c', '#5a0a14', '#c01432', '#ff5a34', '#ffd9b0'); PLUM = rgb('#0b0a0c', '#2a0a2e', '#6a1450', '#c01a5a', '#ff8aa0', '#ffe0d8'); BONE_ = rgb('#0b0a0c', '#3a3336', '#8f857c', '#d9d0c2', '#fffaf0')
@hold
def head(): return turn(statue('goethe', FACE_, light=(-.75, .6, .45), spice=SPICE, much=.07, jit=.12, streak=.3), None, (0, YH, 0), SZ)
def wind(K, x0, a, seed=1, dirn=(1., .46, .16), t=0., gone=None, L=2.9, p=1.7):
    """whatever lies beyond x0 is carried off, the further the wilder. gone: how long the wind has had a stroke that lay there; what has left the picture on the right comes off the edge again, so it never stops. and what lies next to the edge is lifting already"""
    r = rng(seed); c = mid(K); n = len(c); x = c[:, 0] + r.normal(size=n) * .22; s0 = x - x0; d = nz(np.asarray(dirn, F) + r.normal(size=(n, 3)) * [.10, .20, .26]); f = r.uniform(.6, 2.6, n); V = r.normal(size=(n, 3)); s = np.clip(s0, 0, None); on = s0 > 0; z = None; dx = 0.
    if gone is not None: u = (np.clip(s / L, 0, .97) ** (1 / p) + gone(x) * r.uniform(.75, 1.30, n)) % 1.; u = np.where(on, u, 0.); s = L * u ** p; dx = np.where(on, s - s0, 0.); z = np.where(on, np.clip(.12 + u / .12, 0, 1), 1.)
    T = d * (a * s ** 1.6 * f)[:, None] + np.stack([dx + 0 * s, .22 * np.sin(s * 2.4 + c[:, 1] * 2. - 5.5 * t) * s, 0 * s], 1); v = V * (np.minimum(s * 1.6, 2.6 + .4 * s))[:, None]
    if gone is not None: e = np.clip(1 + s0 / .75, 0, 1) ** 1.4 * ~on; th = 1.15 * e * (.5 + .5 * np.sin(r.uniform(8., 17., n) * t + r.uniform(0, 6.28, n))); h = np.sqrt(dot(K['P'][:, -1] - c, K['P'][:, -1] - c)); v = v + np.stack([0 * th, -th, .25 * th], 1); T = T + np.stack([h * (np.cos(th) - 1), 0 * th, h * np.sin(th) + .02 * e], 1)
    k = (c[:, 0] + T[:, 0] < 9.) & (np.abs(T[:, 1]) < 7); return pick(each(K, v, T, z), k)
EDGE = [1.9, .75, .28, -.12, -.45, -.74, -1.02, -2.3]      # how far the wind has got, blow by blow
def front(t):
    q, i = last(T10, t); f = lambda j, x: EDGE[j] + .30 * x * (EDGE[min(j + 1, 7)] - EDGE[j]) * (j < 7)
    if i < 0: return EDGE[0]
    d = (T10[i + 1] if i < 6 else 92.6) - T10[i]; return f(i, i > 0) + (f(i + 1, ss(.1, d, q)) - f(i, i > 0)) * snap(q + .05, .26, 3.) - 1.2 * ss(91.95, 92.3, t)
def go_(t): return .27 * (t - 88.29) + sum(.13 * snap(t - k + .04, .32, 3.) for k in T10 if t > k - .04)      # how much wind there has been
_T = np.arange(88.25, 92.45, 1 / 120); _X = np.minimum.accumulate([front(q) for q in _T]); _G = np.array([go_(q) for q in _T])
def held(t): return lambda x: go_(t) - np.interp(-x, -_X, _G)      # it has had that one since the edge came by
# ---- the word: where, how big, in what paint. every time there is less of it, and it lies lower
WD = [(2.96, 2.06, 1.90, .05), (4.76, 1.98, 1.90, -.05), (2.78, .60, 1.30, -.05), (4.04, .67, 1.30, .06), (2.36, -.37, .92, .05), (3.28, -.33, .92, -.04), (4.20, -.38, .92, .05)]; ZW = .75
PT = [('#0b0a0c', '#c01432'), ('#0b0a0c', '#c01432'), ('#3a0a14', '#d2483a'), ('#3a0a14', '#d2483a'), ('#7a3a34', '#d8947c'), ('#8a4a42', '#e0a48e'), ('#9a5c52', '#e8b8a4')]; GO = [90.78, 90.92, 91.95, 92.08, 92.72, 92.82, 92.94]
@hold
def let_(i): x, y, s, a = WD[i]; return turn(finer(glyph(word(10, i), 500 + i, a=rgb(PT[i][0]), b=rgb(PT[i][1]), h=.30, wild=.7, fat=1.2), 9), rot(0, 0, a)[0], (x, y, ZW), s)
def flown(i, t):
    """the strokes come off his face, drop out of the wind and lie down as a word. later the wind has them again"""
    G = let_(i); n = len(G['P']); r = rng([i, 5]); c = mid(G); u = np.clip((t - T10[i] + .20 - .06 * r.random(n)) / .19, 0, 1); x = u ** 1.6
    if x.max() <= 0: return None
    e = max(t - T10[i], 0); o = np.stack([EDGE[i + 1] + .6 + .9 * r.random(n), YH + r.uniform(.2, 1.7, n), .8 + .6 * r.random(n)], 1); ph = r.uniform(0, 6.28, n); fl = .05 * np.sin(t * 13 + ph)[:, None] * r.normal(size=(n, 3)) * min(e * 3, 1); G = each(G, v=r.normal(size=(n, 3)) * (2.4 * (1 - x))[:, None] + fl, t=(o - c) * (1 - x)[:, None] + np.stack([0 * x, .5 * x * (1 - x) * 4 * (r.random(n) - .2), 1.0 * x * (1 - x)], 1), s=.45 + .55 * x); G = pick(G, u > 0)
    x_, y_, s_, _ = WD[i]; k = ss(.0, .3, e); lost = max(t - GO[i], 0); G = flag(G, t, x_ - .5 * s_, y_, s_, k=(.045 + .020 * math.exp(-e / .25)) * k * (1 + 3 * min(lost, .4)), f=10.5, ph=i * 1.9)
    if lost and i < 4: G = wind(G, x_ + s_ * .62 - 3.0 * lost ** .8, 1.7 + 2.2 * lost, seed=i + 70, dirn=(1., .55, .05)); G = turned(G, t) if t > TURN else G
    if lost and i > 3: G = mirror(wind(mirror(G), -x_ + s_ * .62 - 3.4 * lost ** .8, 1.9 + 3.6 * lost, seed=i + 70, dirn=(1., .30, .10)))      # by then it blows the other way
    return G if len(G['P']) else None
@hold
def crumb(i): x, y, s, a = WD[i]; return turn(finer(mosaic(word(10, i), 90, 520 + i, col=rgb(*PT[i], '#ff4a24' if i < 4 else PT[i][1]), ln=.15, w=.020), 9), rot(0, 0, a)[0], (x, y, ZW + .04), s)
def shed(i, t):
    """all the time a little of the word goes off with the wind"""
    e = t - T10[i] - .10
    if e <= 0: return None
    K = crumb(i); n = len(K['P']); r = rng([i, 6]); v = r.uniform(.45, .85, n); q = r.random(n) + e * v; u = q % 1.; k = (q >= 1) & (t - u / v < GO[i]); f = r.uniform(.6, 1.9, n); T = nz(np.array([1., .42, .10]) + r.normal(size=(n, 3)) * [.05, .22, .30]) * (4.2 * u ** 2.1 * f)[:, None]; T[:, 1] += .16 * np.sin(6 * u - 6 * t + r.uniform(0, 6.28, n)) * u; return pick(each(K, r.normal(size=(n, 3)) * (5 * u)[:, None], T, np.clip(1.25 - u, .1, 1) * np.clip((1 - u) * 7, .02, 1)), k) if k.any() else None
def studio(f=0., k=1.): return [lamp((-6., 6.5, 5.), to=(0, 1.5, 0), w=.4, h=.4, e=900. * k * (1 + .22 * f), mir=0, hard=1), lamp((0., 8., 3.), to=(0, 1, 0), w=5., h=.6, e=5. * k, lit=0), lamp((-7., 2., 2.), to=(0, 1, 0), w=.3, h=4., e=6. * k, lit=0)]
YAW = [(88.2, (-.16, 0)), (90.2, (.0, 0)), (92.2, (.15, 0)), (94.2, (-.02, 0)), (95.5, (-.14, 0)), (96.6, (-.18, 0))]
def eye_(t):
    """one long look at him, from too near to a little too far, and back"""
    u = t - 88.29; pb = 1 - (1 - clamp(u / .85)) ** 3; v = ss(92.0, 96.0, t); E = np.array([.0, 1.55, 3.9]) * (1 - pb) + np.array([1.62 + .05 * u, 1.70 + .03 * math.sin(t), 7.65 - .05 * u]) * pb; A = np.array([-.10, 1.62, 0]) * (1 - pb) + np.array([1.62, 1.52 - .20 * ss(90.9, 91.5, t) * (1 - ss(92.2, 92.9, t)), 0]) * pb; E, A = E + np.array([-.25, .05, -.15]) * v, A + np.array([.0, .03, 0]) * v; y = float(path(t, YAW)[0]) * pb; d = E - A; return A + np.array([d[0] * math.cos(y) + d[2] * math.sin(y), d[1], d[2] * math.cos(y) - d[0] * math.sin(y)]), A, -9 * (1 - pb) + 1.2 * math.sin(t * 1.3)
def worn(t):
    """what the wind has left of him"""
    q, i = last(T10, t); b = sum(math.exp(-(t - k) / .30) * math.sin(min((t - k) / .07, 1.57)) for k in T10 if 0 < t - k < 2.5); H = turn(head(), rot(.05 * b + .02 * math.sin(t * 2.1), 0, -.085 * b + .02 * math.sin(t * 1.7))[0], (.05 * b, 0, 0), at=(0, YH - 1.7, -.2)); return wind(H, front(t), 1.05 + .35 * math.exp(-max(q, 0) / .2), t=t, gone=held(t))
TURN = T11[0] - .03
def turned(G, t):
    """carried off to the left by the wind that has turned round, those on that side first"""
    q = t - TURN; c = mid(G); id_ = np.asarray(G['i'], float); h = lambda s_: (np.sin(id_ * 12.9898 + s_ * 78.233) * 43758.5453) % 1.; e = np.maximum(q - .05 * h(1) - .012 * np.clip(4. - c[:, 0], 0, 6), 0); d = 62. * e ** 1.55 * (.7 + .6 * h(2)); G = each(G, v=np.stack([h(3) - .5, h(4) - .5, h(5) - .2], 1) * (18. * e)[:, None], t=np.stack([-d, .30 * d * (h(6) - .45), .22 * d * h(7)], 1)); return pick(G, c[:, 0] - d > -5.5)
def swept(t):
    """the wind turns round. what brings the one one remembers takes away what was left of the one who was there"""
    return turned(worn(min(t, 92.44)), t)
def mirror(K): return new(K, P=K['P'] * F([-1, 1, 1]), N=K['N'] * F([-1, 1, 1]))
@scene(88.29, T11[0], wet=False)
class forget:
    def frame(t, c, p):
        q, i = last(T10, t); f = math.exp(-max(q, 0) / .08) if i >= 0 else 0.; K = [worn(t), brought(0, t)] + [flown(j, t) for j in range(7) if t > T10[j] - .2] + [shed(j, t) for j in range(7)]; E, A, ro = eye_(t)
        return dict(cam=shook(rolled(look(E, A, fov=40., ap=.012, fd=float(np.linalg.norm(E - A)) - .9), ro), shake(t, T10, a=.035)), lamps=studio(f), ink=[k for k in K if k is not None and len(k['P'])], bg=(.80, .79, .755, .55), far=(100., 20.), ex=1. + .9 * math.exp(-(t - 88.29) / .06), vig=.15)
# ---- and there he is again
KO = 3.3 / 5.6; XF = -.50
PLAS = rgb('#8e897e', '#cfcabd', '#efeadd', '#fffdf4', '#ffffff'); APPLE = rgb('#3a0208', '#a00a12', '#e3120b', '#ff5a3a', '#ffd0b0'); LEAF = rgb('#04110c', '#0b4a35', '#14a06a', '#a8f0b0', '#ffffff'); GRAPE = rgb('#08040c', '#3a0a5a', '#8a1fc0', '#e080ff', '#ffffff'); CAKE = rgb('#4a0424', '#d8104e', '#ff6a9a', '#ffd0dc', '#ffffff')
OB = [  # somebody was there, that much is certain. his eyes were like a watch and like an apple, his nose was like a pistol...
    ('goethe', PLAS, 5.6, (0, -.10, 0), (0, 0, 0)), ('pocket_watch', GOLD, 1.80, (-.95, -.10, 1.62), (0, 0, .10)), ('food_apple_01', APPLE, 2.0, (1.04, -.14, 1.55), (0, .1, 0)), ('pistol', INKY, 2.1, (.06, -.78, 2.05), (0, .15, -1.75)), ('croissant', FIRE, 2.6, (0, -1.42, 1.90), (0, .1, 0)),
    ('Camera_01', LEAF, 2.0, (-2.12, -.35, .55), (1.57, 0, 0)), ('Megaphone_01', GRAPE, 2.1, (2.20, -.30, .62), (.5 * math.pi, 0, .25)), ('strawberry_chocolate_cake', CAKE, 3.7, (0, 2.12, .95), (0, .38, 0)), ('rubber_duck_toy', LEMON, 1.35, (.35, 3.02, 1.15), (-.5, .1, .1))]
@hold
def feat(i): n, C, s, at, (a, b, c) = OB[i]; K = statue(part(n) if n in PIECE else n, C, light=(-.70, .58, .5), s=s, R=rot(a, b, c)[0], seed=i + 2, streak=.26, jit=.12); return turn(K, FACES, tuple(place(i)), KO)
FACES = rot(.24)[0]      # towards us
def place(i): return np.array([XF, YH, 0.]) + FACES @ (np.array(OB[i][3], float) + [0, .10, 0]) * KO
WR = [(2.572, 3.163, 0.874, 0.05), (3.447, 3.202, 0.874, -0.05), (4.321, 3.144, 0.874, 0.04), (5.194, 3.202, 0.874, -0.04), (2.734, 2.03, 1.197, 0.05), (3.95, 2.088, 1.197, -0.05), (5.109, 2.011, 1.159, 0.05), (3.048, 0.398, 1.748, -0.04), (4.824, 0.456, 1.748, 0.05)]
TINT = rgb('#5a5464', '#d89a00', '#c01432', '#3a3450', '#f0541a', '#0b8a56', '#8a1fc0', '#e0145a', '#e8b400')      # every word has some of the paint of the thing it came with
@hold
def back_(i): x, y, s, a = WR[i]; return turn(finer(glyph(word(11, i), 540 + i, a=rgb('#0b0a0c'), b=TINT[i], h=.30, wild=.65, fat=1.16), 9), rot(0, 0, a)[0], (x, y, .35), s)
def gust(t): return sum(math.exp(-(t - k) / .15) * min((t - k + .14) / .10, 1.) for k in T11 if t > k - .14)
def brought(j, t):
    """it comes on the same gust as the thing it belongs to, and is torn off it where it has to stay: shoots past, is held, swings back, and with every next gust it all flutters again"""
    u = t - T11[j]; G = back_(j); n = len(G['P']); r = rng([j, 23]); q = u + .20 - .055 * r.random(n); k = q > 0
    if not k.any(): return None
    x_, y_, s_, _ = WR[j]; x = np.clip(q / .15, 0, 1); c = mid(G); e = np.maximum(q - .15, 0); past = -.46 * np.exp(-e / .080) * np.sin(np.minimum(e * 20., 30.)) * (e > 0); far = np.stack([6.4 + 2.6 * r.random(n) - c[:, 0], .40 * r.normal(size=n) + .35, .9 * r.random(n)], 1)
    G = each(G, v=r.normal(size=(n, 3)) * ((1 - x) * 2.4)[:, None] + np.array([.15, .55, .5]) * past[:, None], t=far * (1 - x)[:, None] + np.stack([past * r.uniform(.75, 1.25, n), .16 * past * r.normal(size=n), -.25 * past], 1), s=.65 + .35 * x); G = flag(G, t, x_ - .5 * s_, y_, s_, k=.010 + .036 * gust(t) * ss(.0, .1, u), f=12., ph=j * 1.7); return pick(G, k)
def lens(x): return .50 * np.clip(1 - x * x, 0, 1) ** .78      # the shape an eye is cut out in, half as wide as 1
def seer(gx, gy, open_=1.):
    """an eye out of a magazine. it is the only one that is open"""
    r = rng(41); L = []; m = 15; y = np.linspace(-.44, .46, m) * open_; hw = np.array([max((np.abs(np.linspace(-1, 1, 200))[lens(np.linspace(-1, 1, 200)) * open_ > abs(v)]).max(initial=0.), .05) for v in y]); z = lambda x, y_: .20 * (1 - np.clip(x * x * .9 + y_ * y_ * 2.2, 0, 1)); u = np.linspace(-1, 1, 9)
    X = u[None] * hw[:, None] * .98 + r.normal(size=(m, 1)) * .015; Y = np.repeat(y[:, None], 9, 1) + r.normal(size=(m, 1)) * .006; L.append(ink(np.stack([X, Y, z(X, Y)], -1), np.stack([X * .35, Y * .5, np.ones_like(X)], -1), np.full(m, .052), h=.35, a=rgb('#e9e2d6'), b=rgb('#fffaf0'), seed=3))
    a = np.linspace(0, 2 * math.pi * .97, 9)
    def ring(R, w, A, B, dz, seed, st=0.): x = gx + R * np.cos(a + st); y_ = gy + R * np.sin(a + st); k = np.clip(np.where(np.abs(y_) > lens(x) * open_ - .02, (lens(x) * open_ - .02) / np.maximum(np.abs(y_), 1e-3), 1), 0, 1); y_ = y_ * k; return ink(np.stack([x, y_, z(x, y_) + dz], -1)[None], np.array([[gx * .3, gy * .3, 1.]]), np.array([w]), h=.35, a=A, b=B, seed=seed)
    L += [ring(.345, .040, rgb('#0b0a0c'), rgb('#1c1016'), .030, 5), ring(.265, .055, rgb('#7a0c1c'), rgb('#ff4a24'), .034, 6, 1.), ring(.175, .055, rgb('#c01432'), rgb('#4a0f45'), .040, 7, 2.2), ring(.085, .075, rgb('#060506'), rgb('#0b0a0c'), .050, 8, 3.)]
    L.append(ink(np.array([[[gx - .16 + .02 * q, gy + .14 + .012 * q, .29] for q in range(9)]]), np.array([[0, 0, 1.]]), np.array([.035]), h=.5, a=rgb('#ffffff'), b=rgb('#fff6e8'), seed=9))
    x = np.linspace(-1.12, 1.10, 9); up = np.stack([x, lens(x) * open_ + .05 + .06 * (x > .9), z(x, lens(x)) + .06], -1); lo = np.stack([x * .97, -lens(x) * open_ - .03, z(x, lens(x)) + .04], -1); L.append(ink(np.stack([up, up + [0.01, .085, -.02], lo]), np.array([[0, .3, 1.], [0, .5, 1.], [0, -.3, 1.]]), np.array([.062, .05, .030]), h=.45, a=rgb('#060506'), b=rgb('#19181c'), seed=11))
    n = 11; x = np.linspace(-.95, 1.02, n); y0 = lens(x) * open_ + .08; q = np.linspace(0, 1, 9)[None]; ln = .20 + .12 * r.random(n); P = np.stack([x[:, None] + (x[:, None] * .55 + .10) * ln[:, None] * q ** 1.4, y0[:, None] + ln[:, None] * q, np.full((n, 9), .10)], -1); L.append(ink(P, np.tile([0, 0, 1.], (n, 1)), np.full(n, .026)[:, None] * (1.1 - .8 * q), h=.4, a=rgb('#060506'), b=rgb('#0b0a0c'), seed=12))
    return cat(*L)
def gaze(t):
    """at each word as it lands, and in the end at you"""
    q, i = last(T11, t); w = lambda j: np.array([.34 + .02 * WR[j][0], .13 * (WR[j][1] - 1.9)]); a = w(max(i, 0)); b = w(max(i - 1, 0)); g = b + (a - b) * ss(.05, .16, q); k = ss(94.88, 94.98, t); return g * (1 - k) + np.array([-.02, -.02]) * k
RUN = 95.44
def drop_(t, j): q = max(t - RUN - (.17 + .034 * ((j * 7) % 9)) * (j > 0), 0); return 9.5 * q * q + .9 * q + 22. * max(q - .25, 0) ** 2      # the head goes first, what was on it hangs there a moment longer
def dirt(t):
    """what it leaves on the way down"""
    r = rng(77); m = 90; j = r.integers(9, size=m); C = np.array([place(k) for k in range(9)])[j]; fl = np.array([drop_(t, k) for k in range(9)])[j]; x = C[:, 0] + r.normal(size=m) * .34; y1 = C[:, 1] + r.normal(size=m) * .34; ln = np.minimum(fl * r.uniform(.5, 1., m), 9.) + .01; z = np.full(m, -.10); pal = np.stack([OB[k][1][min(len(OB[k][1]) - 1, 1 + r.integers(3))] for k in j]); return pull_(np.stack([x, y1, z], 1), np.stack([x + r.normal(size=m) * .03, y1 - ln, z], 1), r.uniform(.02, .10, m), seed=77, m=9, col=pal, h=.45, wob=.004)
def left_(t):
    """every run of paint that is still on the wall when nothing else is: v_I picks them up and hangs its dreams on them"""
    O = [dirt(t)]
    for j in range(9): x, y, s, _ = WR[j]; e = t - T11[j]; fl = drop_(t, j + 1); lk = .30 * s * (1 - math.exp(-max(e - .15, 0) / 1.1)); r = rng([j, 31]); m = 7; X = x + r.uniform(-.42, .42, m) * s; y1 = y + r.uniform(-.2, .4, m) * s; ln = np.minimum((fl + lk) * r.uniform(.4, .95, m), 9.); O.append(pull_(np.stack([X, y1, np.full(m, .33)], 1), np.stack([X, y1 - ln, np.full(m, .33)], 1), r.uniform(.02, .06, m) * s, seed=j + 80, m=9, col=rgb('#0b0a0c'), col2=TINT[j] * F(.75), h=.5, wob=.003))
    return cat(*O)
def lens_(t): E, A, ro = eye_(t); return rolled(look(E, A, fov=40., ap=.012, fd=5.), ro)
NECK = tuple(place(0) + np.array([0, -1.75, -.25])); LAG = [0, .05, .06, .08, .09, .11, .11, .13, .19]; SHOT = RUN - .02
def nod(t):
    """he rocks to it, the way one does with a song one knows; what sits on him comes along a little late"""
    k = ss(92.35, 93.0, t) * (1 + 1. * ss(94.0, 94.5, t)) * (1 - .7 * ss(RUN, RUN + .4, t)); return rot(.15 * swing(t, 4) * k, (.07 * pump(t, 2.6) - .02) * k, .085 * swing(t, 4, .25) * k)[0]
FZ, FX, FY = FACES[:, 2], FACES[:, 0], FACES[:, 1]
def sings(t):
    """how far his mouth is open: he sings along from the moment he has got one"""
    if t < T11[4]: return 0.
    e = sum(C_.e('voc_rms', t + d) for d in (-.03, 0., .03)) / 3; q, i = last(T11, t); return KO * clamp(.10 + 1.25 * e + .30 * math.exp(-q / .10), 0, .95) * ss(T11[4], T11[4] + .10, t) * (1 - ss(95.25, 95.42, t))
def hands_(t):
    """the hours run backwards"""
    c = place(1) + FZ * .30; O = []
    for l, w, v, z in ((.40, .055, -7.3, .02), (.26, .075, -1.9, .0)): a = v * (t - T11[1]) + .35 * math.sin(bt(t) * 6.2832); d = FX * math.sin(a) + FY * math.cos(a); O.append(pull_(c - d * .10 + FZ * z, c + d * l + FZ * z, w, seed=int(l * 100), m=9, face=FZ, col=K0, col2=rgb('#2a0a10'), h=.4, wob=0.))
    return O + [ball(tuple(c + FZ * .03), .06, rgb('#0b0a0c', '#c01432'), 12, 5)]
def acts(j, G, t):
    """nobody on this face can keep still"""
    u = t - T11[j]; k = ss(.05, .35, u) * (1 - .8 * ss(RUN, RUN + .15, t)); P0 = place(j)
    if k <= 0: return G
    if j == 1: return turn(G, rot(0, 0, .22 * swing(t, 1) * k)[0], at=tuple(P0 + [0, .45, 0]))
    if j == 2: return turn(G, rot(0, 0, .10 * swing(t, 2, .3) * k)[0], (0, .05 * abs(swing(t, 2)) * k, 0), at=tuple(P0))
    if j == 3: b = pump(t, 6.) * k * (t > T11[3] + .25) + 2.6 * math.exp(-max(t - SHOT, 0) / .10) * (t > SHOT); return turn(G, FACES @ rot(.05 * b, -.10 * b, .16 * b)[0] @ FACES.T, tuple(FY * .09 * b + FZ * .06 * b), at=tuple(P0 + [0, .30, 0]))
    if j == 4: return gape(G, P0, sings(t), 1.3 * KO, FACES)
    if j == 5: return turn(G, rot(0, 0, .14 * swing(t, 2) * k)[0], at=tuple(P0 + [.5, 0, 0]))
    if j == 6: q, i = last(T11, t); a = math.exp(-q / .22) * k; return turn(G, rot(0, 0, .10 * math.sin(t * 74) * a)[0], tuple(FX * .10 * a), 1 + .16 * a * abs(math.sin(t * 37)), at=tuple(P0 - FX * .3))
    if j == 7: return squash(G, (.17 * pump(t, 3.) - .06 + .10 * math.exp(-u / .16) * math.cos(u * 21)) * k, tuple(P0 - [0, .42, 0]), sh=(.13 * swing(t - .10, 4, .25) * k + .05 * math.sin(t * 17) * pump(t) * k, 0))
    if j == 8: return turn(G, rot(.7 * swing(t, 8) * k, .10 * swing(t, 1) * k, .24 * swing(t, 2, .2) * k)[0], (.20 * swing(t, 4) * k, (.10 * abs(math.sin(math.pi * bt(t))) - .10 * pump(t, 3.)) * k, 0), at=tuple(P0 - [0, .25, 0]))
    return G
@scene(T11[0], END, wet=False)
class remember:
    def frame(t, c, p):
        q, i = last(T11, t); f = math.exp(-q / .08); L_ = t - T11[8]; g = 1.; dark = 0.; K = [swept(t) if t < TURN + .55 else None] + [flown(j, t) for j in (2, 3, 4, 5, 6) if t < GO[j] + 1.1] + [shed(j, t) for j in (2, 3, 4, 5, 6)]
        bl = 1 - .92 * math.exp(-((t - 94.93) / .045) ** 2) - .9 * math.exp(-((t - 93.72) / .045) ** 2); see = turn(finer(seer(*gaze(t), bl), 9), FACES @ rot(-.04, .10, -.10)[0], tuple(place(2) + FACES @ np.array([.02, -.05, .50])), .47)
        G_ = [(j, acts(j, feat(j), t)) for j in range(9)] + [(2, acts(2, see, t))]; g4 = sings(t)
        if g4 > .02: G_.append((4, maw(tuple(place(4) - FZ * .10), g4 * 1.05, 1.16 * KO, FACES, seed=4)))
        if t > T11[1] + .1: G_ += [(1, turn(h, rot(0, 0, .22 * swing(t, 1))[0], at=tuple(place(1) + [0, .45, 0]))) for h in hands_(t)]
        for j, G in G_:      # it all comes back with the wind, and it does not fit
            u = t - T11[j]; n = len(G['P']); r = rng([j, 9]); x = np.clip((u + .20 - .07 * r.random(n) - .22 * (j == 0)) / .19, 0, 1) ** 1.5; k = x > 0
            if not k.any(): continue
            c0 = mid(G); o = np.stack([5.5 + 3. * r.random(n), c0[:, 1] + r.normal(size=n) * 1.2, c0[:, 2] + 1.2 * r.random(n)], 1); kick = .10 * math.exp(-max(u, 0) / .07) * math.cos(u * 34) if u > 0 else 0.; fl = drop_(t, j); G = pick(each(G, v=r.normal(size=(n, 3)) * (2.2 * (1 - x))[:, None], t=(o - c0) * (1 - x)[:, None] + np.array([0, 0, kick], F), s=.6 + .4 * x), k); G = turn(turn(G, nod(t - LAG[j]), at=NECK), rot(.0, 0, .05 * min(fl, 6) * (-1) ** j)[0], (.05 * min(fl, 6) * (-1) ** j, -fl, 0), at=tuple(place(j) * [1, 1, 0])); K.append(G if fl < 7 else None)
            if 0 < u < 1.0: K.append(chunks(t, T11[j], place(j), 22, j + 60, OB[j][1][1:], v=(1.5, 6.), g=7., drag=.8, ax=(.3, .1, .9), spread=1.2, l=(.05, .20), w=(.03, .09), wide=(.35, .35, .1), life=1.0))
        ear = nod(t - .11) @ (place(6) - np.array(NECK)) + np.array(NECK)
        for j in (6, 7, 8): K += rings(t, T11[j] + (.10 if j == 6 else -.02), ear + FX * .45, FX + [0, .06, .2], [rgb('#8a1fc0'), rgb('#ff2e88')], n=3, v=6., R=(.18, .75), w=.032, life=.34, seed=j * 9)
        if SHOT < t < SHOT + .8: at = place(3) - FY * .55 + FZ * .15; K += [chunks(t, SHOT, at, 60, 97, np.stack([rgb('#ff4a24'), rgb('#ffd24a'), K0, rgb('#c01432')]), v=(3., 12.), g=9., drag=1.2, ax=(0, -1, .7), spread=.7, l=(.06, .30), w=(.03, .10), wide=(.2, .1, .1), life=.8)]
        for j in range(9):
            G_j = brought(j, t)
            if G_j is not None:
                x, y, s, _ = WR[j]; e = t - T11[j]; fl = drop_(t, j + 1); a = .10 * math.exp(-max(e, 0) / .20) * math.sin(max(e, 0) * 19) + .035 * math.sin(t * 2.7 + j * 1.3) * ss(.2, .8, e); K.append(turn(G_j, rot(.35 * a, 0, a)[0], (0, -fl + .03 * s * math.sin(t * 2.1 + j), 0), at=(x, y + .5 * s, .35)) if fl < 7 else None)
                lk = .30 * s * (1 - math.exp(-max(e - .15, 0) / 1.1)); r = rng([j, 31]); m = 7; X = x + r.uniform(-.42, .42, m) * s; y1 = y + r.uniform(-.2, .4, m) * s; ln = np.minimum((fl + lk) * r.uniform(.4, .95, m), 9.)
                if lk > .01: K.append(pull_(np.stack([X, y1, np.full(m, .33)], 1), np.stack([X, y1 - ln, np.full(m, .33)], 1), r.uniform(.02, .06, m) * s, seed=j + 80, m=9, col=rgb('#0b0a0c'), col2=TINT[j] * F(.75), h=.5, wob=.003))
        if t > RUN + .01: K.append(dirt(t))
        fsh = math.exp(-(t - 94.92) / .05) * (t >= 94.92) + .8 * math.exp(-(t - SHOT) / .05) * (t >= SHOT); cl = nod(t - .11) @ (place(5) - np.array(NECK)) + np.array(NECK)
        E, A, ro = eye_(t); return dict(cam=shook(rolled(look(E, A, fov=40., ap=.012, fd=float(np.linalg.norm(E - A)) - .8), ro), shake(t, np.append(T11, SHOT), a=.035)), lamps=studio(f, g) + ([lamp(tuple(cl + FZ * 1.1 - FX * .4), to=tuple(place(0) + FZ * .6), w=.5, h=.5, e=60. * fsh, mir=0)] if fsh > .02 else []), ink=[k for k in K if k is not None and len(k['P'])], bg=(.80 * g ** 2, .79 * g ** 2, .755 * g ** 2, .55), far=(100., 20.), ex=1. + .35 * fsh, vig=.15 + .15 * dark)
