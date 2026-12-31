# -*- coding: utf-8 -*-
"""174.2–199.2 秒：从眼泪里退出来 → 是一张脸 → 它吼，把吞下去的全吐出来 → 自己也被吹散 → 风眼里只剩他 → 唰地全倒回去，还是那张脸"""
from giant import *; from p1 import hermite
import giant as G_
T1, T2 = 174.15, 177.24; TK = [q for q, v in K if v > .55]; Z0 = 1.14 / TS
def tearblue(R):
    T = tear(TC, TRX, TRY); [R.fill(T, BLUE, w=.085, gap=.45, pr=1.3, ang=an, ov=0) for an in (.25, 1.7)]; ring(R, T, .05, '#0527B0', 1, .006)
def inside(R, t):
    """眼泪里头：轻声那段，整个缩小放进去"""
    n0 = len(R.S); rng = R.rng; quiet(R, t); S = R.S[R.mark:]; del R.S[n0:]; A = np.concatenate(S).astype(np.float32); A[:, 0:4] = (A[:, 0:4] - np.tile(TQ, 2)) * TS + np.tile(TC, 2); A[:, 4:8] *= TS; R.rng = rng; return A
def tin(R, t):
    def f(R_): tearblue(R_); R_.S.append(inside(R_, min(t, 177.2)))
    return f
def zoom(t):
    x = np.clip((t - T1) / (176.98 - T1), 0, 1); x = x * x * (3 - 2 * x) * .55 + .45 * x ** 2.2; Z = math.exp(math.log(Z0) * (1 - x)); q = quietcam0; c0 = TC + (np.array(q[:2]) - TQ) * TS; k = (1 / Z - 1) / (1 / Z0 - 1); return c0 * k, Z
quietcam0 = keys(QK, T1)
def reveal(R, t):
    if t < T1: return quiet(R, t)
    c, Z = zoom(t); br = ss(176.55, 177.12, t); Z *= 1 + .05 * ss(176.6, 177.2, t); c3 = Cam3((*c, 0), 12 / Z, 0, 0, 0, 12.); back(R); R.bg = '#FFD400'
    if Z < 7: swirl(R, t, c3)
    q = [(2.6, 2.2, -.16 * br)]; j = .010 * br; q.append((1.2, .8, j * math.sin(t * 70))); return giant(R, t, t, c3, .05 * ss(175.8, 176.6, t) * (1 + .6 * math.sin(t * 23)) * (1 - br), q, tearfn=tin(R, t)), '#FFD400'
# ---------------- 吼 ----------------
LN = [(177.24, 34), (181.36, 35), (185.10, 36), (190.56, 37)]; WORDS = [(ch, a) for _, li in LN for ch, a, b in CH(li)]; WE = 193.44
CV = [(177.24, 0, 0, 11.4, 0, 0, 0), (177.36, 0, -.45, 13.2, 0, 0, .02), (178.3, 0, -1.3, 10.2, 0, 0, -.05), (179.75, 0, -2.2, 8.0, .0, 0, .05), (181.1, 0, -2.9, 6.3, .12, 0, .0), (181.36, 0, -2.8, 6.6, .16, .0, 0), (181.62, 0, -1.4, 12.8, .45, .1, 0), (183.2, -.4, -1.3, 11., .92, .62, 0), (184.5, .2, -1.9, 9.2, .98, .25, 0), (185.05, .1, -2.0, 8.6, .9, .1, 0), (185.36, 0, -1.5, 13., .55, -.1, 0), (187.2, .3, -1.6, 10.6, .95, -.75, 0), (189.4, 0, -2.4, 7.8, .70, -.2, 0), (190.5, 0, -2.3, 7.2, .35, .0, 0), (190.82, 0, -1.2, 12.8, .05, 0, -.06), (192.0, 0, -2.0, 10.5, .0, 0, .12), (193.3, 0, -3.1, 7.4, .0, 0, -.05), (193.9, 0, -2.9, 4.4, 0, 0, .3)]
def opn(t):
    e = max([math.exp(-(t - a) / .30) for _, a in WORDS if t > a] or [0]); b = np.interp(t, [177.2, 181.3, 181.4, 185, 190, 193.4], [.95, .95, 1.05, 1.15, 1.3, 1.5]); return (b * (.72 + .30 * e) * out(177.22, 177.31, t, 2) + .16 * math.exp(-((t - 177.33) / .05) ** 2)) * (1 + .03 * math.sin(t * 60)) + 7.5 * ss(193.40, 193.95, t) ** 2
def shocks(t): return [(.6 + 8.5 * (t - k), .55, .17 * math.exp(-(t - k) / .35)) for k in TK if 177.1 < k < t and t - k < .9]
KIND = [('drop',) * 5 + ('kid',), ('robot', 'car', 'plane', 'ball', 'bear', 'duck', 'drum', 'top', 'block', 'bear', 'robot'), ('school', 'bag', 'kid', 'bag', 'bottle', 'kid', 'clock', 'plane', 'school'), ('kid', 'kid', 'man', 'kid', 'stool', 'kid')]
def _emit():
    r = np.random.default_rng(31); E = []
    for t in np.arange(177.28, 193.5, 1 / 24):
        q = 0 if t < 181.36 else 1 if t < 185.1 else 2 if t < 190.56 else 3; near = [k for k in TK if 0 <= t - k < .10]; n = 1 + (3 + q) * (len(near) > 0) + (r.random() < .3 + .15 * q)
        for _ in range(n): k = KIND[q][r.integers(len(KIND[q]))]; E.append((t + r.random() / 24, ['drop', 'kid', 'man', 'stool'].index(k) if k in ('drop', 'kid', 'man', 'stool') else 4, r.uniform(0, 6.283), r.random(), r.integers(16), r.uniform(-1, 1), hash_(k) % 997, k))
    return E
EM = _emit(); ET = np.array([e[0] for e in EM])
_TN = {}
def tint(R, k, bk):
    """吐出来的东西不许是白的，白的只留给字"""
    if k not in ('school', 'clock', 'plane'): return item(R, k, bk)
    if (k, bk % 3) not in _TN: A = item(R, k, bk).copy(); w_ = A[:, 8:11].min(1) > .85; A[w_, 8:11] = rgb({'school': '#8E5BFF', 'clock': '#FFE100', 'plane': '#FFB000'}[k]); _TN[k, bk % 3] = A
    return _TN[k, bk % 3]
def vomit(R, t, st, c3, op):
    """从嘴里吐出来的：先是眼泪，再是玩具、书包和学校，最后是人"""
    bk = ANG(t)
    def f(L):
        a, b = np.searchsorted(ET, [st - 1.5, st])
        for te, ty, ang, u, i, sg, _, k in EM[a:b]:
            e = st - te; r = (.25 if k == 'drop' else .55 * lips(op)[0]) + (.7 + 1.2 * u) * e + (1.4 + 2.2 * u) * e * e; z = (1.6 + 2 * u) * e + (5.5 + 4 * u) * e * e; q = ang + 1.5 * e + .7 * e * e; T_ = drop(R, bk) if k == 'drop' else person(R, i, 10, 'scream' if i % 2 else 'grin', .9 if i % 2 else 0, 3, bk) if k == 'kid' else person(R, i, 35, 'scream', .9, 3, bk) if k == 'man' else stoolT(R, bk) if k == 'stool' else tint(R, k, bk); p = [MO[0] + math.cos(q) * r, MO[1] - .60 * op * .8 + math.sin(q) * r, z]; s = (.20 if k == 'drop' else .20 if k in ('kid', 'man') else .30) * (.8 + .7 * u) * min(e / .16, 1) * (1 + .4 * e); b_ = ang + sg * (2 + 4 * u) * e if k != 'drop' else q + math.pi; place3(L, c3, T_, np.array([p]), np.array([[math.cos(b_), math.sin(b_)]]), np.array([s]), 0, True)
    return f
def fling(t, t0, S, c0):
    """字吼完：每一笔自己甩出去"""
    k = max(t - t0, 0)
    def f(P, i): a = i * 2.4 + .6; d = np.array([math.cos(a) * 1.6, math.sin(a)]); x = np.linspace(0, 1, len(P))[:, None]; q = k * (1 + .5 * x); n = np.array([-d[1], d[0]]); return (P - c0) * (1 + 3.2 * k) + c0 + d * (q * 46) ** 1.3 * .55 + n * np.sin(x * 5 + i) * min(k * 14, 1.6)
    return f if k > 0 else None
def words(R, t, c3, op):
    """上一遍指甲刮出来的那些白字，这回从嘴里吼出来"""
    rx, ry = lips(op); m = np.array([MO[0], MO[1] - .66 * op * .5, .0]); q, d = c3.p(m); H_ = ry * .88 * 2 * c3.f / d * (.45 + .55 * math.cos(c3.pit)); H2 = min(max(H_ * 1.08, 3.3), 7.0); q = q + np.array([0, -.30 * math.sin(c3.pit) * H_ * .5])
    for j, (ch, a) in enumerate(WORDS):
        nx = WORDS[j + 1][1] if j + 1 < len(WORDS) else 193.75
        if nx - a > 1.4: nx = min(nx, a + 1.15)
        if not a - .03 < t < nx + .06: continue
        k = t - a; x = np.clip((k + .03) / .11, 0, 1); s = H2 * (.25 + .75 * x) * (1 + .22 * math.exp(-max(k - .08, 0) / .06) * (k > .08)) * (1 + .12 * k); han(R, ch, q[0], q[1], s, 1, '#FFFDF6', rot=.09 * math.sin(j * 2.9), seed=30 + j, wild=1.15, wt=.128 if len(MED[ch]) < 8 else .108 if len(MED[ch]) < 12 else .092, keep=True, warp=fling(t, nx - .10, s, q))
def gust(R, t, c3, k, n=34, z1=6.):
    """从嘴里往外甩的风"""
    r_ = np.random.default_rng(9); cs = ('#FFFFFF', '#FFFFFF', BLUE, '#FFE100', '#FFFFFF', '#00E0D0', INK, '#FF2E63')
    for j in range(int(n * min(k, 1))):
        a, sp, l, w, o = r_.uniform(0, 6.283), r_.uniform(.8, 1.6), r_.uniform(.8, 2.2), r_.uniform(.03, .11), r_.random(); c = (t * sp * .9 + o) % 1; x = np.linspace(0, 1, 24); r = 1.1 + 9 * (c + .22 * x) ** 1.5; q = a + t * 1.2 + 1.5 * (c + .22 * x) + l * x * .5; P = np.stack([MO[0] + np.cos(q) * r, MO[1] - .5 + np.sin(q) * r, .1 + z1 * (c + .22 * x) ** 2], 1); s, d = c3.p(P)
        if (d < .7).any(): continue
        R.line(s, w * c3.f / d * min(c * 6, 1), cs[j % 8], 1., taper=.25, seed=j * .13)
BGC = [(177.24, '#FFD400', .3), (181.36, '#FF3D8F', -.6), (185.10, '#00C98D', .9), (190.56, '#FF7A00', -.3)]
def sky(R, t, L):
    i = max(j for j, q in enumerate(L) if t >= q[0] or j == 0); t0, c, a = L[i]; p = L[i - 1][1] if i else c; e = t - t0
    if e < .3 and i: back(R, p, 4 + i); flood(R, c, min(e / .16, 1), a, seed=20 + i, cam=(0, 0, .93, 0), pr=1.15, w=1.5)
    else: back(R, c, 5 + i)
    R.bg = c; return c
def shk(t, a=.05): return np.random.default_rng(int(t * 60) + 3).normal(size=2) * a * (kick(t, .07) + .8 * snare(t, .06))
def roar(R, t, st=None, cv=None):
    st = t if st is None else st; op = opn(st); v = hermite(CV, st) if cv is None else cv; s = shk(t, .06) * v[2] / 12; bump = 1 + .05 * kick(t, .08); c3 = Cam3((v[0], v[1], 0), v[2] / bump, max(v[3], 0), v[4], v[5], 12., s); bg = sky(R, st, BGC); up = 1 - math.exp(-(st - 177.2) / 2); swirl(R, st, c3, int(54 + 30 * up), .5 + 2.2 * up, w=1 + .5 * up, cs=SW if bg != '#00C98D' else ('#FFFFFF', '#FFE100', '#FF2F86', '#0AA5FF')); cam = giant(R, t, st, c3, op, shocks(st), ss(181.4, 182.4, st) * (1 - ss(190.2, 190.6, st)), tin(R, 177.2) if st < 192.6 else None, vomit(R, t, st, c3, op)); gust(R, st, c3, min(1.3 * (st - 177.24) + .3, 1) * (1 - ss(193.4, 193.8, st)))
    words(R, st, c3, op)
    return cam, bg

# ---------------- 风眼 193.6–198.35 ----------------
VT0, VT1 = 193.62, 198.30
def _pop():
    r = np.random.default_rng(77); O = []; ks = ['kid'] * 9 + ['man'] * 6 + ['stool'] * 7 + ['clock', 'school', 'robot', 'car', 'bag', 'bear', 'duck', 'plane', 'ball', 'drum', 'bottle', 'sun', 'tree', 'block', 'word', 'word', 'word', 'dish']
    for j in range(640): O.append((ks[r.integers(len(ks))], r.random(), r.uniform(0, 6.283), r.random(), r.integers(16), r.uniform(-1, 1), r.uniform(.75, 1.4)))
    return O
POP = _pop(); VCH = ''.join(dict.fromkeys(c for c, t in WORDS))
CE = [(193.62, 13.5, 0.), (194.6, 12.0, 1.1), (195.6, 8.2, 2.6), (196.3, 3.4, 4.2), (196.9, 2.5, 4.9), (197.45, 2.9, 5.6), (198.0, 11., 7.6), (198.35, 15.5, 9.42)]
VBG = [(193.44, BLUE, .4), (194.80, '#FF2F86', -.6), (196.16, '#FFD400', .8), (197.53, '#00C2F0', -.3)]; TOPZ = 16.
def vortex(R, t):
    """从喉咙往下看：整部片子一圈圈往上旋，他一个人在最底下仰着脸"""
    h, ro = hermite(CE, t); s = shk(t, .07); near = ss(8, 4.5, h) if False else 1 - min(max((h - 4) / 5, 0), 1); c3 = Cam3((0, -.10 + .72 * near, 0), h * (1 - .05 * kick(t, .08)), 0, 0, .10 * math.sin(t * 2.6), 9.5, s); bg = sky(R, t, VBG); bk = ANG(t); L = []; e = t - VT0; g = out(VT0 - .1, VT0 + .45, t, 3); r_ = np.random.default_rng(3); rad = lambda z: 1.75 + .70 * z ** .92
    for j in range(76):                                                 # 五股风，拧着往上
        q, w, l, ci, dr = r_.random(), r_.uniform(.05, .26), r_.uniform(.7, 2.0), r_.integers(8), r_.uniform(-.5, .9); arm_ = (j % 5) * 2 * math.pi / 5; z0 = TOPZ * ((q + e * .30) % 1); x = np.linspace(0, 1, 26); z = z0 + x * 1.6; a = arm_ + dr * .5 - z * .30 + ro + 3.4 * e + x * l; rr = (rad(z) + dr) * g; P = np.stack([np.cos(a) * rr, np.sin(a) * rr, z], 1); sp, d = c3.p(P); ok = d > .9
        if not ok.all(): continue
        n0 = len(R.S); R.line(sp, np.minimum(w * c3.f / d, .7) * min(z0 / 1.2, 1), ('#FFFFFF', '#FFFFFF', '#FFE100', INK, '#00E0D0', '#FF2E63', '#FFFFFF', '#1B49FF')[ci] if bg != BLUE or ci != 7 else '#FFFFFF', 1., taper=.25, seed=j * .13); L.append((float(d.mean()) + .3, R.S.pop()))
    for j in range(int(70 * near)):                                     # 贴着他转的那圈乱线
        r = r_.uniform(1.25, 4.2); a = r_.uniform(0, 6.283) + 9 * e / r ** .5 + np.linspace(0, r_.uniform(.5, 1.7), 22); P = np.stack([np.cos(a) * r * (1 + .05 * np.sin(a * 7 + j)), np.sin(a) * r * (1 + .05 * np.sin(a * 5 + j)), np.full(22, .05)], 1); sp, d = c3.p(P); R.line(sp, r_.uniform(.03, .12) * c3.f / d.mean(), ('#FFFFFF', INK, '#FFFFFF', '#FF2E63', '#1B49FF', '#FF7A00', '#00C98D')[j % 7], 1., taper=.25, seed=j * .17); L.append((30., R.S.pop()))
    for j, (k, u, a0, hh, i, sg, sz) in enumerate(POP):
        z = TOPZ * ((hh + e * (.24 + .10 * u)) % 1); q = (j % 5) * 2 * math.pi / 5 + (u - .5) * .82; rr = (rad(z) + 1.1 * (u - .25) + .25 * math.sin(t * 3 + j)) * g; a = q - z * .30 + ro + 3.4 * e; p = np.array([math.cos(a) * rr, math.sin(a) * rr, z]); d = c3.D - z
        if d < .8: continue
        far = sz * c3.f / d < .9; T_ = (mini(R, i, 10, bk) if far else person(R, i, 10, 'scream' if j % 3 else 'grin', .9 if j % 3 else 0, 3, bk)) if k == 'kid' else (mini(R, i, 35, bk) if far else person(R, i, 35, 'scream', .9, 3, bk)) if k == 'man' else stoolT(R, bk) if k == 'stool' else cap(R, ('w', j % len(VCH), bk), lambda: han(R, VCH[j % len(VCH)], 0, 0, 2.2, 1, ('#FFFFFF', '#FFE100')[j % 2], keep=True, wt=.12)) if k == 'word' else cap(R, ('dish', j % 6), lambda: dish(R, j % 6, (0, 0), 1., 0)) if k == 'dish' else item(R, k, bk); b = a0 * 3 + sg * 5 * e; place3(L, c3, T_, p[None], np.array([[math.cos(b), math.sin(b)]]), np.array([sz * (.36 if k in ('kid', 'man') else .58 if k != 'stool' else .85) * min(z / 1.0, 1)]), 0, True)
    T_ = person(R, 16, 10, 'scream', .8 + .1 * (bk % 3), 1, bk); u = np.array([[.07 * math.sin(t * 31), 1.]]); place3(L, c3, T_, np.array([[0, -1.35, .0]]), u, np.array([.92 * (1 + .06 * kick(t, .08))]), 0); draw3(R, L); return (0, 0, 1, 0), bg
# ---------------- 倒带：吹出去的一样不少，全回来了 ----------------
RW0, RW1 = 198.30, 199.12
def rewind(R, t):
    x = ss(RW0, RW1, t); st = 193.35 + (177.30 - 193.35) * x ** .8; v = np.array([0, -2.2 * (1 - x) - .2 * x, 5.5 + 7.0 * x ** 1.4, 0, 0, .9 * (1 - x) ** 2, 0]); return roar(R, t, st, v)
