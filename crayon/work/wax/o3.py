# -*- coding: utf-8 -*-
"""57.3–73.7 秒：手里是什么 → 沿着线一直找 → 妈妈在白纸那头等 → 拔河，把她一把一把扯散"""
from o2 import *
C8, C9, C10, C11, C12 = ([c[1] for c in CH(i)] for i in range(8, 13))
H0 = home(0) + [.85, -.05]
_P = smooth(np.array([H0, H0 + [.5, -.7], [1.9, -3.0], [4.8, -5.6], [9., -8.2], [14., -9.6], [19., -8.6], [22.5, -5.8], [22.2, -2.6], [19.2, -1.6], [17.6, -4.], [19.8, -6.6], [25., -7.4], [31., -6.4], [36., -8.4], [41., -10.6], [46.5, -10.2], [50.5, -8.2], [53.0, -8.8]]), 14); _pl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(_P, axis=0), axis=1))]); PATH = lambda u: np.array([np.interp(u * _pl[-1], _pl, _P[:, i]) for i in (0, 1)])
CU = lambda t: np.interp(t, [61.0, 61.38, 61.9, 62.34, 62.68, 63.73, 65.1, 65.5], [0, .015, .16, .27, .37, .66, .985, 1.]); MOMP = _P[-1]; MOMS = .84
def hand(R, t):
    R.bg = '#FFD400' if t < 61.4 else '#FFFDF6'
    cu = CU(t); go = ss(60.55, 60.95, t); z0 = .98 + .35 * go + 1.5 * go; fly = ss(61.3, 61.9, t); arr = ss(64.9, 65.6, t); z = z0 * (1 - fly) + 1.18 * fly - .22 * arr; c0 = H0 * go; q = PATH(min(cu + .012 * fly, 1)); ctr = c0 * (1 - fly) + q * fly; ctr = ctr * (1 - arr) + (MOMP + [1.1, 1.7]) * arr; s = shake(R, t, .03 * (1 - .8 * arr), z); d = PATH(min(cu + .01, 1)) - PATH(max(cu - .01, 0)); cam = (ctr[0] + s[0], ctr[1] + s[1], z, 0); bg = '#FFFDF6'
    x, y, zz, _ = cam                                                   # 圈里是黄的；出了圈就是没画过的白纸
    if ctr[1] - 4.5 / z < 5.4 and ctr[0] - 8 / z < 11: a = np.linspace(0, 6.283, 41)[:-1]; E_ = np.stack([np.cos(a) * 11.4, np.sin(a) * 6.6], 1) * (1 + .03 * np.sin(a * 7))[:, None]; [R.fill(E_, '#FFD400', w=ww, gap=.5, pr=1., ang=an, seed=.2) for ww, an in ((1.3, .4), (1.1, -.8))]
    a = np.linspace(0, 1, 300); Q = np.array([PATH(u) for u in a]) if False else _P; vib = np.sin(np.arange(len(Q)) * .7 + t * 22)[:, None] * .02; R.line(Q + vib, .15, RED, 1.15, seed=.31, h=1.2, jit=.004)
    if fly < 1:
        ls = [out(q, q + .12, t, 3) for q in C8[:3]]; L = .42 * sum(ls) / 3
        for i in range(0):
            S, d = ringG(t, i, .35 + .8 * L); S = S + [0, -1.05]; P = pose2(S, d, .92, REST)[0]; lk = H0 - P[HEAD]; lk = lk / np.linalg.norm(lk); g = max([math.exp(-(t - q) / .22) for q in C8[:3] if t > q] or [0]); kid(R, P, np.zeros((12, 2)), STY[i], 1., 'grin', lk, g * .9 if t < C8[3] else (.7 * kick(t, .16) if i % 3 == int(t / BEAT) % 3 else 0), 0, 1.1 + .25 * g, hs=1.05)
        r = STAND.copy(); r[HR] = [.50, 2.95]; r[ER] = [.80, 1.95]; r[HEAD] = [-.16, 1.94]; P = pose2(H0 - np.array([.50, 2.95]) * .95, (0, 1), .95, r)[0]; P[HR] = H0; hide = ss(C8[3], C9[0], t); kid(R, P, np.random.default_rng(int(t * 24)).normal(size=(12, 2)) * hide * 2, HSTY, .95, 'flat', (.5, .9), 0, 0, 1.25, stool=False, hs=1.08)
        for i in range(15):                                             # 一根根手指戳过来
            q = (C8[3:] + C9[:2])[i // 3]; e = t - q - (i % 3) * .03
            if e > 0: a = i * 2.399 + .3; S, d = ringG(t, (i * 7 + 1) % 16, .6); S = S + [0, -1.05]; st = STY[(i * 7 + 1) % 16]; src = S + d * 1.05; src = H0 + (src - H0) / np.linalg.norm(src - H0) * 15; to = H0 + P2(math.atan2(*(src - H0)[::-1])) * (.95 + .22 * (i % 3) + .08 * math.sin(t * 16 + i)); x = out(0, .13, e, 3) * (1 - ss(61.42, 61.62, t)); arm(R, src, src + (to - src) * x, st[0], st[2], .20, True, t)
        R.line(ell(H0, .10, .10), .10, HSTY[2], 1.3); R.line(ell(H0, .11, .11), .05, RED, 1.2)
        say(R, 8, t, [(-6.5, 3.2, 2.1, INK, 0, -.1), (-4.5, 3.35, 2.1, INK, 0, .05), (-2.5, 3.15, 2.1, INK, 0, -.04), (2.3, 3.2, 2.3, INK, 0, -.05), (4.5, 3.35, 2.3, INK, 0, .05), (6.7, 3.2, 2.3, INK, 0, -.05)], (0, 0, .98, 0))
    if t > 60.6:                                                        # 第十行的八个字：跟着线一起起伏
        on = fly > .5; R.bg = bg if on else '#FFD400'; say(R, 9, t, [(-6.85 + 1.62 * (j % 4) + .3 * (j > 3), 3.25 - 1.85 * (j > 3) + .16 * math.sin(t * 5 - j * .9) * fly, 1.65, INK if on else W_, None if on else RED, .05 * math.sin(j * 2.6 + t * 3)) for j in range(8)], cam, wt=.135, uw=.22)
    if fly > .5: mom(R, MOMP, MOMS, w=.15)
    return cam, bg
# ---------------- 拔河 65.8–73.7 ----------------
CT = C10 + C11; KX = lambda j: -10.9 + 1.06 * j; MH = np.array([1.9, -1.1])
def pulled(t):
    """她被扯掉了多少"""
    a = .035 * ss(69.6, 71.5, t) + .010 * math.sin(t * 30) * ss(70, 71, t) * (t < C12[0]);
    for q, v in zip(C12, (.36, .70, 1.0)): a = a + (v - a) * out(q, q + (.34 if v < 1 else .42), t, 2.6)
    return min(max(a, 0), 1)
def tug(R, t):
    R.bg = '#FFD400'
    a = pulled(t); n = sum(t > q for q in CT); y0 = [sum(.55 * (q0 - q1) for q0, q1 in [(1, 0)])]; yk = sum(1.15 * out(q, q + .26, t, 3) for q in C12); hv = sum(.10 * math.exp(-(t - q) / .13) for q, v in K if 65.8 < q < t and v > .6 and t - q < 1); fall = sum(math.exp(-((t - q - .30) / .16) ** 2) for q in C12) + ss(C12[2] + .1, C12[2] + .3, t); zi = ss(65.8, 67.2, t); lh = max([math.exp(-(t - q) / .25) for q in C12 if t > q] or [0.]); z = .96 - .22 * zi + .05 * lh; s = shake(R, t, .04 + .05 * lh, z); cam = (1.2 * (1 - zi) - 1.9 * zi + s[0], .75 + s[1], z, .03 * math.sin(t * 40) * lh); bg = '#FFFDF6'
    xb = -13 + 11.2 * ss(65.8, 66.1, t) + 1.1 * ss(66.1, 69.6, t); xb = xb + sum(d * out(q, q + .22, t, 3) for q, d in zip(C12, (3.2, 3.6, 12.)))                       # 他们的黄颜色跟着压过来
    r_ = np.random.default_rng(9); e = np.linspace(-6.2, 7.6, 15); B = np.stack([xb + r_.uniform(-.7, .7, 15), e], 1); R.fill(np.vstack([[(-15, -6.2)], B, [(-15, 7.6)]]), '#FFD400', w=1.0, gap=.5, pr=1.05, ang=.10, seed=.2); R.fill(np.vstack([[(-15, -6.2)], B - [.5, 0], [(-15, 7.6)]]), '#FFD400', w=1.2, gap=.55, pr=1., ang=1.3, seed=.4)
    gy = -4.1; R.line([(-15, gy - .1), (min(xb, 11), gy - .1)], .22, '#FF8A00', 1.1, seed=.5)
    pt = MH + MOM[0] * MOMS if a <= 0 else MH + momat(a) * MOMS; end = t > C12[2] + .40; hx = .55 - .5 * hv * 2 - yk * .75 - ss(66, 71.5, t) * .5; hh = np.array([hx, -1.35 + .05 * math.sin(t * 33)]); rope = lambda x: hh + (np.array([-11., -1.5]) - hh) * (hh[0] - x) / (hh[0] + 11.)
    if a < 1: mom(R, MH, MOMS, a=a, w=.16, jit=.012 + .03 * lh)
    if a < 1: cord(R, hh, pt, 0, .15, wob=.03 + .10 * lh, t=t)
    else: e2 = t - C12[2] - .42; w_ = np.linspace(0, 1, 30); R.line(np.stack([hh[0] + w_ * max(5 - e2 * 16, .55), hh[1] + np.sin(w_ * 9 + t * 40) * max(1.4 - e2 * 5, 0) * w_ - .5 * w_ ** 2], 1), .15, RED, 1.15, seed=.31)
    if n: cord(R, hh, rope(KX(0) - .9), 0, .15, wob=.02, t=t)
    for j in range(n):
        e = t - CT[j]; pop = out(0, .20, e, 3); x = KX(j) - hv * 1.4 - yk * .8; lean = .42 + .5 * hv + .10 * math.sin(j) + 1.0 * fall * (.7 + .3 * math.sin(j * 5)); d = np.array([-math.sin(min(lean, 1.35)), math.cos(min(lean, 1.35))]); ft = np.array([x + .35, gy + (1 - pop) * -5 + .05]); r = STAND.copy(); S = ft + d * .66 * .95; P = pose2(S, d, .95, r)[0]; P[FL], P[FR] = ft + [-.12, 0], ft + [.42, .02]; P[KL], P[KR] = (P[HIP] + P[FL]) / 2 + [.12, .05], (P[HIP] + P[FR]) / 2 + [.12, .1]; g = rope(x + .55) * pop + P[CHEST] * (1 - pop); P[HL], P[HR] = g, rope(x + .22) * pop + P[CHEST] * (1 - pop); P[EL] = (P[CHEST] + P[HL]) / 2 + [0, -.16]; P[ER] = (P[CHEST] + P[HR]) / 2 + [0, -.2]; i = (j * 5 + 2) % 16; V = np.zeros((12, 2)); V[HEAD] = [-9 * lh, 0]; ha = lh if t > C12[0] else (.7 * snare(t, .15) if j % 2 else .5 * kick(t, .15)); kid(R, P, V, STY[i], 1., 'grin', (.95, .1), min(ha * 1.2, 1), 0, 1.1, stool=False, hs=1.08)
    d = np.array([math.sin(.55), math.cos(.55)]) if a < 1 else np.array([0., 1.]); ft = np.array([hh[0] + .1, gy]); P = pose2(ft + d * .64, d, .95, STAND)[0]; P[FL], P[FR] = ft + [-.35 - .3 * yk * (a < 1), .0], ft + [.1, 0]; P[HR] = hh; P[HL] = hh + [-.25, .02] if a < 1 else P[HL]; P[EL] = (P[CHEST] + P[HL]) / 2 + [0, -.12]; P[ER] = (P[CHEST] + P[HR]) / 2 + [.05, -.12]; kid(R, P, np.zeros((12, 2)), HSTY, .95, 'scream' if a < 1 else 'flat', (.95, .5), .30 + .6 * lh if a < 1 else 0, 0, 1.25, stool=False, hs=1.08); sleeves(R, P, .95)
    for j, (ch, q, b) in enumerate(CH(10) + CH(11)):
        if t > q - .02 and t < C12[0] + .05: k = t - q; x, y, sz = (-10.0 + 2.55 * j, 4.05, 2.7) if j < 3 else (-10.2 + 1.62 * (j - 3), 1.45, 1.95); han(R, ch, x, y + .06 * math.sin(t * 8 + j), sz * (1 + .35 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), INK, rot=.09 * math.sin(j * 2.2), seed=j)
    for j, (x, y, sz) in enumerate(((-8.0, 2.8, 4.8), (-3.2, 3.0, 5.6), (3.0, 2.2, 7.4))):
        if t > C12[j] - .02: k = t - C12[j]; han(R, CH(12)[j][0], x, y, sz * (1 + .35 * math.exp(-max(k - .08, 0) / .06) * (k > .08)), min((k + .02) / .10, 1), INK, rot=(-.12, .10, -.06)[j] + .03 * math.sin(t * 30) * lh, seed=j, wild=1.3)
    return cam, bg
SC3 = [(57.3, hand), (65.8, tug)]
