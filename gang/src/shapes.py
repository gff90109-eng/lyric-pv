# -*- coding: utf-8 -*-
"""things that were scanned, taken apart into brush strokes. needs numpy and scipy, writes data/s_<name>.npz for ink.py.
python shapes.py look name...   a quick look at the points from four sides
python shapes.py make name...   the strokes"""
import sys, os, json, struct, zipfile, glob, re, numpy as np
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'cache', 'shapes', 'raw'); F = np.float32
nz = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def obj(t):
    V = np.array([l.split()[1:4] for l in t.split('\n') if l.startswith('v ')], float); f = []
    for l in t.split('\n'):
        if l.startswith('f '): q = [int(x.split('/')[0]) for x in l.split()[1:]]; f += [(q[0], q[i], q[i + 1]) for i in range(1, len(q) - 1)]
    f = np.array(f); return V, np.where(f < 0, f + len(V), f - 1)
def stl(b):
    n = struct.unpack('<I', b[80:84])[0]
    if 84 + 50 * n == len(b): a = np.frombuffer(b, np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]), n, 84); V = a['v'].reshape(-1, 3).astype(float)
    else: V = np.array(re.findall(rb'vertex\s+(\S+)\s+(\S+)\s+(\S+)', b), float)
    return V, np.arange(len(V)).reshape(-1, 3)
def glb(b, d=''):
    if b[:4] == b'glTF': n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = [b[28 + n:]]
    else: j = json.loads(b); B = [open(os.path.join(d, x['uri']), 'rb').read() for x in j['buffers']]
    ct = {5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}; nc = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
    def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); k = nc[a['type']]; dt = np.dtype('<' + ct[a['componentType']]); st = v.get('byteStride', 0) or dt.itemsize * k; r = np.frombuffer(B[v['buffer']], np.uint8, st * (a['count'] - 1) + dt.itemsize * k, o); r = np.lib.stride_tricks.as_strided(r, (a['count'], dt.itemsize * k), (st, 1)); return np.ascontiguousarray(r).view(dt).reshape(a['count'], k)
    V, I, k = [], [], 0
    def go(i, M):
        nonlocal k
        q = j['nodes'][i]; T = np.eye(4)
        if 'matrix' in q: T = np.array(q['matrix'], float).reshape(4, 4).T
        else:
            x, y, z, w = q.get('rotation', (0, 0, 0, 1)); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]); T[:3, :3] = R * np.array(q.get('scale', (1, 1, 1))); T[:3, 3] = q.get('translation', (0, 0, 0))
        M = M @ T
        if 'mesh' in q:
            for p in j['meshes'][q['mesh']]['primitives']: v = acc(p['attributes']['POSITION']).astype(float); f = acc(p['indices']).reshape(-1, 3).astype(int); V.append(v @ M[:3, :3].T + M[:3, 3]); I.append(f + k); k += len(v)
        for c in q.get('children', ()): go(c, M)
    for i in j['scenes'][j.get('scene', 0)]['nodes']: go(i, np.eye(4))
    return np.vstack(V), np.vstack(I)
def load(n):
    for f in sorted(glob.glob(os.path.join(RAW, n, '*'))):
        e = f.lower().split('.')[-1]
        if e == 'ok': continue
        if e == 'zip':
            z = zipfile.ZipFile(f); q = max((i for i in z.infolist() if i.filename.lower().split('.')[-1] in ('obj', 'stl', 'ply') and '__MACOSX' not in i.filename), key=lambda i: i.file_size); b = z.read(q); return obj(b.decode('utf-8', 'ignore')) if q.filename.lower().endswith('obj') else stl(b)
        b = open(f, 'rb').read()
        if e == 'obj': return obj(b.decode('utf-8', 'ignore'))
        if e == 'stl': return stl(b)
        if e in ('glb', 'gltf'): return glb(b, os.path.dirname(f))
    raise SystemExit('nothing for ' + n)
def turnm(x=0., y=0., z=0.):
    a, b, c = np.radians([x, y, z]); X = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]); Y = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]]); Z = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]]); return Y @ X @ Z
def cloud(n, m=300000, seed=1):
    """points and which way the surface faces there; upright, facing +z, longest side 1"""
    c = CONF.get(n, {}); V, I = load(n); V = V @ turnm(**c.get('rot', {})).T; T = V[I]; cr = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); a = np.linalg.norm(cr, axis=1); r = np.random.default_rng(seed); q = r.choice(len(I), m, p=a / a.sum()); u, v = r.random((2, m)); s = u + v > 1; u, v = np.where(s, 1 - u, u), np.where(s, 1 - v, v); P = T[q, 0] + u[:, None] * (T[q, 1] - T[q, 0]) + v[:, None] * (T[q, 2] - T[q, 0]); N = nz(cr[q]); lo, hi = P.min(0), P.max(0)
    for ax, x, side in c.get('cut', ()): g = (P[:, ax] - lo[ax]) / (hi[ax] - lo[ax]); k = g > x if side > 0 else g < x; P, N = P[k], N[k]
    lo, hi = P.min(0), P.max(0); P = (P - (lo + hi) / 2) / (hi - lo).max() * c.get('s', 1.)
    if c.get('flip'): N = -N
    return P.astype(F), N.astype(F)
def view(P, N, yaw=0., pitch=0., w=200, zoom=.92):
    R = turnm(pitch, 0, 0) @ turnm(0, yaw, 0); p, n = P @ R.T, N @ R.T; x = ((p[:, 0] * zoom + .5) * w).astype(int); y = ((.5 - p[:, 1] * zoom) * w).astype(int); k = (x >= 0) & (x < w) & (y >= 0) & (y < w); o = np.argsort(p[k, 2]); im = np.zeros((w, w), np.uint8); L = nz(np.array([-.5, .6, .7])); s = (40 + 215 * np.clip(n[k] @ L, 0, 1) ** .8).astype(np.uint8); im[y[k][o], x[k][o]] = s[o]; return im
CONF = json.load(open(os.path.join(HERE, 'shapes.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'shapes.json')) else {}
def smooth(P, N, r, k=24):
    t = cKDTree(P); d, i = t.query(P, k); w = np.exp(-(d / r) ** 2)[..., None]; return nz((N[i] * w).sum(1)).astype(F), (P[i] * w).sum(1) / w.sum(1)
def flow(p, n, r, it=8, k=16):
    """which way the form runs, at every place: along where it bends least, evened out over the neighbours"""
    t = cKDTree(p); d, i = t.query(p, k + 1); i = i[:, 1:]; dp = p[i] - p[:, None]; dn = n[i] - n[:, None]; e1 = nz(np.cross(n, np.where(np.abs(n[:, 1:2]) < .9, [[0, 1., 0]], [[1., 0, 0]]))); e2 = np.cross(n, e1); u, v = np.einsum('nki,ni->nk', dp, e1), np.einsum('nki,ni->nk', dp, e2); a, b = np.einsum('nki,ni->nk', dn, e1), np.einsum('nki,ni->nk', dn, e2)
    A = np.stack([np.concatenate([u, 0 * u], 1), np.concatenate([v, u], 1), np.concatenate([0 * v, v], 1)], -1); y = np.concatenate([a, b], 1); M = np.einsum('nki,nkj->nij', A, A) + 1e-9 * np.eye(3); x = np.linalg.solve(M, np.einsum('nki,nk->ni', A, y)[..., None])[..., 0]; S = np.stack([np.stack([x[:, 0], x[:, 1]], -1), np.stack([x[:, 1], x[:, 2]], -1)], -2); w, Q = np.linalg.eigh(S); j = np.abs(w).argmin(1); q = Q[np.arange(len(p)), :, j]; dr = e1 * q[:, :1] + e2 * q[:, 1:]; cf = np.abs(np.abs(w[:, 0]) - np.abs(w[:, 1])); cf = np.minimum(cf / (np.percentile(cf, 80) + 1e-9), 1.) + .02; T = dr[:, :, None] * dr[:, None] * cf[:, None, None]
    for _ in range(it): T = .4 * T + .6 * T[i].mean(1)
    Pn = np.eye(3) - n[:, :, None] * n[:, None]; T = Pn @ T @ Pn; w, Q = np.linalg.eigh(T); return Q[:, :, 2].astype(F)
def thin(P, r, rng):
    """places about r apart"""
    k = np.floor((P - P.min(0)) / r + rng.random(3)).astype(np.int64); h = k[:, 0] * 73856093 ^ k[:, 1] * 19349663 ^ k[:, 2] * 83492791; o = rng.permutation(len(P)); _, i = np.unique(h[o], return_index=True); i = o[i]; t = cKDTree(P[i]); q = t.query_pairs(r * .62, output_type='ndarray'); dead = np.zeros(len(i), bool)
    for a, b in q:
        if not dead[a] and not dead[b]: dead[b] = True
    return i[~dead]
def sight(p, n, P, g=72, m=40, reach=.45, seed=2):
    """how much of the open it sees"""
    lo, hi = P.min(0) - .02, P.max(0) + .02; c = (hi - lo).max() / g; V = np.zeros((g + 2,) * 3, bool); q = ((P - lo) / c).astype(int); V[q[:, 0], q[:, 1], q[:, 2]] = 1; r = np.random.default_rng(seed); D = nz(r.normal(size=(m, 3))); o = np.zeros(len(p)); s = np.zeros(len(p))
    for d in D:
        co = n @ d; d_ = np.where(co[:, None] < 0, -d, d); co = np.abs(co); hit = np.zeros(len(p), bool)
        for x in np.linspace(2.3 * c, reach, 22): a = ((p + n * c * 1.2 + d_ * x - lo) / c).astype(int); k = ((a >= 0) & (a < g + 2)).all(1); a = a.clip(0, g + 1); hit |= k & V[a[:, 0], a[:, 1], a[:, 2]]
        o += co * ~hit; s += co
    return o / s
def strokes(n, levels=((.050, .036, .26), (.026, .019, .15), (.013, .0095, .075)), keep=(0., .10, .20), seed=1, most=14000):
    """levels: how far apart, half width, length. keep: how much finer form must lie there to deserve finer strokes"""
    c = CONF.get(n, {}); levels = c.get('levels', levels); keep = c.get('keep', keep); rng = np.random.default_rng(seed); P, N = cloud(n, c.get('m', 300000)); O = []; Nf, _ = smooth(P, N, .006, 16); big = None
    for l, (r, w, ln) in enumerate(levels):
        s = rng.permutation(len(P))[:min(len(P), int(60000 if l < 2 else 120000))]; p0 = P[s]; t0 = cKDTree(p0); kk = max(12, int(len(s) * 3.14 * (w * 1.1) ** 2 / 3.)); kk = min(kk, 60); d, i = t0.query(p0, kk); n0 = nz(Nf[s][i].mean(1)); p1 = .35 * p0 + .65 * p0[i].mean(1); D = flow(p1, n0, w, it=[10, 7, 4][min(l, 2)]); at = thin(p1, r, rng)
        if l and keep[l] > 0:      # only where the coarse strokes cannot say it
            _, j = big[0].query(p1[at]); dv = 1 - np.einsum('ni,ni->n', big[1][j], n0[at]); at = at[(dv > keep[l] * (.5 + rng.random(len(at)))) | (rng.random(len(at)) < c.get('more', .06))]
        big = (cKDTree(p1), n0); m = len(at); L = ln * rng.uniform(.62, 1.15, m); X = np.zeros((m, 5, 3)); M = np.zeros((m, 5, 3)); X[:, 2], M[:, 2] = p1[at], n0[at]; dd = D[at] * rng.choice([-1, 1], m)[:, None]; a = rng.normal(size=m) * c.get('stray', .22); dd = dd * np.cos(a)[:, None] + np.cross(n0[at], dd) * np.sin(a)[:, None]
        for sg, order in ((1, (3, 4)), (-1, (1, 0))):
            x, nn, di = p1[at].copy(), n0[at].copy(), dd * sg; go = np.ones(m)
            for q in order: y = x + di * (L / 4 * go)[:, None]; _, j = t0.query(y); z = p1[j]; g = n0[j]; z = y - g * np.einsum('ni,ni->n', y - z, g)[:, None]; ok = (np.einsum('ni,ni->n', g, nn) > .45) & (np.linalg.norm(p1[j] - y, axis=1) < max(w * .9, .012)); go = np.where(ok, go, go * .30); z = np.where(ok[:, None], z, x + di * (L / 4 * go)[:, None]); g = np.where(ok[:, None], g, nn); e = D[j]; e = e * np.sign(np.einsum('ni,ni->n', e, di))[:, None]; di = np.where(ok[:, None], nz(.55 * di + .45 * e - g * np.einsum('ni,ni->n', di, g)[:, None]), di); x, nn = z, g; X[:, q], M[:, q] = x, nn
        T = nz(X[:, 3] - X[:, 1]); S = np.cross(M[:, 2], T); ww = w * rng.uniform(.8, 1.2, m)
        for _ in range(3): _, j = t0.query(X[:, 2] + S * ww[:, None] * .8); _, h = t0.query(X[:, 2] - S * ww[:, None] * .8); f = np.minimum(np.einsum('ni,ni->n', n0[j], M[:, 2]), np.einsum('ni,ni->n', n0[h], M[:, 2])); ww = np.where(f < .62, ww * .74, ww)
        lift = [0., .16, .30][min(l, 2)] * levels[0][1] * .55 + rng.random(m) * w * .10; X = X + M * lift[:, None, None]; cav = np.einsum('ni,ni->n', p0[t0.query(X[:, 2], 40)[1]].mean(1) - X[:, 2], M[:, 2]) / w; O.append((X, M, ww, np.full(m, l), sight(X[:, 2], M[:, 2], P), cav))
    o = [np.concatenate(q) for q in zip(*O)]; print(n, [len(q[0]) for q in O]); np.savez(os.path.join(HERE, 'data', f's_{n}.npz'), P=o[0].astype(F), N=nz(o[1]).astype(F), w=o[2].astype(F), lvl=o[3].astype(np.int8), ao=o[4].astype(F), cav=o[5].astype(F))
if __name__ == '__main__':
    import cv2
    if sys.argv[1] == 'look':
        R = []
        for n in sys.argv[3:]: P, N = cloud(n, 160000); a = [view(P, N, y, p) for y, p in ((0, 0), (45, 0), (90, 0), (0, 60))]; a = np.hstack(a); cv2.putText(a, n, (6, 16), 0, .5, 255, 1); R.append(a)
        c = 3 if len(R) > 12 else 2 if len(R) > 6 else 1; R += [R[0] * 0] * (-len(R) % c); cv2.imwrite(sys.argv[2], np.hstack([np.vstack(R[i::c]) for i in range(c)]))
    else:
        for n in sys.argv[2:]: strokes(n)
