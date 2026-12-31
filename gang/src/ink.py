# -*- coding: utf-8 -*-
"""the paint has left the canvas: every picture is a heap of thick strokes hanging in space.
a bundle holds n strokes of m points each (3, 5 or 9): P where they run, N which way the paint faces, w half as wide, h how thick (in half widths), a and b its paint and the streaks in it, L which stroke it looks like, uv which part of it is painted, g how rough, e how much it glows. a picture is a list of bundles"""
import sys, os, math, numpy as np, hand
from folk import tree, rot
F = np.float32; DATA = hand.DATA; LOAD, DRY, KNIFE, DAB = range(0, 12), range(12, 20), range(20, 26), range(26, 32)
def rgb(*h):
    """'#e8261a' -> how much light it throws back"""
    o = np.array([[int(x.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)] for x in h]); o = np.where(o < .04045, o / 12.92, ((o + .055) / 1.055) ** 2.4) * .92 + .004; return (o[0] if len(h) == 1 else o).astype(F)
dot = lambda a, b: np.einsum('...i,...i->...', a, b)
def nz(v): return v / (np.sqrt(dot(v, v))[..., None] + 1e-12)
def many(x, n, k=None):
    x = np.asarray(x, F)
    if k is None: return np.broadcast_to(x, (n,)).copy()
    return np.broadcast_to(x if x.ndim < 3 else x, (n, k)).copy()
def _who(*x):
    """a number for the place in the programme that paints this: the same a moment later, however many strokes there are by then"""
    f = sys._getframe(2); h = hash(x)
    for _ in range(6):
        if f is None: break
        h = hash((h, f.f_code.co_name, f.f_lasti))
        if f.f_code.co_name == 'frame': break
        f = f.f_back
    return np.int64((h * 0x9E3779B97F4A7C15 & 0x3FFFFFFFFFFFFFFF) >> 1)
def ink(P, N, w, h=.20, a=(.8, .79, .75), b=None, L=None, uv=(0., 1.), g=.17, e=0., seed=0, kind=LOAD, i=None):
    """i: which stroke is which, when only some of them are handed over (numbers that stay with a stroke from one moment to the next)"""
    P = np.asarray(P, F); n, m = P.shape[:2]; N = np.asarray(N, F); N = np.broadcast_to(N[:, None] if N.ndim == 2 else N, (n, m, 3)).copy(); w = np.asarray(w, F); w = np.broadcast_to(w[:, None] if w.ndim == 1 and len(w) == n else w, (n, m)).copy(); r = np.random.default_rng(seed); k = np.array(list(kind)); a = many(a, n, 3); uv = np.asarray(uv, F)
    return dict(P=P, N=N, w=w, h=many(h, n), a=a, b=a.copy() if b is None else many(b, n, 3), L=many(k[r.integers(len(k), size=n)] if L is None else L, n), uv=np.broadcast_to(uv, (n, 2)).copy(), g=many(g, n), e=many(e, n), i=_who(seed, m, n) + np.arange(n) if i is None else _who(seed, m) + np.asarray(i, np.int64))
def new(K, **k): return dict(K, **k)
def pick(K, i): return {q: v[i] for q, v in K.items()}
def cat(*Ks): return {q: np.concatenate([K[q] for K in Ks]) for q in Ks[0]}
def finer(K, m):
    """the same strokes with m points each"""
    P, N, w = K['P'], K['N'], K['w']; s = P.shape[1]
    if s == m: return K
    t = np.linspace(0, s - 1, m); j = np.minimum((t // 2).astype(int) * 2, s - 3); f = ((t - j) / 2).astype(F); A, B, C = 2 * f * f - 3 * f + 1, 4 * f - 4 * f * f, 2 * f * f - f; q = lambda v, x: v[:, j] * x(A) + v[:, j + 1] * x(B) + v[:, j + 2] * x(C); return new(K, P=q(P, lambda x: x[None, :, None]), N=nz(q(N, lambda x: x[None, :, None])), w=q(w, lambda x: x[None]))
def mid(K): return K['P'][:, K['P'].shape[1] // 2]
def turn(K, R=None, t=(0, 0, 0), s=1., at=(0, 0, 0)):
    """all of it as one thing: turned (3x3), scaled, carried"""
    P = (K['P'] - np.asarray(at, F)) * F(s); N = K['N']
    if R is not None: R = np.asarray(R, F).reshape(3, 3); P, N = P @ R.T, N @ R.T
    return new(K, P=P + np.asarray(t, F) + np.asarray(at, F), N=N, w=K['w'] * F(s))
def axis(v):
    """rotation about v by its length, for many at once"""
    v = np.asarray(v, F).reshape(-1, 3); a = np.sqrt(dot(v, v)); u = v / (a[:, None] + 1e-9); c, s = np.cos(a), np.sin(a); x, y, z = u.T; C = 1 - c; return np.stack([c + x * x * C, x * y * C - z * s, x * z * C + y * s, y * x * C + z * s, c + y * y * C, y * z * C - x * s, z * x * C - y * s, z * y * C + x * s, c + z * z * C], -1).reshape(-1, 3, 3).astype(F)
def each(K, v=None, t=None, s=None):
    """every stroke for itself: turned about its own middle (v: axis times angle), carried, scaled"""
    c = mid(K)[:, None]; P = K['P'] - c; N, w = K['N'], K['w']
    if v is not None: R = axis(v); P = np.einsum('nij,nmj->nmi', R, P); N = np.einsum('nij,nmj->nmi', R, N)
    if s is not None: s = many(s, len(P)); P = P * s[:, None, None]; w = w * s[:, None]
    P = P + c
    if t is not None: P = P + np.asarray(t, F).reshape(-1, 1, 3)
    return new(K, P=P, N=N, w=w)
def warp(K, f, e=1e-3):
    """f moves points; the strokes go along"""
    P, N, w = K['P'], K['N'], K['w']; Q = f(P); T = np.gradient(P, axis=1); S = nz(np.cross(N, T)); A = (f(P + nz(T) * F(e)) - Q) / F(e); B = (f(P + S * F(e)) - Q) / F(e); M = np.cross(A, B); return new(K, P=Q.astype(F), N=nz(M).astype(F), w=w * np.sqrt(dot(B, B)))
def cast(K, eye, d):
    """slide every stroke along the line of sight from eye (d: how many times as far): from there nothing has changed"""
    eye = np.asarray(eye, F); d = many(d, len(K['P'])); return new(K, P=eye + (K['P'] - eye) * d[:, None, None], w=K['w'] * d[:, None])
def grow(K, u, v=None):
    """painted as far as u (0..1 of its length), from v on"""
    n = len(K['P']); u = np.clip(many(u, n), 1e-3, 1); v = np.zeros(n, F) if v is None else np.clip(many(v, n), 0, .999); k = u > v + 2e-3; K = pick(K, k); u, v = u[k], v[k]; a, b = K['uv'].T; l = b - a; return new(K, uv=np.stack([a - l * v / (u - v), a + l * (1 - v) / (u - v)], 1).astype(F))
def lerp(A, B, x):
    """from one picture to another, stroke by stroke; x a number or one for each"""
    n = len(A['P']); x = many(x, n); o = {}
    for q in A: k = x.reshape((n,) + (1,) * (A[q].ndim - 1)); o[q] = A[q] * (1 - k) + B[q] * k if q not in ('L', 'i') else np.where(x < .5, A[q], B[q]) if q == 'L' else A[q]
    o['N'] = nz(o['N']); return o
def sort(K, seed=None):
    """neighbours come one after the other, so that two pictures can be matched"""
    from folk import spread
    c = mid(K); a = c.min(0); k = ((c - a) / (float((c.max(0) - a).max()) + 1e-9) * 1023).astype(np.int64); return pick(K, np.argsort(spread(k[:, 0]) | spread(k[:, 1]) << 1 | spread(k[:, 2]) << 2, kind='stable'))
def count(K, n, seed=0):
    """exactly n strokes: some twice, or some left out, spread evenly"""
    m = len(K['P']); i = (np.arange(n) * m // n) if n >= m else np.sort(np.random.default_rng(seed).permutation(m)[:n]); return pick(K, i)
# ---- characters
def glyph(c, seed=1, wild=.8, fat=1.06, a=(.8, .79, .75), b=None, h=.16, lift=.012, kind=None, m=9, **k):
    """a character lying in the plane z = 0, in a box from -.5 to .5, y up"""
    Q = hand.swipes(c, seed, wild, fat); r = np.random.default_rng([ord(c[0]), seed]); P, W, L = [], [], []
    for i, (p, w, kd) in enumerate(Q):
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); x = np.linspace(-.022, 1.022, m) * s[-1]; q = np.stack([np.interp(x, s, p[:, 0]), -np.interp(x, s, p[:, 1]), np.full(m, i * lift)], 1); d0, d1 = nz(p[1] - p[0]), nz(p[-1] - p[-2]); q[0, :2] += np.array([d0[0], -d0[1]]) * x[0]; q[-1, :2] += np.array([d1[0], -d1[1]]) * (x[-1] - s[-1]); P.append(q); W.append(np.interp(x, s, w) * 1.25); L.append(r.choice(list(kind) if kind is not None else list(DAB) if kd == 2 else list(DRY)[:6] if kd == 1 else list(LOAD) + list(DRY)[:3] if s[-1] > .45 else list(LOAD)))
    return ink(np.array(P), (0, 0, 1), np.array(W), h=h, a=a, b=b, L=np.array(L), **k)
def frame(at, face=(0, 0, 1), up=(0, 1, 0)):
    """(R, t) so that x runs right, y up and z towards face"""
    z = nz(np.asarray(face, float)); x = nz(np.cross(up, z)); return np.stack([x, np.cross(z, x), z], 1), np.asarray(at, float)
def say(T, at, size, face=(0, 0, 1), up=(0, 1, 0), dx=(1.02, 0.), seed=1, **k):
    """a row (or column: dx=(0,-1.05)) of characters, its middle at at. gives a list, one bundle each"""
    R, o = frame(at, face, up); n = len(T); return [turn(glyph(c, seed + i, **k), R, o + R @ np.array([(i - (n - 1) / 2) * dx[0] * size, (i - (n - 1) / 2) * dx[1] * size, 0]), size) for i, c in enumerate(T)]
# ---- to the card
def pieces(K):
    P, N, w, uv = K['P'], K['N'], K['w'], K['uv']; n, m = P.shape[:2]; S = (m - 1) // 2; P0, Pm, P1 = P[:, 0:-1:2], P[:, 1::2], P[:, 2::2]; C = .5 * (P0 + P1); X = .5 * (P1 - P0); X = np.where(dot(X, X)[..., None] < 1e-14, F(1e-6), X); Xh = nz(X); Nm = N[:, 1::2]; Z = Nm - Xh * dot(Nm, Xh)[..., None]; bad = dot(Z, Z) < 1e-8; Z = np.where(bad[..., None], np.cross(Xh, np.roll(Xh, 1, -1) + F(.01)), Z); Z = nz(Z); Y = np.cross(Z, Xh); wm = np.maximum(w[:, 1::2], 1e-6); hz = np.maximum(K['h'][:, None] * wm, 1e-7); s = Pm - C
    ta = lambda q: np.clip(dot(q, Y) / np.maximum(dot(q, Z), .35), -1.6, 1.6); tq = (ta(N[:, 0:-1:2]) - ta(N[:, 2::2])) * .5 * wm / hz; w0, w1 = np.clip(w[:, 0:-1:2] / wm, .02, 3), np.clip(w[:, 2::2] / wm, .02, 3); u = np.linspace(0, 1, S + 1).astype(F); du = (uv[:, 1:] - uv[:, :1]); U0, U1 = uv[:, :1] + du * u[None, :-1], uv[:, :1] + du * u[None, 1:]; Yw, Zw = Y * wm[..., None], Z * hz[..., None]
    A = np.concatenate([C, (dot(s, Z) / hz)[..., None], X, (dot(s, Y) / wm)[..., None], Yw, tq[..., None], Zw, 0 * tq[..., None]], -1); e = np.abs(Yw) * np.maximum(np.maximum(w0, w1), 1)[..., None] + np.abs(Zw) * (1.1 + np.abs(tq))[..., None]; Q = C + 2 * s; lo = np.minimum(np.minimum(P0, P1), Q) - e; hi = np.maximum(np.maximum(P0, P1), Q) + e
    return A.reshape(-1, 16), np.concatenate([P0, Q, P1, e], -1).reshape(-1, 12), None, np.stack([U0, U1, np.broadcast_to(K['L'][:, None], U0.shape), np.broadcast_to(np.arange(n, dtype=F)[:, None], U0.shape)], -1).reshape(-1, 4), np.stack([w0, w1, 0 * w0, 0 * w0], -1).reshape(-1, 4)
CUT_ = (2.0, .1, 4)      # at most so many boxes for each piece, how much a cut must gain, how often one may cut
def boxes(c, _=[None]):
    """-> the boxes, and whether they move (then there are two for each)"""
    import ctypes as ct, sys
    if _[0] is None: l = _[0] = ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bvh.dll' if sys.platform == 'win32' else 'bvh.dylib' if sys.platform == 'darwin' else 'bvh.so')); l.bvh.argtypes = [ct.c_int, ct.c_void_p, ct.c_float, ct.c_int, ct.c_int, ct.c_void_p, ct.c_int, ct.c_int]; l.moves.argtypes = [ct.c_int, ct.c_void_p]; l.moves.restype = ct.c_float
    c = np.ascontiguousarray(c, F); n = len(c); mv = int(_[0].moves(n, c.ctypes.data) > MOVE_); cap = int(n * CUT_[0]) + 64; o = np.zeros((2 * cap, 4 if mv else 2, 4), F); k = _[0].bvh(n, c.ctypes.data, CUT_[1], CUT_[2], cap, o.ctypes.data, 30, mv); return o[:k], mv
MOVE_ = float(os.environ.get('MOVE_', 1.25))
def later(A, B):
    """every stroke of A as it is a moment later. strokes come and go while something is being painted or flies apart: each is looked up by its number, and only one that is really gone stands still"""
    if len(A) == len(B) and all(p['P'].shape == q['P'].shape and np.array_equal(p['i'], q['i']) for p, q in zip(A, B)): return B
    G, O = {}, []; K_ = ('P', 'N', 'w', 'uv', 'h')
    for q in B: G.setdefault(q['P'].shape[1], []).append(q)
    for m, L in G.items(): i = np.concatenate([q['i'] for q in L]); o = np.argsort(i, kind='stable'); G[m] = i[o], o, {k: np.concatenate([q[k] for q in L]) for k in K_}
    M = {}
    for p in A: M.setdefault(p['P'].shape[1], []).append(p['i'])
    at = {}
    for m, L in M.items():
        i = np.concatenate(L); o = np.argsort(i, kind='stable'); j = i[o]; lo = np.searchsorted(j, j); n = np.searchsorted(j, j, 'right') - lo; to = np.full(len(i), -1)
        if m in G: b, ob, _ = G[m]; l2 = np.searchsorted(b, j); n2 = np.searchsorted(b, j, 'right') - l2; k = (n2 == n) & (n > 0); to[o[k]] = ob[(l2 + np.arange(len(j)) - lo)[k]]
        at[m] = [to, 0]
    for p in A:
        m = p['P'].shape[1]; to, s = at[m]; t = to[s:s + len(p['P'])]; at[m][1] += len(t); k = t >= 0; q = dict(p)
        if k.any():
            for z in K_: v = p[z].copy(); v[k] = G[m][2][z][t[k]]; q[z] = v
            c = m // 2; d = np.sqrt(dot(q['P'][:, c] - p['P'][:, c], q['P'][:, c] - p['P'][:, c]))
            if len(d) >= 200:      # what has run out at one end and begins again at the other did not fly across the picture
                j = d > 12 * np.quantile(d, .95) + 1e-3
                if j.any():
                    for z in K_: q[z][j] = p[z][j]
        O.append(q)
    return O
def tray():
    """32 pulls of a brush: how high the paint lies, how much of it there is. shipped small, unpacked once"""
    f = os.path.join(DATA, 'ink.npy')
    if not os.path.exists(f):
        z = np.load(os.path.join(DATA, 'ink.npz')); A = np.stack([z['a'].astype(F) * z['s'][0] + z['o'][0], z['b'].astype(F) * z['s'][1] + z['o'][1]], -1).astype(np.float16); g = f + f'.{os.getpid()}.npy'; np.save(g, A)
        try: os.replace(g, f)
        except OSError: return A
    return np.load(f)
class Ink:
    def __init__(s, g):
        A = tray(); s.g = g; n, H, W = A.shape[:3]; s.T = g.tex(W, H, n, fmt='rg16float', dim='array', mips=8); b = A.astype(F)
        for k in range(8):
            for l in range(n): s.T.put(b[l].astype(np.float16), layer=l, mip=k)
            b = (b[:, ::2, ::2] + b[:, 1::2, ::2] + b[:, ::2, 1::2] + b[:, 1::2, 1::2]) * F(.25) if min(b.shape[1:3]) > 1 else b
        s.n = 0
    def put(s, A, B=None):
        A = [K for K in A if K is not None and len(K['P'])]; B = [K for K in B if K is not None and len(K['P'])] if B else A
        B = later(A, B) if B is not A else A
        S, lo, hi, C, k = [], [], [], [], 0
        for p, q in zip(A, B):
            a = pieces(p); b = pieces(q) if q is not p else a; M = a[3].copy(); M[:, 3] += k; S.append(np.concatenate([a[0], b[0], M, a[4]], 1)); lo.append(np.concatenate([a[1], b[1]], 1)); C.append(np.concatenate([p['a'], p['g'][:, None], p['b'], p['e'][:, None]], 1)); k += len(p['P'])
        S = np.concatenate(S).astype(F); C = np.nan_to_num(np.concatenate(C).astype(F), posinf=0., neginf=0.); lo = np.concatenate(lo).astype(F); bad = ~(np.isfinite(S).all(1) & np.isfinite(lo).all(1)) | (np.abs(lo).max(1) > 4e3)
        if bad.any(): i = int(np.argmin(bad)); print('left out', int(bad.sum()), 'broken pieces', flush=True); S[bad] = S[i]; lo[bad] = lo[i]      # one stroke that is nowhere would open the whole tree
        N, mv = boxes(lo); n = len(S)
        if n > s.n: s.n = int(n * 1.3) + 1024; s.bS, s.bN = s.g.buf(s.n * 160), s.g.buf(s.n * 2 * int(CUT_[0] + 1) * 64)
        if not hasattr(s, 'bP') or s.bP.n < C.nbytes: s.bP = s.g.buf(int(C.nbytes * 1.3) + 4096)
        s.bS.put(S); s.bN.put(N); s.bP.put(C); return dict(kn=(len(N), n, k, mv)), dict(kS=s.bS, kN=s.bN, kP=s.bP, kT=s.T)
# ---- things that were scanned (shapes.py)
def ramp(C, s):
    """colours from dark to light, s 0..1"""
    C = np.asarray(C, F); x = np.clip(s, 0, 1) * (len(C) - 1); i = np.minimum(x.astype(int), len(C) - 2); f = (x - i)[:, None]; return C[i] * (1 - f) + C[i + 1] * f
EXTRA = {}      # what the scan of a thing does not show, its dial, its screen, its candles: name -> f(bundle, paints). see props.py
_st = {}
SAME = {'old_gas_mask': 'food_apple_01', 'theodoric': 'rubber_duck_toy', 'zenobia': 'marble_bust_01'}      # scans nobody could make out on a pair of shoulders, and who stands in for them
def raw(name):
    name = SAME.get(name, name)
    if name not in _st: z = np.load(next((f for f in (os.path.join(DATA, '..', '..', 'mine', 'data', f's_{name}.npz'),) if os.path.exists(f)), os.path.join(DATA, f's_{name}.npz'))); z = {k: z[k] for k in z.files}; g = np.isfinite(z['P']).all((1, 2)) & np.isfinite(z['N']).all((1, 2)) & np.isfinite(z['w'].reshape(len(z['P']), -1)).all(1) & np.isfinite(z['ao']) & np.isfinite(z['cav']); _st[name] = {k: v[g] for k, v in z.items()}
    if name == 'grotesque' and 'front' not in _st: a_, b_ = math.cos(.75), math.sin(.75); q = (np.diag([-1., 1., -1.]) @ np.array([[1., 0, 0], [0, a_, b_], [0, -b_, a_]])).astype(F); z = _st[name]; z['P'], z['N'], _st['front'] = z['P'] @ q, z['N'] @ q, 1      # it is a pot: its mouth towards us
    return _st[name]
def shade(N, ao, cav, light=(-.5, .65, .6), k=1.15, ao_=.65, cav_=.30): return np.maximum(.5 + .5 * N @ nz(np.asarray(light, F)), 0) ** 1.25 * k * ((1 - ao_) + ao_ * ao) - cav_ * np.clip(cav, 0, 1)
def statue(name, C, light=(-.5, .65, .6), jit=.10, streak=.22, k=1.15, ao=.65, cav=.30, seed=0, h=(.30, .34, .38), fat=1., spice=None, much=.0, kind=(LOAD, LOAD, DAB), g=.17, turn_=0., R=None, t=None, s=1., lvl=9, keep=None, e=0.):
    """a scanned thing in strokes. C: its paints from shade to light; light: where the painter thought it came from; spice: paints that turn up where nobody expects them, much: how many of them; R, t, s: turned, carried, scaled, the light staying where it is; lvl: leave out finer strokes than this"""
    z = raw(name) if isinstance(name, str) else name; r = np.random.default_rng(seed); n = len(z['P']); N = z['N'][:, 2]
    if R is not None: R = np.asarray(R, F).reshape(3, 3); N = N @ R.T
    c, s_ = math.cos(turn_), math.sin(turn_); L = nz(np.asarray(light, F)); L = np.array([L[0] * c - L[2] * s_, L[1], L[0] * s_ + L[2] * c], F); v = shade(N, z['ao'], z['cav'], L, k, ao, cav); v = v + r.normal(size=n) * jit; a = ramp(C, v); b = ramp(C, v + r.normal(size=n) * streak); lv = z['lvl'].astype(int)
    if spice is not None: q = r.random(n) < much; S = np.atleast_2d(spice); a[q] = S[r.integers(len(S), size=q.sum())]; q = r.random(n) < much * 2; b[q] = S[r.integers(len(S), size=q.sum())]
    K_ = [np.array(list(x)) for x in kind]; Ly = np.array([K_[l][r.integers(len(K_[l]))] for l in lv]); K = ink(z['P'], z['N'], z['w'] * 1.25 * fat, h=np.array(h, F)[lv] * r.uniform(.7, 1.3, n), a=a, b=b, L=Ly, g=g, e=e)
    if lvl < 9: K = pick(K, lv <= lvl)
    x = EXTRA.get(SAME.get(name, name)) if isinstance(name, str) else None; K = x(K, np.atleast_2d(np.asarray(C, F))) if x else K
    if keep is not None: K = pick(K, keep(mid(K)))
    return K if R is None and t is None and s == 1. else turn(K, R, (0, 0, 0) if t is None else t, s)
