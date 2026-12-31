# -*- coding: utf-8 -*-
"""the cover, not a part of the film: somebody roars. his face is wound up out of the same strokes as the vat, ring after ring round his mouth, and his mouth is the vat; four have taken their places on his lip. (roar.py makes the face)"""
from gang import *
import props
S = begin(); Z_ = np.load(os.path.join(DATA, 'roar_c.npz')); Z_ = {k: Z_[k] for k in Z_.files}; LIP = Z_['C']; MC = LIP.mean(0); ONE = lambda *a: np.array(a, float)
SKIN = rgb('#0a0412', '#2c0a3e', '#7a4a7e', '#d6ccd2', '#f7f1e4', '#ffffff'); LIPS = rgb('#1a0004', '#5a0410', '#b00814', '#e3180f', '#ff4a2a'); IVORY = rgb('#2a1014', '#8a7a80', '#e8e0d4', '#fffbf0', '#ffffff'); FLESH = rgb('#040001', '#1c0106', '#4a030c', '#9a0a14', '#d81a1c')
HOT = rgb('#c00a14', '#0a060a', '#ff5a00', '#4a1478', '#e3120b', '#0b6a48', '#c00a5a', '#0a060a', '#ffa600', '#7a0614', '#e0107e', '#5b1a8c', '#e3120b', '#0c9c55', '#ff6a00', '#0a060a', '#ffd800', '#c00a5a', '#3a0a5a', '#e3120b'); DEEP = rgb('#0a060a', '#3a0408', '#7a0614', '#2a0a3e', '#0a060a', '#5a0440', '#06301f', '#c00a14'); RARE = rgb('#ffd800', '#f4efe2', '#0c9c55', '#e0107e', '#ff6a00', '#7a1fb0')
CREEP = rgb('#c00a14', '#e3120b', '#ff5a00', '#c00a5a', '#4a1478', '#ffb000', '#0b6a48', '#e3120b', '#7a0614', '#e0107e', '#ff5a00', '#5b1a8c', '#0c9c55', '#c00a14', '#ffd800', '#4a1478', '#e3120b', '#ff5a00')
L0 = (-.55, .62, .55)
def down(C, f): f = np.asarray(f, float); return np.stack([C[..., 0] * f ** .85, C[..., 1] * f ** 1.9, C[..., 2] * f ** 1.1], -1)
def face_(o, seed=1):
    z = Z_; r = rng(seed); n = len(z['fP']); d = z['fd']; c = z['fN'][:, 4]; v = shade(c, z['fao'], np.clip(z['fcv'] * 2.2, -1, 1), L0, o.get('fk', 1.05), .80, .55) + r.normal(size=n) * .06; a = ramp(SKIN, v); b = ramp(SKIN, v + r.normal(size=n) * .16); w = (.45 + .70 * np.clip(v, 0, 1))[:, None]
    X = z['fP'][:, 4]; dx, dy = X[:, 0] - MC[0], X[:, 1] - MC[1]; u = np.clip(o.get('dye', .0) + .50 * dx / 9. - .34 * dy / 9. + .55 * (d - 3.) / 8. + .16 * np.sin(1.1 * dx + .7 * dy) + .10 * r.normal(size=n), 0, 1); cl = ~((np.abs(X[:, 0]) < 2.6) & (X[:, 1] > MC[1] + 2.) & (X[:, 1] < 6.)) | (not o.get('und')); q = (r.random(n) < o.get('stray', .02) + .95 * u ** 1.5) & cl; D = CREEP[(d / .98 + r.random(n) * .9).astype(int) % len(CREEP)]; a[q] = (D * w)[q]; q2 = (r.random(n) < 3 * o.get('stray', .02) + .35 * u) & cl; b[q2] = any_of(CREEP, n, r)[q2]
    lp = o.get('lw', .74) + o.get('lw', .74) * .68 * (dy < -1.); k = d < lp; vl = v + .10; LC = o.get('lips', LIPS); a[k] = ramp(LC, vl)[k]; b[k] = ramp(LC, vl + .22 * r.normal(size=n))[k]
    if o.get('tidez'): th_ = np.arctan2(X[:, 1] - MC[1], X[:, 0]); ht = X[:, 2] - o['tidez'] - 1.0 * np.sin(5. * th_) - .7 * np.sin(11. * th_ + 1.) - .8 * r.normal(size=n); k = ht < 0; T_ = o.get('climb', CLIMB); i_ = np.clip((ht + 6.) / 6. * len(T_) + 1.2 * r.normal(size=n), 0, len(T_) - 1).astype(int); a[k] = tint(T_[i_], v + .10)[k]; b[k] = tint(T_[np.clip(i_ + r.integers(-2, 3, n), 0, len(T_) - 1)], v + .10)[k]
    if o.get('dip'): ht = X[:, 1] - o['dip'] + .8 * np.sin(1.3 * X[:, 0]) + .5 * np.sin(3.1 * X[:, 0] + 1.) + .7 * r.normal(size=n) - .22 * X[:, 0]; k = ht < 0; H_ = any_of(CREEP, n, r); a[k] = tint(H_, v)[k]; b[k] = tint(any_of(CREEP, n, r), v)[k]
    return ink(z['fP'], z['fN'], z['fw'] * 1.10, h=np.array([.46, .42, .38])[z['fl'].astype(int)] * r.uniform(.8, 1.25, n), a=a, b=b, seed=seed, kind=list(LOAD), g=.15)
TIDE = rgb('#8a0610', '#c00a14', '#ff2a08', '#e3120b', '#ff6a00', '#ffb000', '#ff5a00', '#ffd800', '#f4efe2', '#ff8a1a', '#e3120b', '#e0107e', '#f4efe2', '#c00a5a', '#ff5a00', '#7a1fb0', '#c00a14', '#0c9c55', '#4a1478', '#7a0614', '#0b6a48', '#c00a5a', '#3a0a5a', '#e3120b')
def tint(H, v):
    """one paint from its deepest shade to its light"""
    H = np.asarray(H, float); v = np.clip(v, 0, 1.149); X = np.array([0., .22, .50, .82, 1.15]); K = np.stack([np.broadcast_to(rgb('#07030b'), H.shape), H * .24 + rgb('#2c0a3e') * .20, H * .95, H * .74 + rgb('#fff2d8') * .28, H * .34 + rgb('#fffaf0') * .68], 0); i = np.clip(np.searchsorted(X, v, side='right') - 1, 0, 3); f = ((v - X[i]) / (X[i + 1] - X[i]))[:, None]; j = np.arange(len(v)); return K[i, j] * (1 - f) + K[i + 1, j] * f
def dyed(o, seed=1):
    """he is the vat himself: every ring has its paint, and it goes on behind him"""
    z = Z_; r = rng(seed); n = len(z['fP']); d = z['fd']; c = z['fN'][:, 4]; v = shade(c, z['fao'], np.clip(z['fcv'] * 2.2, -1, 1), L0, o.get('fk', 1.05), .80, .55) + r.normal(size=n) * .05; T_ = o.get('tide', TIDE); u = d / o.get('tw', 14.) * len(T_) + r.normal(size=n) * o.get('tj', .9); i = np.clip(u, 0, len(T_) - 1).astype(int); H = T_[i]; q = r.random(n) < .07; H[q] = any_of(RARE, n, r)[q]; G_ = T_[np.clip(i + r.integers(-2, 3, n), 0, len(T_) - 1)]; a = tint(H, v); b = tint(G_, v + r.normal(size=n) * .12); dy = z['fP'][:, 4][:, 1] - MC[1]; lp = .62 + .40 * (dy < -1.); k = d < lp; C = o.get('lips', LIPS); vl = v + .10; a[k] = ramp(C, vl)[k]; b[k] = ramp(C, vl + .22 * r.normal(size=n))[k]
    return ink(z['fP'], z['fN'], z['fw'] * 1.10, h=np.array([.46, .42, .38])[z['fl'].astype(int)] * r.uniform(.8, 1.25, n), a=a, b=b, seed=seed, kind=list(LOAD), g=.15)
def of(k, C, seed, light=L0, kk=1.15, g=.12, h=.32, ao=.7, dim=None): z = Z_; r = rng(seed); n = len(z[k + 'P']); v = shade(z[k + 'N'][:, 4], z[k + 'ao'], np.clip(z[k + 'cv'] * 2, -1, 1), light, kk, ao, .3) + r.normal(size=n) * .07; v = v * dim(z[k + 'P'][:, 4]) if dim else v; return ink(z[k + 'P'], z[k + 'N'], z[k + 'w'] * 1.15, h=h, a=ramp(C, v), b=ramp(C, v + .16 * r.normal(size=n)), seed=seed, g=g)
CLIMB = rgb('#ffb000', '#ff5a00', '#e3120b', '#ffd800', '#c00a14', '#ff6a00', '#e3120b', '#5b1a8c', '#c00a14', '#ff3a08', '#7a0614', '#4a1478', '#e3120b', '#ff8a00', '#c00a5a')
def under(o, seed=12):
    z = Z_; r = rng(seed); n = len(z['uP']); v = shade(z['uN'][:, 4], z['uao'], np.clip(z['ucv'] * 2., -1, 1), L0, o.get('fk', 1.05), .80, .5) * .62 + r.normal(size=n) * .05; a, b = ramp(SKIN, v), ramp(SKIN, v + r.normal(size=n) * .12); X = z['uP'][:, 4]; k = X[:, 2] < o.get('tidez', -9.) + 1.1 * r.normal(size=n); a[k] = tint(any_of(o.get('climb', CLIMB), n, r), v + .15)[k]; return ink(z['uP'], z['uN'], z['uw'], h=.30, a=a, b=b, seed=seed, g=.13)
def mend(o):
    """where the rings of the lower lip begin and end there was a hole; a few more pulls go across it"""
    r = rng(77); g = np.linspace(0, 1, 9); O = []
    for i, z0 in enumerate((6.55, 6.85, 7.15, 7.45, 7.75, 8.0)):
        a, b = -1.75 + .8 * r.random() + .25 * (i % 2), 1.0 + .9 * r.random() - .25 * (i % 2); x = a + (b - a) * g; y = np.interp(z0, [6.5, 7.2, 7.5, 7.8, 8.1], [-11.27, -11.34, -11.24, -11.13, -10.86]) + .135 * x ** 2; N = nz(ONE(0, -.92, .15 + .65 * np.clip((z0 - 6.9) / 1.1, 0, 1)) + np.stack([.27 * x, 0 * x, 0 * x], 1)); v = .52 + .20 * (z0 - 6.5) / 1.5 + .05 * r.normal(); O.append(ink((np.stack([x, y, z0 + .05 * np.sin(x * 2 + i)], 1) + N * (.10 + .02 * i))[None], N[None], (.25 * np.sin(np.linspace(.45, 2.7, 9)) ** .4)[None], h=.40, a=ramp(o.get('lips', LIPS), np.array([v]))[0], b=ramp(o.get('lips', LIPS), np.array([v + .16 * r.normal()]))[0], seed=300 + i, kind=[1, 4, 7, 2, 8], g=.15))
    return O
def eyes_():
    """shut so hard that there is only a line left"""
    O = []
    for s_, sg in (('L', 1), ('R', -1)):
        e, n = Z_['e' + s_], Z_['n' + s_]; j = np.linspace(0, len(e) - 1, 9); g = lambda q: np.stack([np.interp(j, np.arange(len(q)), q[:, i]) for i in range(3)], 1); e, n = g(e), nz(g(n)); w = np.sin(np.linspace(.35, 2.9, 9)) ** .6
        for i, (dy, k, C) in enumerate(((0., .19, '#08040a'), (-.16, .13, '#12060e'), (.22, .12, '#2c0a3e'))): O.append(ink((e + n * (.10 + .03 * i) + ONE(0, dy, 0))[None], n[None], (k * w)[None], h=.5, a=rgb(C), b=rgb('#3a0a2a'), seed=40 + i, g=.12))
        b, m = g(Z_['b' + s_]), nz(g(Z_['m' + s_])); r = rng([9, sg + 2])
        for i in range(5): f = np.linspace(0, 1, 9); O.append(ink((b + m * (.16 + .05 * i) + np.stack([0 * f, (.30 * (i - 2) / 2) * (1 - .6 * f) + .05 * np.sin(f * 5 + i), 0 * f], 1))[None], m[None], (.20 * np.sin(np.linspace(.5, 2.9, 9)) ** .5)[None] * r.uniform(.8, 1.2), h=.55, a=rgb(['#08040a', '#12060e', '#0a060a', '#2c0a3e', '#08040a'][i]), b=rgb('#4a1478' if i == 3 else '#241018'), seed=60 + i, g=.12))
    return O
def on_face(x, y, up=0., _=[None]):
    """a place on his face straight in front of (x, y), and which way it looks"""
    if _[0] is None: X = Z_['fP'][:, 1:8:2].reshape(-1, 3).astype(float); M = Z_['fN'][:, 1:8:2].reshape(-1, 3).astype(float); g = X[:, 2] > 3.; _[0] = X[g], M[g]
    X, M = _[0]; x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); P = np.zeros(x.shape + (3,)); N = np.zeros(x.shape + (3,))
    for i in np.ndindex(x.shape): d2 = (X[:, 0] - x[i]) ** 2 + (X[:, 1] - y[i]) ** 2; w = np.exp(-d2 / .16) + 1e-12; j = np.argsort(d2)[:24]; w = w[j]; P[i] = (x[i], y[i], (X[j, 2] * w).sum() / w.sum()); n = (M[j] * w[:, None]).sum(0); N[i] = n / (np.linalg.norm(n) + 1e-9)
    return P + N * up, N
def eye_(s_): e = Z_['e' + s_]; return (e[:, 0].min() + e[:, 0].max()) / 2, float(e[:, 1].mean()), (e[:, 0].max() - e[:, 0].min()) / 2
def clear_(K, o):
    """the big rings do not run over his eyes"""
    k = np.ones(len(K['P']), bool)
    for s_ in 'LR': cx, cy, hw = eye_(s_); q = ((K['P'][..., 0] - cx) / (hw * 1.25)) ** 2 + ((K['P'][..., 1] - cy - .05) / 1.02) ** 2; k &= ~((q < 1.).sum(1) >= 3) | (K['P'][:, 0, 2] < 3.)
    return pick(K, k)
def lids(o):
    """pressed shut: the ball of the eye under the lid, one black line, and what the pressing does to the skin beside it"""
    O = []; g = np.linspace(-1, 1, 17)
    for s_, sg in (('L', 1), ('R', -1)):
        cx, cy, hw = eye_(s_); hw = hw * o.get('ew', 1.22); dk = (0., .0)[sg < 0]
        def put(x, dy, w, C, D, h, up, seed, ball=.0): P, N = on_face(cx + x, cy + dy, 0.); u = up + ball * np.clip(1 - (x / hw) ** 2 - (dy / 1.1) ** 2, 0, 1); P = P + ONE(0, -.25, 1) * u[:, None] if np.ndim(u) else P + ONE(0, -.25, 1) * u; N = nz(np.stack([.35 * x / hw, .55 * dy + .05, np.ones(17)], 1)); O.append(ink(P[None], N[None], (w * np.sin(np.linspace(.28, 2.86, 17)) ** .55)[None], h=h, a=rgb(C), b=rgb(D), seed=seed, kind=[1, 4, 7, 2], g=.12))
        c = 1 - g ** 2
        for i, (b, w, C, D) in enumerate(((1.24, .20, '#2c0a3e', '#4a1f55'), (1.02, .30, '#a98aac', '#d6ccd2'), (.76, .34, '#f7f1e4', '#e8ddd8'), (.48, .34, '#fffaf0', '#e0d4d8'), (.24, .28, '#c9b6c8', '#8f6f98'))): put(g * hw * (1.02 - .02 * i), b * c ** .8 + (-.10) * (1 - c) - .10 * g * sg, w, C, D, .34, .20 + .02 * i, 200 + i, .62)
        for i, (b, w, C, D) in enumerate(((.0, .21, '#050206', '#14060e'), (.04, .12, '#0a0408', '#2a0a1c'), (-.36, .17, '#7a4a7e', '#a98aac'), (-.66, .18, '#e8ddd8', '#c9b6c8'), (-.96, .11, '#2c0a3e', '#5a2a66'))): put(g * hw * (1.16 - .04 * i), b * c ** .8 - .10 * (1 - c) - .14 * g * sg, w, C, D, .5, (.42, .56, .28, .24, .20)[i], 210 + i, (.60, .60, .35, .2, .0)[i])
        q = np.linspace(0, 1, 9)
        for i, an in enumerate((.62, .30, .02, -.28, -.58)): L_ = (1.4, 1.8, 1.9, 1.6, 1.2)[i]; x = cx + sg * (hw * 1.12 + q * L_ * math.cos(an)); y = cy - .15 + q * L_ * math.sin(an) + .10 * np.sin(q * 3 + i) - .10 * (i - 2); P, N = on_face(x, y, .42); O.append(ink(P[None], N[None], (.095 * np.sin(np.linspace(.5, 2.95, 9)) ** .6)[None], h=.6, a=rgb('#12060e'), b=rgb('#4a1f55'), seed=230 + i, kind=[1, 4, 7], g=.12))
        for i, (x, an) in enumerate(((.42, 1.42), (.78, 1.22), (1.10, 1.05))): xx = sg * (x + q * .6 * math.cos(an)); y = 3.7 + (2.1 - .4 * i) * q * math.sin(an) + .1 * i; P, N = on_face(xx, y, .36); O.append(ink(P[None], N[None], (.10 * np.sin(np.linspace(.4, 2.9, 9)) ** .6)[None], h=.6, a=rgb('#1a0a1e'), b=rgb('#5b2a66'), seed=240 + i, kind=[1, 4, 7], g=.12))
    return O
def wall(o, r, zb=.8): q = np.clip((r - 11.) / 22., 0, 9); return zb + o.get('bowl', 9.) * q ** 1.7
def rings_(o, r0=8.2, r1=46., seed=3, zb=.8, m=17, near=None):
    """the vat he lies at the bottom of: its walls come up round us"""
    r = rng([seed, 1]); O = []; x = r0; k = 0; bo = o.get('bowl', 9.)
    while x < r1:
        w = r.choice([.55, .9, 1.25, 1.7], p=[.25, .30, .28, .17]) * (1 + .030 * (x - r0)); n = max(int(6.2832 * x / (9. + .55 * x)), 5); a = (np.arange(n) + r.random())[:, None] / n * 6.2832 + np.linspace(-.12, 1.16, m)[None] / n * 6.2832 * r.uniform(.8, 1.2, (n, 1)); rr = (x + .22 * w * np.sin(a * 2 + k * 1.7) + .14 * w * r.normal(size=(n, 1))) * np.exp(o.get('spin', 0.) * (a - a[:, m // 2:m // 2 + 1])); q = np.clip((rr - 11.) / 22., 0, 9); z = zb + bo * q ** 1.7 + .30 * w * r.random((n, 1)); P = np.stack([MC[0] + np.sin(a) * rr, MC[1] + np.cos(a) * rr, z], -1); sl = bo * 1.7 / 22. * q ** .7; N = nz(np.stack([-np.sin(a) * sl, -np.cos(a) * sl, np.ones_like(a)], -1) + r.normal(size=(n, 1, 3)) * .06)
        HT = o.get('hot', HOT); H_ = o.get('deep', DEEP) if x < o.get('halo', 11.2) else HT; c = H_[r.integers(len(H_), size=n)]; c0 = H_[(k * 7) % len(H_)]; A = np.where((r.random(n) < .62)[:, None], c0, c); A = np.where((r.random(n) < o.get('rare', .09))[:, None], any_of(o.get('rarec', RARE), n, r), A); B = np.where((r.random(n) < .5)[:, None], any_of(HT, n, r), down(A, .45) if o.get('und') else A * .45)
        if near is not None: r2 = rng([seed, 9, k]); kn = near(P) & (r2.random(n) < o.get('cutin', .6)); A = np.where(kn[:, None], any_of(DEEP, n, r2), A); B = np.where(kn[:, None], any_of(rgb('#3a0a5a', '#7a0614', '#06301f', '#5a0440', '#ff5a00', '#0a060a'), n, r2), B)
        O.append(ink(P, N, w * o.get('rw', .60) * r.uniform(.75, 1.2, n), h=.46, a=down(A, r.uniform(.7, 1.1, n)) if o.get('und') else A * r.uniform(.7, 1.1, (n, 1)), b=B, seed=seed * 50 + k, kind=list(LOAD) + list(DRY)[:3], g=.13 if near is None else np.where(near(P), o.get('mat_', .17), .13))); x += w * .92; k += 1
    x = 6.5; k = 0
    while x < r1 + 4: w = 2.3 * (1 + .03 * (x - 6.5)); n = max(int(6.2832 * x / (8. + .5 * x)), 5); a = (np.arange(n) + r.random())[:, None] / n * 6.2832 + np.linspace(-.15, 1.2, m)[None] / n * 6.2832; q = np.clip((x - 11.) / 22., 0, 9); P = np.stack([MC[0] + np.sin(a) * x, MC[1] + np.cos(a) * x, 0 * a + zb - .55 + bo * q ** 1.7], -1); sl = bo * 1.7 / 22. * q ** .7; N = nz(np.stack([-np.sin(a) * sl, -np.cos(a) * sl, np.ones_like(a)], -1)); O.append(ink(P, N, w * .75, h=.35, a=any_of(rgb('#0a060a', '#22040c', '#140618', '#300408', '#0c0a10'), n, r), b=any_of(rgb('#3a0a14', '#2a0a34', '#5a0610', '#1c1420'), n, r), seed=seed * 90 + k, g=.12)); x += w * .9; k += 1
    return cat(*O)
SUN2 = [(8., ('#ffd800', '#ffe23a', '#fff0a0', '#ffc800')), (12.5, ('#ffc400', '#ffd800', '#ffa600', '#ffb400')), (16.5, ('#ff8a00', '#ff7a00', '#ff5a00', '#ffa600')), (20.5, ('#ff3a08', '#f02a08', '#e3120b', '#ff5a00')), (24.5, ('#c00a14', '#e3120b', '#a00a1c', '#8a0612')), (29., ('#7a0614', '#4a0430', '#9a0812', '#3a0a5a')), (35., ('#2a0a3e', '#3a0a5a', '#12060e', '#4a0430'))]
SUN = [(8., ('#ffe23a', '#ffd800', '#fff6c8', '#ffc800')), (12.5, ('#ffc800', '#ffd800', '#ffa600', '#ffe23a')), (16.5, ('#ff8a00', '#ffa600', '#ff5a00', '#ffc800')), (20.5, ('#ff3a08', '#ff5a00', '#e3120b', '#ff8a00')), (24.5, ('#c00a14', '#e3120b', '#c00a5a', '#9a0812')), (29., ('#7a0614', '#5a0440', '#c00a14', '#4a1478')), (35., ('#2a0a3e', '#3a0a5a', '#0a060a', '#5a0440'))]
def glory(o, r0=6.6, r1=50., seed=3, zb=.8, m=21):
    """the vat behind him, and it burns: every round of the brush runs a little further in"""
    r = rng([seed, 1]); O = []; x = r0; k = 0; bo = o.get('bowl', 9.); T_ = o.get('sun', SUN2); fatr = o.get('fatr', .74); dim_ = o.get('dimw'); R_ = np.array([q for q, _ in T_]); C_s = [rgb(*c) for _, c in T_]; odd = rgb(*o.get('odd', ('#0a060a', '#fffaf0', '#0b6a48', '#5b1a8c', '#0a060a'))); pt = o.get('spiral', .085); val = o.get('val', .86)
    pick = lambda x, n: np.array([C_s[i][j] for i, j in zip(np.clip(np.searchsorted(R_, x * o.get('sr', 1.) + r.normal(size=n) * 1.2), 1, len(R_)) - 1, r.integers(4, size=n))])
    def sheet(a, rr, up): q = np.clip((rr - 11.) / 22., 0, 9); sl = bo * 1.7 / 22. * q ** .7; return np.stack([MC[0] + np.sin(a) * rr, MC[1] + np.cos(a) * rr, zb + bo * q ** 1.7 + up], -1), nz(np.stack([-np.sin(a) * sl, -np.cos(a) * sl, np.ones_like(a)], -1))
    while x < r1:
        w = r.choice([.45, .8, 1.2, 1.75], p=[.24, .30, .28, .18]) * (1 + .030 * (x - r0)); n = max(int(6.2832 * x / (10. + .62 * x)), 5); f = np.linspace(-.14, 1.22, m)[None]; a = (np.arange(n) + r.random())[:, None] / n * 6.2832 + f / n * 6.2832 * r.uniform(.75, 1.35, (n, 1)); rr = x * np.exp(pt * (a - a[:, m // 2:m // 2 + 1])) + .16 * w * np.sin(a * 2 + k * 1.7) + .18 * w * r.normal(size=(n, 1)); P, N = sheet(a, rr, .34 * w * r.random((n, 1))); N = nz(N + r.normal(size=(n, 1, 3)) * .07)
        vx = val * float(np.interp(x, [9., 13., 17., 24., 32.], o.get('vr', (1.05, .98, .74, .72, .80)))); A = pick(x, n) * r.uniform(vx - .12, vx + .10, (n, 1)); A = np.where((r.random(n) < o.get('oddn', .08))[:, None], any_of(odd, n, r), A); B = np.where((r.random(n) < .66)[:, None], pick(x + 3.6, n) * .8, pick(max(x - 2., 8.), n));
        if dim_ is not None: c_ = P[:, m // 2, :2]; q_ = 1 - dim_[3] * np.exp(-((c_[:, 0] - dim_[0]) ** 2 + (c_[:, 1] - dim_[1]) ** 2) / dim_[2] ** 2); A = A * q_[:, None]; B = B * q_[:, None]
        O.append(ink(P, N, w * fatr * r.uniform(.8, 1.2, (n, 1)) * (.62 + .38 * np.sin(np.pi * np.clip(f * .8 + .12, 0, 1)) ** .5), h=.48, a=A, b=B, seed=seed * 50 + k, kind=list(LOAD) + list(DRY)[:3], g=.14)); x += w * .90; k += 1
    x = 5.5; k = 0
    while x < r1 + 4: w = 2.3 * (1 + .03 * (x - 6.5)); n = max(int(6.2832 * x / (8. + .5 * x)), 5); a = (np.arange(n) + r.random())[:, None] / n * 6.2832 + np.linspace(-.15, 1.2, m)[None] / n * 6.2832; P, N = sheet(a, 0 * a + x, -.55); hot = x < 17.; O.append(ink(P, N, w * .75, h=.35, a=any_of(rgb('#a80a10', '#c00a14', '#8a0612', '#d83a08') if hot else rgb('#30040c', '#1c0620', '#48060c', '#3a0408'), n, r), b=any_of(rgb('#e3120b', '#7a0614', '#ff5a08') if hot else rgb('#3a0a14', '#2a0a34', '#5a0610'), n, r), seed=seed * 90 + k, g=.12)); x += w * .9; k += 1
    return cat(*O)
def mark(o, E, A, UP):
    """the word lies on the liquid and goes round with it"""
    f0 = nz(A - E); s_ = nz(np.cross(f0, ONE(*UP))); u0 = np.cross(s_, f0); s2 = nz(s_ * ONE(1, 1, 0)); th = o.get('mrot', 0.); v2 = u0 - s_ * dot(u0, s_); v2 = nz(ONE(*(v2[:2] / max(1e-6, 1)), 0)); v2 = nz(v2 - s2 * dot(v2, s2)); sq = o.get('my', 1. / max(abs(float(dot(v2, u0))), .35)); X, Y = o.get('mat', (15., 0.)); H = o.get('mh', 15.); sw = o.get('mw', .0); sd = o.get('cs', 5); C = rgb(*o.get('ca', ('#0a060a', '#140a12', '#060406'))); D = rgb(*o.get('cb', ('#3a0a2a', '#0a060a', '#5a0410'))); c0 = MC * ONE(1, 1, 0) + s2 * X + v2 * Y * sq; rc = np.linalg.norm((c0 - MC)[:2]); O = []; Q = hand.swipes('缸', sd, o.get('cw', .45), 1.0)
    ct_, st_ = math.cos(th), math.sin(th)
    if o.get('polar'):
        ac = math.atan2(s2[1], s2[0]) + o.get('pa', .25); rc = o.get('pr', 19.)
        def f(P): P = np.asarray(P, float); R_ = rc + P[..., 0] * H; an = ac + P[..., 1] * H * sq / rc * o.get('pt', 1.) + o.get('mw', 0.) * P[..., 0]; return np.stack([MC[0] + R_ * np.cos(an), MC[1] + R_ * np.sin(an), wall(o, R_) + o.get('mz', .75) + P[..., 2] * H], -1)
    else:
      def f(P): P = np.asarray(P, float); P = np.stack([P[..., 0] * ct_ - P[..., 1] * st_, P[..., 0] * st_ + P[..., 1] * ct_, P[..., 2]], -1); W = c0 + P[..., :1] * H * s2 + P[..., 1:2] * H * sq * v2; d = W[..., :2] - MC[:2]; R_ = np.hypot(d[..., 0], d[..., 1]); an = np.arctan2(d[..., 1], d[..., 0]) + sw * (R_ - rc) / rc; return np.stack([MC[0] + R_ * np.cos(an), MC[1] + R_ * np.sin(an), wall(o, R_) + o.get('mz', .75) + P[..., 2] * H], -1)
    for i, (p, w, _) in enumerate(Q):
        q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); m = 17; r = rng([sd, i, 3]); w = w * o.get('cf', 1.45); e0, e1 = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0]), (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]); x = np.linspace(-.05, 1.05, m); W_ = np.interp(x * q[-1], q, w); L = np.array([[1, 4, 7, 2, 8, 5, 10][i % 7]])
        def line(x): X = x * q[-1]; u = np.stack([np.interp(X, q, p[:, 0]), np.interp(X, q, p[:, 1])], -1); u = u + np.where(X[..., None] < 0, X[..., None] * e0, 0) + np.where(X[..., None] > q[-1], (X[..., None] - q[-1]) * e1, 0); return u * ONE(1, -1)
        u = line(x); P = np.concatenate([u, np.full((m, 1), .010 * (i % 7))], 1); nb = o.get('nb', 9); y0 = (np.arange(nb) + .5) / nb * 2 - 1; r.shuffle(y0); x0 = -.06 + .10 * r.random(nb) ** 2 - .05 * (np.abs(y0) < .5); x1 = 1.02 + .10 * r.normal(size=nb) * .8; X = x0[:, None] + (x1 - x0)[:, None] * np.linspace(0, 1, m)[None]; u2 = line(X); d = np.gradient(u2, axis=1); d /= np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9; wx = np.interp(X * q[-1], q, w); of_ = (y0[:, None] + .10 * np.sin(X * r.uniform(3, 7, (nb, 1)) + r.uniform(0, 6, (nb, 1)))) * wx * .86; B = np.stack([u2[..., 0] - d[..., 1] * of_, u2[..., 1] + d[..., 0] * of_, .010 * (i % 7) + .010 + .016 * r.random((nb, 1)) + 0 * of_], -1); bw = wx / nb * o.get('bwk', 1.75) * r.uniform(.8, 1.25, (nb, 1))
        O += [warp(ink(P[None], (0, 0, 1), (W_ * .96)[None], h=.36, a=C[i % len(C)], b=D[i % len(D)], L=L, seed=sd + i, g=.13), f, 2e-3), warp(ink(B, (0, 0, 1), bw, h=o.get('bh', .75), a=any_of(C, nb, r), b=any_of(D, nb, r), seed=sd * 3 + 61 + i, kind=list(LOAD) + list(DRY)[:4], g=.13), f, 2e-3)]
        if o.get('bed', 1): O.append(warp(ink((P - ONE(0, .010, .020))[None], (0, 0, 1), (W_ * 1.42)[None], h=.25, a=rgb(o.get('bedc', '#0a0208')), b=rgb('#3a0408'), L=L, seed=sd + 91 + i, g=.12), f, 2e-3))
        n = o.get('drag', 14); r = rng([sd, i, 5]); j = r.integers(1, 16, n); p0 = P[j] + np.stack([r.normal(size=n) * .02, r.normal(size=n) * .02, .012 + .02 * r.random(n)], 1); W0 = f(p0); d = W0[:, :2] - MC[:2]; R0 = np.hypot(d[:, 0], d[:, 1]); a0 = np.arctan2(d[:, 1], d[:, 0]); ln = H * r.uniform(.05, o.get('dl', .42), n) * r.random(n) ** o.get('dp', .5); g = np.linspace(-.12, 1., 11)[None]; an = a0[:, None] + o.get('way', -1.) * g * (ln / R0)[:, None]; R_ = R0[:, None] * np.exp(-.06 * g * (ln / R0)[:, None]); lift = W0[:, 2:] - wall(o, R0)[:, None]; pt = np.stack([MC[0] + R_ * np.cos(an), MC[1] + R_ * np.sin(an), wall(o, R_) + lift * (1 - .55 * np.clip(g, 0, 1))], -1); O.append(ink(pt, (0, 0, 1), (H * .011 * r.uniform(.5, 1.9, n))[:, None] * (1 - .55 * np.clip(g, 0, 1)), h=.6, a=any_of(C, n, r), b=any_of(np.concatenate([C, D]), n, r), seed=sd * 7 + i, kind=list(LOAD) + list(DRY)[:2], g=.13))
    n = o.get('over', 0)
    if n: r = rng([sd, 19]); u = r.uniform(-.5, .5, (n, 2)); u[:, 1] = -.5 + .75 * r.random(n) ** 1.5; W0 = f(np.stack([u[:, 0], u[:, 1], 0 * u[:, 0] + .05], 1)); d = W0[:, :2] - MC[:2]; R0 = np.hypot(d[:, 0], d[:, 1]); a0 = np.arctan2(d[:, 1], d[:, 0]); g = np.linspace(-.5, .5, 13)[None]; an = a0[:, None] + g * (r.uniform(3., 9., n) / R0)[:, None]; R_ = R0[:, None] * np.exp(-.085 * (an - a0[:, None])); T_ = rgb('#c00a14', '#7a0614', '#ff5a00', '#e3120b', '#3a0a5a', '#ffa600'); pt = np.stack([MC[0] + R_ * np.cos(an), MC[1] + R_ * np.sin(an), wall(o, R_) + o.get('mz', .75) + .055 * H - 1.0 * (2 * g) ** 4], -1); O.append(ink(pt, (0, 0, 1), (r.uniform(.10, .34, n))[:, None] * (.3 + .7 * np.cos(g * math.pi) ** .5), h=.6, a=any_of(T_, n, r), b=any_of(T_, n, r), seed=sd * 11, kind=list(LOAD), g=.13))
    return O
def blast(o, E, A, UP):
    """he has roared the word in two. the pot is thrown to the left, the work to the right; every level stroke points at his mouth, the further out the bigger. where it was nearest to him it is in pieces"""
    sd = o.get('cs', 5); Q = hand.swipes('缸', sd, o.get('cw', .35), 1.0); ri, ro = o.get('cr', (9.6, 22.)); ph = o.get('cph', .80); C = rgb(*o.get('ca', ('#fffaf0', '#f4efe2', '#ffffff', '#ece4d8'))); D = rgb(*o.get('cb', ('#fffaf0', '#dcd4c8', '#c9bcc4', '#f4efe2'))); RM = rgb(*o.get('crim', ('#0a0306', '#2a0408', '#0a060a'))); ub = o.get('ub', .30); nb = o.get('nb', 7); O = []; e_ = ONE(*E); sh = o.get('shake', 1.)
    for sg, idx, c0, hw, cy, vs in ((-1, range(0, 7), -.25, .25, -.055, o.get('vl', .93)), (1, range(7, 10), .24, .285, -.10, o.get('vr_', 1.30))):
        tl = o.get('tilt', .14) if sg < 0 else o.get('tiltr', o.get('tilt', .14))
        def at(x, y): u = .5 + sg * (x - c0) / (2 * hw); v = (y - cy) * vs; R_ = ri + (ro - ri) * u; an = tl + v * ph; return np.stack([MC[0] + sg * R_ * np.cos(an), MC[1] + R_ * np.sin(an), wall(o, R_) + o.get('cz', 1.6) + o.get('rise', 2.) * np.clip(u, 0, 1.3) ** 1.5], -1), u
        for i in idx:
            p, w, _ = Q[i]; r = rng([sd, i, 77]); q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); t = np.linspace(-.03, 1.03, 81); X = t * q[-1]; e0, e1 = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0]), (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]); x = np.interp(X, q, p[:, 0]) + np.where(X < 0, X * e0[0], 0) + np.where(X > q[-1], (X - q[-1]) * e1[0], 0); y = -(np.interp(X, q, p[:, 1]) + np.where(X < 0, X * e0[1], 0) + np.where(X > q[-1], (X - q[-1]) * e1[1], 0)); W, u = at(x, y); W[:, 2] += o.get('st', .30) * (i if sg < 0 else i - 7); hwd = np.interp(X, q, w) / .05 * (o.get('cf', .92) if sg < 0 else o.get('cfr', o.get('cf', .92) * 1.2)) * (.66 + .68 * np.clip(u, -.1, 1.2)); s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=1))])
            cut = [0.]; c = 0.      # where it breaks
            while c < s_[-1]:
                uc = float(np.interp(c, s_, u)); lim = ub * r.uniform(.75, 1.3)
                if uc < lim: c += r.uniform(.8, 2.1) * (.7 + uc); cut.append(min(c, s_[-1]))
                else:
                    j = np.flatnonzero((s_ > c) & (u < lim)); c = s_[j[0]] if len(j) else s_[-1]; cut.append(c)
            cut = np.unique(np.round(cut, 4)); cut = cut[np.concatenate([[True], np.diff(cut) > .35])]; cut[-1] = s_[-1]
            for a, b in zip(cut[:-1], cut[1:]):
                g = np.linspace(a, b, 17); P = np.stack([np.interp(g, s_, W[:, j]) for j in range(3)], 1); wd = np.interp(g, s_, hwd); um = float(np.interp((a + b) / 2, s_, u)); k = float(np.clip((ub * 1.15 - um) / ub, 0, 1)); md = P[8]; dr = nz(ONE(md[0] - MC[0], md[1] - MC[1], 0)); mv = sh * (dr * k ** 1.2 * r.uniform(.2, 1.5) + r.normal(size=3) * .32 * k + ONE(0, 0, 1) * k * r.uniform(0, 2.4)); th = sh * r.normal() * .34 * k; tz = sh * r.normal(size=2) * .45 * k; Rm = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, 1.]]) @ rot(tz[0], tz[1])[0]; P = (P - md) @ Rm.T + md + mv; n0 = nz(ONE(0, -.28, 1.)) @ Rm.T; d = nz(np.gradient(P, axis=0)); sd_ = nz(np.cross(np.broadcast_to(n0, d.shape), d)); L = b - a
                O.append(ink((P - n0 * .10)[None], n0, (wd * o.get('rk', 1.20))[None], h=.30, a=RM[i % len(RM)], b=RM[(i + 1) % len(RM)], seed=sd * 13 + len(O), kind=[1, 4, 7, 2], g=.13)); O.append(ink(P[None], n0, (wd * .96)[None], h=.30, a=C[i % len(C)], b=D[i % len(D)], seed=sd * 17 + len(O), kind=[1, 4, 7, 2, 8], g=.13))
                yo = (np.arange(nb) + .5) / nb * 2 - 1; r.shuffle(yo); j0 = r.uniform(-.10, .16, nb) * min(1.6, L); j1 = L + r.uniform(-.16, .12, nb) * min(1.6, L); G = j0[:, None] + (j1 - j0)[:, None] * np.linspace(0, 1, 17)[None]; H_ = np.stack([np.interp(G, np.linspace(0, L, 17), P[:, j]) for j in range(3)], -1); ov = np.clip(G - L, 0, None) + np.clip(G, None, 0); H_ = H_ + ov[..., None] * np.where((G > L)[..., None], d[-1], d[0]); sv = np.stack([np.interp(G, np.linspace(0, L, 17), sd_[:, j]) for j in range(3)], -1); wg = np.interp(G, np.linspace(0, L, 17), wd); H_ = H_ + sv * (yo[:, None] * wg * .84)[..., None] + n0 * (.10 + .16 * r.random((nb, 1)))[..., None]; O.append(ink(H_, n0, wg / nb * o.get('ov', 2.3) * r.uniform(.8, 1.25, (nb, 1)), h=o.get('bh', .42), a=any_of(C, nb, r), b=any_of(D, nb, r), seed=sd * 19 + len(O), kind=list(LOAD), g=.13))
    return O
def shards(o, E):
    """what flew off: along the roar, the nearer to us the bigger"""
    n = o.get('sn', 260); r = rng([o.get('cs', 5), 177]); C = rgb(*o.get('ca', ('#fffaf0', '#f4efe2', '#ffffff', '#ece4d8'))); sg = np.where(r.random(n) < .5, -1., 1.); an = o.get('tilt', .14) + r.normal(size=n) * o.get('sa', .55); R_ = o.get('sr0', 8.8) + r.gamma(1.6, o.get('srg', 2.6), n); f = np.clip((R_ - 9.) / 12., 0, 1.4); di = np.stack([sg * np.cos(an), np.sin(an), .18 + 0 * an], 1); z = wall(o, R_) + 1.2 + r.random(n) ** 1.6 * o.get('sz_', 9.); P0 = np.stack([MC[0] + sg * R_ * np.cos(an), MC[1] + R_ * np.sin(an), z], 1); ln = np.exp(r.normal(size=n) * .75) * .42 * (.7 + 1.3 * f); ln = np.clip(ln, .10, 3.6); d = nz(di + r.normal(size=(n, 3)) * .26); bend = r.normal(size=(n, 3)) * .10; x = np.linspace(-.5, .5, 7)[None, :, None]; P = P0[:, None] + d[:, None] * ln[:, None, None] * x + bend[:, None] * (ln[:, None, None] * (1 - 4 * x * x)); N = nz(ONE(0, -.25, 1) + r.normal(size=(n, 3)) * .55); q = r.random(n); A_ = any_of(C, n, r); K_ = any_of(rgb('#e3120b', '#c00a14', '#ff3a08', '#ffd800', '#0a060a'), n, r); A_ = np.where((q < o.get('sred', .22))[:, None], K_, A_); return [ink(P, N, (ln * r.uniform(.16, .42, n))[:, None] * (1 - .35 * (2 * x[..., 0]) ** 2), h=.55, a=A_, b=np.where((r.random(n) < .5)[:, None], A_, any_of(C, n, r)), seed=41, kind=list(LOAD) + list(DAB), g=.13)]
# the word as two doors: the pot on the left, the work on the right, in the picture's own measure (x from left to right, y from the bottom, both 0 .. 1), each stroke with how fat it is at its beginning and at its end
POT = [([(.33, .802), (.66, .795), (1.0, .806)], .95, 1.05, 2), ([(.55, 1.07), (.38, .875), (.03, .665)], 1.12, .60), ([(-.02, .492), (.45, .505), (1.03, .515)], 1.12, .98), ([(.590, .80), (.600, .45), (.585, .085)], 1.05, .95), ([(.150, .385), (.158, .22), (.180, .03)], .92, .82), ([(.155, .070), (.55, .066), (.99, .085)], 1.05, 1.05), ([(.955, .400), (.962, .20), (.955, -.02)], .98, .88)]
WORK = [([(.03, .800), (.48, .800), (.95, .822)], .98, 1.05), ([(.500, .80), (.488, .45), (.500, .11)], 1.05, 1.0), ([(-.04, .092), (.48, .090), (1.03, .100)], 1.05, 1.20)]
class Eye:
    """from a place in the picture (right, up; half its height is 1) to a place in the world"""
    def __init__(s, E, A, UP, fov): s.E = E; s.f = nz(A - E); s.s = nz(np.cross(s.f, ONE(*UP))); s.u = np.cross(s.s, s.f); s.t = math.tan(math.radians(fov) / 2)
    def at(s, X, Y, z): d = s.f + s.t * (np.asarray(X, float)[..., None] * s.s + np.asarray(Y, float)[..., None] * s.u); return s.E + d * ((z - s.E[2]) / d[..., 2])[..., None]
    def see(s, P): d = P - s.E; D = d @ s.f; return (d @ s.s) / D / s.t, (d @ s.u) / D / s.t, D
    def far(s, P): return (P - s.E) @ s.f * s.t      # how long 1 is there
class Gate:
    """he has roared the word open: every level stroke points at his mouth and comes nearer the further out it is"""
    def __init__(s, o, I): s.o = o; s.I = I; s.vp = o.get('vp') or tuple(float(q[0]) for q in I.see(MC[None])[:2]); s.Xi, s.Xo = o.get('gx', (.80, 1.63)); s.kx, s.ks = o.get('gk', (1.45, 1.9)); s.zi, s.zo = o.get('gz', (3.0, 8.)); s.bu = o.get('gb', .09); s.fl = o.get('flare', .30); s.le = o.get('lean', .16); s.box = o.get('gy', ((-.93, .90), (-.86, .74)))
    def put(s, sg, x, y):
        """-> right, up, size there (1 at the outer edge), how far out 0 .. 1"""
        U = 1 - x if sg < 0 else x; p = U / (s.kx - (s.kx - 1) * np.minimum(U, 1.2)); S = np.maximum(1 / s.ks + (1 - 1 / s.ks) * p, .2); b, t = s.box[sg > 0]; Y = s.vp[1] + (b + (t - b) * y - s.vp[1]) * (S + s.fl * (p * p - p)); return sg * (s.Xi + (s.Xo - s.Xi) * p + s.bu * S * (1 - (2 * y - 1) ** 2) + s.le * (y - .5) * S), Y, S, p
    def z(s, p): return s.zi + (s.zo - s.zi) * np.clip(p, -.2, 1.2)
    def mid(s, sg): X, Y, S, p = s.put(sg, np.array([.5]), np.array([.45])); return s.I.at(X, Y, s.z(p))[0]
WHITE_ = ('#fffaf0', '#f4efe2', '#ffffff', '#f7efe4'); STAIN = ('#e3120b', '#e0107e', '#c00a14', '#7a1fb0', '#ff5a00')
def ribbons(P0, d, n, L, w, k1, k2, tw, m=9):
    """torn-off pulls of paint: they start in P0 the way d, facing n, L long; k1 bends them flat, k2 rolls them up, tw twists them (all in radians over the whole length)"""
    d = nz(np.asarray(d, float)); n = nz(n - d * dot(n, d)[:, None]); P = [np.asarray(P0, float)]; N = [n]; q = 8; st = (m - 1) * q; j = 0
    def spin(v, ax, a): c, s_ = np.cos(a)[:, None], np.sin(a)[:, None]; return v * c + np.cross(ax, v) * s_ + ax * dot(ax, v)[:, None] * (1 - c)
    X = P[0].copy()
    for j in range(st):
        X = X + d * (L / st)[:, None]; s_ = np.cross(n, d); d2 = spin(d, n, k1 / st); d2 = spin(d2, s_, k2 / st); n2 = spin(n, s_, k2 / st); n2 = spin(n2, d2, tw / st); d, n = nz(d2), nz(n2 - d2 * dot(n2, d2)[:, None])
        if (j + 1) % q == 0: P.append(X.copy()); N.append(n.copy())
    P, N = np.stack(P, 1), np.stack(N, 1); P -= P.mean(1, keepdims=True) - np.asarray(P0, float)[:, None]; g = np.linspace(-1, 1, m)[None]; return P, N, w[:, None] * (1 - .30 * np.abs(g) ** 3)
def gate(o, I):
    G = Gate(o, I); sd = o.get('cs', 5); C = rgb(*o.get('ca', WHITE_)); D = rgb(*o.get('cb', ('#f4efe2', '#e6dcd6', '#fffaf0', '#e9d6da'))); SN = rgb(*o.get('stain', STAIN)); RM = rgb(*o.get('crim', ('#060205', '#12040a', '#0a0408'))); O = []; w0 = o.get('gw', .13); gl = o.get('glow', .05); ub = o.get('ub', .24); wl = o.get('gwild', 1.); track = []; m = 17; sh = o.get('shake', 1.); ends = []
    for sg, Q in ((-1, POT), (1, WORK)):
        sd = o.get('cs', 5) if sg < 0 else o.get('csr', o.get('cs', 5))
        for i, (pt, wa, wb, *oe) in enumerate(Q):
            r = rng([sd, i, sg + 5]); q9 = sd * 100 + i * 9 + (2000 if sg > 0 else 0); pt = np.array(pt, float) + r.normal(size=(3, 2)) * .012 * wl; q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pt, axis=0), axis=1))]); q /= q[-1]; t = np.linspace(-.2, 1.2, 181); c = np.array([np.polyfit(q, pt[:, k], 2) for k in (0, 1)]); x, y = np.polyval(c[0], t), np.polyval(c[1], t); X, Y, S, p = G.put(sg, x, y); W = I.at(X, Y, G.z(p) + o.get('gst', .34) * i); hw = w0 * S * (wa + (wb - wa) * np.clip(t, 0, 1)) * I.far(W); k = (t >= 0) & (t <= 1); track.append((X[k], Y[k], (hw / I.far(W))[k], p[k])); d = nz(np.gradient(W, axis=0)); n0 = nz(ONE(*o.get('gn', (0., -.12, 1.)))); sv = nz(np.cross(np.broadcast_to(n0, d.shape), d)); s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=1))]); sa, sb = np.interp(0., t, s_), np.interp(1., t, s_); hm = hw[k].mean(); un = hm * o.get('gt', .11)
            inn = [min(p[k][0], p[k][-1]) < ub and abs(p[k][0] - p[k][-1]) > .15 and (p[k][z_] < p[k][-1 - z_]) for z_ in (0, -1)]      # which of its ends the roar has reached
            def pull(off, a, b, wf, up, A, B, kd, seed, h=.30, dr=0., tip=(0, 0), fan=0., lift=0.):
                g = np.linspace(a, b, m); f = np.linspace(0, 1, m); w_ = np.interp(g, s_, hw); tp = f if tip[1] else 1 - f; P = np.stack([np.interp(g, s_, W[:, j]) + (off + dr * (f - .5) + fan * tp ** 2) * w_ * np.interp(g, s_, sv[:, j]) for j in range(3)], 1) + n0 * up - I.f * (lift * hm * tp ** 2)[:, None]; v = 1 - .20 * np.abs(2 * f - 1) ** 4
                if any(tip): v = v * np.clip(1.02 - tp, 0, 1) ** .7
                return ink(P[None], n0, (w_ * wf * v)[None], h=h, a=A, b=B, seed=seed, kind=kd, g=.16, e=gl if A[0] > .5 else 0.)
            def part(a, b, how, q9, mv=None):
                """one unbroken length of it. how its two ends are: 0 the brush ran dry, 1 torn to fibres, 2 broken off"""
                K = []; e_ = [{0: -.30, 1: 1.5, 2: .0}[h_] * hm for h_ in how]; bw = lambda h_: {0: r.uniform(-.8, .6), 1: r.uniform(.6, 2.2), 2: r.uniform(-.22, .30)}[h_] * hm
                K.append(pull(0., a + e_[0] - .10 * hm, b - e_[1] + .10 * hm, o.get('rk', 1.13), -un * .9, RM[i % 3], RM[(i + 1) % 3], [1, 4, 7, 2], q9, h=o.get('rh', .10))); K.append(pull(0., a + e_[0], b - e_[1], .98, 0., C[i % len(C)], D[i % len(D)], [1, 4, 7, 2, 8], q9 + 1, h=o.get('bh', .30)))
                for j in range(o.get('nb', 3)): st_ = r.random() < o.get('stained', .35); K.append(pull((-.42, .40, .05)[j % 3] + r.normal() * .08, a + bw(how[0]), b - bw(how[1]), r.uniform(.42, .62), un * (1. + .7 * j), C[r.integers(len(C))], SN[r.integers(len(SN))] if st_ else D[r.integers(len(D))], list(LOAD), q9 + 2 + j, h=o.get('bh', .30), dr=r.normal() * .25))
                for z_, sgn in ((0, -1), (1, 1)):
                    end = a if z_ == 0 else b
                    if how[z_] == 0:      # the brush runs dry outside
                        for j in range(o.get('dry', 3)): a9 = end - sgn * r.uniform(.6, 2.0) * hm; b9 = np.clip(a9 + sgn * r.uniform(1.6, 3.0) * hm, 0, s_[-1]); K.append(pull(r.uniform(-.72, .72), a9, b9, r.uniform(.10, .22), un * (3.2 + .6 * j), C[r.integers(len(C))], D[r.integers(len(D))], list(DRY), q9 + 900 + j + 5 * z_, h=.35))
                    if how[z_] == 1:      # and inside it is torn to fibres, and they all point at his mouth
                        for j in range(o.get('fib', 15)): a9 = end - sgn * min(r.uniform(1.4, 2.8) * hm, .8 * (b - a)); b9 = np.clip(end + sgn * hm * (-.6 + o.get('fl_', 3.8) * r.random() ** 1.5), 0, s_[-1]); K.append(pull(r.uniform(-.86, .86), a9, b9, r.uniform(.10, .30), un * r.uniform(.6, 3.4), C[r.integers(len(C))], SN[r.integers(len(SN))] if r.random() < .3 else D[r.integers(len(D))], list(LOAD), q9 + 950 + j * 2 + z_, h=.45, tip=(z_ == 0, z_ == 1), fan=r.normal() * .75 * sh, lift=r.uniform(-.2, 1.6) * sh))
                K = cat(*K)
                if mv is not None: th, to = mv; md = np.array([np.interp((a + b) / 2, s_, W[:, j]) for j in range(3)]); c_, s9 = math.cos(th), math.sin(th); Rm = np.array([[c_, -s9, 0], [s9, c_, 0], [0, 0, 1.]]) @ rot(*(r.normal(size=2) * .16 * sh))[0]; K = turn(K, Rm, to, at=md)
                return K
            if o.get('lay', 1.5):
                for j in range(2): g = np.linspace(-.05 - .03 * j, 1.05 + .02 * j, m); Xg, Yg = np.interp(g, t, X), np.interp(g, t, Y); Pg = I.at(Xg, Yg, wall(o, 9. + 9. * np.clip(np.interp(g, t, p), 0, 1.1)) + .95 + .12 * j); O.append(ink(Pg[None], (0, 0, 1), (np.interp(g, t, hw / I.far(W)) * I.far(Pg) * (o.get('lay', 1.5), o.get('lay', 1.5) * .72)[j])[None], h=.16, a=rgb(('#07030a', '#0d0512', '#0a0306')[(i + j) % 3]), b=rgb(('#1c0626', '#2a0410', '#0a060a')[(i + j) % 3]), seed=q9 + 7000 + j, kind=[1, 4, 7, 2, 5], g=.40))
            if not any(inn): O.append(part(sa, sb, (0, 0), q9)); continue
            L = sb - sa; z_ = 0 if inn[0] else 1; sgn = -1 if z_ == 0 else 1; end = sa if z_ == 0 else sb; ends.append((np.array([np.interp(end, s_, W[:, j]) for j in range(3)]), hm)); up_ = 1. if np.interp(end, s_, Y) > G.vp[1] else -1.; out = nz(ONE(sg, 0, 0)); cu = [r.uniform(*o.get('brk', (.24, .34))) * L]      # it is broken once or twice, and the piece nearest to him has turned the furthest
            if cu[0] > 2.4 * hm: cu.append(cu[0] + r.uniform(1.3, 1.9) * hm) if L - cu[0] > 4.2 * hm and r.random() < .75 else None
            gp = [r.uniform(.10, .22) * hm * sh for _ in cu]; lo = 0.
            for n_, (c9, g9) in enumerate(zip(cu, gp)):
                e0, e1 = end - sgn * lo, end - sgn * (c9 - g9); f9 = (1., .38)[min(n_, 1)] * sh; how = [2, 2]; how[z_] = 1 if n_ == 0 else 2; O.append(part(min(e0, e1), max(e0, e1), tuple(how), q9 + 3000 + 40 * n_, (r.choice([-1, 1]) * r.uniform(.07, .17) * f9 * o.get('trn', 1.), (I.u * up_ * r.uniform(.12, .50) + out * r.uniform(-.15, .25) - I.f * r.uniform(.3, 1.1)) * hm * f9))); lo = c9 + g9
            e0 = end - sgn * lo; how = [oe[0] if oe else 0] * 2; how[z_] = 2; O.append(part(min(e0, sb if z_ == 0 else sa), max(e0, sb if z_ == 0 else sa), tuple(how), q9))
    # and what is broken out altogether, hanging in the gap and before his cheeks
    n = o.get('chunk', 7)
    for i, (e, hm) in enumerate(ends):
        if n < 1: break
        sd = o.get('ks', 5) if e[0] < MC[0] else o.get('ksr', o.get('ks', 5)); r = rng([sd, 311, i])
        Xe, Ye, De = (float(q[0]) for q in I.see(e[None])); a = r.uniform(0, 6.283, n); R_ = hm * r.uniform(.4, 2.9, n); P0 = e + (I.s * np.cos(a)[:, None] + I.u * np.sin(a)[:, None]) * R_[:, None] - I.f * (hm * r.uniform(.6, 3.2, n))[:, None]; X9, Y9, _ = I.see(P0); k = (np.abs(X9) > o.get('ck', .64)) & (Y9 > -.98) & ~((X9 > -1.06) & (X9 < -.84) & (Y9 > -.52) & (Y9 < -.12)); dr_ = nz((X9 - G.vp[0])[:, None] * I.s + (Y9 - G.vp[1])[:, None] * I.u + r.normal(size=(n, 3)) * .55 * np.hypot(X9, Y9 - G.vp[1])[:, None]); P, N, w = ribbons(P0, dr_, ONE(0, -.12, 1.) + r.normal(size=(n, 3)) * .40, hm * r.uniform(.9, 2.6, n), hm * r.uniform(.14, .50, n), r.normal(size=n) * .5, r.normal(size=n) * .6, r.normal(size=n) * .5)
        if k.any(): O.append(pick(ink(P, N, w, h=.36, a=any_of(C, n, r), b=np.where((r.random(n) < .4)[:, None], any_of(SN, n, r), any_of(D, n, r)), seed=sd * 7 + i + 5000, kind=list(LOAD), g=.15, e=gl), k))
    return O + burst(o, I, G, track) + (burst(dict(o, bs=o.get('bs', 5) + 50, sn=60, ray=80, curl=14, big=4), I, G, track, .97, 1.55) if o.get('vfov') else [])
def close_(o, I):
    """does a stroke of the ground pass close by the word?"""
    G = Gate(o, I); T = []
    for sg, Q in ((-1, POT), (1, WORK)):
        for pt, *_ in Q: pt = np.array(pt, float); t = np.linspace(0, 2, 13); X, Y, S, p = G.put(sg, np.interp(t, [0, 1, 2], pt[:, 0]), np.interp(t, [0, 1, 2], pt[:, 1])); T.append(np.stack([X, Y, S * o.get('gw', .13)], 1))
    T = np.concatenate(T)
    def f(P): X, Y, _ = I.see(P); d = np.hypot(X[..., None] - T[:, 0], Y[..., None] - T[:, 1]) - T[:, 2]; return (d.min(-1) < .10).mean(1) > .30
    return f
def burst(o, I, G, track, ylo=0., yhi=1.12):
    """what flew off goes the way the roar goes, out of his mouth past both his cheeks: crumbs, long splinters like rays, and some whole curls of paint. none of it lies on the word or on him"""
    r = rng([o.get('bs', o.get('cs', 5)), 177]); C = rgb(*o.get('ca', WHITE_)); V = rgb('#e0107e', '#ffd800', '#e3120b', '#ff5a00', '#7a1fb0', '#ffd800', '#c00a14', '#ffa600'); K2 = rgb('#0a060a', '#fffaf0', '#ffd800', '#2a0408', '#e0107e', '#fffaf0'); T = np.concatenate([np.stack([a, b, c], 1) for a, b, c, _ in track]); O = []
    #            how many, from how many | length, spread, least, most | from where outwards | width to length | which way: spread, off | bent, rolled, twisted | room | thick
    for j_, (n, n0, l0, sp, lo, hi, rad, asp, sa, da, bend, room, h) in enumerate(((o.get('sn', 120), 420, .024, .55, .008, .06, (.84, .24), (.10, .26), .60, .30, (.4, .4, .4), 0., .5), (o.get('ray', 120), 900, .15, .50, .05, o.get('rl', .34), (.86, .30), (.014, .060), .62, .05, (.14, .22, .2), .035, .5), (o.get('curl', 26), 500, .15, .35, .08, .30, (.90, .34), (.07, .14), .75, .35, (1.1, 1.2, .8), .11, .34), (o.get('big', 5), 300, .42, .22, .32, .62, (1.35, .20), (.07, .12), .85, .22, (.9, .9, .7), .40, .28))):
        if n < 1: continue
        sg = np.where(r.random(n0) < .5, -1., 1.); an = o.get('stl', .06) + r.normal(size=n0) * sa; R_ = rad[0] + r.gamma(1.6, rad[1], n0); X, Y = G.vp[0] + sg * R_ * np.cos(an), G.vp[1] + R_ * np.sin(an)
        if ylo: X, Y = r.uniform(-1.9, 1.9, n0), r.uniform(ylo, yhi, n0) * np.where(r.random(n0) < .5, -1, 1); sg = np.sign(X); an = np.arctan2(Y - G.vp[1], np.abs(X)); R_ = np.hypot(X, Y - G.vp[1])
        f = np.clip((R_ - .84) / .9, 0, 1.3); ln = np.clip(np.exp(r.normal(size=n0) * sp) * l0 * (.55 + 1.3 * f), lo, hi); half = ln * r.uniform(*asp, n0); D_ = np.stack([sg * np.cos(an + sg * r.normal(size=n0) * da), np.sin(an + sg * r.normal(size=n0) * da)], 1); D_ /= np.linalg.norm(D_, axis=1)[:, None]; g = np.linspace(-.5, .5, 7); Q = np.stack([X, Y], 1)[:, None] + D_[:, None] * (ln[:, None] * g)[..., None]
        dw = (np.hypot(Q[..., 0][..., None] - T[:, 0], Q[..., 1][..., None] - T[:, 1]) - T[:, 2]).min((1, 2)); head = ((Q[..., 0] / .73) ** 2 + ((Q[..., 1] - G.vp[1] - .28) / 1.0) ** 2).min(1); k = (np.abs(X) < 2.0) & (np.abs(Y) < yhi) & (np.abs(Y) >= ylo) & ((np.abs(X) > .74) | (Y > -.5)) & (head > 1.) & (dw > half + .012); got = []
        for j in np.flatnonzero(k):
            if len(got) >= n: break
            if not got or room == 0 or (np.hypot(Q[j][:, None, None, 0] - Q[got][None, ..., 0], Q[j][:, None, None, 1] - Q[got][None, ..., 1])).min() > room * r.uniform(.6, 1.4): got.append(j)
        q = np.array(got, int); m = len(q)
        if not m: continue
        p = np.clip((np.abs(X[q]) - G.Xi) / (G.Xo - G.Xi), 0, 1.1); wz = wall(o, 9. + 9. * p); z = wz + 1.4 + (G.z(p) + (1., 3., 3., 6.)[j_] - 2.2) * r.random(m) ** (.9, .7, .6, .3)[j_]; P0 = I.at(X[q], Y[q], z); fr = I.far(P0); d = D_[q][:, :1] * I.s + D_[q][:, 1:] * I.u - I.f * r.uniform(-.05, (.5, .35, .7, .6)[j_], (m, 1)); P, N, w = ribbons(P0, d, ONE(0, -.1, 1.) + r.normal(size=(m, 3)) * (.5, .25, .4, .3)[j_], ln[q] * fr, half[q] * fr, *(r.normal(size=m) * b_ for b_ in bend))
        if j_ == 1: g9 = np.linspace(0, 1, P.shape[1])[None]; w = half[q][:, None] * fr[:, None] * np.clip(g9 / .85, 0, 1) ** .9 * 1.15 * (1 - .25 * np.clip((g9 - .85) / .15, 0, 1)) + 1e-3
        wh = r.random(m) < (o.get('white', .72), .74, .40, .0)[j_]; A = np.where(wh[:, None], any_of(C, m, r), any_of(V, m, r)); B = np.where(wh[:, None], np.where((r.random(m) < .45)[:, None], any_of(V, m, r), any_of(C, m, r)), any_of(K2, m, r)); O.append(ink(P, N, w, h=h, a=A, b=B, seed=41 + j_, kind=list(LOAD) + (list(DAB) if j_ == 0 else []), g=.14))
    return O
def word_(o, f, sd, cw, C, D, nb=9, cf=1.45, h=.5, e=0., seed=0, o_rim=None, st=.022, rk=1.26, gapx=(0., 0.)):
    """the word in bundles of ridges; f takes the flat box (-.5 .. .5) to where it is wanted"""
    O = []
    for i, (p, w, _) in enumerate(hand.swipes('缸', sd, cw, 1.0)):
        p = np.asarray(p, float) + (np.array(gapx) if i >= 7 else 0.)
        q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); m = 17; r = rng([sd, i, 3]); w = w * cf; e0, e1 = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0]), (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]); x = np.linspace(-.04, 1.04, m); W_ = np.interp(x * q[-1], q, w)
        def line(x): X = x * q[-1]; u = np.stack([np.interp(X, q, p[:, 0]), np.interp(X, q, p[:, 1])], -1); u = u + np.where(X[..., None] < 0, X[..., None] * e0, 0) + np.where(X[..., None] > q[-1], (X[..., None] - q[-1]) * e1, 0); return u * ONE(1, -1)
        if o_rim: P = np.concatenate([line(x), np.full((m, 1), st * i - .006)], 1); O.append(warp(ink(P[None], (0, 0, 1), (W_ * rk)[None], h=.34, a=rgb(o_rim[i % len(o_rim)]), b=rgb(o_rim[(i + 1) % len(o_rim)]), seed=sd + i + seed + 300, g=.13, e=e * .8), f, 2e-3))
        P = np.concatenate([line(x), np.full((m, 1), st * i)], 1); y0 = (np.arange(nb) + .5) / nb * 2 - 1; r.shuffle(y0); rg = o.get('rag', .10); x0 = -.05 + rg * r.random(nb) ** 1.5; x1 = 1.04 - rg * r.random(nb) ** 1.5 + .4 * rg * r.random(nb); X = x0[:, None] + (x1 - x0)[:, None] * np.linspace(0, 1, m)[None]; u2 = line(X); d = np.gradient(u2, axis=1); d /= np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9; wx = np.interp(X * q[-1], q, w); of_ = y0[:, None] * wx * .86; B = np.stack([u2[..., 0] - d[..., 1] * of_, u2[..., 1] + d[..., 0] * of_, st * i + .006 + .008 * r.random((nb, 1)) + 0 * of_], -1); bw = wx / nb * 1.9 * r.uniform(.8, 1.25, (nb, 1))
        O += [warp(ink(P[None], (0, 0, 1), (W_ * .96)[None], h=.36, a=C[i % len(C)], b=D[i % len(D)], seed=sd + i + seed, g=.13, e=e), f, 2e-3), warp(ink(B, (0, 0, 1), bw, h=h, a=any_of(C, nb, r), b=any_of(D, nb, r), seed=sd * 3 + 61 + i + seed, kind=list(LOAD), g=.13, e=e), f, 2e-3)]
    return O
def throat(o, E, A, UP):
    """what he roars burns at the back of his throat"""
    f0 = nz(A - E); s_ = nz(np.cross(f0, ONE(*UP))); u = np.cross(s_, f0); x, y, z = o.get('tat', (.9, .9, 2.5)); c = MC + s_ * x + u * y + f0 * z; H = o.get('th', 4.4); rl = o.get('trot', -.06); a = s_ * math.cos(rl) + u * math.sin(rl); b = -s_ * math.sin(rl) + u * math.cos(rl)
    return word_(o, lambda P: c + np.asarray(P, float)[..., :1] * H * a + np.asarray(P, float)[..., 1:2] * H * b - np.asarray(P, float)[..., 2:] * H * f0, o.get('cs', 5), o.get('cw', .45), rgb(*o.get('ca', ('#ffd800', '#ff9a00', '#ffe23a'))), rgb(*o.get('cb', ('#ff5a00', '#e3120b', '#fff6c8'))), nb=o.get('nb', 6), cf=o.get('cf', 1.45), e=o.get('ce', .6), o_rim=o.get('crim', ('#7a0614', '#5a0410', '#8a0a08')), rk=o.get('rk', 1.26), gapx=o.get('gapx', (.03, .02)))
def icon(o):
    """as on an icon, where the name stands on both sides of the glory: the pot on the left, the work on the right, and he between them"""
    sd = o.get('cs', 5); Q = hand.swipes('缸', sd, o.get('cw', .30), 1.0); O = []; H = o.get('ch', 17.); X = o.get('cx', 13.2); Y = o.get('cy', -1.5); C = rgb(*o.get('ca', ('#0a060a', '#140a12', '#060406'))); D = rgb(*o.get('cb', ('#3a0a2a', '#0a060a', '#5a0410'))); r = rng([sd, 8])
    for sg, idx, c0, wd in ((-1, range(0, 7), -.245, o.get('wl', 1.25)), (1, range(7, 10), .25, o.get('wr', 1.15))):
        def f(P, sg=sg): P = np.asarray(P, float); x = sg * X + P[..., 0] * H; y = Y + P[..., 1] * H; R_ = np.hypot(x - MC[0], y - MC[1]); return np.stack([x, y, wall(o, R_) + o.get('cz', .75) + P[..., 2] * H], -1)
        for i in idx:
            p, w, _ = Q[i]; q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); x = np.linspace(-.03, 1.03, 17) * q[-1]; e0, e1 = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0]), (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]); u = np.stack([np.interp(x, q, p[:, 0]), np.interp(x, q, p[:, 1])], 1); u[0] += e0 * x[0]; u[-1] += e1 * (x[-1] - q[-1]); w = np.interp(x, q, w) * o.get('cf', 1.35); P = np.stack([(u[:, 0] - c0) * wd, -u[:, 1], np.full(17, .012 * (i % 7))], 1); L = np.array([[1, 4, 7, 2, 8, 5, 10][i % 7]])
            O += [warp(ink(P[None], (0, 0, 1), w[None], h=.42, a=C[i % len(C)], b=D[i % len(D)], L=L, seed=sd + i, g=.13), f, 2e-3), warp(ink((P + ONE(.003, -.008, .016))[None], (0, 0, 1), (w * .55)[None], h=.46, a=C[(i + 1) % len(C)], b=D[(i + 2) % len(D)], L=L[::-1], seed=sd + 61 + i, g=.13), f, 2e-3)]
    return O
def on_lip(x, out=.35):
    """where one stands on the lower lip"""
    q = LIP[LIP[:, 1] < MC[1]]; i = np.argmin(np.abs(q[:, 0] - x)); return q[i] + np.array([0, .12, out])
XS = (-2.75, -.98, .98, 2.75); CHALK = rgb('#120e16', '#55485e', '#cfc6c4', '#fffdf4', '#ffffff')
def four(o):
    O = []; sz = o.get('sz', 2.5)
    for i, x in enumerate(XS): O.append(fig('ready_low_1', 1.9 + .17 * i, on_lip(x), sz, CHALK, ['horsehead', 'lion_head', 'skull2', 'bull_head'][i], yaw=[.95, .14, -.14, -.40][i], hR=rot(math.pi / 2 - .0)[0] @ rot(0, -.25)[0] if i == 0 else None, seed=i, hs=1.75, lvl=1, light=(-.5, .7, .5)))
    return O
def round_(o):
    """he lies on his back, his mouth is open to the sky, and they stand round the rim of it"""
    O = []; sz = o.get('sz', 2.5); A0 = o.get('ra', (200., 232., 262., 292.)); cl = ['horsehead', 'lion_head', 'skull2', 'bull_head']; up = rot(0., math.pi / 2)[0]
    for i, a in enumerate(A0):
        t = math.radians(a); d = ONE(math.cos(t), math.sin(t), 0); j = np.argmax((LIP - MC) @ d - 3. * np.abs((LIP - MC) @ ONE(-d[1], d[0], 0))); q = LIP[j] + d * .25 + ONE(0, 0, .30); K = cat(*np.atleast_1d([fig('ready_low_1', 1.9 + .17 * i, (0, 0, 0), sz, CHALK, cl[i], yaw=o.get('ry', (0., 0., 0., 0.))[i], hR=rot(math.pi / 2)[0] @ rot(0, -.25)[0] if i == 0 else None, seed=i, hs=o.get('hs', 1.9), lvl=1, light=(-.5, .7, .5))]).ravel()); T_ = t + math.pi / 2 + (math.pi if o.get('rin', 0) else 0); R = np.array([[math.cos(T_), -math.sin(T_), 0], [math.sin(T_), math.cos(T_), 0], [0, 0, 1.]]) @ np.array([[1., 0, 0], [0, 0, -1.], [0, 1., 0]]); O.append(turn(K, R, q))
    return O
def foam(o, seed=21):
    """the liquid piles up against him and closes over his neck"""
    r = rng(seed); O = []; T_ = rgb(*o.get('foam', ('#ffe23a', '#ffd800', '#fff6c8', '#ffa600', '#ff5a00', '#e3120b', '#c00a14', '#ffd800'))); W_ = Z_['wl']; th = np.concatenate([W_[:, 0] - 6.2832, W_[:, 0], W_[:, 0] + 6.2832]); rh = np.tile(W_[:, 1], 3); K = np.exp(-(np.arange(-10, 11) / 4.5) ** 2); K /= K.sum(); rh = np.convolve(np.pad(rh, 10, 'edge'), K, 'valid')
    for k, (n, dr, z0, w, ln) in enumerate(((13, 1.5, 1.0, .62, 8.), (15, .75, 1.35, .52, 7.), (17, .15, 1.75, .40, 5.5), (15, 2.3, 1.05, .34, 7.), (19, .45, 1.95, .20, 4.5))):
        a0 = (np.arange(n) + r.random(n) * .8) / n * 6.2832 - math.pi; g = np.linspace(-.5, .5, 15)[None]; R0 = np.interp(a0, th, rh); a = a0[:, None] + g * (ln * r.uniform(.7, 1.3, n) / R0)[:, None]; R_ = np.interp(a, th, rh) + dr + .30 * r.normal(size=(n, 1)) + g * r.uniform(-.2, .9, (n, 1)); P = np.stack([MC[0] + R_ * np.cos(a), MC[1] + R_ * np.sin(a), z0 + .3 * r.random((n, 1)) - 1.0 * (2 * g) ** 4], -1); N = nz(np.stack([-.5 * np.cos(a), -.5 * np.sin(a), np.ones_like(a)], -1) + r.normal(size=(n, 1, 3)) * .10); rd = (np.cos(a[:, 7]) > -.25)[:, None]; T2 = rgb('#c00a14', '#e3120b', '#ff3a08', '#7a0614', '#ff5a00', '#4a0430'); ca_ = np.where(rd, any_of(T2, n, r), any_of(T_, n, r)); cb_ = np.where(rd, any_of(T2, n, r), any_of(T_, n, r)); O.append(ink(P, N, w * r.uniform(.7, 1.3, (n, 1)) * (.35 + .65 * np.sin(np.pi * (g + .5)) ** .5), h=.5, a=ca_ * val_(o), b=cb_ * val_(o), seed=seed + k, kind=list(LOAD), g=.14))
    return O
def val_(o): return o.get('val', .86)
def row(o, E, A, UP):
    """in the picture's own upright: four along the near edge of the mouth, two looking in from each side, black behind them"""
    f = nz(A - E); s_ = nz(np.cross(f, ONE(*UP))); u = np.cross(s_, f); q = LIP - LIP.mean(0); sx, sy = q @ s_, q @ u; w_ = np.abs(sx).max(); O = []; sz = o.get('sz', 2.6); cl = ['horsehead', 'lion_head', 'skull2', 'bull_head']; back = -f
    for i, x in enumerate(o.get('xs', (-.62, -.22, .20, .62))):
        k = np.flatnonzero(sy < 0); j = k[np.argmin(np.abs(sx[k] - x * w_))]; at = LIP[j] + back * o.get('bk', .30) + u * o.get('lift', .10); up = nz(u + o.get('ln', .15) * ONE(0, 0, 1)); fw = nz(back - up * dot(back, up)); sd = np.cross(up, fw); K = fig('ready_low_1', 1.9 + .17 * i, (0, 0, 0), sz, CHALK, cl[i], yaw=o.get('ya', (1.05, .55, -.35, -1.0))[i], hR=rot(o.get('hy', (0., 0., 0., 0.))[i], o.get('hp', (-.25, -.5, -.6, -.35))[i], o.get('hr', (-.35, 0., 0., 0.))[i])[0] @ (HORSE if i == 0 else np.eye(3)), seed=i, hs=o.get('hs', 1.9), lvl=1, light=(-.5, .7, .5)); K = cat(*K) if isinstance(K, (list, tuple)) else K; O.append(turn(K, np.stack([sd, up, fw], 1), at))
    return O
def band(o, E, A, UP):
    f = nz(A - E); s_ = nz(np.cross(f, ONE(*UP))); u = np.cross(s_, f); q = LIP - LIP.mean(0); sx, sy = q @ s_, q @ u; w_ = np.abs(sx).max(); k = np.flatnonzero(sy < 0); j = k[np.argmin(np.abs(sx[k] - o.get('xs', (-.62, -.22, .20, .62))[0] * w_))]; at = LIP[j] - f * o.get('bk', .30) + u * o.get('lift', .10); sz = o.get('sz', 2.6); up = nz(u + o.get('ln', .15) * ONE(0, 0, 1)); fw = nz(-f + up * dot(f, up)); sd = np.cross(up, fw); J, _ = act('ready_low_1', 1.9, at=(0, 0, 0), size=sz, yaw=o.get('ya', (1.05, .55, -.35, -1.0))[0]); nk = at + J[0, NECK].astype(float) @ np.stack([sd, up, fw], 0); to = lambda a, b, c: nk + s_ * a + u * b - f * c; O = [hoop(nk + u * .03, .11 * sz, .06 * sz, rgb('#ff1a10', '#e3120b'), n=5, axis_=tuple(up), h=.5, seed=5)]; m = o.get('sc', 1.)
    for j, (dy, w, C, D, seed) in enumerate(((0., .15, '#ff1408', '#b00410', 3), (-.10, .11, '#e3120b', '#7a0614', 4))): g = np.linspace(0, 1, 25); x = -(.05 + 2.1 * g) * sz * m; y = (.08 + .62 * g + dy * g ** .7 + .10 * np.sin(g * 9 + j * 1.7) * g ** .6) * sz * m; c = (.10 + .30 * g + .10 * np.sin(g * 7 + j * 2.)) * sz; P = np.stack([to(a, b, c_) for a, b, c_ in zip(x, y, c)]); O.append(ink(P[None], facing(P[None], E) + (1.1 * np.sin(g * 9 + j * 1.6))[None, :, None] * u, (w * sz * (.55 + .7 * g ** .6) * (1 - .6 * g ** 6))[None], h=.22, a=rgb(C), b=rgb(D), seed=70 + j, g=.13, kind=[1, 4, 7]))
    return O
def curve(K, n, k0=0.): K = np.asarray(K, float); return np.stack([path(x, [(i, q) for i, q in enumerate(K)]) for x in np.linspace(k0, len(K) - 1, n)])
def scarf(o, eye):
    """round the neck of the first of them, and out into the wind"""
    J, _ = act('ready_low_1', 1.9, at=on_lip(XS[0]), size=o.get('sz', 2.5), yaw=.45); nk = J[0, NECK].astype(float); K = [nk + q for q in np.array([(.10, .0, .25), (-.8, .25, 1.0), (-2.4, 1.3, 2.2), (-4.6, .6, 3.0), (-6.8, 2.1, 3.0), (-9.6, 1.5, 3.4), (-12.6, 3.6, 3.2), (-16.5, 3.4, 3.6), (-21., 6.4, 3.)])]; O = [hoop(nk + ONE(0, .02, .02), .27, .15, rgb('#ff1a10', '#e3120b'), n=5, axis_=(0, 1, .25), h=.5, seed=5)]
    m = o.get('sl', 1.); K = K[:max(int(round(len(K) * m)), 4)]
    for j, (dy, w, C, D) in enumerate(((0., .34, '#ff1408', '#b00410'), (-.62, .24, '#e3120b', '#7a0614'))): P = curve(K, 33); f = np.linspace(0, 1, 33); P = P + np.stack([0 * f, dy * f ** .7 + .20 * np.sin(f * 15 + j * 1.9) * f, .45 * np.sin(f * 11 + j * 2.2) * f + .05 * j], 1); O.append(ink(P[None], facing(P[None], eye) + (1.25 * np.sin(f * 12 + j * 1.6))[None, :, None] * ONE(.1, 1, .2), (w * (.6 + .9 * f ** .6) * (1 - .5 * f ** 5))[None], h=.22, a=rgb(C), b=rgb(D), seed=70 + j, g=.13, kind=[1, 4, 7]))
    return O
def threads(o):
    """what still hangs between his jaws"""
    r = rng(12); O = []
    for i, (x, y0, y1, w) in enumerate(((-3.0, -1.1, -7.0, .055), (-2.45, -.95, -5.2, .035), (2.75, -1.1, -6.6, .05), (3.05, -1.3, -5.4, .03), (2.2, -.9, -3.6, .04))): f = np.linspace(0, 1, 11); P = np.stack([x + .10 * np.sin(f * 4 + i), y0 + (y1 - y0) * f, 10.2 - 1.0 * f * (1 - f) * 4 + .15 * r.normal() + 0 * f], 1); O.append(ink(P[None], (0, 0, 1), (w * (1 + 2.2 * (2 * f - 1) ** 4))[None], h=.9, a=rgb('#f4efe2'), b=rgb('#ffffff'), seed=90 + i, g=.05))
    return O
def sign(o):
    a, b = o.get('ca', ('#ff3a08', '#ffd23a')); K = finer(glyph('缸', o.get('cs', 21), a=rgb(a), b=rgb(b), h=.34, wild=o.get('cw', .55), fat=1.25, e=o.get('ce', .0)), 9); return turn(K, rot(0., -.10)[0], o.get('cat', (0, -3.75, 6.8)), o.get('csz', 4.1))
def torn(o):
    """the word is one thing on the left and one on the right, and he has come through the middle of it"""
    Q = hand.swipes('缸', o.get('cs', 5), .35, 1.0); O = []; H = o.get('ch', 15.); a, b = o.get('ca', ('#f4efe2', '#cfc6b8')); X = o.get('cx', 13.9)
    for sg, idx, c0, wd in ((-1, range(0, 7), -.24, 1.32), (1, range(7, 10), .24, 1.18)):
        P, W, L = [], [], []; r = rng([o.get('cs', 5), sg + 3])
        for i in idx: p, w, _ = Q[i]; q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); x = np.linspace(-.03, 1.03, 13) * q[-1]; e0, e1 = nz(p[1] - p[0]), nz(p[-1] - p[-2]); u = np.stack([np.interp(x, q, p[:, 0]), np.interp(x, q, p[:, 1])], 1); u[0] += e0 * x[0]; u[-1] += e1 * (x[-1] - q[-1]); P.append(np.stack([(u[:, 0] - c0) * wd, -u[:, 1], np.full(13, .012 * (i % 7))], 1)); W.append(np.interp(x, q, w) * o.get('cf', 1.35)); L.append([1, 4, 7, 2, 8, 5, 10][i % 7])
        P, W = np.array(P), np.array(W); K = ink(P, (0, 0, 1), W, h=.30, a=rgb(a), b=rgb(b), L=np.array(L), seed=o.get('cs', 5) + sg, g=.13); K2 = ink(P + np.array([.004, -.012, .020]), (0, 0, 1), W * .55, h=.36, a=rgb(a) * F(1.02), b=rgb('#ffffff'), L=np.array(L)[::-1], seed=9 + sg, g=.13); O.append(turn(cat(K, K2), rot(-sg * o.get('cyaw', .38), -.12, -sg * o.get('crol', .10))[0], (sg * X, o.get('cy', -3.6), o.get('cz', 5.0)), H))
    return O
def shout(o):
    """the word flies out of his mouth to both sides, the bigger the further, and he has come through the middle of it: what is a pot on the left and what is work on the right. every upright runs along a ring, every level stroke points at the mouth"""
    sd = o.get('cs', 5); Q = hand.swipes('缸', sd, o.get('cw', .30), 1.0); O = []; a, b = rgb(*o.get('ca', ('#f4efe2', '#cfc6b8'))); ri, ro = o.get('cr', (9.6, 21.)); ph = o.get('cph', .84); dy = o.get('cdy', -.02)
    for sg, idx, c0, wd in ((-1, range(0, 7), -.245, 1.72), (1, range(7, 10), .25, 1.62)):
        def f(P, sg=sg, d=0.): P = np.asarray(P, float); R_ = ri + (ro - ri) * (.5 + sg * P[..., 0]); an = (P[..., 1] + dy) * ph; return np.stack([MC[0] + sg * R_ * np.cos(an), MC[1] + R_ * np.sin(an), wall(o, R_) + o.get('cz', 1.3) + P[..., 2] * 12.], -1)
        r = rng([sd, sg + 3])
        for i in idx:
            p, w, _ = Q[i]; q = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); x = np.linspace(-.03, 1.03, 17) * q[-1]; e0, e1 = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0]), (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]); u = np.stack([np.interp(x, q, p[:, 0]), np.interp(x, q, p[:, 1])], 1); u[0] += e0 * x[0]; u[-1] += e1 * (x[-1] - q[-1]); w = np.interp(x, q, w) * o.get('cf', 1.45); P = np.stack([(u[:, 0] - c0) * wd, -u[:, 1], np.full(17, .018 * (i % 7))], 1); L = np.array([[1, 4, 7, 2, 8, 5, 10][i % 7]])
            O += [warp(ink((P - ONE(0, .012, .030))[None], (0, 0, 1), (w * 1.38)[None], h=.22, a=rgb('#050305'), b=rgb('#2a0408'), L=L, seed=sd + 31 + i, g=.12), f, 2e-3), warp(ink(P[None], (0, 0, 1), w[None], h=.34, a=a, b=b, L=L, seed=sd + i, g=.13), f, 2e-3), warp(ink((P + ONE(.004, -.010, .022))[None], (0, 0, 1), (w * .50)[None], h=.42, a=a * F(1.02), b=rgb('#ffffff'), L=L[::-1], seed=sd + 61 + i, g=.13), f, 2e-3)]
    n = o.get('cn', 150); r = rng([sd, 77]); an = r.normal(size=n) * .42 + np.where(r.random(n) < .5, 0, math.pi); R_ = 8.8 + 7. * r.random(n) ** 1.6; di = np.stack([np.cos(an), np.sin(an), 0 * an], 1); P0 = np.stack([MC[0] + di[:, 0] * R_, MC[1] + di[:, 1] * R_, wall(o, R_) + 1.2 + 3.2 * r.random(n)], 1); ln = r.uniform(.25, 1.7, n) * (.6 + .06 * R_); d = nz(di + r.normal(size=(n, 3)) * .38); x = np.linspace(-.5, .5, 5)[None, :, None]; O.append(ink(P0[:, None] + d[:, None] * ln[:, None, None] * x, nz(ONE(0, -.2, 1) + r.normal(size=(n, 3)) * .5), ln * r.uniform(.10, .30, n), h=.4, a=any_of(np.stack([a, a, b, rgb('#c00a14')]), n, r), b=any_of(np.stack([a, b]), n, r), seed=sd + 99, kind=list(LOAD) + list(DAB), g=.13))
    return O
CAMS = [((0., -15., 27.), (0., -3.0, 8.), 45.), ((0., -13., 30.), (0., -3.4, 8.), 40.), ((-11., -13., 27.), (.2, -3.2, 7.), 42.), ((0., -9.6, 41.), (0., -4.6, 8.), 29.), ((-7., -14., 28.), (.1, -3.2, 7.), 43.), ((0., -11., 33.), (0., -3.6, 7.), 42.), ((0., -9., 34.), (0., -2.6, 7.), 36.), ((0., -14., 22.), (0., -3.9, 8.), 40.), ((-44., -3., 6.), (0., 1., 6.), 34., (0., 0., 1.)), ((-30., -22., 20.), (0., 0., 6.), 36., (0., .5, 1.))]
RED_ = dict(hot=rgb('#c00a14', '#e3120b', '#9a0812', '#ff2408', '#7a0614', '#e3120b', '#5a0410', '#d01010'), deep=rgb('#1a0206', '#3a0408', '#5a0410', '#0a0204'), rarec=rgb('#ff5a00', '#7a0614', '#2a0208'), rare=.10)
YEL_ = dict(hot=rgb('#ffc800', '#ffd800', '#ffa600', '#ffe23a', '#f08a00', '#ffd000'), deep=rgb('#3a1a00', '#8a4a00', '#c87800', '#1a0a00'), rarec=rgb('#fff6d0', '#ff7a00'), rare=.10)
BON_ = dict(hot=rgb('#e9e4da', '#f4f0e8', '#dcd6cc', '#ffffff', '#cfc8c0', '#f0ece4'), deep=rgb('#2a2428', '#8a8488', '#c0b8b8', '#120e12'), rarec=rgb('#ffffff', '#b8b0b4'), rare=.10)
GRN_ = dict(hot=rgb('#0b6a48', '#0c9c55', '#07472f', '#0a7a4a', '#053222', '#0e8a58'), deep=rgb('#02110b', '#06301f', '#030a08'), rarec=rgb('#ffd800', '#0a060a'), rare=.05)
BLK_ = dict(hot=rgb('#0a090c', '#141217', '#050406', '#1c1a20', '#0d0c10'), deep=rgb('#020102', '#060507'), rarec=rgb('#3a0408', '#2a0a3e', '#06301f', '#5a0410'), rare=.22)
def lights(o, I=None):
    f = ONE(0, -8.2, 10.6); L = [key((-24., 26., 36.), (0, -3, 6), o.get('key', 3900.), 1.0), lamp((28., 6., 16.), to=(0, -4, 5), w=1.2, h=7., e=ONE(1., .16, .10) * o.get('rim', 120.), mir=0, hard=1), lamp((-26., -10., 10.), to=(0, -6, 4), w=1., h=6., e=ONE(1., .30, .62) * 30., mir=0, hard=1), lamp(o.get('sat', (-7., 6., 27.)), to=o.get('sto', tuple(f)), w=.35, h=.35, e=o.get('spot', 1500.), mir=0, hard=1, cone=o.get('scone', 11.)), bar((-20., 0., 30.), (0, -4, 6), .6, 14., 6.), bar((0., 34., 22.), (0, 0, 6), 14., 1., 5.)]
    if o.get('side'): L.append(lamp(o.get('sdat', (20., -14., 30.)), to=o.get('sdto', (15.5, -3.5, 3.)), w=.5, h=.5, e=o['side'], mir=0, hard=1, cone=o.get('sdc', 15.)))
    if o.get('title') == 'gate':
        G = Gate(o, I)
        for sg, e in ((-1, o.get('le', 700.)), (1, o.get('re', 1500.))):
            if e: q = G.mid(sg); L.append(lamp(tuple(q - I.f * o.get('lf', 15.) + I.s * sg * o.get('lx', -2.) + I.u * o.get('ly', 17.)), to=tuple(q), w=.5, h=.5, e=e, mir=0, hard=1, cone=o.get('lc', 20.)))
    if o.get('fire', 1.): L.append(lamp(o.get('fat', (0., -5.5, 1.5)), to=o.get('fto', (0, -4.5, 9.)), w=2.2, h=1.6, e=ONE(*o.get('fc', (1., .30, .08))) * 60. * o.get('fire', 1.), mir=0))
    return L
PALE = rgb('#1a0004', '#6a0a1c', '#c8505a', '#ecd9d0', '#fdf6ea', '#ffffff'); BASE = dict(back='sun', sl=.45, fire=0., lips=PALE, lw=.5, dip=-13.)
#VAR
# the picture that was chosen. all of it is 4:3; the middle of it (without vfov) is the 16:9
COVER = dict(title='gate', und=1, row=1, lids=1, sl=0, sc=.72, fire=0., xs=(-.62, -.23, .20, .60), sz=2.9, lift=.2, bk=.35, hp=(-.6, -.5, -.6, -.35), hr=(-.6, 0., 0., 0.), sat=(-9., -14., 28.), sto=(0., -9.3, 10.4), scone=9., spot=1100., rw=.66, spin=.05, eye=((0., -15., 27.), (0., -4.0, 8.), 47.), fov=47., gx=(.83, 1.68), gw=.165, gk=(1.42, 2.2), cutin=.6, le=1000., re=1500., rim=75., cs=14, csr=8, chunk=5, stained=.25, bs=11, ks=5, ksr=6, vfov=60.204)
VAR = [dict(COVER)]
def orb_(th, ph, d, A, fov, up): t, p = math.radians(th), math.radians(ph); return (tuple(ONE(*A) + d * ONE(math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t))), A, fov, up)
def use(n):
    """another mould of him"""
    global Z_, LIP, MC
    z = np.load(os.path.join(DATA, n + '.npz')); Z_ = {k: z[k] for k in z.files}; LIP = Z_['C']; MC = LIP.mean(0); on_face.__defaults__ = (0., [None])
def show(o, **k):
    use(o.get('head', 'roar_c'))
    E, A, fv, *UP = orb_(*o['orb']) if 'orb' in o else o['eye'] if 'eye' in o else CAMS[o['cam']]; E, A = ONE(*E), ONE(*A); UP = UP[0] if UP else (0, 1, 0); A = ONE(*o['zoom'][0]) if 'zoom' in o else A; fv = o['zoom'][1] if 'zoom' in o else fv; dark = lambda P: np.clip((P[:, 2] - 3.) / 7., 0, 1) * .75; K = [(lambda q: clear_(q, o) if o.get('lids') else q)(dyed(o) if o.get('dyed') else face_(o)), of('t', IVORY, 2, kk=1.15, h=.25), of('g', FLESH, 3, g=np.where(Z_['gP'][:, 4, 2] < 5.5, .8, .10) if o.get('und') else .08, dim=dark), of('s', rgb('#010001', '#080102', '#1e0106', '#42040c') if o.get('und') else rgb('#010001', '#0a0103', '#2a0208', '#5a0610'), 4, dim=(lambda P: dark(P) * .55) if o.get('und') else dark, g=np.where(Z_['sP'][:, 4, 2] < 5.5, .8, .12) if o.get('und') else .12), glory(o) if o.get('back') == 'sun' else rings_(o, near=close_(o, Eye(E, A, UP, o.get('fov', fv))) if o.get('title') == 'gate' else None)] + (mark(o, E, A, UP) if o.get('title') == 'mark' else throat(o, E, A, UP) if o.get('title') == 'throat' else []) + (icon(o) if o.get('title') == 'icon' else [sign(o)] if o.get('title') == 'mouth' else torn(o) if o.get('title') == 'torn' else shout(o) if o.get('title') == 'shout' else blast(o, E, A, UP) + (shards(o, E) if o.get('sn', 1) else []) if o.get('title') == 'blast' else gate(o, Eye(E, A, UP, o.get('fov', fv))) if o.get('title') == 'gate' else []) + eyes_() + (lids(o) if o.get('lids') else []) + (row(o, E, A, UP) if o.get('row') else round_(o) if o.get('round') else four(o)) + ((foam(o) if not o.get('und') else []) + [under(o)] + mend(o) + (band(o, E, A, UP) if o.get('sc') else []) if o.get('row') else []) + (scarf(o, E) if o.get('sl', 1.) > 0 else []) + (threads(o) if not o.get('row') else [])
    return dict(dict(cam=look(E, A, up=UP, fov=o.get('vfov', o.get('fov', fv)), ap=.03, fd=float(np.linalg.norm(E - ONE(0, -7., 10.)))), lamps=lights(o, Eye(E, A, UP, o.get('fov', fv))), ink=K, bg=(.008, .006, .010, 1.), far=(200., 40.), vig=.30, ex=1.1, boil=0, shut=0.), **k)
@scene(0., 90., wet=False)
class roar:
    def frame(t, c, p): return show(VAR[int(t + 1e-3) % len(VAR)])
