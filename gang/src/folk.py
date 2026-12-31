# -*- coding: utf-8 -*-
"""people in space. everybody is 22 joints; whatever moves the joints moves him. numpy only, for ten thousands at once"""
import os, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
HIPS, SPINE, CHEST, NECK, HEAD, CROWN, LSH, LEL, LWR, LHA, RSH, REL, RWR, RHA, LHI, LKN, LAN, LTO, RHI, RKN, RAN, RTO = range(22)
LIMBS = np.array([(4, 4, .062, .062), (14, 18, .060, .060), (0, 1, .078, .070), (1, 2, .070, .078), (6, 10, .046, .046), (2, 4, .040, .032), (6, 7, .036, .028), (7, 8, .028, .020), (8, 9, .021, .013), (10, 11, .036, .028), (11, 12, .028, .020), (12, 13, .021, .013), (14, 15, .060, .041), (15, 16, .041, .025), (16, 17, .028, .020), (18, 19, .060, .041), (19, 20, .041, .025), (20, 21, .028, .020)], np.float32)
MIRROR = np.array([0, 1, 2, 3, 4, 5, 10, 11, 12, 13, 6, 7, 8, 9, 18, 19, 20, 21, 14, 15, 16, 17])
STAND = np.array([(0, .53, 0), (0, .64, -.005), (0, .80, 0), (0, .845, 0), (0, .925, .012), (0, .995, .01), (.105, .80, 0), (.135, .63, -.01), (.145, .47, .02), (.145, .385, .035), (-.105, .80, 0), (-.135, .63, -.01), (-.145, .47, .02), (-.145, .385, .035), (.052, .52, 0), (.056, .28, .01), (.056, .045, -.01), (.066, .018, .085), (-.052, .52, 0), (-.056, .28, .01), (-.056, .045, -.01), (-.066, .018, .085)], np.float32)
def rot(yaw=0., pitch=0., roll=0.):
    """turn about the upright, then tip forward (pitch), then to the side; any of them an array"""
    y, p, r = np.broadcast_arrays(*[np.atleast_1d(np.asarray(v, np.float32)) for v in (yaw, pitch, roll)]); cy, sy, cp, sp, cr, sr = np.cos(y), np.sin(y), np.cos(p), np.sin(p), np.cos(r), np.sin(r); o, z = np.ones_like(y), np.zeros_like(y); Y = np.stack([cy, z, sy, z, o, z, -sy, z, cy], -1).reshape(-1, 3, 3); P = np.stack([o, z, z, z, cp, -sp, z, sp, cp], -1).reshape(-1, 3, 3); R = np.stack([cr, -sr, z, sr, cr, z, z, z, o], -1).reshape(-1, 3, 3); return Y @ P @ R
class Moves:
    """what people do. names as in mocap/clips.json; without the library everybody just stands"""
    def __init__(s, path=os.path.join(HERE, 'mocap')):
        s.name = {'': 0}; s.info = [dict(name='', loop=True, seconds=1., speed=0., events={})]; f = os.path.join(path, 'clips.npz')
        if os.path.exists(f): z = np.load(f); s.pos, s.look, s.root, s.start, s.count = [z[k] for k in ('pos', 'look', 'root', 'start', 'count')]; s.info = json.load(open(os.path.join(path, 'clips.json'), encoding='utf-8')); s.name = {c['name']: i for i, c in enumerate(s.info)}
        else: s.pos = np.repeat(STAND[None], 60, 0); s.look = np.tile(np.array([[0, 0, 1.]], np.float32), (60, 1)); s.root = np.zeros((60, 2), np.float32); s.start, s.count = np.array([0]), np.array([60])
        s.pos = lengthen(s.pos.astype(np.float32)); s.loop = np.array([bool(c.get('loop')) for c in s.info])
    def kind(s, k): return [i for i, c in enumerate(s.info) if c.get('kind') == k] or [0]
    def ids(s, names): return np.array([s.name.get(n, 0) if isinstance(n, str) else n for n in names])
    def at(s, clip, t, flip=None):
        """clip: which (index array), t: seconds into it -> joints (N,22,3) with the hips over the origin, where he looks (N,3), how far he has gone (N,2)"""
        clip, t = np.broadcast_arrays(np.atleast_1d(clip), np.atleast_1d(np.asarray(t, np.float64))); n = s.count[clip]; x = t * 60.; lp = s.loop[clip]; per = np.maximum(n - 1, 1); lap = np.floor(x / per); x = np.where(lp, x - lap * per, np.clip(x, 0, n - 1.001)); i = np.minimum(x.astype(int), n - 2).clip(0); f = (x - i).astype(np.float32)[:, None]; a = s.start[clip] + i; b = a + (n > 1); J = s.pos[a] * (1 - f[..., None]) + s.pos[b] * f[..., None]; L = s.look[a] * (1 - f) + s.look[b] * f; g = s.root[a] * (1 - f) + s.root[b] * f + (s.root[s.start[clip] + n - 1] - s.root[s.start[clip]]) * np.where(lp, lap, 0)[:, None]
        if flip is not None: m = np.broadcast_to(flip, (len(J),)).astype(bool); K = J[:, MIRROR] * np.array([-1, 1, 1], np.float32); J = np.where(m[:, None, None], K, J); L = np.where(m[:, None], L * np.array([-1, 1, 1], np.float32), L); g = np.where(m[:, None], g * np.array([-1, 1]), g)
        return J.astype(np.float32), L.astype(np.float32), g.astype(np.float32)
def blend(A, B, w):
    """from one pose into another; w a number or an array"""
    w = np.asarray(w, np.float32); w1 = w.reshape(-1, 1, 1) if w.ndim else w; w2 = w.reshape(-1, 1) if w.ndim else w; return tuple([A[0] * (1 - w1) + B[0] * w1, A[1] * (1 - w2) + B[1] * w2, A[2] * (1 - w2) + B[2] * w2])
def place(pose, at, size=.2, yaw=0., pitch=0., roll=0., pivot=HIPS, R=None, walk=False):
    """puts him there. at: where his feet are (N,3) or, when he tips over, where his hips are if air=True. pivot: about what he turns (joint number, or None for the ground under him)"""
    J, L, g = pose; at = np.atleast_2d(np.asarray(at, np.float32)); n = max(len(J), len(at)); s = np.broadcast_to(np.asarray(size, np.float32), (n,))[:, None, None]; R = rot(yaw, pitch, roll) if R is None else R; J = np.broadcast_to(J, (n, 22, 3)); c = np.zeros((n, 1, 3), np.float32) if pivot is None else J[:, pivot:pivot + 1] * np.array([0, 1, 0], np.float32)
    if walk: J = J + np.stack([g[:, 0], 0 * g[:, 0], g[:, 1]], 1)[:, None]
    return ((J - c) @ np.swapaxes(np.broadcast_to(R, (n, 3, 3)), 1, 2) + c) * s + at[:, None], np.einsum('nij,nj->ni', np.broadcast_to(R, (n, 3, 3)), np.broadcast_to(L, (n, 3)))
def cells(lo, hi, cell=None, most=(192, 64, 192)):
    """boxes into a grid: (corner, cell), counts, start and number for every cell, and who is in it"""
    L = lo.min(0) - 1e-3; H = hi.max(0) + 1e-3; c = cell or float(np.median((hi - lo).max(1))) * .55; c = max(c, float(((H - L) / np.array(most)).max()), 1e-4); N = np.maximum(np.minimum(np.ceil((H - L) / c).astype(int), most), 1); a = np.floor((lo - L) / c).astype(int).clip(0, N - 1); b = np.floor((hi - L) / c).astype(int).clip(0, N - 1); n = b - a + 1; k = n.prod(1); i = np.repeat(np.arange(len(lo)), k); q = np.arange(k.sum()) - np.repeat(np.cumsum(k) - k, k); x = q % n[i, 0]; y = q // n[i, 0] % n[i, 1]; z = q // (n[i, 0] * n[i, 1]); m = a[i, 0] + x + N[0] * (a[i, 1] + y + N[1] * (a[i, 2] + z)); o = np.argsort(m, kind='stable'); T = int(N.prod()); cnt = np.bincount(m, minlength=T); st = np.cumsum(cnt) - cnt; return (*L, c), N, np.stack([st, cnt], 1).astype(np.uint32), i[o].astype(np.uint32)
def weights(k, n):
    """paint numbers (0 black 1 white 2 yellow 3 red), or weights already"""
    k = np.asarray(k)
    if k.ndim == 2: return np.broadcast_to(k, (n, 3)).astype(np.float32)
    if k.ndim == 1 and len(k) == 3 and k.dtype.kind == 'f': return np.broadcast_to(k, (n, 3)).astype(np.float32)
    k = np.broadcast_to(k, (n,)).astype(int); o = np.zeros((n, 3), np.float32); m = k > 0; o[np.nonzero(m)[0], k[m] - 1] = 1; return o
def knife(n=96, seed=3):
    """thick paint worked with a knife, for the shader to wrap round every limb: lumps, long cuts, patches, grain. it repeats"""
    f = os.path.join(HERE, 'data', f'knife_{n}_{seed}.npy')
    if os.path.exists(f): return np.load(f)
    r = np.random.default_rng(seed); k = np.fft.fftfreq(n) * n; z, y, x = np.meshgrid(k, k, k, indexing='ij'); q = np.sqrt(x * x + y * y + z * z); xy = np.hypot(x, y); band = lambda v, a, b: np.exp(-np.clip(a - v, 0, None) ** 2 / (.12 * a + .3) ** 2 - np.clip(v - b, 0, None) ** 2 / (.12 * b + .3) ** 2)
    def make(F): v = np.fft.ifftn(np.fft.fftn(r.normal(size=(n, n, n))) * F).real; return v / v.std()
    lump = np.tanh(.8 * make(band(q, 3, 7)) + .35 * make(band(q, 8, 15))); c = make(band(xy, 7, 15) * np.exp(-(z / 1.6) ** 2)); cut = .45 - 1.45 * np.exp(-(c / .22) ** 2) + .22 * np.tanh(make(band(xy, 14, 30) * np.exp(-(z / 3.) ** 2))); o = np.stack([lump, cut, np.tanh(make(band(q, 1.5, 5))), np.tanh(make(band(q, 14, 34)))], -1).astype(np.float16); np.save(f, o); return o
def lengthen(J, legs=1.17, arms=1.09, neck=1.25):
    """thinner people are longer ones: the same movement, longer bones, still as tall as before"""
    P = np.array([-1, 0, 1, 2, 3, 4, 2, 6, 7, 8, 2, 10, 11, 12, 0, 14, 15, 16, 0, 18, 19, 20]); k = np.ones(22, np.float32); k[[15, 16, 19, 20]] = legs; k[[7, 8, 11, 12]] = arms; k[4] = neck; o = J.copy()
    for i in range(1, 22): o[..., i, :] = o[..., P[i], :] + (J[..., i, :] - J[..., P[i], :]) * k[i]
    h = STAND[:, 1]; g = (h[14] - h[16]) * (legs - 1) + (h[4] - h[3]) * (neck - 1); lo = J[..., 1].min(-1); o = o / (1 + g); o[..., 1] += (lo - o[..., 1].min(-1))[..., None]; return o
def spread(v): v = (v | v << 16) & 0x030000FF; v = (v | v << 8) & 0x0300F00F; v = (v | v << 4) & 0x030C30C3; return (v | v << 2) & 0x09249249
def tree(lo, hi):
    """boxes, sorted so that neighbours lie together, under boxes that hold two at a time -> how many places at the bottom, all the boxes"""
    n = len(lo); c = lo + hi; a = c.min(0); k = ((c - a) / (float((c.max(0) - a).max()) + 1e-9) * 1023).astype(np.int64); o = np.argsort(spread(k[:, 0]) | spread(k[:, 1]) << 1 | spread(k[:, 2]) << 2, kind='stable'); L = 1 << max(int(math.ceil(math.log2(max(n, 2)))), 1); i = np.arange(L) * n // L; j = (np.arange(L) + 1) * n // L; has = j > i; N = np.zeros((2 * L, 2, 4), np.float32); N[:, 0, 3] = -1; N[:, 0, :3] = 1e6; N[:, 1, :3] = -1e6; w = o[i[has]]; q = L + np.nonzero(has)[0]; N[q, 0, :3] = lo[w]; N[q, 1, :3] = hi[w]; N[q, 0, 3] = w
    while L > 1: h = L // 2; N[h:L, 0, :3] = np.minimum(N[L:2 * L:2, 0, :3], N[L + 1:2 * L:2, 0, :3]); N[h:L, 1, :3] = np.maximum(N[L:2 * L:2, 1, :3], N[L + 1:2 * L:2, 1, :3]); L = h
    return N
FEW = np.array([(4, 4, .062, .062), (0, 2, .078, .080), (6, 10, .046, .046), (2, 4, .040, .032), (6, 7, .036, .028), (7, 9, .028, .015), (10, 11, .036, .028), (11, 13, .028, .015), (14, 15, .060, .041), (15, 16, .041, .026), (18, 19, .060, .041), (19, 20, .041, .026)], np.float32)
class Folk:
    """a group for the picture. J (N,22,3) in the world, size: how tall; paint: what they are painted with; paint2, lvl: other paint below this height of the body (0 soles, 1 crown); torn: how ragged that border is; head, fat, belly: how thick; face: 0 none, 1 his laughing face, 2 turned over, 3 the face on whatever paint; furrow: how much the brush shows"""
    def __init__(s, g): s.g = g; s.T = g.buf(np.concatenate([LIMBS, FEW])); k = knife(); s.S = g.tex(k.shape[2], k.shape[1], k.shape[0], dim='3d', data=k); s.cap = 0; s.cg = 0
    def grow(s, n, c):
        g = s.g
        if n > s.cap: s.cap = int(n * 1.3) + 64; s.J, s.K, s.W = g.buf(s.cap * 22 * 16), g.buf(s.cap * 22 * 16), g.buf(s.cap * 112)
        if c > s.cg: s.cg = c; s.N = g.buf(s.cg * 32)
    @staticmethod
    def one(q):
        J = np.asarray(q['J'], np.float32).reshape(-1, 22, 3).copy(); n = len(J); f = lambda k, d: np.broadcast_to(np.asarray(q.get(k, d), np.float32), (n,)); h = f('head', 1.); s = f('size', .2)
        if q.get('lift', True): u = J[:, 5] - J[:, 4]; u = u / (np.linalg.norm(u, axis=1, keepdims=True) + 1e-9); J[:, 4] += u * ((h - 1) * .050 * s)[:, None]; J[:, 5] += u * ((h - 1) * .050 * s)[:, None]
        a = weights(q.get('paint', 1), n); b = weights(q.get('paint2', 2), n); look = np.broadcast_to(np.asarray(q.get('look', (0, 0, 1)), np.float32), (n, 3)); W = np.zeros((n, 7, 4), np.float32); W[:, 1] = np.stack([s, f('fat', 1.), h, f('furrow', 1.)], 1); W[:, 2, :3] = a; W[:, 2, 3] = f('lvl', -9.); W[:, 3, :3] = b; W[:, 3, 3] = f('torn', 1.); W[:, 4, :3] = look; W[:, 4, 3] = f('face', 0.); W[:, 5, 0] = f('belly', 1.); W[:, 5, 1] = f('bare', .85); W[:, 5, 2] = f('ghost', 0.); r = s * np.maximum(np.maximum(.085 * W[:, 1, 1] * np.maximum(W[:, 5, 0], 1.), .066 * h), .03); return J, W, r
    def put(s, Q, Q1=None):
        Q = [q for q in (Q if isinstance(Q, (list, tuple)) else [Q]) if len(q['J'])]; Q1 = Q if Q1 is None else [q for q in (Q1 if isinstance(Q1, (list, tuple)) else [Q1]) if len(q['J'])]
        if not Q: return None
        A = [s.one(q) for q in Q]; B = [s.one(q) for q in Q1]; J = np.concatenate([a[0] for a in A]); W = np.concatenate([a[1] for a in A]); r = np.concatenate([a[2] for a in A]); K = np.concatenate([b[0] for b in B]); K = K if K.shape == J.shape else J; K = np.where(np.abs(K - J).max((1, 2), keepdims=True) > 3. * W[:, 1, 0].reshape(-1, 1, 1), J, K)      # somebody who is suddenly elsewhere leaves no trace
        lo = np.minimum(J.min(1), K.min(1)) - r[:, None]; hi = np.maximum(J.max(1), K.max(1)) + r[:, None]
        # the capsule he lies in, and a ball round that
        E = np.concatenate([J, K], 1); a = .5 * (J[:, HEAD] + K[:, HEAD]); b = .25 * (J[:, LAN] + J[:, RAN] + K[:, LAN] + K[:, RAN]); h = .5 * (a - b); m = .5 * (a + b); x = np.clip(((E - m[:, None]) * h[:, None]).sum(2) / ((h * h).sum(1)[:, None] + 1e-9), -1, 1); d = np.linalg.norm(E - m[:, None] - h[:, None] * x[..., None], axis=2).max(1) + r; W[:, 0, :3] = m; W[:, 0, 3] = d; W[:, 6, :3] = h; W[:, 6, 3] = np.linalg.norm(h, axis=1) + d
        N = tree(lo, hi); n = len(J); s.grow(n, len(N)); o = np.zeros((n, 22, 4), np.float32); o[..., :3] = J; s.J.put(o); o[..., :3] = K; s.K.put(o); s.W.put(W); s.N.put(N); return dict(fn_=(len(N) // 2, 0, 0, n)), dict(fJ=s.J, fK=s.K, fT=s.T, fW=s.W, fN=s.N, fS=s.S)
# ---- where people stand
def rings(R0, rows, gap, d, y=0., jit=.08, seed=4, rise=0.):
    """rows of people round a middle: (N,4) x y z angle. face the middle with yaw=-angle-pi/2"""
    r = np.random.default_rng(seed); A = []
    for i in range(rows): R_ = R0 + i * d; n = max(int(2 * math.pi * R_ / gap), 1); a = (np.arange(n) + .5 * (i % 2)) / n * 2 * math.pi; A.append(np.stack([np.cos(a) * R_, np.full(n, y + rise * i), np.sin(a) * R_, a], 1))
    A = np.concatenate(A); A[:, [0, 2]] += r.normal(size=(len(A), 2)) * jit * gap; return A
def field(W, H, gap, jit=.08, seed=4):
    """people as thick as grass on W by H: (N,2) x z"""
    r = np.random.default_rng(seed); nx, nz = int(W / gap) + 1, int(H / (gap * .866)) + 1; z, x = np.meshgrid(np.arange(nz), np.arange(nx), indexing='ij'); P = np.stack([(x + .5 * (z % 2)) * gap - W / 2, z * gap * .866 - H / 2], -1).reshape(-1, 2); return P + r.normal(size=P.shape) * jit * gap
def letters(text, gap, W, H=None, at=(0., 0.), space=1.05, fat=.95, wild=.5, seed=1, jit=.06, down=False):
    """people who stand as characters (seen from above, x right, z towards you): (N,2) places and which character each belongs to. W, H: one character"""
    import hand
    H = H or W; O, K = [], []; n = len(text)
    for k, c in enumerate(text):
        D = hand.sdf(c, fat=fat, wild=wild, seed=seed + k); P = field(W * 1.25, H * 1.25, gap, jit, seed + k); q = (P / [W * 1.25, H * 1.25] + .5) * len(D) - .5; i = np.clip(q.astype(int), 0, len(D) - 1); m = D[i[:, 1], i[:, 0]] * min(W, H) > gap * .12; s = (k - (n - 1) / 2) * space; O.append(P[m] + ([at[0], at[1] + s * H] if down else [at[0] + s * W, at[1]])); K.append(np.full(m.sum(), k))
    return np.concatenate(O), np.concatenate(K)
def match(A, B, seed=0, turns=400):
    """who goes where, so that a crowd changes its picture without everybody running through everybody. A (N,2 or 3), B (M,..) -> for every one of A the number of his place in B (some of B stay empty or are shared when the numbers differ)"""
    r = np.random.default_rng(seed); n, m = len(A), len(B); a, b = A[:, [0, -1]], B[:, [0, -1]]; k = np.arange(n) % m if n <= m else np.concatenate([np.arange(m), r.integers(0, m, n - m)])
    if n < m: k = r.permutation(m)[:n]
    oa = np.lexsort((a[:, 0], np.round(a[:, 1] / (np.ptp(a[:, 1]) + 1e-9) * 12))); ob = k[np.lexsort((b[k, 0], np.round(b[k, 1] / (np.ptp(b[:, 1]) + 1e-9) * 12)))]; o = np.empty(n, int); o[oa] = ob
    for _ in range(turns): p = r.permutation(n); i, j = p[:n // 2], p[n // 2:n // 2 * 2]; d = lambda u, v: ((a[u] - b[o[v]]) ** 2).sum(1); s = d(i, i) + d(j, j) > d(i, j) + d(j, i); oi = o[i[s]].copy(); o[i[s]] = o[j[s]]; o[j[s]] = oi
    return o
