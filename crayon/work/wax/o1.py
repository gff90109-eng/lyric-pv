# -*- coding: utf-8 -*-
"""0–24.6 秒：画出他 → 他一吹，满圈人被卷走 → 一鼓一个砸回凳子 → 开场五字 → 围上来 → 主角出局（被涂掉）"""
import sys, os, math, json, zlib, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from song import K, S as SN, kick, snare, ss, out, bar, BEAT; from wax import *; from kid import *
hash_ = lambda q: zlib.crc32(q.encode())
def _load_words():
    with open(os.path.join(HERE, '..', 'lyrics', 'chars.json'), encoding='utf-8') as f:
        rows = json.load(f)
    local = os.path.join(HERE, '..', '..', 'mine', '文字.txt')
    if os.path.isfile(local):
        with open(local, encoding='utf-8-sig') as f:
            text = [''.join(line.split()) for line in f.read().splitlines()]
        if len(text) != len(rows):
            raise ValueError(f'请保留示例的 {len(rows)} 行文字，目前有 {len(text)} 行')
        for n, (line, row) in enumerate(zip(text, rows), 1):
            count = len(row['ch'])
            if len(line) != count:
                raise ValueError(f'第 {n} 行需要 {count} 个字，读到了 {len(line)} 个')
            row['text'] = line
            for item, char in zip(row['ch'], line):
                item[0] = char
    missing = sorted({c[0] for r in rows for c in r['ch']} - set(MED))
    if missing:
        raise ValueError('缺少这些字的笔画，请按 README 补字：' + ''.join(missing))
    return rows

LY = _load_words()
def CH(i):
    return [(c[0], c[1], c[2]) for c in LY[i]['ch']]

N = 16; HERO = N; FPS = 60; DUR = 25.2; TH = np.pi / 2 + 2 * np.pi * np.arange(N) / N + .10; AX, BY = 4.75, 1.85; HS = .74; HY = -.05
HIT = [10.97, 11.65, 11.99, 12.20, 12.33, 12.51, 12.84, 13.01, 13.19, 13.37, 13.47]; GO = [(0,), (8,), (4, 12), (14,), (6,), (2, 10), (13, 5), (9,), (1, 7), (11,), (3, 15)]; LAND = np.zeros(N); END = 13.71
for q, g in zip(HIT, GO): LAND[list(g)] = q
PAL = [('#0A5BFF', '#12266B', '#FFE3CF', '#1A1030', 2), ('#FF7A00', '#14305A', '#FFD0A0', '#3A1230', 1), ('#00A862', '#5A2BD6', '#FFE9D9', '#1A1030', 0), ('#B026FF', '#0A5BFF', '#FFC9A8', '#2A0A2E', 4), ('#FF4FA0', '#0B7A53', '#FFF0E2', '#7A1B00', 1), ('#00B8D9', '#D6006E', '#FFD3AE', '#1A1030', 5), ('#7BD100', '#7A1FD1', '#FFE3CF', '#1A1030', 3), ('#2A2AE0', '#FF7A00', '#FFC9A8', '#251040', 0)]
STY = [(*PAL[i % 8][:3], PAL[(i * 3 + 1) % 8][3], (2, 1, 0, 4, 5, 3, 2, 1, 4, 0, 5, 2, 1, 3, 4, 0)[i], INK) if i < 8 else (PAL[(i * 3 + 2) % 8][0], PAL[(i * 5) % 8][1], PAL[(i + 3) % 8][2], PAL[i % 8][3], (2, 1, 0, 4, 5, 3, 2, 1, 4, 0, 5, 2, 1, 3, 4, 0)[i], INK) for i in range(N)]; HSTY = ('#FFFFFF', '#E3182D', '#FFF6EE', '#E3182D', 0, '#C80F26')
rng = np.random.default_rng(4)
def slot(a, A=AX, B=BY):
    """椭圆上的位子和朝外的方向"""
    a = np.atleast_1d(a); p = np.stack([np.cos(a) * A, np.sin(a) * B], 1); d = np.stack([np.cos(a) / A, np.sin(a) / B], 1) + .35 * np.stack([np.cos(a), np.sin(a)], 1) / B; return p, d / np.linalg.norm(d, axis=1, keepdims=True)
def spin(t):
    """圈转了多少：一鼓推一把"""
    a = 0.
    for k, v in K:
        if 2.7 < k < min(t, 5.5): a += .19 * v * (1 - math.exp(-(t - k) * 5.5))
    return a
RHO = spin(6.); FA, FR0, FS = rng.uniform(0, 6.28, N), (np.arange(N) * .618) % 1, rng.uniform(.85, 1.35, N); FS[[3, 9, 14]] = 1.9
def omega(t): return 5.6 * ss(5.4, 7.0, t) + 2.8 * ss(8.1, 9.6, t)
_g = np.arange(5, 14, 1 / 240); _o = np.cumsum([omega(q) for q in _g]) / 240; PHI = lambda t: np.interp(t, _g, _o)
PRESS = (18.47, 19.15, 19.83, 20.31, 20.52, 20.86, 21.19, 21.88)
def sim():
    """整段算一遍"""
    p = os.path.join(HERE, '..', '..', '.cache', 'wax_o1.npz'); src = open(__file__).read(); src += open(os.path.join(HERE, 'kid.py')).read(); key = float(hash_(src[src.index('N = 16'):src.index('SIM = None')] + src[src.index('EDG ='):]))
    if os.path.exists(p):
        d = np.load(p)
        if float(d['key']) == key: return d
    dt = 1 / 480; sc = np.full(N + 1, .92); sc[HERO] = HS; P = np.zeros((N + 1, 12, 2)); HR_ = REST.copy(); HR_[[KL, KR], 1] = -.12; HR_[[FL, FR], 1] = -.68; HR_[[FL, FR], 0] = (-.2, .2); HR_[[HL, HR], 0] = (-.62, .62); HR_[[HL, HR], 1] = .05; S0, d = slot(TH); HO = np.array([0, HY - .55 * HS])
    P[:N] = pose(S0, d, sc[:N]); P[HERO] = HR_ * HS + HO; Q = P.copy(); nf = int(DUR * FPS) + 2; O = np.zeros((nf, N + 1, 12, 2), np.float32); C = np.zeros((nf, N + 1), np.float32); lnd = {}; lg = np.array([.6, .7, .6, 1.1, .9, 1.1, .9, 1.2, 1.4, 1.2, 1.4, .2]); LS, LD = slot(TH + RHO)
    for f in range(nf):
        for sub in range(8):
            t = f / FPS + sub * dt; T = np.zeros_like(P); KP = np.zeros((N + 1, 12)); W = np.zeros_like(P); KW = np.zeros((N + 1, 12)); dmp = np.full(N + 1, .16); S0, d = slot(TH + (spin(t) if t < END else RHO)); cl = np.zeros(N + 1)
            if t > 17.6:                                              # 全体翻个身，头朝里围过来；22.44 退开看热闹
                x = np.clip((t - 17.68 - np.arange(N) * .013) / .26, 0, 1); x = x * x * (3 - 2 * x); pr = sum(ss(q - .02, q + .10, t) for q in PRESS) / 8; bk = ss(22.42, 22.60, t); A2, B2 = 8.0 - 2.75 * pr * (1 - bk) + 1.5 * bk, 4.95 - 1.85 * pr * (1 - bk) + .25 * bk; S2, _ = slot(TH + RHO, A2, B2); S0 = S0 + (S2 - S0) * x[:, None]; b = np.arctan2(d[:, 1], d[:, 0]) + np.pi * x; d = np.stack([np.cos(b), np.sin(b)], 1); sc[:N] = .92 + pr * (1 - bk) * .42
            T[:N] = pose(S0, d, sc[:N]); U = 0.; free = (t > 5.51 + .02 * np.arange(N)) & (t < LAND); KP[:N] = np.array([95, 130, 260, 70, 420, 70, 420, 90, 90, 90, 90, 6000.])
            if t < 5.9: U = 24 * ss(2.95, 4.4, t) * (.5 + .8 * kick(t, .16)); KP[:N, [HEAD, CHEST, KL, FL, KR, FR]] *= 1 - .88 * ss(3., 5.0, t); cl[:N] = .3
            if 15.0 < t < 17.6:
                for q, sg in ((15.02, 1), (15.62, -1), (16.34, 1), (17.36, -1)): U += sg * 30 * math.exp(-max(t - q, 0) / .15) * (t > q)
            r = np.linalg.norm(P[:N], axis=2, keepdims=True) + .3; tg = np.stack([-P[:N, :, 1], P[:N, :, 0]], -1) / r; ns = np.sin(P[:N, :, :1] * 2.1 + t * 17) * np.cos(P[:N, :, 1:] * 1.7 - t * 13); W[:N] = tg * U * (1 + .35 * ns) + P[:N] / r * U * .22; KW[:N] = 5.5 * lg * (abs(U) > .05)
            for i in range(N):
                if free[i]:
                    ang = TH[i] + spin(t) + PHI(t) * (.80 + .16 * FR0[i]); u_ = ss(5.5, 6.5, t); a_ = AX + u_ * (1.6 + 5.0 * FR0[i] + .8 * math.sin(t * 2.3 + FA[i]) - AX) - .5 * kick(t, .15); b_ = BY + u_ * (.9 + 2.5 * FR0[i] + .5 * math.sin(t * 2.3 + FA[i]) - BY) - .3 * kick(t, .15); sc[i] = .92 + (FS[i] - .92) * ss(5.6, 6.8, t); T[i, ST] = (math.cos(ang) * a_, math.sin(ang) * b_); KP[i] = 0; KP[i, ST] = 900; cl[i] = .5; tl = LAND[i] - .22; sv = (P[i, ST] - Q[i, ST]) / dt; o = P[i, ST] / (np.linalg.norm(P[i, ST]) + .4); tt = np.array([-o[1], o[0]]); W[i] = sv + (tt * 7 + o * 11) * (1 + .5 * ns[i]); KW[i] = 10 * lg
                    if t > tl:
                        if i not in lnd: lnd[i] = (P[i, ST].copy(), sc[i])
                        x = np.clip((t - tl) / .22, 0, 1) ** 2.2; P[i, ST] = lnd[i][0] + (LS[i] - lnd[i][0]) * x; Q[i, ST] = P[i, ST]; sc[i] = lnd[i][1] + (.92 - lnd[i][1]) * x; KP[i, ST] = 0
                elif t > LAND[i] and t < 17.6: T[i:i + 1] = pose(LS[i:i + 1], LD[i:i + 1], sc[i:i + 1]); KP[i, :ST] *= 1 + 2.4 * math.exp(-(t - LAND[i]) / .12)
            bl = ss(2.40, 2.75, t) * (1 - ss(2.786, 2.85, t)); T[HERO] = HR_ * HS + HO; T[HERO, HEAD] += [0, -.12 * bl]; T[HERO, [HL, HR]] += np.array([[-.05, .62], [.05, .62]]) * HS * (ss(2.7, 2.9, t) * (1 - ss(10.9, 11.2, t))); KP[HERO] = 260; dmp[HERO] = .2; W[HERO] = [4 * math.sin(t * 9), 0]; KW[HERO] = 2. * lg * ss(2.8, 3.2, t) * (1 - ss(13.4, 13.9, t)); KP[HERO, ST] = 6000
            sq = sum(math.exp(-(t - q) / .09) for q in PRESS if t > q); T[HERO] = (T[HERO] - HO) * [1 - .10 * sq, 1 - .10 * sq] + HO
            if t > 23.2: q = 1.5 * ss(23.2, 23.42, t); T[HERO] = (T[HERO] - [0, -1.]) @ np.array([[math.cos(q), -math.sin(q)], [math.sin(q), math.cos(q)]]) + [-.9 * q / 1.5, -.62]
            step(P, Q, T, KP, W, KW, sc, EDG, LEN, dt, dmp, .9, cl)
        O[f] = P; C[f] = sc
    np.savez(p, P=O, C=C, key=key); return np.load(p)
SIM = None; STY = [Sty(q, i) for i, q in enumerate(STY)]; HSTY = Sty(HSTY, -1)
def at(t):
    global SIM
    if SIM is None: d = sim(); SIM = (d['P'], d['C'])
    f = min(max(t * FPS, 0), len(SIM[0]) - 2); i = int(f); e = f - i; return SIM[0][i] * (1 - e) + SIM[0][i + 1] * e, (SIM[0][i + 1] - SIM[0][i]) * FPS, SIM[1][i]
# ---------- 被卷进来的东西：整首歌里要出现的都先转一圈 ----------
def thing(R, k, x, y, a, s):
    c, n = math.cos(a), math.sin(a); M = np.array([[c, n], [-n, c]]) * s; g = lambda *P: np.array(P, float) @ M + [x, y]; w = .10 * s; L = lambda P, col, ww=1.6, sm=False: R.line(smooth(g(*P), 5) if sm else g(*P), w * ww, col, 1., jit=.012 * s); F = lambda P, col, an=.7: (R.fill(g(*P), col, w=w * 1.7, gap=.5, pr=.95, ang=an + a, ov=.02 * s), ring(R, np.vstack([np.linspace(g(P[i])[0], g(P[(i + 1) % len(P)])[0], 4)[:-1] for i in range(len(P))]), w * .9, INK, 1, .012 * s)); E = lambda cx, cy, r, col: (R.fill(ell(g((cx, cy))[0], r * s, r * s), col, w=w * 1.7, gap=.5, pr=.95), ring(R, ell(g((cx, cy))[0], r * s, r * s), w * .9, INK, 1, .012 * s))
    if k == 'sun': E(0, 0, .62, '#FFC800'); [L([(math.cos(q) * .8, math.sin(q) * .8), (math.cos(q) * 1.25, math.sin(q) * 1.25)], '#FF7A00', 2.) for q in np.linspace(0, 6.28, 11)[:-1]]
    elif k == 'school': F([(-1.3, -.8), (1.3, -.8), (1.3, .5), (-1.3, .5)], '#FFFFFF'); F([(-1.5, .5), (1.5, .5), (0, 1.25)], '#FF2E63'); F([(-.28, -.8), (.28, -.8), (.28, -.05), (-.28, -.05)], '#0A5BFF'); [F([(q - .2, -.2), (q + .2, -.2), (q + .2, .2), (q - .2, .2)], '#00B8D9') for q in (-.8, .8)]; L([(0, 1.25), (0, 2.)], INK); F([(0, 2.), (.6, 1.8), (0, 1.6)], '#FF2E63')
    elif k == 'robot': F([(-.5, -.5), (.5, -.5), (.5, .4), (-.5, .4)], '#00B8D9'); F([(-.38, .45), (.38, .45), (.38, 1.), (-.38, 1.)], '#C9D6E8'); E(-.17, .75, .1, '#FF2E63'); E(.17, .75, .1, '#FF2E63'); L([(-.5, .2), (-.95, -.2)], INK, 2); L([(.5, .2), (.95, .5)], INK, 2); L([(-.25, -.5), (-.25, -1.)], INK, 2.4); L([(.25, -.5), (.25, -1.)], INK, 2.4)
    elif k == 'bottle': F([(-.3, -1.), (.3, -1.), (.3, .1), (.12, .4), (.12, .95), (-.12, .95), (-.12, .4), (-.3, .1)], '#00A862'); F([(-.28, -.6), (.28, -.6), (.28, -.15), (-.28, -.15)], '#FFFFFF')
    elif k == 'clock': E(0, 0, .8, '#FFFFFF'); L([(0, 0), (.02, .55)], '#E3182D', 2); L([(0, 0), (.4, -.1)], INK, 2); [L([(math.cos(q) * .6, math.sin(q) * .6), (math.cos(q) * .72, math.sin(q) * .72)], INK) for q in np.linspace(0, 6.28, 13)[:-1]]
    elif k == 'car': F([(-1.1, -.35), (1.1, -.35), (1.05, .1), (.55, .15), (.3, .6), (-.45, .6), (-.7, .15), (-1.1, .1)], '#7A1FD1'); E(-.6, -.42, .24, '#FFFFFF'); E(.6, -.42, .24, '#FFFFFF')
    elif k == 'bag': F([(-.6, -.7), (.6, -.7), (.6, .45), (.35, .7), (-.35, .7), (-.6, .45)], '#FF5A1F'); L([(-.6, -.02), (.6, -.02)], INK); F([(-.32, -.5), (.32, -.5), (.32, -.12), (-.32, -.12)], '#FFC800')
    elif k == 'tree': F([(-.16, -1.1), (.16, -1.1), (.12, 0), (-.12, 0)], '#B026FF'); E(0, .45, .78, '#00A862')
    elif k == 'plane': F([(-1.2, 0), (1.2, .55), (-.2, -.45)], '#FFFFFF'); L([(-.75, -.1), (1.2, .55)], INK, 1.)
    elif k == 'ball': E(0, 0, .5, '#FF2E63'); L([(-.45, .1), (0, .22), (.45, .1)], '#FFFFFF', 1.4, True); L([(-.4, -.2), (0, -.05), (.4, -.2)], '#FFFFFF', 1.4, True)
TH2 = [('school', -6.6, 3.2, .1, 1.15), ('sun', 7.2, 3.6, 0, 1.15), ('tree', 7.9, -.4, 0, 1.2), ('tree', -8.2, -.6, 0, 1.2), ('robot', 6.6, -3.5, .3, 1.0), ('bottle', -6.4, -3.5, -.3, 1.0), ('clock', 3.6, 4.3, 0, .8), ('car', -3.2, -4.6, .1, .9), ('bag', 3.4, -4.6, .3, .9), ('plane', -3.2, 4.5, .3, .9), ('ball', 8.2, -3.8, 0, 1.0), ('ball', -8.3, 1.4, 0, .7)]
def things(R, t):
    e = ss(5.5, 6.6, t); ph = PHI(t) * .8 if t > 5.4 else 0.
    for i, (k, x, y, a, s) in enumerate(TH2):
        r, q = math.hypot(x, y), math.atan2(y, x); wob = ss(3., 5., t) * .12 * math.sin(t * 11 + i); lt = 13.71
        r2 = r + e * (2.4 + 4.6 * ((i * .37) % 1) - r + .9 * math.sin(t * 1.9 + i)); q2 = q + ph * (.9 + .15 * ((i * .61) % 1)); s2 = s * (1 + .4 * e * math.sin(i * 2.1 + t * 1.3)); b = ss(10.7, 11.6, t)
        if b > 0: r2 = r2 * (1 - b) + (r2 + 13) * b
        if t > 11.7: continue
        thing(R, k, r2 * math.cos(q2), r2 * math.sin(q2) * (1 - .38 * e), a + wob + e * ph * 1.3, s2)
def ribbons(R, t, front):
    """风：一大团发疯的乱涂，从他嘴里转出来。front=False 垫在人后面的粗笔，True 甩在人前面的细笔"""
    if not 2.786 < t < 13.4: return
    r_ = np.random.default_rng(77 + front); k = t - 2.786; ph = PHI(t) * 1.25 + 7 * (1 - math.exp(-k * 1.5)) + 1.6 * k; up = min(.55 + .10 * k + .45 * ss(5.5, 6.5, t) + .5 * ss(8.1, 9., t), 1.6) * (1 - ss(11., 13.3, t)); n = int((26 if front else 44) * min(up, 1)); g = 1 - math.exp(-k * 5.5)
    wh = np.array(['#FFFFFF', '#FFFFFF', '#FFFFFF', '#1A1030', '#FFE600', '#00E0D0', '#FF2E63', '#1B49FF'])
    for j in range(n):
        q, w, ln, lp, c, p0, dr = r_.random(), r_.uniform(.10, .40), r_.uniform(.9, 3.6), r_.uniform(3, 9), r_.integers(8), r_.uniform(0, 6.28), r_.uniform(.5, 1.1)
        cyc = (k * dr * .55 + q) % 1; rm = (.6 + 9. * cyc) * g; w = w * (.45 if front else 1.) * (.4 + .85 * cyc) * up; x = np.linspace(0, 1, 54); a = p0 + ph * (1.25 - .35 * cyc) - (1 - x) * ln; r = rm * (.80 + .20 * x); lo = (.10 + .16 * cyc) * (1.6 if front else 1.); a2 = x * ln * lp + p0 + bk_(t) * .7
        P = np.stack([np.cos(a) * r * 1.12 + np.cos(a2) * lo * 1.4, np.sin(a) * r * .72 + np.sin(a2) * lo], 1); R.line(P, w, wh[c], .95, taper=.2, seed=j * .13, op=min(cyc * 8, 1) * min((1 - cyc) * 8, 1))
bk_ = lambda t: math.floor(t * 24)
def crumbs(R, p, k, s=1., c='#FFFFFF', sd=0):
    """砸下去溅出来的蜡渣"""
    if not 0 <= k < .30: return
    r_ = np.random.default_rng(sd); e = 1 - (1 - k / .30) ** 3
    for a in np.linspace(0, 6.28, 15)[:-1] + r_.random() * 2: l = r_.uniform(.7, 1.5) * s; u = np.array([math.cos(a), math.sin(a)]); R.line([p + u * l * (.35 + .65 * e), p + u * l * (.35 + .65 * e + .30 * (1 - e))], .13 * s * (1 - .7 * e), c, 1.1)
def twist(t, t0, sg=1):
    """字被风扯散：每一笔各飞各的，像绳子一样甩（不整个拧，整个拧会转成卍的样子）"""
    k = max(t - t0, 0)
    def f(P, i):
        x = np.linspace(0, 1, len(P))[:, None]; q = np.clip(k * 2.3 - (.18 * (i * .618 % 1) + .22 * x), 0, None); a = 1.1 + i * 2.4; d = np.array([math.cos(a) * 1.5, math.sin(a)]); n = np.array([-d[1], d[0]]); return P + d * q ** 1.8 * 9 + n * np.sin(x * 7 + k * 26 + i) * np.minimum(q * 1.6, .9)
    return f if k > 0 else None
def big(R, ch, t, t0, c, sz=7.6):
    if not t0 - .03 < t < t0 + 1.14: return
    k = t - t0; p = min((k + .03) / .24, 1); z = 1 + .16 * math.exp(-k / .06) if p >= 1 else 1.; R_ = R.rng.normal(size=2) * .02; han(R, ch, *R_, sz * z, p, c, warp=twist(t, t0 + .62), wt=.128, wild=1.2, keep=True)
HC = np.array([0., HY - .55 * HS + 2. * HS]); HRR = .62 * HS * 1.06
NEWKID = False
def head0(R, t):
    """开头：一根红线把他画出来"""
    P, V, C = at(t); c = HC; r = HRR; w = .085 * HS; p1 = ss(.08, .82, t); a = np.linspace(0, 1, 90); q = np.pi * .62 + a * np.pi * 2 * 2.12; rr = r * (1.04 - .05 * a + .02 * np.sin(a * 23)); L = np.stack([c[0] + np.cos(q) * rr, c[1] + np.sin(q) * rr * .96], 1); u = np.array([0, 1.]);
    if t > 2.12: R.fill(ell(c, r, r * .95), HSTY[2], w=w * 2, gap=.5, pr=.95, b=ss(2.12, 2.36, t), ov=0)
    R.line(L, w * 1.05, '#E3182D', 1., b=p1, seed=.3)
    for tt, x in ((1.10, -.38), (1.30, .38)):
        if t > tt: k = 1 + 1.4 * math.exp(-(t - tt) / .035); e = np.array([x * r, .16 * r]) + c; R.line([e, e + [.004, .006]], .30 * r * k, '#E3182D' if False else INK, 1.3)
    if NEWKID and t > 1.42:                                             # 片尾：另一个小孩，刘海、两根辫子
        x = ss(1.44, 2.14, t) if t < 2.14 else 1.; z = np.linspace(0, 1, 30); X = -.95 + 1.90 * z; g = lambda a, b: np.stack([c[0] + np.asarray(a) * r, c[1] + np.asarray(b) * r], 1); up = np.arange(30) % 2 > 0; R.line(g(X, np.where(up, np.sqrt(np.maximum(1 - X ** 2, 0)) + .12, .40 + .06 * np.sin(z * 31))), w * 1.35, '#E3182D', 1.1, b=min(x * 2.2, 1), jit=.008, seed=.6)
        for sg, x0 in ((-1, .45), (1, .72)):
            b = float(np.clip((x - x0) / .27, 0, 1))
            if b > 0: C_ = smooth(np.array([(.90, .46), (1.28, .66), (1.62, .38), (1.74, -.12), (1.70, -.62)]), 9); d = np.gradient(C_, axis=0); d = d / np.linalg.norm(d, axis=1, keepdims=True); n = len(C_); k = np.linspace(0, 1, n); am = (.07 + .30 * np.sin(np.pi * np.clip(k * .86 + .06, 0, 1)) ** .8) * np.where(np.arange(n) % 2, 1, -1); Q = C_ + np.stack([-d[:, 1], d[:, 0]], 1) * am[:, None]; R.line(g(sg * Q[:, 0], Q[:, 1]), w * 1.35, '#E3182D', 1.1, b=b, jit=.008, seed=.6)
        return
    if t > 1.42: x = ss(1.44, 2.14, t); z = np.linspace(0, 1, 24); H = np.stack([c[0] + (-1.02 + 2.04 * z) * r, c[1] + (np.where(np.arange(24) % 2, 1.62, .62) - 1.1 * (2 * z - 1) ** 2 * .75 + .12 * np.sin(z * 40)) * r], 1); R.line(H, w * 1.45, '#E3182D', 1.1, b=x, jit=.010, seed=.6)
LS_, LD_ = slot(TH + RHO)
def scene(R, t):
    P, V, C = at(t); bk = math.floor(t * 12); R.boil(bk * 131 + 5); fl = [(2.786, '#0AA5FF', .5), (5.51, '#FF2F86', -.6), (8.244, '#00C98D', .9), (10.97, '#FFD400', -.35), (18.47, '#FF5A1F', .7), (20.31, '#FF2F6E', -.8), (22.44, '#FFD400', .2)]; bg = '#FFFDF6'
    # ---- 镜头 ----
    z = 6.4; cx, cy, ro = 0., HC[1] + .10, 0.
    if t < 2.786: z = 6.6 - .9 * ss(0, 1.4, t) + 1.4 * ss(2.3, 2.77, t); cx = .16 * math.cos(1.95 + 13.3 * ss(.08, .82, t)) * (1 - ss(.7, 1.05, t)) + .1 * (ss(1.44, 2.14, t) * 2 - 1) * ss(1.3, 1.5, t) * (1 - ss(2.1, 2.3, t)); cy = HC[1] + .05 + .10 * ss(1.4, 1.6, t) * (1 - ss(2.1, 2.3, t))
    else:
        x = 1 - math.exp(-(t - 2.786) * 7.5); z = math.exp(math.log(7.1) * (1 - x) + math.log(.90) * x); cy = (HC[1] + .05) * (1 - x); ro = .5 * math.exp(-(t - 2.786) * 5)
        if t > 5.4: z *= 1 - .10 * ss(5.5, 7., t) * (1 - ss(10.7, 10.97, t)); ro += .22 * math.sin((t - 5.5) * 1.1) * ss(5.5, 6.5, t) * (1 - ss(10.4, 10.97, t))
        if t > 13.6: z *= 1 + .55 * ss(13.68, 13.80, t) + .10 * ss(13.8, 15, t) - .55 * ss(14.85, 15.05, t)
        if t > 17.6: z *= 1 + .05 * ss(17.7, 18., t) + .55 * ss(18.4, 22.3, t) ** 1.3 - .60 * ss(22.42, 22.52, t)
    kk = kick(t, .07); z *= 1 + .035 * kk * (t > 2.8); sh = R.rng.normal(size=2) * .035 * (kick(t, .06) + .8 * snare(t, .05)) * (t > 2.8) / z; cx += sh[0]; cy += sh[1]; cam = (cx, cy, z, ro)
    # ---- 底色：一把涂满 ----
    for i, (t0, c, a) in enumerate(fl):
        if t >= t0 - .02:
            p = min((t - t0 + .02) / .20, 1)
            if i + 1 < len(fl) and t > fl[i + 1][0] + .2: bg = c; continue
            c2 = (min(z, .84) if t < 14 else z / (1 + .035 * kk))
            if t > t0 + .16: flood(R, c, min((t - t0 - .16) / .30, 1), a + 1.25, seed=30 + i, w=1.5, pr=.95, cam=(cx - sh[0], cy - sh[1], c2, 0))
            flood(R, c, p, a, seed=10 + i, cam=(cx - sh[0], cy - sh[1], min(z, .84) if t < 14 else z / (1 + .035 * kk), 0)); R.bg = c
    if t < 2.786:
        head0(R, t); c = HC; r = HRR
        if t > 2.42: q = 1 if t > 2.62 else .55; j = 1 + .25 * math.exp(-((t - 2.45) % .2) / .04);
        if t > 2.42: [R.fill(ell(c + [x * r, -.28 * r], .34 * r * q * j, .30 * r * q * j), '#FF3D7A', w=.10, gap=.6, pr=.9, ang=1.1) for x in (-.80, .80)]; R.line(ell(c + [0, -.46 * r], .07 * r, .07 * r), .07, '#E3182D', 1.1)
        return cam, bg
    mk = len(R.S); things(R, t); ribbons(R, t, False)
    od = list(range(N)); od.sort(key=lambda i: C[i])
    for i in od:
        fly = 5.5 < t < LAND[i]; sit = t > LAND[i]; lk = -P[i, HEAD] / (np.linalg.norm(P[i, HEAD]) + 1e-6); gp = 0.; md = 'flat'; ey = 1.
        if t < 5.51: gp = ss(3.1, 4.4, t) * (.45 + .5 * kick(t, .2)); lk = lk * 1.
        elif fly: gp = 1.; ey = 1.25; md = 'scream'
        elif t < 13.71: gp = .5 * math.exp(-(t - LAND[i]) / .2)
        elif t < 17.7: md = 'grin'; gp = 0.; ey = 1.05
        else: md = 'grin'; gp = 0 if t < 19.8 else (.75 * (.35 + .65 * kick(t, .16)) if (i + int(t / BEAT)) % 2 else 0.); ey = 1.1
        kid(R, P[i], V[i] * (1 if not sit or t < LAND[i] + .3 or t > 15 else .3), STY[i], C[i] / .92, md, lk, gp, 0., ey, hs=1.05)
    ribbons(R, t, True)
    for i in range(N): crumbs(R, LS_[i], t - LAND[i], 1.1, '#FFFFFF', i)
    # ---- 他 ----
    gp = (ss(2.786, 2.82, t) * (1 - ss(10.9, 11.1, t))) * (.85 + .15 * math.sin(t * 40)); lk = (0, 0) if t < 13.7 else (math.sin(t * 3.) * .9, .2); H = P[HERO].copy()
    if t < 24.05: kid(R, H, V[HERO] * .5, HSTY, HS, 'flat', lk, gp, 0, 1.15 if t > 13.7 else .9, stool=False, hs=1.06)
    for ch, t0, c in (('大', 2.786, INK), ('风', 5.51, INK), ('吹', 8.244, INK)): big(R, ch, t, t0, c)
    # ---- 歌词 ----
    if 14.9 < t < 18.9:
        n0 = len(R.S)
        for j, (ch, a, b) in enumerate(CH(0)):
            nx = CH(0)[j + 1][1] if j < 4 else 18.9
            if a - .02 < t < nx + .02: k = t - a; of = ss(18.38, 18.60, t) if j == 4 else 0; han(R, ch, (0, 0, .35, 0, .1)[j], (-.1, -.1, -.1, -.1, -.1)[j] + of * 9, (4.4 if j < 4 else 6.0) * (1 + .35 * math.exp(-max(k - .08, 0) / .06) * (k > .08)), min((k + .02) / .13, 1), INK, rot=.09 * math.sin(j * 2.9), seed=j, wild=1.25, wt=.12)
        if t < 18.6: kid(R, H, V[HERO] * .5, HSTY, HS, 'flat', lk, gp, 0, 1.3, stool=False, hs=1.06)
    if t > 22.3: blame(R, t, cam)
    return cam, bg
def _mess(seed, n, r0, r1, c, sq=.8):
    r_ = np.random.default_rng(seed); a = np.cumsum(r_.uniform(2.2, 4.0, n)); g = np.linspace(0, 1, n); rad = r0 + (r1 - r0) * (.25 + .75 * g) * (.55 + .45 * r_.random(n)); return smooth(np.stack([c[0] + np.cos(a) * rad, c[1] + np.sin(a) * rad * sq], 1), 5)
MESS = _mess(3, 130, .3, 1.95, (-.12, -.25), .95)
def blame(R, t, cam):
    """主角出局：一支大蜡笔把他涂掉，涂到笔折断"""
    x, y, z, r = cam; C1 = '#0A3CFF'; tip = None
    for t0, X, sd in ((22.82, [[-1.45, 1.15], [1.35, -1.55]], .4), (23.04, [[1.45, 1.1], [-1.45, -1.5]], .5)):
        p = ss(t0, t0 + .12, t); X = np.array(X)
        if p > 0: q = np.linspace(0, 1, 14)[:, None]; L = X[0] + (X[1] - X[0]) * q; [R.line(L + R.rng.normal(size=2) * .03, .22, C1, 1.25, b=p, jit=.018, seed=sd + e) for e in (0, .07)]; tip = X[0] + (X[1] - X[0]) * p
    prog = np.interp(t, [23.25, 23.40, 23.74, 24.60], [0, .06, .22, 1.])
    if t > 23.25: R.line(MESS, .24, C1, 1.3, b=prog, seed=.8, h=1.5); tip = MESS[min(int(prog * (len(MESS) - 1)), len(MESS) - 1)] if t > 23.4 else tip
    e = ss(22.40, 22.82, t); far = np.array([3.2, 3.4]) * (1 - e) + np.array([-1.45, 1.15]) * e; tip = far if tip is None else tip; a = 1.0 + .14 * math.sin(t * 29) + .10 * (tip[0] if t > 23.3 else 0)
    if t < 24.60: crayon(R, tip, a, C1, .95)
    else:
        k = t - 24.60; u = np.array([math.cos(1.05), math.sin(1.05)]); p = MESS[-1]; g = np.array([0, -9.]) * k * k; crayon(R, p + u * 1.9 + np.array([5.5, 6.]) * k + g, 1.05 - 9 * k, C1, .95, (1.95, 4.2)); crayon(R, p + np.array([-4.5, 4.5]) * k + g, 1.05 + 11 * k, C1, .95, (0, 1.95)); crumbs(R, p + u * 1.8, k, 1.5, C1, 5)
    for j, (ch, a, b) in enumerate(CH(1)):
        if t < a - .02: continue
        k = t - a; w = (-5.2, -2.75, 2.75, 5.2)[j]; s = 2.6 * (1 + .25 * math.exp(-max(k - .1, 0) / .06) * (k > .1)); ro = {2: -.38 * ss(23.26, 23.36, t) * (1 + .5 * math.exp(-max(t - 23.36, 0) / .07) * math.cos(max(t - 23.36, 0) * 40))}.get(j, 0.); yy = {2: -.5 * ss(23.3, 23.45, t), 3: 0}.get(j, 0.); han(R, ch, x + w / z, y + (yy + .1) / z, s / z, min((k + .02) / .16, 1), '#FFFFFF', '#E3182D', rot=ro, w=.14, uw=.225)
def crayon(R, p, a, c, s=1., cut=(0, 4.2)):
    """一支蜡笔，p 笔尖，a 笔身方向；cut：只留笔身的哪一截（折断用）"""
    u = np.array([math.cos(a), math.sin(a)]); v = np.array([-u[1], u[0]]); o = cut[0]; g = lambda *Q: np.array([np.asarray(p) + (u * (x - o) + v * y) * s for x, y in Q]); w = .09 * s; lo, hi = cut; H = lambda x0, x1, h, col, an: R.fill(g((x0, -h), (x0, h), (x1, h), (x1, -h)), col, w=w * 1.8, gap=.45, pr=1.2, ov=0, ang=a + an) if x1 > x0 + .02 else None
    if lo < .4: R.fill(g((0, -.10), (0, .10), (.45, .30), (.45, -.30)), c, w=w * 1.6, gap=.45, pr=1.2, ov=0)
    H(max(.45, lo), hi, .34, c, .2); H(max(.75, lo), min(3.7, hi), .35, '#FFFFFF', 1.2)
    for x in (.95, 3.45):
        if lo < x < hi: R.line(g((x, -.34), (x, .34)), w * 1.4, c, 1.1)
    q = [(x, y) for x, y in ((1.3, -.1), (1.7, .14), (2.1, -.12), (2.5, .14), (2.9, -.1)) if lo < x < hi]
    if len(q) > 1: R.line(smooth(g(*q), 4), w * 1.3, c, 1.1)
    K_ = [(0, -.10), (0, .10), (.45, .34)] if lo < .4 else [(lo, -.34), (lo + .12, -.1), (lo - .05, .12), (lo, .34)]; J = [(hi, .34), (hi - .1, .1), (hi + .08, -.12), (hi, -.34)] if hi < 4 else [(hi, .34), (hi, -.34)]; Q = g(*K_, *J, *([(.45, -.34)] if lo < .4 else [])); ring(R, np.vstack([np.linspace(Q[i], Q[(i + 1) % len(Q)], 5)[:-1] for i in range(len(Q))]), w, INK, 1, .01)
