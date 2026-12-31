# -*- coding: utf-8 -*-
"""111.8–155.4 秒：大人嚎（嘴里还有个小孩）→ 又小又驼的妈妈，把自己拆了编成凳子 → 举着去炫耀 → 终于坐进圈里 → 手里是什么 → 凳子全踢了 → 凳子山"""
from o4 import *
C21, C22, C23, C24, C25, C26, C27, C28, C29 = ([c[1] for c in CH(i)] for i in range(21, 30)); PAPER = '#FFFDF6'
def hero(R, P, mood='flat', look=(0, 0), gape=0., eye=1.25, s=.95, V=None, hs=1.1, sty=HSTY, slv=False): kid(R, P, np.zeros((12, 2)) if V is None else V, sty, s, mood, look, gape, 0, eye, stool=False, hs=hs); dress(R, P, 0, 35, s, hs, hero=True, stub=sty[5]); sleeves(R, P, s) if slv else None
def stand(p, d=(0, 1), s=.95, **kw):
    """p 是脚底"""
    r = tall(1.); [r.__setitem__(k_, v) for k_, v in kw.get('r', {}).items()]; d = np.asarray(d, float); d = d / np.linalg.norm(d); return pose2(np.asarray(p, float) + d * 1.05 * s, d, s, r)[0]
# ---------- 一次画很多把凳子 ----------
_SB = {}
def stools(R, X, Y, A, S, t=0.):
    """每把凳子：位置、转角、大小。画一把，盖很多个章"""
    b = int(t * 12 + 1e-6) % 3
    if b not in _SB:
        keep, rg = R.S, R.rng; R.S, R.rng = [], np.random.default_rng(50 + b); q = np.array([(-.36, .10), (.36, .10), (.52, -.62), (.30, -.62), (.20, -.18), (-.20, -.18), (-.30, -.62), (-.52, -.62)]); w = .085
        for a, an in ((q[[0, 5, 6, 7]], 1.4), (q[[1, 2, 3, 4]], 1.7)): R.fill(a, '#F0142F', w=w * 1.3, gap=.5, pr=1.05, ang=an, ov=0)
        R.line([(-.40, .10), (.40, .10)], w * 2.4, '#FF3B3B', 1.1); R.line(np.array([(-.44, .20), (.44, .20), (.38, .0), (.54, -.66), (.29, -.66), (.19, -.20), (-.19, -.20), (-.29, -.66), (-.54, -.66), (-.38, 0.), (-.44, .20)]), w * .55, '#8E0A1E', 1.1, jit=.01); R.line([(-.33, .13), (.33, .13)], w * .7, '#FFB3A8', .9); _SB[b] = np.concatenate(R.S); R.S, R.rng = keep, rg
    B = _SB[b]; n, m = len(X), len(B)
    if not n: return
    O = np.tile(B, (n, 1)); c, s_ = np.repeat(np.cos(A), m), np.repeat(np.sin(A), m); k = np.repeat(np.asarray(S, float), m); x, y = np.repeat(X, m), np.repeat(Y, m)
    for i in (0, 2): u, v = O[:, i].copy(), O[:, i + 1].copy(); O[:, i] = (u * c - v * s_) * k + x; O[:, i + 1] = (u * s_ + v * c) * k + y
    O[:, 4:8] *= k[:, None]; O[:, 12] = (O[:, 12] + np.repeat(np.arange(n) * .137, m)) % 1; R.S.append(O.astype(np.float32))
def stool1(R, p, a, s, t): stools(R, np.array([p[0]]), np.array([p[1]]), np.array([a]), [s], t)
# ---------------- 嚎 111.78–114.5 ----------------
def bigface(R, c, s, t, op, u, adult):
    c = np.asarray(c, float); rr = 3.05 * s; v = np.array([math.sin(t * 40) * .06, math.cos(t * 47) * .06]) * op * s; H = ell(c + v, rr * (1 - .06 * op), rr * (.95 + .16 * op), u, 34)
    for sg in (-1, 1):                                                  # 泪
        r_ = np.random.default_rng(5 + (sg > 0)); o = c + np.array([sg * 1.1, .75]) * s
        for j in range(54): q = (t * 2.3 + r_.random()) % 1; vx, vy = sg * r_.uniform(2.2, 9.), r_.uniform(1.0, 6.5); T = q * .95; x = np.linspace(max(T - .24, 0), T, 8); R.line(o + np.stack([vx * x, vy * x - 9.5 * x * x], 1) * s, .34 * (.6 + q) * s, (W_, '#1B49FF', '#9FE3FF')[j % 3], 1.1, taper=.15)
    R.fill(H, HSTY[2], w=.52 * s, gap=.45, pr=1., ov=0); ring(R, H, .30 * s, RED, 3, .03 * s); hair(R, c + v, u, rr * 1.02, 0, RED, .24 * s)
    for x in (-.40, .40): e = c + v + np.array([x * rr, .22 * rr]); f = lambda *P: e + np.array(P, float) * s; R.line(smooth(f((-.62, -.10), (-.25, .30), (.25, .30), (.62, -.10)), 5), .26 * s, INK, 1.2, jit=.02 * s); [R.line(f((q, -.05), (q * 1.3, -1.6 - .3 * math.sin(t * 30 + q))), .30 * s, '#1B49FF', 1.1, jit=.03 * s) for q in (-.35, 0, .35)]
    if adult:
        for x in (-.40, .40): e = c + v + np.array([x * rr, .22 * rr]); R.line(smooth(e + np.array([(-.75, .75), (0, 1.05), (.75, .75)]) * s, 4), .16 * s, '#C80F26', 1.)
        for a in np.linspace(math.pi * 1.12, math.pi * 1.88, 15):
            for q in (.90, .78): p = c + v + np.array([math.cos(a + q) * 0 + math.cos(a) * rr * q, math.sin(a) * rr * (q + .06)]); R.line([p, p + np.array([0, -.16]) * s], .10 * s, '#C80F26', 1.)
    M = ell(c + v + np.array([0, -.45 * rr - .15 * op * s]), rr * (.30 + .24 * op), rr * (.10 + .46 * op), u, 26); R.fill(M, RED if not adult else '#7A0A1E', w=.42 * s, gap=.4, pr=1.3, ov=0); ring(R, M, .22 * s, INK, 2, .03 * s)
    if not adult: R.fill(ell(c + v + np.array([0, -.62 * rr - .38 * rr * op]), rr * .24 * op, rr * .15 * op, u, 14), '#FF7A9A', w=.3 * s, gap=.45, pr=1.1, ov=0)
    return c + v, rr
def teeth(R, c, rr, s, op): [R.fill(np.array([(q - .2, 0), (q + .2, 0), (q + .16, -.42), (q - .16, -.42)]) * s + c + np.array([0, -.45 * rr - .15 * op * s + rr * (.08 + .42 * op) - abs(q) * .22 * s]), W_, w=.16 * s, gap=.4, pr=1.3, ov=0) for q in (-.88, -.44, 0, .44, .88)]
def cry2(R, t):
    c1 = np.array([0, -.35]); m1 = c1 + [0, -.60 * 3.05]; s2 = .150; m2 = m1 + np.array([0, -.55 * 3.05]) * s2; D1 = ss(112.86, 113.24, t); D2 = ss(114.18, 114.50, t) ** 2; g = max([math.exp(-(t - q) / .55) for q in C21[:4] if t > q] or [0.]); op = .45 + .55 * g; z = (.42 + .62 * out(111.78, 111.98, t, 4)) * math.exp(D1 * math.log(1 / s2)) * math.exp(D2 * 3.); s = shake(R, t, .05, z); ctr = (np.array([0, 0]) * (1 - D1) + m1 * D1) * (1 - D2) + m2 * D2; cam = (ctr[0] + s[0], ctr[1] + s[1], z, .05 * math.sin(t * 19) * op); u = np.array([.05 * math.sin(t * 21), 1.]); bg = page(R, [(111.78, '#00B4F5', .4)], t, (0, 0, min(z, 1.1), cam[3]) if D1 < .02 else cam, '#FF5FA8')
    if D1 < 1: a, rr = bigface(R, c1, 1., t, max(op, .8 * (t > 112.5)), u, True)
    else: flood(R, '#7A0A1E', 1, .3, cam=cam, pr=1.2); flood(R, '#7A0A1E', 1, 1.6, cam=cam, pr=1.2)
    b, r2 = bigface(R, m1, s2, t + .3, op, u, False); teeth(R, b, r2, s2, op)
    if D1 < 1: teeth(R, a, rr, 1., max(op, .8 * (t > 112.5)))
    for j, (x, y, sz) in enumerate(((-5.35, 1.7, 3.7), (5.4, 1.8, 3.1), (-5.3, 1.6, 3.7), (5.4, -1.4, 3.1))):
        ch, q, _ = CH(21)[j]
        if t > q - .02: k_ = t - q; o, sc = (m1 * 0, 1.) if j < 2 else (m1, s2); p = o + np.array([x, y]) * sc; han(R, ch, p[0], p[1], sz * sc * (1 + .3 * math.exp(-max(k_ - .1, 0) / .06) * (k_ > .1)), min((k_ + .02) / .12, 1), INK if j < 2 else W_, rot=.1 * math.sin(j * 3 + t * 8), seed=j + 7, wild=1.2, keep=True)
    return cam, bg
# ---------------- 妈妈 114.5–119.6 ----------------
def hunch(P, h):
    """上半身往手的那边弯下去"""
    P = P.copy(); a = h * np.clip((P[:, 1] - .8) / 4.2, 0, 1); x, y = P[:, 0] - 2.9, P[:, 1] - .8; P[:, 0], P[:, 1] = 2.9 + x * np.cos(a) - y * np.sin(a), .8 + x * np.sin(a) + y * np.cos(a); return P
OLD = hunch(MOM, .62); OLD[:, 0] += np.where(OLD[:, 1] > .0, 0, 0); _ol = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(OLD, axis=0), axis=1))]); oldat = lambda u: np.array([np.interp(u * _ol[-1], _ol, OLD[:, i]) for i in (0, 1)])
SP = np.array([(-.44, .20), (.44, .20), (.38, .02), (-.38, .02), (-.44, .20), (-.40, .0), (-.54, -.66), (-.29, -.66), (-.19, -.20), (.19, -.20), (.29, -.66), (.54, -.66), (.40, .0), (.44, .20), (.30, .06), (.20, .18), (.08, .05), (-.04, .18), (-.16, .05), (-.28, .18), (-.38, .06), (-.42, -.1), (-.24, -.18), (-.46, -.3), (-.30, -.42), (-.50, -.52), (-.36, -.62), (-.24, -.12), (0, -.10), (.24, -.14), (.42, -.14), (.24, -.26), (.48, -.34), (.30, -.46), (.52, -.54), (.36, -.64)]); SPd = np.vstack([np.linspace(a, b, 7)[:-1] for a, b in zip(SP[:-1], SP[1:])] + [SP[-1:]]); _sl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(SPd, axis=0), axis=1))]); spat = lambda u: np.array([np.interp(u * _sl[-1], _sl, SPd[:, i]) for i in (0, 1)])
def mother2(R, t):
    z = 1. + .35 * (1 - out(114.5, 114.85, t, 3)); go = [q for q in C22[:3]]; pull = sum(out(q, q + .22, t, 3) for q in go); yk = sum(math.exp(-(t - q) / .12) for q in go if t > q); s = shake(R, t, .02); cam = (s[0], s[1], z, 0); R.bg = PAPER; R.mark = len(R.S); GY_ = -4.05; dx = -1.15 + .45 * pull; ms = .43; H = np.array([-1.55 + dx, -2.80]); un = sum(v * ss(q, q + d, t) for q, v, d in zip(C22[3:], (.24, .30, .28, .14), (.5, .55, .40, .22))); b = ss(114.52, 115.62, t) ** .9 if t < 116.9 else 1 - un * 1.0
    done = t > C22[6] + .20; e = t - C22[6] - .20; SC, SSZ = np.array([4.3, -1.7]), 3.5; look_s = ss(116.9, 117.2, t)
    # 他：比妈妈高一大截，一只手低低地牵着
    fp = np.array([-3.5 + dx, GY_]); jump = .9 * math.sin(min(max(e - .28, 0) / .30, 1) * math.pi) * (e > .28); P = stand(fp + [0, jump], (.10 + .10 * yk, 1), 1.12); hold = H if not done else None
    if hold is not None: P[HR] = H; P[ER] = (P[CHEST] + H) / 2 + [.10, .12]
    # 凳子飞到他手里
    if done: f = ss(0, .30, e); sp_ = SC * (1 - f) + (P[HEAD] + [0, 1.95]) * f + np.array([0, 1.6 * math.sin(math.pi * f)]); up = ss(.18, .32, e); P[HL], P[HR] = P[HL] * (1 - up) + (sp_ + [-.42, -.42]) * up, P[HR] * (1 - up) + (sp_ + [.42, -.42]) * up; P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [-.35 * up, 0], (P[CHEST] + P[HR]) / 2 + [.35 * up, 0]
    if b > .012 and not done: q = OLD * ms * [1, 1] + H; q[:, 0] += np.maximum(q[:, 1] + 3, 0) * .10 * yk; R.line(q, .125, RED, 1.2, b=b, jit=.010, seed=.31, h=1.2)
    if t < C22[6] + .10 and un > 0:                                     # 她从脚开始散，线一路过去，编成凳子
        p = min(un * 1.02, 1); en = H + oldat(max(b, 0)) * ms; pn = SC + spat(p) * SSZ; R.line(SPd * SSZ + SC, .15, RED, 1.2, b=p, jit=.012, seed=.31, h=1.2); m = (en + pn) / 2 + np.array([0, -.9 - .3 * math.sin(t * 14)]); R.line(smooth([en, m, pn], 14), .125, RED, 1.2, jit=.012, seed=.31)
    if t > C22[6] - .02:
        if not done: R.line(SPd * SSZ + SC, .15, RED, 1.2, jit=.012, seed=.31); R.line(SPd * SSZ + SC + [.03, .05], .42, '#F0142F', 1.2, b=ss(C22[6] - .02, C22[6] + .16, t), jit=.03)
        else: stool1(R, sp_, -6.283 * f, SSZ * (1 - f) + 1.75 * f, t); crumbs(R, SC, e, 2.4, '#FF8E9A', 3)
    hero(R, P, 'grin' if t > 117.0 else 'flat', (.9, -.35) if t < 116.9 else ((.95, .25) if not done else (0, 1)), .55 * (done and e > .25 and e < .8), 1.25, 1.12, slv=True)
    say(R, 21, t, [(-6.6, 3.0, 2.1, RED, 0, -.05), (-4.7, 3.15, 2.1, RED, 0, .04), (-6.5, .9, 2.4, RED, 0, .03), (3.6, 2.4, 3.1, RED, 0, -.05)][:2] + [(2.2, 2.5, 3.0, RED, 0, .03), (5.2, 2.2, 3.0, RED, 0, -.05)], cam, 4, off=115.84); say(R, 22, t, [(-6.6, 3.0, 2.2, RED, 0, -.06), (-4.6, 3.15, 2.2, RED, 0, .06), (-2.6, 3.0, 2.2, RED, 0, -.04)], cam, off=116.86); say(R, 22, t, [(-.4, 2.9, 2.4, RED, 0, .04), (2.0, 3.05, 2.4, RED, 0, -.05), (4.4, 2.9, 2.4, RED, 0, .05), (6.7, 3.0, 2.1, RED, 0, -.08)], cam, 3)
    return cam, PAPER
# ---------------- 举着去炫耀 119.6–125.1 ----------------
CARRY = [('car', 1.5, 6), ('school', 1.35, 0), ('robot', 1.7, 9), ('plane', 1.9, 5), ('bag', 1.7, 13), ('clock', 1.7, 10)]
def runner(R, p, t, i, k, s, sc, ph=0.):
    """举着东西跑：腿真迈，胳膊顶着，东西的重量让手一沉一沉"""
    from act import gait, lagged, RUN
    def f(u):
        q = u * 3.2 + ph * .16; r = gait(q, g=1., **{**RUN, 'lean': .26, 'head': -.10}); sg_ = -.12 * math.cos(4 * math.pi * (q - .30)); c = r[CHEST]; r[[HL, HR]] = c + np.array([(-.62 - .08, 1.34 + sg_), (.62 - .08, 1.34 + sg_)]); r[[EL, ER]] = c + np.array([(-.95, .52 + sg_ * .6), (.95, .52 + sg_ * .6)]); return r
    P = np.array(p) + [0, 1.05 * s] + lagged(f, t, k=.7) * s; top = (P[HL] + P[HR]) / 2; return P, top
def show2(R, t):
    stop = ss(121.92, 122.08, t); burst = t > C23[6]
    if not burst:
        z = .74 + .03 * kick(t, .1); s = shake(R, t, .05, z); cam = (s[0], 1.0 + s[1], z, -.04 * (1 - stop) + .10 * math.exp(-max(t - 121.98, 0) / .12) * (t > 121.98)); bg = page(R, [(119.55, '#16C15C', .1)], t, cam, PAPER); D = 24 * (min(t, 122.) - 119.6)
        for i in range(34): r_ = np.random.default_rng(i + 90); y = r_.uniform(-3.0, 7.0); L = r_.uniform(2, 7) * (1 - stop) + .01; x = 13 - ((D * r_.uniform(.7, 1.6) + r_.uniform(0, 40)) % 30); R.line([(x, y), (x + L, y)], r_.uniform(.3, .7) * (1 - stop) + .001, (W_, Y_, '#B6FF6E')[i % 3], .95, taper=.25)
        R.fill([(-14, -6.), (14, -6.), (14, -3.6), (-14, -3.6)], '#FF8A00', w=.6, gap=.5, pr=1., ang=.05, seed=.2)
        if t > 121.2: thing(R, 'school', 7.3 + 17 * (1 - out(121.25, 121.95, t, 2.5)), -.9, 0, 3.0)
        for m, (k, sz, i) in enumerate(CARRY[:5]):                      # 一个个从他身后超过去，举的都比他大
            t0 = (119.75, 120.25, 120.6, 120.95, 121.3)[m]; e = t - t0
            if -.05 < e < 1.4: x = -13 + 21 * e; P, tp = runner(R, (x, -3.95 - .12 * m), t, i, k, 1.15, sz, m); thing(R, k, tp[0], tp[1] + .8 * sz, .1 * math.sin(t * 14 + m), sz); man(R, P, np.zeros((12, 2)) + [12, 0], i, AGE[i], 1.15, 'grin', (-1, .2), .5 if m % 2 else 0, 0, 1.1, sw=-.5)
        px = -2.6 + 1.3 * stop
        if stop < .5: P, tp = runner(R, (px, -3.9), t, 0, 0, 1.0, 1.)
        else: P = stand((px, -3.75), (-.12 * math.exp(-max(t - 122, 0) / .15), 1), 1.0, r={HL: (-.62, 2.95), HR: (.62, 2.95), EL: (-.95, 2.1), ER: (.95, 2.1)}); tp = (P[HL] + P[HR]) / 2
        stool1(R, tp + [0, 1.35], .10 * math.sin(t * 16) * (1 - stop), 1.75, t); hero(R, P, 'grin', (1, .3), 0, 1.25, 1.0, np.zeros((12, 2)) + [8 * (1 - stop), 0]); say(R, 23, t, [(-6.4, 3.0, 2.6, INK, 0, -.10), (-3.9, 3.2, 2.6, INK, 0, .08), (1.6, 3.2, 2.3, INK, 0, -.05), (3.9, 3.05, 2.3, INK, 0, .05)], cam, off=121.28); say(R, 23, t, [(-6.2, 2.4, 3.2, INK, 0, -.05), (-3.0, 2.6, 3.2, INK, 0, .06)], cam, 4); return cam, bg
    e = t - C23[6]; k = kick(t, .12); zo = out(C23[8] - .03, C23[8] + .30, t, 3); z = .74 * (1 + .05 * k) * (1 - zo) + .235 * zo * (1 + .03 * k); s = shake(R, t, .06, z); cam = (s[0], 1.2 + 6.6 * zo + s[1], z, 0); ph = t * .9; cs = ['#FFE100', '#FF2F86', '#FFE100', '#00B4F5']; R.bg = '#FFE100'
    for i in range(16): a, b = 2 * math.pi * i / 16 + ph, 2 * math.pi * (i + 1.04) / 16 + ph; r0 = (17 + 34 * zo) * min(e / .16, 1); c = np.array([0, 1.2]); R.fill(np.array([c + P2(a) * .1, c + P2(a) * r0, c + P2(b) * r0, c + P2(b) * .1]), cs[i % 4], w=.62 * (1 + 2 * zo), gap=.5, pr=1.05, ang=a + 1.35, seed=.1 * i, ov=0)
    R.mark = len(R.S)
    if zo > 0:                                                          # 退开一看：两边全是更大的
        for m, (x, i, s2, k2, sz) in enumerate(((-9.5, 6, 3.0, 'car', 5.2), (10., 0, 3.6, 'school', 4.6), (-23., 9, 5.2, 'robot', 7.), (24.5, 5, 5.6, 'plane', 9.))):
            P = stand((x, -10. - .6 * m), (.06 * math.sin(t * 7 + m), 1), s2, r={HL: (-.7, 2.95), HR: (.7, 2.95), EL: (-1.05, 2.1), ER: (1.05, 2.1)}); tp = (P[HL] + P[HR]) / 2; thing(R, k2, tp[0], tp[1] + .72 * sz, .06 * math.sin(t * 9 + m), sz); man(R, P, np.zeros((12, 2)), i, AGE[i], s2, 'grin', (-np.sign(x), -.7), .6 * snare(t, .15), 0, 1.1)
    j = .9 * max(1 - ((t - C23[6] - .16) / .16) ** 2, 0) + .9 * max(1 - ((t - C23[7] - .16) / .16) ** 2, 0); P = stand((0, -3.4 + j), (0, 1), 1.0, r={HL: (-.7, 2.95), HR: (.7, 2.95), EL: (-1.05, 2.1), ER: (1.05, 2.1)}); tp = (P[HL] + P[HR]) / 2; stool1(R, tp + [0, 1.45], .08 * math.sin(t * 9), 1.9, t); hero(R, P, 'grin' if zo < .8 else 'flat', (0, .8) if zo < .5 else (math.sin(t * 9), .9), 0, 1.3, 1.0)
    n0 = len(R.S)
    for m, (x, y, q) in enumerate(((-6.0, .9, C23[6]), (6.0, .9, C23[7]))):
        if t > q - .02: k_ = t - q; han(R, CH(23)[6 + m][0], x, y, 5.6 * (1 + .3 * math.exp(-max(k_ - .1, 0) / .06) * (k_ > .1)), min((k_ + .02) / .15, 1), INK, rot=(-.12, .10)[m], seed=m + 3, wild=1.2)
    if t > C23[8] - .02: han(R, CH(23)[8][0], 9.8, -2.2, 3.6, min((t - C23[8] + .02) / .12, 1), INK, rot=.15)
    onpaper(R, n0); return cam, '#FFE100'
# ---------------- 坐进圈里 125.1–133.7 ----------------
RA, RB = 6.7, 2.75; KS = [q for q, v in K if 127.9 < q < 133.5 and v > .55]
_g2 = np.arange(127, 134, 1 / 240); _w2 = np.array([4.6 * ss(127.8, 131., q) * (1 - ss(133.42, 133.70, q)) for q in _g2]); _p2 = np.cumsum(_w2) / 240; _p2 = _p2 * (2 * math.pi * round(_p2[-1] / (2 * math.pi)) / _p2[-1]); PH2 = lambda t: float(np.interp(t, _g2, _p2))
RC = ['#FF2E63', '#FF7A00', '#7BD100', '#00B8D9', '#B026FF', '#FF4FA0', '#00A862', '#0A8BFF', '#FFFFFF', '#FF5A1F', '#8E2BFF', '#00C98D']
def ell2(a, rx=RA, ry=RB): p, d = slot(np.atleast_1d(a), rx, ry); return p[0], d[0]
def join(R, t):
    op = ss(125.12, 125.75, t); sp = PH2(t); w = float(np.interp(t, _g2, _w2)); k = kick(t, .1); z = .72 * (1 + .04 * k) * (1 + .05 * ss(128, 131, t)); s = shake(R, t, .035, z); cam = (s[0], s[1], z, .10 * math.sin(t * 1.5) * min(w / 4, 1)); bg = page(R, [(125.08, '#FFD400', -.35)], t, cam, '#FFE100')
    for m, q in enumerate(KS):                                          # 每一鼓，地上多一圈颜色
        f = (.985 - .068 * (m % 13)); a0 = math.pi / 2 - PH2(q); b = min((t - q) / .42, 1)
        if b > 0: a = a0 - np.linspace(0, 6.4, 90); R.line(np.stack([np.cos(a) * RA * f, np.sin(a) * RB * f], 1) * (1 + .012 * np.sin(a * 9 + m))[:, None], .30, RC[m % 12], 1.05, b=b, seed=.1 * m, jit=.012)
    gp = 2 * math.pi / 17; A = [math.pi / 2 - gp * (i + 1) for i in range(16)]; PP = []; sc = .80
    for i in range(16): even = math.pi / 2 - 2 * math.pi * (i + .5) / 16; a = even * (1 - op) + A[i] * op - sp; p, d = ell2(a); L = P2(math.atan2(d[1], d[0]) - .30 * min(w / 4, 1) + .09 * math.sin(t * 9.2 + i) * (1 - min(w / 4, 1))); hop = .16 * abs(math.sin((t - T0_) * math.pi / BEAT + i)); PP.append((pose2(p + d * (hop + .35 * w / 4.6), L, sc, sit(1.))[0], d, i, p))
    # 他：从中间走过去，把凳子放下，坐
    pt, dt = ell2(math.pi / 2 - sp); mv = ss(126.05, 126.78, t); seated = t > C24[5] - .05
    if not seated:
        q0 = np.array([0, -1.55]); f = q0 * (1 - mv) + (pt + [0, -.35]) * mv; hopy = .5 * abs(math.sin(mv * math.pi * 2)); P = stand(f + [0, hopy], (0, 1), sc); on = t > C24[4]; sp_ = (P[HEAD] + [0, 1.5]) if not on else pt * 1.
        if not on: P[HL], P[HR] = sp_ + [-.34, -.3], sp_ + [.34, -.3]; P[EL], P[ER] = P[CHEST] + [-.6, .55], P[CHEST] + [.6, .55]
        hs_ = (sp_, 0., 1.45)
    else: L = P2(math.atan2(dt[1], dt[0]) - .30 * min(w / 4, 1)); P = pose2(pt + dt * (.16 * abs(math.sin((t - T0_) * math.pi / BEAT)) + .35 * w / 4.6 + .5 * math.exp(-(t - C24[5]) / .08)), L, sc, sit(1.))[0]; hs_ = (P[ST], math.atan2(L[1], L[0]) - math.pi / 2, 1.)
    if t > C24[6] - .05:                                                # 手拉手
        h = out(C24[6] - .05, C24[6] + .12, t, 3); AL = [P] + [q[0] for q in PP]; D_ = [dt] + [q[1] for q in PP]
        for i in range(17): a_, b_ = AL[i], AL[(i + 1) % 17]; m = (a_[CHEST] + b_[CHEST]) / 2 - (D_[i] + D_[(i + 1) % 17]) * .12; a_[HR] = a_[HR] * (1 - h) + m * h; b_[HL] = b_[HL] * (1 - h) + m * h; a_[ER] = (a_[CHEST] + a_[HR]) / 2 - D_[i] * .1; b_[EL] = (b_[CHEST] + b_[HL]) / 2 - D_[(i + 1) % 17] * .1
    for Q, d, i, p in sorted(PP, key=lambda q: -q[3][1]): V = np.zeros((12, 2)); V[HEAD] = np.array([d[1], -d[0]]) * w * 1.6; man(R, Q, V, i, AGE[i], sc, 'grin', (np.array([0, 3.]) - Q[HEAD]) / 6 if not seated else (d[1], -d[0]), (.8 * snare(t, .16) if i % 2 else .6 * kick(t, .16)), .5 * min(w / 4, 1), 1.1, stool=True)
    stool1(R, hs_[0], hs_[1], hs_[2], t); V = np.zeros((12, 2)); V[HEAD] = np.array([dt[1], -dt[0]]) * w * 1.6; hero(R, P, 'grin', (dt[1] * .8, .3), .75 * kick(t, .2) if seated else 0, 1.25, sc, V, 1.12)
    say(R, 24, t, [(-2.85, .72, 1.42, INK, 0, -.05), (-1.45, .84, 1.42, INK, 0, .05), (1.45, .84, 1.42, INK, 0, .05), (2.85, .72, 1.42, INK, 0, -.06), (-1.75, -.78, 1.42, INK, 0, .06), (-.35, -.88, 1.42, INK, 0, -.05), (1.15, -.82, 1.5, INK, 0, .05)], cam, off=128.0); return cam, bg
# ---------------- 追着红线走 133.7–142.1 ----------------
CR = np.array([(.0, .0), (.10, .5), (.30, 1.2), (.42, 1.9), (.35, 2.25), (-.10, 2.15), (-.55, 1.95), (-.95, 2.15), (-1.05, 2.6), (-.75, 2.95), (-.30, 2.92), (-.05, 2.6), (-.20, 2.2), (-.55, 2.05), (-.92, 2.3), (-.90, 2.75), (-.5, 3.02), (-.30, 3.05), (-.28, 3.35), (.02, 3.35), (.03, 3.08), (-.2, 3.0), (.10, 2.65), (.6, 2.62), (1.5, 2.70), (2.4, 2.70), (3.1, 2.58), (3.45, 2.1), (3.45, 1.4), (3.35, .6), (3.35, .05), (3.9, .02), (4.35, .05), (4.3, .18), (3.7, .16), (3.35, .1), (3.1, .7), (2.95, 1.35), (2.4, 1.72), (1.6, 1.78), (1.0, 1.75), (.85, 1.5), (.82, .8), (.80, .05), (.45, -.02)]); CRd = smooth(CR, 6)
def resam(P, n=300): L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); return np.stack([np.interp(np.linspace(0, L[-1], n), L, P[:, i]) for i in (0, 1)], 1)
from mums import crawl_mum, stand_mum
NL = 1000; CRr, SPr = resam(crawl_mum(), NL), resam(SPd, NL)
def ask2(R, t):
    zi = ss(136.98, 137.34, t); H = np.array([1.05, -1.0]); z = math.exp(math.log(.98) * (1 - zi) + math.log(13.) * zi ** 1.3); s = shake(R, t, .03, z)
    if t < 137.36:
        c = np.array([0, 0]) * (1 - ss(136.98, 137.2, t)) + H * ss(136.98, 137.2, t); cam = (c[0] + s[0], c[1] + s[1], z, 0); bg = page(R, [(133.70, '#FFD400', .3)], t, (0, 0, .95, 0), '#FFD400'); fl = ss(133.62, 133.86, t); ls = [out(q, q + .12, t, 3) for q in C25[:3]]; L = .42 * sum(ls) / 3; sc = .80; PP = []
        for i in range(16): p1, d1 = ell2(math.pi / 2 - 2 * math.pi * (i + 1) / 17); b1 = math.atan2(d1[1], d1[0]); S2, d2 = ringG(t, i, .35 + .8 * L); S2 = S2 + d2 * -.55 + [0, -1.05]; b2 = b1 + math.pi; S = p1 * (1 - fl) + S2 * fl; b2 = math.atan2(d2[1], d2[0]); db = (b2 - b1 + 2 * math.pi) % (2 * math.pi); u = P2(b1 + db * fl); PP.append((pose2(S, u, sc, sit(1.))[0], u, i))
        for P, u, i in PP: lk = np.array([0, -1.]) - P[HEAD]; lk = lk / np.linalg.norm(lk); g = max([math.exp(-(t - q) / .22) for q in C25[:3] if t > q] or [0]); man(R, P, np.zeros((12, 2)), i, AGE[i], sc, 'grin', lk, g * .9 if t < C25[3] else (.7 * kick(t, .16) if i % 3 == int(t / BEAT) % 3 else 0), 0, 1.1 + .25 * g, stool=True)
        f = np.array([0, 2.6]) * (1 - fl) + np.array([0, -2.35]) * fl; P = stand(f, (0, 1), .82); P[HR] = H; P[ER] = (P[CHEST] + H) / 2 + [0, -.15]; hero(R, P, 'flat' if t > 134. else 'grin', (.7, -.6) if t < 135.8 else (math.sin(t * 6), .3), 0, 1.3, .82, None, 1.12); stool1(R, H + [.10, .05], .5 + .06 * math.sin(t * 9), 1.15, t); R.line(ell(H + [-.05, -.1], .10, .10), .12, HSTY[2], 1.3)
        for i in range(15):
            q = (C25[3:] + C26[:2])[i // 3]; e = t - q - (i % 3) * .03
            if e > 0 and zi < .5: a = i * 2.399 + .3; P, u, i2 = PP[(i * 7 + 1) % 16]; src = P[CHEST]; to = H + P2(math.atan2(*(src - H)[::-1])) * (.95 + .22 * (i % 3) + .08 * math.sin(t * 16 + i)); x = out(0, .13, e, 3); arm(R, src, src + (to - src) * x, INK, wear(i2, 30)[2], .20, True, t)
        say(R, 25, t, [(-6.5, 3.2, 2.1, INK, 0, -.1), (-4.5, 3.35, 2.1, INK, 0, .05), (-2.5, 3.15, 2.1, INK, 0, -.04), (2.3, 3.2, 2.3, INK, 0, -.05), (4.5, 3.35, 2.3, INK, 0, .05), (6.7, 3.2, 2.3, INK, 0, -.05)], (0, 0, .98, 0)); say(R, 26, t, [(-1.2, 1.8, 1.9, W_, 0, -.05), (1.0, 1.9, 1.9, W_, 0, .05)], cam, front=True) if False else None; return cam, bg
    # 钻进红塑料里面：原来是一根线绕出来的。跟着线走，退开一看，是她
    mo = ss(139.35, 140.25, t); s1, o1_ = 6.2, np.array([0, 1.1]); s2, o2_ = 1.06, np.array([.55, -3.75]); A = SPr * s1 + o1_; B = CRr * s2 + o2_; Q = A * (1 - mo) + B * mo; Q = Q + np.stack([np.sin(np.arange(NL) * .093 + t * 16), np.cos(np.arange(NL) * .081 + t * 14)], 1) * .16 * math.sin(math.pi * mo); u = .04 + .90 * ss(137.5, 139.6, t) ** .9; hd = Q[int(u * (NL - 1))]; far = ss(139.30, 140.15, t); z = (3.4 - 1.0 * ss(137.4, 138.2, t)) * (1 - far) + 1.0 * far; c = hd * (1 - far); cam = (c[0] + s[0], c[1] + s[1], z, .10 * math.sin(t * 2.2) * (1 - far)); page(R, [(137.36, PAPER, .5)], t, cam, '#F0142F'); g_ = ss(137.55, 138.3, t); bg = rgb('#F0142F') * (1 - g_) + rgb(PAPER) * g_; w = .16 * (1 - far) + .14 * far; R.line(Q, w, RED, 1.2, seed=.31, h=1.2, jit=.008)
    if t < 137.8: R.line(Q + [.02, .03], .62, '#F0142F', 1.2, a=ss(137.36, 137.8, t), jit=.03)
    if t > 139.95:
        bz = o2_ + np.array([2.25, 2.60]) * s2; pop = out(139.95, 140.15, t, 3); sw = math.sin(t * 9.2); r = sit(1.); r[[FL, FR]] = [(-.75 + .10 * sw, -.45), (-.35 - .10 * sw, -.62)]; r[[KL, KR]] = [(-.72, .25), (-.42, .20)]; P = pose2(bz + [0, .05 + 3 * (1 - pop)], (0, 1), .95, r)[0]; hero(R, P, 'grin', (-.6, .2), 0, 1.25, .95, slv=True)
    say(R, 26, t, [(-6.85 + 1.62 * (j % 4) + .3 * (j > 3), 3.25 - 1.85 * (j > 3) + .16 * math.sin(t * 5 - j * .9), 1.65, INK, 0, .05 * math.sin(j * 2.6)) for j in range(8)], cam, front=t < 139.7); return cam, bg
# ---------------- 挤兑 142.1–149.9；凳子山 –155.4 ----------------
G9 = -4.0; CT2 = C27 + C28; NP = 10; PXs = lambda j: -10.4 + 1.18 * j; HX = 5.4; r9 = np.random.default_rng(21)
REST9 = []                                                              # 堆：一行一行往上，越往上越少
for q in range(12):
    n_ = 19 - int(q * 1.55); [REST9.append((HX * 0 + (k_ - (n_ - 1) / 2) * 1.22 + r9.uniform(-.2, .2), G9 + .62 + q * .86 + r9.uniform(-.1, .1), r9.choice([0, math.pi, 1.57, -1.57, .5, -.6, 2.6]) + r9.uniform(-.2, .2))) for k_ in range(n_)]
REST9 = np.array(REST9); RW = np.concatenate([[q] * (19 - int(q * 1.55)) for q in range(12)])
def scorn(R, t):
    lh = max([math.exp(-(t - q) / .25) for q in C29 if t > q] or [0.]); ce = ss(147.6, 148.0, t); z = .74 + .04 * lh; s = shake(R, t, .04 + .07 * lh, z); cam = (-1.9 * (1 - ce) + s[0], .75 + s[1] + .4 * ce, z, .03 * math.sin(t * 40) * lh); bg = page(R, [(142.12, '#FFD400', .1)], t, cam, PAPER); R.line([(-16, G9 - .1), (16, G9 - .1)], .22, '#FF8A00', 1.1, seed=.5); hx = HX * (1 - ce)
    fly = []
    for j in range(NP):
        q = CT2[j]; e = t - q; i = (j * 5 + 2) % 16; x = PXs(j); lv = max(t - q - .55 - .06 * j, 0); x2 = x - 1.2 * lv - 9 * lv * lv
        if x2 > -17:
            wk = lv > 0; r = {}
            if -.10 < e < .30: kk_ = math.sin(min(max((e + .10) / .30, 0), 1) * math.pi); r = {FR: (.26 + 1.1 * kk_, -1.05 + .9 * kk_), KR: (.22 + .5 * kk_, -.2 + .35 * kk_)}
            if wk: ph = t * 20 + j; r = {FL: (-.55 * math.sin(ph), -1.0 + .4 * max(math.cos(ph), 0)), FR: (.55 * math.sin(ph), -1.0 + .4 * max(-math.cos(ph), 0))}
            P = stand((x2, G9), (-.12 * (0 < e < .3) - .2 * wk, 1), .95, r=r); man(R, P, np.zeros((12, 2)) - [8 * wk, 0], i, AGE[i], .95, 'grin', (.9, -.1) if not wk else (-1, 0), .8 * math.exp(-max(e, 0) / .3) * (e > 0) if not wk else .5 * kick(t, .15), 0, 1.1)
        if e <= 0: fly.append((x + .75, G9 + .65, 0., 1.))
        else: T_ = .62; dx, dy = HX + (-1.7, 1.8, -2.9, 2.9, -1.1, 1.2, -4.0, 0.2, 4.1, -2.2)[j], G9 + .6 + (0, 0, 0, 0, .85, .85, 0, 3.6, 0, .85)[j]; f = min(e / T_, 1); y = (G9 + .65) * (1 - f) + dy * f + 11 * f * (1 - f) * .62; e3 = max(e - T_, 0); y += abs(math.sin(min(e3 / .25, 1) * math.pi)) * .5 * (e3 < .25); fly.append(((x + .75) * (1 - f) + dx * f - (HX - hx) * 1., y, -7.5 * (1 - f) + (0., 2.8, -.5, 1.57, 3.3, .4, -1.5, .12, 3.0, .7)[j], 1.)); crumbs(R, np.array([dx - (HX - hx), dy - .4]), e3 if f >= 1 else 9, 1.3, W_, j)
    # 他坐在自己那把上，凳子一把把砸过来
    hit = max([math.exp(-(t - q - .62) / .12) for q in CT2 if t > q + .62] or [0]); bur = t > C29[2] + .16
    if not bur: r = sit(1.); P = pose2((hx, G9 + .70), (.10 * hit * math.sin(t * 50), 1 - .1 * hit), .95, r)[0]; stool1(R, (hx, G9 + .65), 0, 1.0, t); hero(R, P, 'flat' if t < 143.4 else 'scream' if hit > .3 else 'flat', (-.9, .3) if t < 147.7 else (0, 1), .5 * hit + .8 * ss(147.7, 147.9, t), 1.35)
    if fly: F = np.array(fly); stools(R, F[:, 0], F[:, 1], F[:, 2], F[:, 3] * 1.12, t)
    for m, (q, a, b) in enumerate(zip(C29, (0, 2, 5), (2, 5, 12))):     # 三个字：三车
        k_ = (RW >= a) & (RW < b); X = REST9[k_]; e = t - q + .30 - (RW[k_] - a) * .035 - (np.arange(k_.sum()) * .618 % 1) * .10; ok = e > 0
        if ok.any(): X, e = X[ok], e[ok]; T_ = .30; f = np.minimum(e / T_, 1); y = X[:, 1] + 13 * (1 - f ** 2); bo = np.maximum(e - T_, 0); y = y + .35 * np.abs(np.sin(np.minimum(bo / .2, 1) * math.pi)); stools(R, X[:, 0], y, X[:, 2] + (1 - f) * 5, np.full(len(X), 1.25), t)
    for j, (ch, q, b) in enumerate(CH(27) + CH(28)):
        if t > q - .02 and t < C29[0] - .1: k_ = t - q; x, y, sz = (-10.0 + 2.55 * j, 4.9, 2.7) if j < 3 else (-10.2 + 1.75 * (j - 3), 2.5, 2.05); n0 = len(R.S); han(R, ch, x, y + .06 * math.sin(t * 8 + j), sz * (1 + .35 * math.exp(-max(k_ - .1, 0) / .055) * (k_ > .1)), min((k_ + .02) / .13, 1), INK, rot=.09 * math.sin(j * 2.2), seed=j); onpaper(R, n0)
    for j, (x, y, sz) in enumerate(((-7.0, 4.3, 4.6), (-1.6, 4.4, 5.4), (5.0, 3.8, 7.2))):
        if t > C29[j] - .02: k_ = t - C29[j]; n0 = len(R.S); han(R, CH(29)[j][0], x, y, sz * (1 + .35 * math.exp(-max(k_ - .08, 0) / .06) * (k_ > .08)), min((k_ + .02) / .10, 1), INK, rot=(-.12, .10, -.06)[j] + .03 * math.sin(t * 30) * lh, seed=j, wild=1.3)
    return cam, bg
MK = [q for q, v in K if 149.9 < q < 154.2 and v > .55]
_mr = np.random.default_rng(8); MROW = [np.stack([(np.arange(n_) - (n_ - 1) / 2) * 1.16 + _mr.uniform(-.22, .22, n_), np.full(n_, -.86 * q) + _mr.uniform(-.14, .14, n_), _mr.choice([0, 0, math.pi, 1.57, -1.57, .5, -.6, 2.6], n_) + _mr.uniform(-.25, .25, n_)], 1) for q in range(46) for n_ in [1 + int(q * .92 + .5)]]
_cr = np.random.default_rng(14); CL = [((-1) ** q * _cr.uniform(5.0, 9.0), 7.5 + q * 2.1, _cr.uniform(.9, 1.6)) for q in range(16)]
def clouds(R, x, y, s, t):
    for a, b, r in ((-1.1, -.1, .6), (0, .25, .85), (1.1, -.05, .65)): R.fill(ell((x + a * s, y + b * s), r * s, r * .72 * s), W_, w=.30 * s, gap=.5, pr=1.05, ov=.04)
MT9 = [(153.98, 23., -5.5, 1.25, 4, '#1F6BFF'), (154.16, -24., -3.5, 1.2, 8, '#FF3D8B'), (154.32, 12.5, -13.5, 1.6, 13, '#00B46E'), (154.66, -11.5, -15.5, 1.75, 1, '#7A3BFF'), (154.83, 33.5, -13., 1.7, 6, '#FF8A00'), (155.08, -34., -14.5, 1.8, 10, '#00A8E8'), (155.17, 1.5, -23.5, 1.9, 15, '#FF5FA8')]      # 顶上来的时刻、在哪、山尖比他低多少、多大、谁、什么颜色
_M9 = {}
def _mt9(R, j, b):
    """别人的山：也是凳子堆的，各是各的颜色。画一遍存着"""
    if (j, b) not in _M9:
        q, x, y, s, i, c = MT9[j]; keep, rg = R.S, R.rng; R.S, R.rng = [], np.random.default_rng(300 + j * 7 + b); N_ = 30 if y < -10 else 44; hw = lambda d: .55 + d * .60; D_ = np.linspace(.6, N_ * .86 + 2, 10); H_ = np.vstack([np.stack([-hw(D_), -D_], 1), np.stack([hw(D_), -D_], 1)[::-1]]); R.fill(H_, {'#FF8A00': '#FF4A00'}.get(c, '#%02X%02X%02X' % tuple(int(int(c[v:v + 2], 16) * .72) for v in (1, 3, 5))), w=.62, gap=.55, pr=1.05, ov=.05, ang=.5 + j, seed=.2); X = np.concatenate([m_ for m_ in MROW[:N_]]); n0 = len(R.S); stools(R, X[::-1, 0], X[::-1, 1], X[::-1, 2], np.full(len(X), 1.25), b / 12 + .01); A = np.concatenate(R.S[n0:]); del R.S[n0:]; cc = rgb(c); l_ = A[:, 8:11] @ np.array([.5, .3, .2], np.float32); A[:, 8:11] = np.where(l_[:, None] > .72, cc * .45 + .55, np.where(l_[:, None] < .36, cc * .22, cc * .93 + .07)); R.S.append(A); _M9[j, b] = np.concatenate(R.S).astype(np.float32); R.S, R.rng = keep, rg
    return _M9[j, b]
def others(R, t, top, front):
    from act import snap
    """退远了才看见：旁边一座一座都是山，每座尖上都坐着一个人，谁也够不着谁"""
    for j in sorted(range(len(MT9)), key=lambda k_: -MT9[k_][2]):
        q, x, y, s, i, c = MT9[j]; e = t - q + .05
        if e <= 0 or (y < -10) != front: continue
        u = snap(e, 2.6, .55); ap = np.array([x, top + y - 44. * (1 - u)]); A = _mt9(R, j, int(t * 12 + 1e-6) % 3).copy(); A[:, 0:8] *= s; A[:, [0, 2]] += ap[0]; A[:, [1, 3]] += ap[1]; R.S.append(A); r = sit(1.); w = math.sin(t * 6 + j) * .12; r[[FL, FR], 0] += [w, -w]
        if e < .32: r[[HL, HR]] = [(-1.0, 2.9), (1.0, 2.9)]; r[[EL, ER]] = [(-.85, 2.0), (.85, 2.0)]
        P = pose2(ap + [0, .95 * s], (.05 * math.sin(t * 7 + j), 1), .95 * s, r)[0]; stool1(R, ap + [0, .92 * s], 0, 1.25 * s, t); kid(R, P, np.zeros((12, 2)), STY[i], .95 * s * 1.1, 'grin' if e < .32 else 'flat', (math.copysign(1, math.sin((t - 152.5) * 3.4 + j * 1.3)), 0), .6 * math.exp(-e / .2), 0, 1.3, stool=False, hs=1.15)
def mountain(R, t):
    """每一鼓，山在他屁股底下长一截。长到顶，退开一看，就他一个"""
    H = 7.2 + sum(2.6 * out(q, q + .20, t, 3) for q in MK); far = ss(153.0, 154.1, t); zz = .74 * (1 - ss(149.95, 151., t) * .0); z = zz * (1 - far) + .205 * far; k = kick(t, .1); s = shake(R, t, .05 * (1 - far * .7), z); top = G9 + .6 + H; tl = G9 + .6 + 7.2 + sum(2.6 * out(q + .10, q + .55, t, 2) for q in MK); cy = (tl + .1) * (1 - far) + (top - 13.0) * far; z *= 1 - .20 * ss(153.9, 155.6, t); cy = max(cy, (top + 4.25 - 4.45 / z) * ss(150.3, 150.5, t) - 99 * (t < 150.3)); cam = (s[0] + .4 * math.sin(t * 1.3) * (1 - far), cy + s[1], z, .04 * math.sin(t * 2.1) * (1 - far)); bg = page(R, [(149.95, '#00C2F0', .5), (152.6, '#FFE100', -.4)], t, cam, '#C79BFF'); [clouds(R, x_, y_, s_, t) for x_, y_, s_ in CL if abs(y_ - cy) < 6 / z + 2]; X = np.concatenate([m_ for q, m_ in enumerate(MROW) if top - .86 * q > (cy - 5.6 / z) and top - .86 * q > G9 - 1 - 40 * far]); hop = .10 * k
    if t > 153.8: others(R, t, top, False)
    if len(X) and t > 152.8: ys = np.linspace(top - .9, max(cy - 5.6 / z, (X[:, 1] + top).min()), 16); hw = np.array([max([abs(a_) for a_, b_ in X[:, :2] if abs(b_ + top - y_) < 1.3] or [.3]) for y_ in ys]) * .93; R.fill(np.vstack([np.stack([-hw, ys], 1), np.stack([hw, ys], 1)[::-1]]), '#E8420F', w=.62, gap=.55, pr=1.05, ov=0, ang=.4, seed=.2)     # 山身子：缝里不漏云
    jig = np.sin(np.arange(len(X)) * 1.7 + t * 40) * .05 * k; stools(R, X[::-1, 0], (X[:, 1] + top + jig)[::-1], X[::-1, 2], np.full(len(X), 1.25), t)
    em = out(150.06, 150.75, t, 3); r = sit(1.); up = 1 - ss(151.9, 152.5, t); r[HL] = r[HL] * (1 - up) + np.array([-1.0, 2.9 + .3 * math.sin(t * 17)]) * up; r[HR] = r[HR] * (1 - up) + np.array([1.0, 2.9 + .3 * math.cos(t * 17)]) * up; r[EL] = r[EL] * (1 - up) + np.array([-.85, 2.0]) * up; r[ER] = r[ER] * (1 - up) + np.array([.85, 2.0]) * up; sw = math.sin(t * 6) * .12; r[[FL, FR], 0] += [sw, -sw]; P = pose2((0, top + .95 - 2.6 * (1 - em) + hop), (.04 * math.sin(t * 7), 1), .95, r)[0]; stool1(R, (0, top + .92 - 2.6 * (1 - em) + hop), 0, 1.25, t); hero(R, P, 'grin' if t < 152.5 else 'flat', (0, .5) if t < 152.5 else (math.copysign(1, math.sin((t - 152.5) * 3.4)), .0), .9 * kick(t, .25) if t < 152.3 else 0, 1.3)
    if t > 153.8: others(R, t, top, True)
    if t < 150.45:                                                          # 上一张的三声重音，被长起来的山顶飞
        e = t - 149.90; q = max(e, 0) ** 1.6 * 34
        for j, (x, y_, sz, ro) in enumerate(((-7.0, 4.3, 4.6, -.12), (-1.6, 4.4, 5.4, .10), (5.0, 3.8, 7.2, -.06))): zz_ = .80 / z; dx = (-1.1, -.25, 1.)[j] * q; han(R, CH(29)[j][0], cam[0] + (x + dx) * zz_, cam[1] + (y_ - 1.0 + q * .75) * zz_, sz * zz_, 1, INK, rot=ro + (.5, -.3, -.6)[j] * e * 2.2, seed=j, wild=1.3)
    return cam, bg
SC5 = [(111.77, cry2), (114.5, mother2), (119.58, show2), (125.08, join), (133.68, ask2), (142.10, scorn), (149.93, mountain)]
