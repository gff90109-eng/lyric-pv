# -*- coding: utf-8 -*-
"""what the pictures are made with: paints, things thrown, characters out of many strokes, big single pulls, light"""
from kit import *; from body import *
MAN, FEW_ = Man('man'), Man('few')
FIRE = rgb('#0d0610', '#3a0618', '#9c0f1e', '#f22a10', '#ff8a00', '#ffd23a', '#fff4cf'); BONE = rgb('#050607', '#1c2320', '#59605a', '#b9b6a6', '#f3ecd2', '#ffffff'); ACID = rgb('#0a0414', '#3b0a6b', '#c0108a', '#ff3d7a', '#ffd400', '#fbffd0'); GOLD = rgb('#1a0503', '#5c1206', '#c4450a', '#f79a00', '#ffd21f', '#fff7c2'); FACE = rgb('#120612', '#4a0f45', '#c01432', '#ff4a24', '#ff9d5c', '#ffd9b0', '#fff6e8'); INKY = rgb('#030304', '#07070a', '#121114', '#2c2a30', '#77737c'); BLOOD = rgb('#070203', '#2c0408', '#8c0712', '#e0131c', '#ff4b2e', '#ffc9a8'); MOSS = rgb('#04100b', '#0b3322', '#137a4a', '#3ecf6e', '#c9f28a', '#ffffe0'); PINK = rgb('#2a0418', '#8c0b4a', '#f0287e', '#ff7fb0', '#ffd0dc', '#ffffff'); LEMON = rgb('#1b1200', '#7a4a00', '#e8a400', '#ffe000', '#fff36b', '#fffde0')
K0, WH, RD, YE, MG, GR, OR, PK, VI = rgb('#070608', '#f4efe2', '#e3120b', '#ffd800', '#e0107e', '#0c9c55', '#ff6a00', '#ff8fb4', '#5b1a8c')      # no blue before the sea
VIVID = np.stack([RD, RD, OR, YE, MG, GR, K0, WH, PK, VI]); rng = np.random.default_rng
def any_of(C, n, r, p=None): C = np.atleast_2d(C); return C[r.choice(len(C), n, p=p)]
def off(P, T=None):
    """some way across a line, for whatever has no face of its own"""
    d = nz(np.gradient(P, axis=1)) if T is None else T; u = np.where(np.abs(d[..., 1:2]) < .85, np.array([0, 1., 0], F), np.array([1., 0, 0], F)); return nz(np.cross(d, u))
def facing(P, eye):
    """turned to whoever stands at eye"""
    d = nz(np.gradient(P, axis=1)); e = nz(np.asarray(eye, F) - P); return nz(e - d * dot(e, d)[..., None])
def streak(f, t, T, eye, w, m=5, **k):
    """what flies leaves itself behind: f(times (n,m)) -> places; T: how many seconds long"""
    w = np.asarray(w, F); w = np.full(np.size(t), w, F) if w.ndim == 0 else w; w = w[:, w.shape[1] // 2] if w.ndim > 1 else w; n = len(w); T = many(T, n); q = np.maximum(many(t, n)[:, None] - T[:, None] * np.linspace(1, 0, m)[None], 0); P = f(q).astype(F); d = P[:, -1] - P[:, 0]; k_ = dot(d, d) < 1e-7; P[k_] += np.linspace(0, .004, m)[None, :, None] * np.array([1., .3, .2], F); return ink(P, facing(P, eye), w[:, None] * np.linspace(.35, 1.15, m)[None] ** .6, **k)
def thrown(P0, V, g=9., drag=1.2):
    """f(times): thrown from P0 with V, air holds it back"""
    P0, V = np.asarray(P0, F), np.asarray(V, F); return lambda q: (P0[:, None] if P0.ndim == 2 else P0) + V[:, None] * ((1 - np.exp(-drag * q)) / drag)[..., None] - np.array([0, .5 * g, 0], F) * (q * q)[..., None]
def cone(n, r, axis_=(0, 1, 0), spread=.6, v=(1., 6.), p=1.5):
    """n speeds round an axis"""
    a = nz(np.asarray(axis_, F)); d = nz(a + r.normal(size=(n, 3)) * spread); return (d * (v[0] + (v[1] - v[0]) * r.random(n) ** p)[:, None]).astype(F)
def pull_(a, b, w, seed=0, bow=0., m=9, face=(0, 0, 1), k=LOAD, col=K0, col2=None, h=.16, wob=.02, **q):
    """one big pull of the brush from a to b (many: arrays of them)"""
    a, b = np.atleast_2d(np.asarray(a, F)), np.atleast_2d(np.asarray(b, F)); n = len(a); r = rng(seed); x = np.linspace(0, 1, m)[None, :, None]; d = b - a; l = np.linalg.norm(d, axis=1); f = np.broadcast_to(np.asarray(face, F), (n, 3)); s = nz(np.cross(f, d)); P = a[:, None] * (1 - x) + b[:, None] * x + s[:, None] * (4 * x * (1 - x) * many(bow, n)[:, None, None] * l[:, None, None] + wob * l[:, None, None] * np.sin(x * r.uniform(4, 9, (n, 1, 1)) + r.uniform(0, 6, (n, 1, 1)))); return ink(P, f, many(w, n), h=h, a=col, b=col2, seed=seed, kind=k, **q)
def mosaic(c, n, seed=1, wild=.5, fat=1.0, ln=.13, w=.026, col=VIVID, p=None, thick=.05, h=.32, loose=.25, **k):
    """a character out of n small strokes, in the plane z = 0, box -.5 to .5"""
    r = rng([seed, ord(c[0])]); S = hand.swipes(c, seed, wild, fat); L = [np.linalg.norm(np.diff(q[0], axis=0), axis=1).sum() * float(np.mean(q[1])) for q in S]; cnt = np.maximum((np.array(L) / sum(L) * n).astype(int), 3); P, W = [], []
    for (q, ww, _), k_ in zip(S, cnt): s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); l = ln * r.uniform(.5, 1.3, k_); x0 = r.random(k_) * np.maximum(s[-1] - l * .8, 1e-3) - l * .1; x = x0[:, None] + l[:, None] * np.linspace(0, 1, 5)[None]; X, Y = np.interp(x, s, q[:, 0]), np.interp(x, s, q[:, 1]); wx = np.interp(x, s, ww) * 1.1; d = np.stack([np.gradient(X, axis=1), np.gradient(Y, axis=1)], -1); d = d / (np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9); o = (r.random(k_) * 2 - 1)[:, None] * np.maximum(wx - w * .7, 0); X, Y = X - d[..., 1] * o, Y + d[..., 0] * o; P.append(np.stack([X, -Y, np.broadcast_to((r.random(k_) * thick)[:, None], X.shape)], -1)); W.append(w * r.uniform(.6, 1.4, k_))
    P = np.concatenate(P).astype(F); W = np.concatenate(W); N = nz(np.array([0, 0, 1.], F) + r.normal(size=(len(P), 1, 3)) * loose * .5); N = np.broadcast_to(N, P.shape); return ink(P, N, W, h=h, a=any_of(col, len(P), r, p), b=any_of(col, len(P), r, p), seed=seed, kind=list(LOAD) + list(DAB), **k)
def fit(K, n):
    """as many strokes as wanted, five points each"""
    return count(finer(K, 5), n)
def morph(A, B, x, arc=0., up=(0, 1, 0), spin=0., seed=0):
    """A's strokes fly over and become B; x one number for each"""
    n = len(A['P']); x = np.clip(many(x, n), 0, 1); e = x * x * (3 - 2 * x); K = lerp(A, B, e); q = np.sin(np.pi * e); r = rng(seed); t = np.asarray(up, F) * (arc * q * r.uniform(.4, 1.3, n))[:, None] if arc else None; v = r.normal(size=(n, 3)) * (spin * q)[:, None] if spin else None; return each(K, v, t) if (arc or spin) else K
def flash(t, H, tau=.08, floor=0.): q, i = last(H, t); return floor + (math.exp(-q / tau) if i >= 0 else 0.), i
def key(at, to=(0, 0, 0), e=500., s=.4, hard=1): return lamp(at, to=to, w=s, h=s, e=e, mir=0, hard=hard)
def bar(at, to=(0, 0, 0), w=.3, h=3., e=6.): return lamp(at, to=to, w=w, h=h, e=e, lit=0.)
def orbit(to, d, yaw, el): y, p = math.radians(yaw), math.radians(el); return np.asarray(to, float) + d * np.array([math.sin(y) * math.cos(p), math.sin(p), math.cos(y) * math.cos(p)])
def rolled(c, a): a = math.radians(a); x, y = c['cx'], c['cy']; return dict(c, cx=x * math.cos(a) + y * math.sin(a), cy=y * math.cos(a) - x * math.sin(a))
def shook(c, s): return dict(c, ro=np.asarray(c['ro']) + c['cx'] * s[0] + c['cy'] * s[1], **{k: v for k, v in rolled(c, s[2]).items() if k in ('cx', 'cy')})
def path(t, K):
    """softly through places: K = [(time, point)], Catmull-Rom in time"""
    T = [k[0] for k in K]; P = np.array([k[1] for k in K], float); i = int(np.clip(np.searchsorted(T, t) - 1, 0, len(T) - 2)); f = clamp((t - T[i]) / (T[i + 1] - T[i])); d = T[i + 1] - T[i]; g = lambda j: (P[min(j + 1, len(P) - 1)] - P[max(j - 1, 0)]) / max(T[min(j + 1, len(P) - 1)] - T[max(j - 1, 0)], 1e-6); a, b = g(i) * d, g(i + 1) * d; h = f * f; q = h * f; return (2 * q - 3 * h + 1) * P[i] + (q - 2 * h + f) * a + (3 * h - 2 * q) * P[i + 1] + (q - h) * b
def hold(f):
    """remember what was made once"""
    m = {}
    def g(*a, **k): x = repr((a, sorted(k.items()))); x in m or m.__setitem__(x, f(*a, **k)); return m[x]
    return g
LN = {}
def word(n, i, j=None): L = LN.setdefault(n, C_.line(n)); return L[i][0] if j is None else ''.join(c[0] for c in L[i:j])
def at_(n, i): L = LN.setdefault(n, C_.line(n)); return L[i][1]
# ---- a sea of strokes
def swell(W, x, z, t):
    """height of the water; W: (which way, how long, how high, how fast, when)"""
    y = 0 * x
    for a, l, h, v, ph in W: k = 6.2832 / l; q = k * (x * math.cos(a) + z * math.sin(a)) - v * k * t + ph; s = np.sin(q); y = y + h * (s + .28 * np.cos(2 * q) * s)
    return y
WAVES = [(1.35, 11., .42, 3.6, 0.), (1.9, 6.3, .24, 2.9, 1.), (1.0, 3.7, .13, 2.2, 2.), (2.3, 2.1, .06, 1.7, 3.)]
class Sea:
    def __init__(s, layers=((30., 20., .95, .23, 3400), (120., 80., 3.4, .74, 2600), (640., 430., 15., 3.0, 2200)), seed=1): r = rng(seed); s.L = [(X, Z, l, w, r.random((n, 2)).astype(F), r.random((n, 6)).astype(F), any_of(np.arange(12), n, r) if False else np.array(list(LOAD) + list(DRY)[:4])[r.integers(16, size=n)]) for X, Z, l, w, n in layers]
    def __call__(s, t, E, go, C, W=WAVES, lum=.42, tilt=.5, high=.55, glit=None, sun=None, wake=None, spread=.34, gl_e=.6, far_calm=1., low=0., e=0., g=.15, jit=.16, foam=rgb('#ffe2a0', '#ff8a30')):
        """E: where we are, go: which way (x, z). C: paints from trough to crest. sun: which way the light comes from (x, z); glit: paints of its path on the water. wake: f(x, z) -> more height, and how much foam"""
        E = np.asarray(E, F); go = nz(np.asarray(go, F)); O = []; prev = None
        for i, (X, Z, l, w, U, V, Lk) in enumerate(s.L):
            c = np.array([E[0], E[2]]) + go * Z * .42; D = np.array([X, X], F) if abs(go[0]) > .3 and abs(go[1]) > .3 else (np.array([X, Z], F) if abs(go[1]) > .5 else np.array([Z, X], F)); p = U * D; p = p + D * np.round((c - p) / D); rel = p - np.array([E[0], E[2]], F); q = np.abs(p - c) / D * 2; k = q.max(1) < 1
            if prev is not None: q0 = np.abs(p - prev[0]) / prev[1] * 2; k &= (q0.max(1) > .86) & (np.linalg.norm(rel, axis=1) > .7 * l + 1.4 * w + 1.)      # behind whoever is looking lie pulls as long as a street: one that reaches under the lens would come up through it
            prev = (c, D); p, v, L_ = p[k], V[k], Lk[k]; edge = np.clip((1 - q[k].max(1)) / .12, 0, 1); n = len(p); a = (v[:, 0] - .5) * 2 * spread + math.atan2(go[0], -go[1]) * 1.; d = np.stack([np.cos(a), np.sin(a)], 1); ln = l * (.5 + .9 * v[:, 1]) * (.3 + .7 * edge); x = p[:, None] + d[:, None] * (ln[:, None] * np.linspace(-.5, .5, 5)[None])[..., None]; am = [1., 1., far_calm][min(i, 2)]
            h = lambda xx, zz: swell(W, xx, zz, t) * am + (wake(xx, zz)[0] if wake and i == 0 else 0); y = h(x[..., 0], x[..., 1]); ep = .05 * l; nx = -(h(x[..., 0] + ep, x[..., 1]) - y) / ep; nzz = -(h(x[..., 0], x[..., 1] + ep) - y) / ep; N = nz(np.stack([nx, np.ones_like(nx), nzz], -1)); m = 2; hy = y[:, m]; sv = nz(np.array([sun[0], 0, sun[1]], F)) if sun is not None else np.array([0, 0, -1.], F); fc = N[:, m] @ sv; val = lum + tilt * fc + high * hy + (v[:, 2] - .5) * 2 * jit + low; A = ramp(C, val); B = ramp(C, val + (v[:, 3] - .5) * .45); em = np.full(n, e, F)
            if glit is not None: rl = p - np.array([E[0], E[2]], F); dd = np.linalg.norm(rl, axis=1) + 1e-6; az = np.abs(rl @ np.array([sv[2], -sv[0]]) / dd); wd = .10 + 1.6 / (dd + 3.); pr = np.exp(-(az / wd) ** 2) * (.35 + .9 * np.clip(fc * 2 + .3, 0, 1)); on = v[:, 4] < pr; gC = np.atleast_2d(glit); A[on] = gC[(v[on, 5] * len(gC)).astype(int)]; B[on] = gC[(v[on, 3] * len(gC)).astype(int)]; em[on] = gl_e
            if wake and i == 0: fo = wake(p[:, 0], p[:, 1])[1]; on = v[:, 4] < fo; A[on] = foam[0]; B[on] = foam[1]
            P = np.stack([x[..., 0], y, x[..., 1]], -1); O.append(ink(P, N, w * (.6 + .8 * v[:, 5]) * (.3 + .7 * edge), h=.30, a=A, b=B, L=L_, g=g, e=em, i=np.nonzero(k)[0] + i * 100000))
        return O
def spray_(src, t, eye, rate=70, life=.7, v=(1.5, 4.), up=(1.5, 4.5), w=(.02, .06), col=WH, seed=0, g=9., spread=1., back=(0, 0, 0), T=(.03, .08)):
    """drops thrown up all the time by something that moves: src(times) -> places"""
    k0 = int(math.ceil((t - life) * rate)); k = np.arange(k0, int(t * rate) + 1); n = len(k); r = rng(seed); U = r.random((997, 8))[k % 997]; tb = k / rate; o = src(tb).astype(F); a = U[:, 0] * 6.283; s = (v[0] + (v[1] - v[0]) * U[:, 1]) * spread; V = np.stack([np.cos(a) * s, up[0] + (up[1] - up[0]) * U[:, 2] ** 1.5, np.sin(a) * s], 1) + np.asarray(back, F); q = (t - tb).astype(F); ls = np.clip((life - q) / (.3 * life), 0, 1); return streak(thrown(o, V, g, .6), q, T[0] + (T[1] - T[0]) * U[:, 3], eye, (w[0] + (w[1] - w[0]) * U[:, 4] ** 2) * ls + 1e-4, a=any_of(col, 997, rng(seed + 1))[k % 997], seed=seed, h=.4, i=k)

def dome(E, go, C, seed=0, n=900, D=95., h0=-6., h1=62., wide=150., ln=17., w=2.4, slope=.0, bow=.02, lum=None, e=0., drift=0., jit=.10):
    """a sky of wide pulls behind everything. go: which way we look; C: paints from the horizon up"""
    r = rng([seed, 17]); g = nz(np.array([go[0], 0, go[1]], F)); s = np.array([-g[2], 0, g[0]], F); u = r.random(n) ** 1.1; y = h0 + (h1 - h0) * u; x = ((r.random(n) + drift) % 1. - .5) * 2 * wide; l = ln * r.uniform(.5, 1.5, n); c = np.asarray(E, F) * np.array([1, 0, 1], F) + g * D + s * x[:, None] + np.array([0, 1., 0], F) * y[:, None] - g * (r.random(n) * 3)[:, None]; d = s + np.array([0, 1., 0], F) * (slope + r.normal(size=n) * .08)[:, None]; v = np.clip(u + r.normal(size=n) * jit, 0, 1) if lum is None else lum(x / wide, u) + r.normal(size=n) * jit; K = pull_(c - d * l[:, None], c + d * l[:, None], w * r.uniform(.5, 1.3, n), seed=seed, bow=bow * r.normal(size=n), m=5, face=-g, col=ramp(C, v), col2=ramp(C, v + r.normal(size=n) * jit * 1.5), h=.2); K['e'][:] = e; return K
def suck(K, q, to, seed=0, d=.35):
    """drawn into a place, stroke after stroke, and gone (q: seconds since it began)"""
    r = rng([seed, 23]); n = len(K['P']); u = np.clip((q - r.random(n) * d * .6) / (d * r.uniform(.7, 1.2, n)), 0, 1) ** 2.2; k = u < .995; c = mid(K); K = each(K, v=r.normal(size=(n, 3)) * (u * 2.)[:, None], t=(np.asarray(to, F) - c) * u[:, None], s=1 - .85 * u); return pick(K, k)

# ---- heads that bang
def bang(t, H, dn=.78, up=.42, wind=.55, fall=.15, ret=.20, small=(), sm=.16):
    """how far the head is down (radians) at time t, H: the blows. and how hard it was just hit"""
    q, i = last(H, t); p = H[i + 1] - t if i + 1 < len(H) else 9.; f = clamp((fall - p) / fall) ** 2; w = ss(wind, fall, p) if p > 0 else 0.; a = (dn * math.exp(-max(q - .03, 0) / ret) * (1 + .25 * math.sin(min(q, .5) * 22) * math.exp(-q / .1))) if i >= 0 else 0.; q2, j = last(list(small), t) if len(small) else (9., -1); a += sm * math.exp(-q2 / .09) if j >= 0 else 0.; return a * (1 - w) + (-up * w) * (1 - f) + dn * f, (math.exp(-q / .09) if i >= 0 else 0.)
def head_at(th, at, yaw=0., roll=0., low=.55): R = rot(yaw)[0] @ rot(0., th)[0] @ rot(0., 0., roll)[0]; piv = np.array([0, -low, -.12], F); return R, np.asarray(at, F) + piv - R @ piv      # nods about a neck that is low and behind
@hold
def hairs(n, seed): r = rng([seed, 90]); d = r.normal(size=(n * 4, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); k = (d[:, 1] > .05) & (d[:, 2] < .55) | (d[:, 2] < -.35) & (d[:, 1] > -.35); d = d[k][:n]; return d.astype(F), r.random((len(d), 6)).astype(F)
def hair(pose, t, s, eye, C, n=420, L=1.5, seed=0, lag=.030, rad=(.36, .42, .38), mid_=(0, .06, -.04), w=.030, m=9, grav=.62, h=.28, wave=.10, part=1.):
    """long hair, late for everything the head does. pose(t) -> (R, place) of a head s high"""
    d, v = hairs(n, seed); n = len(d); rt = d * np.array(rad, F) + np.array(mid_, F); ln = L * (.55 + .6 * v[:, 0]) * s; P = np.zeros((n, m, 3), F); X = [pose(t - lag * j) for j in range(m)]; P[:, 0] = rt @ np.asarray(X[0][0], F).T * s + X[0][1]
    for j in range(1, m): R, o = X[j]; R = np.asarray(R, F); q = j / (m - 1); out = d @ R.T; root = rt @ R.T * s + np.asarray(o, F); g = np.array([0, -1., 0], F); sw = wave * np.stack([np.sin(v[:, 1] * 6.28 + t * 3 + q * 4), 0 * q + v[:, 2] - .5, np.cos(v[:, 3] * 6.28 + t * 2.6 + q * 4)], 1); vel = (np.asarray(X[j - 1][1], F) - np.asarray(o, F)); dr = nz(out * (1.05 - q) + g * grav * (.25 + q) + sw); goal = root + dr * (ln * q)[:, None]; st = goal - P[:, j - 1]; P[:, j] = P[:, j - 1] + nz(st) * (ln / (m - 1))[:, None]
    if part:      # the face stays free, except when the hair has just been thrown over it
        R, o = X[0]; R = np.asarray(R, F); q = (P - np.asarray(o, F)) @ R / s; x, y, z = q[..., 0], q[..., 1], q[..., 2]; f = np.clip((z + .12) / .22, 0, 1) * np.clip((.46 - y) / .16, 0, 1) * np.clip((y + 1.3) / .5, 0, 1) * part; g = np.where(rt[:, :1] >= 0, 1., -1.) * np.maximum(np.abs(x), .40 + .10 * v[:, 5:6]); q = np.stack([x * (1 - f) + g * f, y, z * (1 - f * .8)], -1); P = (q * s) @ R.T + np.asarray(o, F)
    A = any_of(C, n, rng(seed + 1)); return ink(P.astype(F), facing(P, eye), (w * s * (.6 + .9 * v[:, 4]))[:, None] * (1 - np.linspace(0, 1, m) ** 2.5 * .75)[None], h=h, a=A, b=A * .5, seed=seed + 3)
def shatter(A, B, q, seed=0, out=.9, t0=.04, t1=.46, up=.25, spin=2.6):
    """at the blow (q = 0) A flies apart and comes down as B, both the same number of strokes about their own middle"""
    n = len(A['P']); r = rng([seed, 41]); d = t0 + (t1 - t0) * r.uniform(.25, 1., n); u = np.clip((q - .02) / d, 0, 1); x = u * u * (3 - 2 * u); K = lerp(A, B, x); e = np.where(q > 0, (1 - (1 - u) ** 2) * (1 - u) ** 1.2 * 3.2, 0); c = mid(K); v = nz(c + r.normal(size=(n, 3)) * .35) + np.array([0, up, .15], F); return each(K, v=r.normal(size=(n, 3)) * (e * spin * .5)[:, None], t=v * (e * out * r.uniform(.25, 1.25, n) * .5)[:, None])

def swirl(phi, t, s, at, C, n=700, L=(1.0, 2.6), r0=.34, lag=.030, seed=0, w=.030, m=9, h=.28, z=(-.25, .10), wave=.10):
    """hair flung outwards by the turning: phi(time) how far it has turned"""
    r = rng([seed, 71]); a = r.random(n) * 6.283; ln = (L[0] + (L[1] - L[0]) * r.random(n) ** 1.4) * s; j = np.arange(m); ph = np.array([phi(t - lag * k) for k in j]); q = j / (m - 1); rr = r0 * s * r.uniform(.8, 1.15, n)[:, None] + ln[:, None] * q[None]; an = a[:, None] + ph[None] + wave * np.sin(q[None] * 5 + t * 5 + r.random(n)[:, None] * 6.28); zz = (z[0] + (z[1] - z[0]) * r.random(n))[:, None] * s * (1 - q[None] * .6) + .06 * s * np.sin(q[None] * 7 + a[:, None] * 3); P = np.stack([np.cos(an) * rr, np.sin(an) * rr, zz], -1) + np.asarray(at, F); A = any_of(C, n, r); return ink(P.astype(F), facing(P, np.asarray(at, F) + np.array([0, 0, 9.], F)), (w * s * r.uniform(.6, 1.6, n))[:, None] * (1 - np.linspace(0, 1, m) ** 2.5 * .7)[None], h=h, a=A, b=A * .5, seed=seed)

# ---- the cast
NH = 3000
LOOKS = {'lion_head': (FIRE, 0.), 'skull2': (BONE, 0.), 'bull_head': (BLOOD, 0.), 'david': (rgb('#04110c', '#0b4a35', '#14a06a', '#a8f0b0', '#ffffff'), -.25), 'horsehead': (rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4'), 1.35), 'horned': (GOLD, 0.), 'grotesque': (rgb('#08040c', '#3a0a5a', '#8a1fc0', '#e080ff', '#ffffff'), .42), 'Television_01': (LEMON, 0.), 'goethe': (BLOOD, 0.), 'old_gas_mask': (rgb('#050807', '#1b3a2a', '#4a8a50', '#c8e080', '#ffffe8'), 0.), 'eagle': (FIRE, .6), 'theodoric': (BONE, 0.), 'cat': (ACID, 0.), 'marble_bust_01': (PINK, 0.), 'zenobia': (rgb('#04110c', '#0b4a35', '#14a06a', '#a8f0b0', '#ffffff'), 0.)}
@hold
def who(n, k=NH, C=None):
    """a head of k strokes: the broad ones first, or the face falls to bits"""
    c, y = LOOKS[n]; K = statue(n, C if C is not None else c, light=(-.5, .58, .75), seed=3, jit=.09, streak=.25, ao=.85, cav=.48, much=.035, spice=np.stack([RD, YE, WH, K0]), fat=1.05, turn_=0.); lv = raw(n)['lvl'].astype(int); lv = np.concatenate([lv, np.full(len(K['P']) - len(lv), -1)]) if len(K['P']) > len(lv) else lv
    if n in CUT: lo, sc = CUT[n]; ok = mid(K)[:, 1] > lo; K, lv = pick(K, ok), lv[ok]; K = turn(K, None, (0, -(max(lo, -.5) + .5) / 2 * sc, 0), sc)
    if len(lv) > k: K = pick(K, np.sort(np.argsort(lv + rng(5).random(len(lv)) * .999, kind='stable')[:k]))
    K = turn(K, rot(y)[0]); return sort(fit(K, k))
CUT = {'bull_head': (-.16, 1.45), 'david': (-.07, 1.75), 'marble_bust_01': (-.1, 1.7), 'zenobia': (-.1, 1.7), 'horsehead': (-.6, 1.1), 'horned': (-.6, 1.35)}
def pow_(at, q, C, n=300, seed=0, v=(2., 9.), s=1., eye=(0, 0, 9), w=(.015, .07), life=.8, up=.3, T=(.04, .10)):
    """paint flung off at a blow"""
    if q <= 0 or q > life: return None
    r = rng([seed, 61]); d = nz(r.normal(size=(n, 3)) + np.array([0, up, .35], F)); V = d * (v[0] + (v[1] - v[0]) * r.random(n) ** 1.8)[:, None] * s; o = np.asarray(at, F) + d * (.25 + .3 * r.random(n))[:, None] * s; return streak(thrown(o, V, 8. * s, 1.6), q, T[0] + (T[1] - T[0]) * r.random(n), eye, s * (w[0] + (w[1] - w[0]) * r.random(n) ** 2.5) * (1 - .6 * q / life), a=any_of(C, n, r), b=any_of(C, n, r), seed=seed, h=.4)

def big_w(K, k): return new(K, w=K['w'] * F(k))
def round_(K, b, R=(.52, .60, .52)):
    """blown up like a balloon: b 0 as it was, 1 a ball; what was painted on it stays"""
    if b <= 1e-3: return K
    R = np.array(R, F); f = lambda P: (lambda l: P * (1 - b + b / l)[..., None])(np.sqrt(np.sum((P / R) ** 2, -1)) + 1e-6); return warp(K, f)
JET = rgb('#020203', '#050507', '#0b0b0e', '#15151a')
def tube(c, puff=.0, seed=1, wild=.45, fat=1., C=JET, light=(-.5, .65, .6), na=11, jit=.07, g=.09, k=1.2, h=.24, cut=1., spin=.35):
    """a character blown up out of long balloons, every balloon a handful of long pulls; box -.5 to .5. c: a character, or a list of (points, half widths, 0)"""
    S = hand.swipes(c, seed, wild, fat) if isinstance(c, str) else c; r = rng([seed, 19]); P, N, W = [], [], []
    for p, w, kd in S:
        p = np.asarray(p, float); d = np.linalg.norm(np.diff(p, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(d)]) + np.arange(len(p)) * 1e-6; L = s[-1]; rho = float(np.mean(w)) * .72 + puff; x = np.concatenate([[-.96 * rho, -.62 * rho], np.linspace(0, L, 5), [L + .62 * rho, L + .96 * rho]]); xc = np.clip(x, 0, L); e = np.clip((x - xc) / rho, -1, 1); cap = np.sqrt(np.clip(1 - e * e, .03, 1)); X, Y = np.interp(xc, s, p[:, 0]), -np.interp(xc, s, p[:, 1]); tx, ty = np.interp(xc, s, np.gradient(p[:, 0], s)), -np.interp(xc, s, np.gradient(p[:, 1], s)); l = np.sqrt(tx * tx + ty * ty) + 1e-9; tx, ty = tx / l, ty / l; X, Y = X + tx * (x - xc), Y + ty * (x - xc); R_ = (np.interp(xc, s, w) * .72 + puff) * cap; a = ((np.arange(na) + r.random(na) * .5) / na * 6.283)[:, None] + spin * (np.arange(9) / 8 - .5)[None] * r.choice([-1, 1]); ca, sa = np.cos(a), np.sin(a); P.append(np.stack([X - ty * ca * R_, Y + tx * ca * R_, sa * R_], -1)); N.append(np.stack([-ty * ca * cap + tx * e, tx * ca * cap + ty * e, sa * cap], -1)); W.append(np.broadcast_to(6.283 * (np.interp(xc, s, w) * .72 + puff) * (.35 + .65 * cap) / na * .80, (na, 9)) * r.uniform(.85, 1.2, na)[:, None])
    P, N, W = np.concatenate(P).astype(F), nz(np.concatenate(N)).astype(F), np.concatenate(W).astype(F); n = len(P); v = (.5 + .5 * N[:, 4] @ nz(np.asarray(light, F))) ** 1.3 * k + r.normal(size=n) * jit; return ink(P, N, W, h=h, a=ramp(C, v), b=ramp(C, v + r.normal(size=n) * .2), seed=seed, g=g)
def ball(at, R, C, n=90, seed=0, spot=None, sr=.42, s_col=K0, look_=(0, 0, 1), g=.08):
    """a ball of dabs; spot: with a pupil that looks along look_"""
    i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = i * 2.39996 * 1.0; d = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1).astype(F); l = nz(np.asarray(look_, F)); r = rng([seed, 5]); t = nz(np.cross(d, r.normal(size=(n, 3)))); q = R * 2.2 / math.sqrt(n); s = np.linspace(-1, 1, 5); P = d[:, None] + t[:, None] * (s * q * 1.5 / R)[None, :, None]; N = nz(P); P = np.asarray(at, F) + N * R; c = any_of(C, n, r); k = d @ l
    if spot is not None: c = np.where((k > math.cos(sr))[:, None], s_col, c)
    return ink(P.astype(F), N.astype(F), q * 1.25, h=.18, a=c, b=c * .9, seed=seed, g=g)

def rosette(R0, R1, k, n, col, w=.012, m=5, z=0., seed=0, tw=0., h=.2, **q):
    """the lines on money: n curves that run round and swing k times between two radii"""
    r = rng([seed, 13]); sg = 2 * k; a = np.linspace(0, 1, m)[None] + np.arange(sg)[:, None]; th = a / sg * 6.2832; P = []
    for j in range(n): f = j / n * 6.2832; rr = R0 + (R1 - R0) * (.5 + .5 * np.cos(k * th + f + tw)); P.append(np.stack([np.cos(th) * rr, np.sin(th) * rr, 0 * rr + z + .02 * np.sin(k * th * .5 + f)], -1))
    P = np.concatenate(P).astype(F); return ink(P, (0, 0, 1), np.full(len(P), w), h=h, a=any_of(col, len(P), r), b=any_of(col, len(P), r), seed=seed, **q)
_a = np.linspace(0, 1, 9)
DIG = {'0': [(np.stack([-.24 * np.sin(_a * np.pi), -.40 * np.cos(_a * np.pi)], 1), np.full(9, .062), 0), (np.stack([.24 * np.sin(_a * np.pi), -.40 * np.cos(_a * np.pi)], 1), np.full(9, .062), 0)], '1': [(np.array([[.0, -.42], [.0, -.2], [.0, .1], [.0, .42]]), np.full(4, .07), 0), (np.array([[-.17, -.27], [-.08, -.35], [.0, -.42]]), np.array([.04, .055, .06]), 0)]}
@hold
def digit(c, puff=.02, C=JET, na=8, seed=3): return tube(DIG[c], puff, seed, C=C, na=na)
# ---- pieces of scanned things
@hold
def part(n):
    s, f = PIECE[n]; z = raw(s); c = z['P'][:, z['P'].shape[1] // 2]; k = f(c); o = {q: v[k] for q, v in z.items()}; c = c[k]; lo, hi = c.min(0), c.max(0); e = float((hi - lo).max()); o['P'] = (o['P'] - (lo + hi) / 2) / e; o['w'] = o['w'] / e; return o
PIECE = {'bottle0': ('wine_bottles_01', lambda c: c[:, 0] < -.3), 'bottle1': ('wine_bottles_01', lambda c: (c[:, 0] > -.26) & (c[:, 0] < 0)), 'bottle2': ('wine_bottles_01', lambda c: (c[:, 0] > .06) & (c[:, 0] < .28)), 'bottle3': ('wine_bottles_01', lambda c: c[:, 0] > .32), 'pistol': ('service_pistol', lambda c: (c[:, 0] > -.24) & (c[:, 1] > .02)), 'goblet': ('brass_goblets', lambda c: (c[:, 0] > -.17) & (c[:, 0] < .17))}
def thing(n, C, **k): return statue(part(n) if n in PIECE else n, C, **k)
WINE = rgb('#010302', '#04140c', '#0a3a20', '#1f7a3e', '#a8e08a', '#f4ffe0')

# ---- somebody who does something, and holds something
HORSE = rot(math.pi / 2)[0]
def fig(clip, tt, at, size, C, head=None, yaw=0., hs=1.5, seed=0, lvl=1, chin=None, hands=None, lod=None, **k):
    """hands: {'l': (where the wrist goes, elbow towards), 'r': ...}; chin: which way the head looks, upright"""
    J, L = act(clip, tt, at=at, size=size, yaw=yaw, **{q: k.pop(q) for q in ('pitch', 'roll', 'pivot', 'walk') if q in k})
    if chin is not None: J = chin_up(J, chin, size); L = chin
    for h, (H, pole) in (hands or {}).items(): J = reach(J, h == 'l', H, pole, size)
    return (lod or MAN)(J, L, size, C, head=head, hs=hs, seed=seed, lvl=lvl, hR=k.pop('hR', HORSE if head == 'horsehead' else None), **k)
def reach(J, left, H, pole=(0, -1, 0), size=1.):
    """puts a hand where it is wanted"""
    J = np.array(J, F); a, b, c, d = (LSH, LEL, LWR, LHA) if left else (RSH, REL, RWR, RHA); S_, H, pole = J[0, a], np.asarray(H, F), np.asarray(pole, F); lu, lf, lh = [float(np.linalg.norm(REST[q] - REST[p])) * size for p, q in ((a, b), (b, c), (c, d))]; v = H - S_; D = float(np.linalg.norm(v)); u = v / (D + 1e-9); D = min(D, (lu + lf) * .999); x = (D * D + lu * lu - lf * lf) / (2 * D + 1e-9); y = math.sqrt(max(lu * lu - x * x, 0)); q = pole - u * dot(pole, u); q = q / (np.linalg.norm(q) + 1e-9); E_ = S_ + u * x + q * y; W_ = S_ + u * D; J[0, b], J[0, c] = E_, W_; J[0, d] = W_ + nz(W_ - E_) * lh; return J
def hoop(at, R, w, C, n=10, axis_=(0, 1, 0), h=.25, seed=0, m=5, **k):
    """a ring of strokes"""
    z = nz(np.asarray(axis_, F)); x = nz(np.cross(np.array([1., 0, 0], F) if abs(z[0]) < .8 else np.array([0, 1., 0], F), z)); y = np.cross(z, x); a = (np.arange(n)[:, None] + np.linspace(-.12, 1.12, m)[None]) / n * 6.2832; P = np.asarray(at, F) + (np.cos(a)[..., None] * x + np.sin(a)[..., None] * y) * R; N = nz(np.cos(a)[..., None] * x + np.sin(a)[..., None] * y + z * .6); return ink(P.astype(F), N.astype(F), w, h=h, a=any_of(C, n, rng(seed)), seed=seed, **k)
def ripple(at, R, w, C, n=11, seed=0, gap=.22, m=11, C2=None, **k):
    """a ring on water the way a brush puts it: long strokes, thin at both ends and fat in the middle, laid round with gaps, none quite on the line, a second finer round inside; hoop() is for things that are really round"""
    O = []
    for q, (kr, kw) in enumerate(((1., 1.), (.84, .55))):
        u = rng([seed, 171, q]).random((n, 7)); j = np.flatnonzero(u[:, 0] > gap + .12 * q); a0 = (np.arange(n) + .7 * u[:, 1]) / n * 6.2832; s = np.linspace(-.5, .5, m)[None]; an = a0[:, None] + s * (6.2832 / n * (.75 + .85 * u[:, 2:3])); rr = R * kr * (1 + .07 * (u[:, 3:4] - .5)) * (1 + .14 * s * (u[:, 4:5] - .5)); P = np.stack([np.cos(an) * rr, 0 * an, np.sin(an) * rr], -1) + np.asarray(at, float); W = w * kw * (.55 + .9 * u[:, 5:6]) * (.10 + .95 * np.cos(np.linspace(-1, 1, m) * 1.5) ** .8)[None]; N = nz(np.stack([.35 * np.cos(an), 1 + 0 * an, .35 * np.sin(an)], -1)); O.append(ink(P[j].astype(F), N[j].astype(F), W[j], h=.45, a=any_of(C, n, rng([seed, q]))[j], b=None if C2 is None else any_of(C2, n, rng([seed, q, 1]))[j], seed=seed, i=j + q * 100, L=np.array(list(LOAD))[(j * 7 + seed + q) % len(LOAD)], **k))
    return cat(*O)
def drum(at, R, H, skin=WH, shell=RD, rim=GOLD[4], axis_=(0, 1, 0), seed=0, n=13):
    """a drum: skin, shell, two rims. axis_: which way the skin looks"""
    r = rng([seed, 88]); z = nz(np.asarray(axis_, F)); x = nz(np.cross(np.array([1., 0, 0], F) if abs(z[0]) < .8 else np.array([0, 1., 0], F), z)); y = np.cross(z, x); at = np.asarray(at, F); v = np.linspace(-.93, .93, n); l = np.sqrt(1 - v * v) * 1.02; a, b = [at + z * .01 + (y * v[:, None] + x * (s * l)[:, None]) * R for s in (-1, 1)]; O = [pull_(a, b, R / n * 1.25, seed=seed, m=5, face=z, col=skin, col2=np.asarray(skin) * F(.82), h=.14, wob=.006), pull_((a + np.roll(a, 1, 0)) / 2 - z * .03 * R, (b + np.roll(b, 1, 0)) / 2 - z * .03 * R, R / n * 1.3, seed=seed + 5, m=5, face=z, col=np.asarray(skin) * F(.8), h=.1, wob=.006)]; k = 22; q = (np.arange(k) + r.random(k) * .3) / k * 6.2832; d = np.cos(q)[:, None] * x + np.sin(q)[:, None] * y; O.append(pull_(at + d * R * 1.0, at + d * R * 1.0 - z * H, 6.2832 * R / k * .62, seed=seed + 1, m=5, face=d, col=any_of(np.stack([shell, np.asarray(shell) * F(.6)]), k, r), h=.2)); return cat(*O, finer(hoop(at + z * .03, R * 1.03, R * .055, rim, 12, z, seed=seed), 5), finer(hoop(at - z * H, R * 1.03, R * .05, rim, 12, z, seed=seed + 2), 5))

def rays(at, face, R0, R1, n, cols, sect=0, seed=0, w=.10, e=0., spin=0., l=(.5, 1.4), jit=.0, z=0., p=.8):
    """a burst of pulls round a point; sect: so many wedges, each with the next paint"""
    r = rng([seed, 97]); a = r.random(n) * 6.2832; q = r.random(n) ** p; rr = R0 + (R1 - R0) * q; Rm, o = frame(at, face); ln = r.uniform(*l, n) * (.35 + .9 * rr / R1); u = np.stack([np.cos(a + spin), np.sin(a + spin), 0 * a], 1); cols = np.atleast_2d(cols); c = cols[(np.floor(a / 6.2832 * sect + r.normal(size=n) * jit).astype(int) % len(cols)) if sect else r.integers(len(cols), size=n)]; A_ = u * rr[:, None] + np.array([0, 0, 1.]) * (z + r.random(n) * .10)[:, None]; B_2 = u * (rr + ln)[:, None] + np.array([0, 0, 1.]) * (z + r.random(n) * .10)[:, None]; K = pull_(A_ @ Rm.T + o, B_2 @ Rm.T + o, w * (.35 + 1.0 * rr / R1) * r.uniform(.6, 1.4, n), seed=seed, m=5, face=Rm[:, 2], col=c, col2=np.clip(c * F(1.35) + F(.01), 0, 1), h=.28); K['e'][:] = e; return K

def chunks(t, t0, at, n, seed, col, v=(1., 4.), g=2.2, drag=.9, ax=(0, -1, .3), spread=1., l=(.10, .34), w=(.04, .13), wide=(.5, .1, .5), life=9., spin=2.2):
    """what breaks off: pieces that tumble slowly"""
    q = t - t0
    if q < 0 or q > life: return None
    r = rng([seed, 9]); V = cone(n, r, ax, spread, v); P0 = np.asarray(at, F) + r.normal(size=(n, 3)) * np.array(wide); d = nz(r.normal(size=(n, 3))) * r.uniform(*l, n)[:, None]; K = pull_(-d, d, r.uniform(*w, n), seed=seed, m=5, col=any_of(col, n, r), col2=any_of(col, n, r), h=.35); return each(K, v=r.normal(size=(n, 3)) * F(q * spin + .3), t=thrown(P0, V, g, drag)(np.full((n, 1), q))[:, 0], s=clamp((life - q) / .3) if life < 9 else None)
# ---- painting over something that is not flat
def hmap(c, lo, hi, n=80, base=0., blur=3):
    """how far something stands out towards +z, as a function of x, y. c: points on it"""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float); H = np.full((n, n), base); i = ((c[:, :2] - lo) / (hi - lo) * (n - 1)).round().astype(int); k = ((i >= 0) & (i < n)).all(1); np.maximum.at(H, (i[k, 1], i[k, 0]), c[k, 2])
    for _ in range(2): M = np.maximum.reduce([np.roll(H, s, a) for s, a in ((0, 0), (1, 0), (-1, 0), (1, 1), (-1, 1))]); H = np.where(H <= base + 1e-6, M, H)
    for _ in range(blur): H = (H * 2 + np.roll(H, 1, 0) + np.roll(H, -1, 0) + np.roll(H, 1, 1) + np.roll(H, -1, 1)) / 6
    def f(x, y): u = np.clip((np.asarray(x, float) - lo[0]) / (hi[0] - lo[0]), 0, 1) * (n - 1.001); v = np.clip((np.asarray(y, float) - lo[1]) / (hi[1] - lo[1]), 0, 1) * (n - 1.001); a, b = u.astype(int), v.astype(int); p, q = u - a, v - b; return (H[b, a] * (1 - p) + H[b, a + 1] * p) * (1 - q) + (H[b + 1, a] * (1 - p) + H[b + 1, a + 1] * p) * q
    return f
def drape(K, f, off=0., tilt=.7, e=.06):
    """laid over f, the way a full brush goes over a face"""
    P = K['P']; x, y = P[..., 0], P[..., 1]; z = f(x, y); gx, gy = (f(x + e, y) - f(x - e, y)) / (2 * e), (f(x, y + e) - f(x, y - e)) / (2 * e); N = nz(np.stack([-gx * tilt + K['N'][..., 0], -gy * tilt + K['N'][..., 1], np.ones_like(x)], -1)); return new(K, P=np.stack([x, y, z + off + P[..., 2]], -1).astype(F), N=N.astype(F))
def writes(K, t, t0, dur=.18, lead=.02):
    """stroke after stroke, as a hand does it; there when it is sung"""
    n = len(K['P']); u = np.clip((t - t0 + lead - np.arange(n) / n * dur * .75) / (dur * .40), 0, 1); return grow(K, 1 - (1 - u) ** 2) if u[-1] < 1 else K
# ---- cut out of boards: where a character is not
def inside(c, seed, wild, fat, n=260, ext=.62):
    """where the brush would have been: a grid over the box -ext..ext, y up"""
    g = (np.arange(n) + .5) / n * 2 * ext - ext; X, Y = np.meshgrid(g, g); D = np.full(X.shape, 9.)
    for p, w, _ in hand.swipes(c, seed, wild, fat):
        p = np.asarray(p, float) * [1, -1]; w = np.asarray(w, float)
        for a, b, wa, wb in zip(p[:-1], p[1:], w[:-1], w[1:]): d = b - a; u = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / (d @ d + 1e-12), 0, 1); D = np.minimum(D, np.hypot(X - a[0] - u * d[0], Y - a[1] - u * d[1]) - (wa + (wb - wa) * u) * 1.12)
    return g, D < 0
def runs_of(m):
    d = np.diff(np.concatenate([[0], m.astype(int), [0]])); return np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
