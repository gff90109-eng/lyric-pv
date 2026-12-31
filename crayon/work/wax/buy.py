# -*- coding: utf-8 -*-
"""114.5–119.6 秒：她把自己拆了给他做玩具。
还是那一根线。木马，他摇头；飞机，他摇头；线快没了，只剩牵着他的那只手，做成一把凳子——他松开手去接"""
from one import *; from one import _st; from o5 import hero, stand, stool1, SPd, C21, C22, PAPER
B0, B1 = 114.45, 119.05; HG, PG, SG, AG = C22[3], C22[4], C22[5], C22[6]; GND = -4.05
HRS = np.array([(1.95, -1.25), (1.05, -1.92), (0, -2.12), (-1.05, -1.92), (-1.95, -1.25), (-1.45, -1.70), (-1.02, -1.80), (-1.02, -.75), (-1.18, -.05), (-1.32, .55), (-1.42, .92), (-1.85, .70), (-2.22, .62), (-2.42, .86), (-2.22, 1.15), (-1.85, 1.50), (-1.55, 1.82), (-1.42, 2.30), (-1.22, 1.86), (-.90, 1.82), (-1.02, 1.50), (-.66, 1.42), (-.80, 1.10), (-.46, .98), (-.56, .68), (-.20, .42), (.20, .34), (.70, .44), (1.10, .55), (1.45, .30), (1.62, .10), (2.05, .42), (2.45, .05), (2.42, -.55), (2.10, -.95), (2.05, -.40), (1.62, -.15), (1.38, -.75), (1.42, -1.62), (1.06, -1.78), (.92, -.92), (.55, -.50), (0, -.58), (-.48, -.48), (-.62, -.95), (-.66, -1.86)])
PLN = np.array([(2.35, .30), (1.3, -.38), (.2, -.62), (-1.0, -.58), (-1.75, -.18), (-1.98, .05), (-2.30, .62), (-2.22, 1.18), (-1.98, 1.10), (-1.94, .50), (-2.00, .05), (-1.72, -.45), (-1.80, -1.05), (-2.06, -1.05), (-2.12, -.50), (-1.98, .05), (-1.62, .40), (-.95, .50), (-.72, 1.02), (-.22, 1.18), (.22, .95), (.32, .48), (1.2, .46), (1.72, .62), (1.95, 1.45), (2.45, 1.58), (2.40, .85), (2.30, .32), (1.6, .10), (.75, .02), (1.15, -.95), (1.45, -1.75), (.85, -1.85), (.15, -1.0), (-.35, .0), (.1, .12), (.6, .04)])
TOYS = [(HG, smooth(HRS, 6) * [1.12, 1.12] + [4.05, -1.62]), (PG, smooth(PLN, 6) * [1.30, 1.20] + [4.05, -1.05]), (SG, SPd * 3.5 + [4.3, -1.7])]; SC, SSZ = np.array([4.3, -1.7]), 3.5
# 老了：同一幅画，小了，头低下去，头发也不怎么飘了

def _old():
    q = MM.copy(); x, y = q[:, 0], q[:, 1]; w = np.clip((y - .8) / 1.2, 0, 1) * np.clip((x - .8) / .6, 0, 1); a = .34 * w; dx, dy = x - 2.6, y - .7; q = np.stack([2.6 + dx * np.cos(a) - dy * np.sin(a), .7 + dx * np.sin(a) + dy * np.cos(a)], 1); return (q - q[0]) * [.41, .44]
OLDM = _old()
def grip1(t): pull = sum(out(q, q + .22, t, 3) for q in C22[:3]); return np.array([-2.95 - 1.0 + .40 * pull, -2.62])
LEFT = [(HG, .64), (PG, .36), (SG, .13), (AG + .02, 0.)]                          # 每做一样，她还剩多少
def kept(t): return [1.] [0] if t < HG else [v for q, v in LEFT if t >= q][-1]
def tgt(t):
    H = grip1(t); q = OLDM.copy(); x, y = q[:, 0], q[:, 1]; f = np.clip((x - 2.4) / 3, 0, 1); q[:, 1] += f * (.10 * np.sin(x * 3.2 - t * 6)); q[:, 1] += .05 * math.sin(t * 9) * np.clip(x / 3, 0, 1); q = q + H; m = kept(t)
    if m >= 1: return rs(q), 7., .55
    k = [s for a, s in TOYS if t >= a][-1]; e = t - [a for a, s in TOYS if t >= a][-1]; a_ = .10 * math.sin(e * 9) * math.exp(-e * 1.2) * (t < SG); c = k.mean(0); d = k - c; k = c + np.stack([d[:, 0] * math.cos(a_) - d[:, 1] * math.sin(a_), d[:, 0] * math.sin(a_) + d[:, 1] * math.cos(a_)], 1)
    if m <= 0: return rs(k), 9., .7
    n = max(int(N1 * m), 2); A = q[:n]; p0, p1 = A[-1], k[0]; L = smooth(np.array([p0, (p0 + p1) / 2 + [0, -.5], p1]), 14)[1:-1]; ha = max(int(N1 * m * (.55 + .45 * m)), 40); return np.vstack([rs(A, ha), rs(np.vstack([L, k]), N1 - ha)]), 7.5, .55
SW2 = [(HG, .30), (PG, .26), (SG, .22), (AG + .02, .08)]
_LB = None
def simb():
    global _LB
    if _LB is not None: return _LB
    p = os.path.join(HERE, '..', '..', '.cache', 'buyline.npz'); key = float(hash_(open(os.path.join(HERE, 'buy.py'), encoding='utf-8').read().split('# ---------- 画')[0] + open(os.path.join(HERE, 'one.py'), encoding='utf-8').read().split('MM = rs(mum())')[0]))
    if os.path.exists(p):
        d = np.load(p)
        if float(d['key']) == key: _LB = d['P']; return _LB
    P = tgt(B0)[0]; V = np.zeros_like(P); O = []; hold = P.copy(); on = np.ones(N1, bool)
    for f in range(int((B1 - B0) * 60) + 2):
        O.append(P.astype(np.float32).copy())
        for s in range(8):
            t = B0 + f / 60 + s * DT; T, fr, z = tgt(t); k, c = (2 * math.pi * fr) ** 2, 4 * math.pi * fr * z; sw = [(q, d) for q, d in SW2 if q <= t]
            if sw and t < sw[-1][0] + sw[-1][1] + .07: w_ = np.clip((t - sw[-1][0] - (1 - UU) * sw[-1][1]) / .07, 0, 1)[:, None]; w_ = w_ * w_ * (3 - 2 * w_); TT = hold * (1 - w_) + T * w_
            else: TT = T; hold = T.copy()
            _st(P, V, TT, on, k, c, 0., 14000., DT)
    _LB = np.array(O); np.savez(p, P=_LB, key=key); return _LB
def lineb(t): L = simb(); f = min(max((t - B0) * 60, 0), len(L) - 1.001); i = int(f); return L[i] * (1 - f + i) + L[i + 1] * (f - i)
# ---------- 画 ----------
def _hull(P, k):
    from scipy.spatial import ConvexHull
    P = np.asarray(P)[:, :2]; h = P[ConvexHull(P).vertices]; c = h.mean(0); return c + (h - c) * k
PCH = [(HG + .20, _hull(TOYS[0][1], 1.10), '#FFD400', .55, .42), (PG + .20, _hull(TOYS[1][1], 1.08), '#1F8BFF', -.62, .40), (SG + .02, _hull(TOYS[2][1], 1.22), '#FF4F9A', 1.15, .38)]
def patches(R, t):
    """她变一样，就上一把颜色。他摇头不要，颜色还留在纸上，一层盖一层。最后一阵风全刮走（接下一段的风）"""
    g = min(max((t - 119.36) / .20, 0), 1); dx = 17. * g ** 2
    for j, (q, H, c, an, w) in enumerate(PCH):
        e = t - q
        if e <= 0: continue
        P = H + [dx + g * g * 6 * j, 0]; P[:, 0] += (H[:, 1] - H[:, 1].min()) * .9 * g; rng, R.rng = R.rng, np.random.default_rng(31 + j); R.fill(P, c, w=w, gap=.80, ang=an, pr=1.05, ov=.26, h=.9, seed=.2 + .2 * j, b=min((e + .02) / .24, 1)); R.rng = rng
def buy(R, t):
    k = kick(t, .09); yk = sum(math.exp(-(t - q) / .12) for q in C22[:3] if t > q); hit = sum(math.exp(-(t - q) / .10) for q, _ in TOYS if t > q); s = shake(R, t, .02 + .05 * min(hit, 1)); z = 1 + .02 * k + .035 * min(hit, 1); cam = (s[0], s[1], z, 0); R.bg = PAPER; R.mark = len(R.S)
    done = t > AG + .14; e = t - AG - .14; H = grip1(t); fp = np.array([H[0] - 2.15, GND]); jump = .9 * math.sin(min(max(e - .28, 0) / .30, 1) * math.pi) * (e > .28)
    no = sum(ss(a, a + .06, t) * (1 - ss(b - .08, b, t)) for a, b in ((HG + .26, PG), (PG + .22, SG))); sh = no * math.sin((t - HG) * 34)
    P = stand(fp + [0, jump], (.08 + .10 * yk + .05 * sh, 1), 1.18); P[HEAD, 0] += .10 * sh; q = lineb(t)
    if not done: P[HR] = q[0] + [.02, .05]; P[ER] = (P[CHEST] + P[HR]) / 2 + [.10, .14]
    if t > SG + .12 and not done: r_ = ss(SG + .12, SG + .34, t); P[HL] = P[HL] * (1 - r_) + (P[CHEST] + [1.55, .55]) * r_; P[EL] = P[EL] * (1 - r_) + (P[CHEST] + [.5, -.35]) * r_
    if done: f = ss(0, .30, e); sp_ = SC * (1 - f) + (P[HEAD] + [0, 1.95]) * f + np.array([0, 1.6 * math.sin(math.pi * f)]); up = ss(.18, .32, e); P[HL], P[HR] = P[HL] * (1 - up) + (sp_ + [-.42, -.42]) * up, P[HR] * (1 - up) + (sp_ + [.42, -.42]) * up; P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [-.35 * up, 0], (P[CHEST] + P[HR]) / 2 + [.35 * up, 0]
    e0 = t - 114.5; wide = 20. * math.exp(-max(e0, 0) / .055)                 # 满屏的红，收成一根线
    patches(R, t)
    if not done:
        R.line(q, .135 + wide, RED, 1.25, seed=.31, h=1.3, jit=.004)
        if t > AG - .02: R.line(SPd * SSZ + SC + [.03, .05], .42, '#F0142F', 1.2, b=ss(AG - .02, AG + .14, t), jit=.03)
    else: stool1(R, sp_, -6.283 * f, SSZ * (1 - f) + 1.75 * f, t); crumbs(R, SC, e, 2.4, '#FF8E9A', 3)
    if e0 > .10: hero(R, P, 'grin' if t > SG + .10 else 'flat', ((.9, -.2) if t < HG + .1 else (.95 + 0 * sh, .1)) if t < SG or not done else (0, 1), .55 * (done and e > .25 and e < .8), 1.25 + .25 * (SG + .1 < t < AG + .2), 1.18, slv=True)
    say(R, 21, t, [(-6.6, 3.0, 2.1, RED, 0, -.05), (-4.7, 3.15, 2.1, RED, 0, .04)], cam, 4, off=115.22); say(R, 21, t, [(2.2, 2.7, 2.8, RED, 0, .03), (5.0, 2.5, 2.8, RED, 0, -.05)], cam, 6, off=116.0); say(R, 22, t, [(-6.6, 3.1, 2.1, RED, 0, -.06), (-4.6, 3.2, 2.1, RED, 0, .06), (-2.6, 3.1, 2.1, RED, 0, -.04)], cam, off=116.86); say(R, 22, t, [(-.4, 3.15, 2.2, RED, 0, .04), (2.0, 3.25, 2.2, RED, 0, -.05), (4.4, 3.15, 2.2, RED, 0, .05), (6.7, 3.2, 2.0, RED, 0, -.08)], cam, 3)
    return cam, PAPER
