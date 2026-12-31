# -*- coding: utf-8 -*-
"""前两次哭，跟高潮是同一只手（d044）。
35.14 小孩：躺在地上撒泼，鼓敲一下蹬一脚，蹬得自己在地上转圈，眼泪甩成风车。镜头钻进他嘴里，嗓子眼那头是白纸，纸上站着妈妈。
111.77 大人：满脸胡茬皱纹，张嘴一嚎，嗓子里躺着的还是那个撒泼的小孩。镜头又钻进去，这回那头是一片红。
177.34 第三次在 climax8。"""
import math, numpy as np
import knot7 as K7
from knot7 import *; from scrawl import *
from climax8 import wd, bake, cat8, rise
from song import kick, snare, ss, K, S
from lib import CH, say
HK = sorted([(q, v) for q, v in K if v > .45] + [(q, v) for q, v in S if v > .45])
def hits(a, b, gap=.12):
    O = []
    for q, v in HK:
        if a < q < b and (not O or q - O[-1] > gap): O.append(q)
    return O
BT = lambda a, b: [q for q in 2.786 + np.arange(700) * 60 / 176 if a < q < b]
def tf(D, s=1., rot=0., x=0., y=0., z=0., px=0., py=0.):
    """整张画放大、转、挪；绕 (px,py) 转"""
    P, W, C, B = D; c, n = math.cos(rot) * s, math.sin(rot) * s; X, Y = P[..., 0] - px, P[..., 1] - py; return np.stack([x + X * c - Y * n, y + X * n + Y * c, z + P[..., 2] * s], -1), W * s, C, B
def word(R, t, tick, ch, a, end, x, y, S, c, ro=0., src=None, seed=0, hit=0., tilt=0., fly=(9, 3), zc=1., oc=(0, 0), ex=3.2, dt=.15):
    """一个字：a 那一刻砸到位，end 甩走"""
    if not a - .13 < t < end + dt: return
    x, y, S = x / zc + oc[0], y / zc + oc[1], S / zc
    P, W, C, B = wd(ch, seed); k = t - a; S = S * (1 + .20 * math.exp(-max(k, 0) / .06) * math.cos(max(k, 0) * 26) * (k > 0) + .07 * hit * (k > .1)); ro = ro + tilt * (k > .05); cc, n = math.cos(ro) * S, math.sin(ro) * S; Q = np.stack([x + P[..., 0] * cc - P[..., 1] * n, y + P[..., 0] * n + P[..., 1] * cc, np.zeros(P.shape[:2])], -1); D = (Q, W * S, np.tile(rgb(c), (len(P), 1)), np.full(len(P), .8)); o = np.array([x, y, 0]); s0 = np.array([*(src if src is not None else (x, y)), 0.])
    if k < 0: D = swirl8(((Q - o) * .10 + s0, D[1] * .3, D[2], D[3]), D, (k + .13) / .13, 5 + seed, .9, .3, .5, (x, y))
    elif t > end: D = swirl8(D, ((Q - o) * ex + o + np.array([fly[0] * np.sign(x - oc[0]) / zc, fly[1] / zc, 0.]), D[1] * .3, D[2], D[3]), (t - end) / dt * .8, 5 + seed, 1.6, 1.2, .6, (x, y))
    draw(R, D, Eye(), tick + seed, .012, 1.25, 1.1)
A8 = lambda a: 2.786 + round((a + .06 - 2.786) / (60 / 176 / 2)) * 60 / 176 / 2                 # 收到八分音符的一半
# ---------- 躺在地上撒泼 ----------
def body(t, kk, op):
    """头在原点。kk 第几脚（小数＝这一脚蹬到哪了）"""
    s = Sk(23); n = int(kk); f = kk - n; e = 1 - (1 - min(f * 1.0, 1)) ** 3; L = [0., 0.]; L[n % 2] = e; L[1 - n % 2] = 1 - e * .9; w = .30
    for d, q in ((-1, L[0]), (1, L[1])):
        h = np.array([d * .34, -2.75]); kn = np.array([d * (1.45 - .75 * q), -3.05 - .55 * q]); ft = np.array([d * (1.25 - .15 * q), -2.75 - 2.15 * q]); wb = .10 * math.sin(t * 46 + d); s.l([h, kn, ft + [wb, 0]], w * 1.25, RED, 2, .05); s.l([ft + [wb, 0], ft + [wb + d * .42, -.10]], w * 1.25, RED, 2, .03)
    s.scr([(-.55, -1.3), (.55, -1.3), (.72, -2.9), (-.72, -2.9)], WHT, .30, .7, .4, .15, .02, .2); s.l([(-.55, -1.3), (-.74, -2.95), (.74, -2.9), (.55, -1.3)], .15, RED, 3, .06, False)
    for d, q in ((-1, L[1]), (1, L[0])):
        sh = np.array([d * .50, -1.65]); el = np.array([d * (1.75 + .2 * q), -2.35 + .5 * q]); hd = np.array([d * (2.65 - .2 * q), -2.75 + 2.35 * q]); s.l([sh, el, hd], .34, WHT, 2, .02); s.l([sh, el, hd], .14, RED, 3, .06); v = hd - el; a = math.atan2(v[1], v[0])
        for u in (-.7, -.2, .3, .8): s.l([hd, hd + P2(a + u) * .42], .13, RED, 1, .02)
        if q > .3 and f < .5:                                             # 拳头砸地：几道短线
            for u in np.linspace(-1.2, 1.2, 5): s.l([hd + P2(a + u) * (.55 + f), hd + P2(a + u) * (.85 + 1.4 * f)], .10, WHT, 1, .02)
    return s.out()
def tant(t, th, kk, op, look=(0, 0), tear=1., deep=None, gr=1.):
    """撒泼的小孩。deep：嗓子眼那头是什么颜色"""
    F = K7.face(t, op, 0, tear, look, 3, 1.9); L = [body(t, kk, op), tf(F, .47)]
    if deep: L.append(tf(throat(op, deep, gr), .47))
    return tf(cat8(L), 1., th, 0, 0, 0, 0, -.85)
def throat(op, col, gr=1.):
    """嗓子：一圈一圈往里，尽头一片 col"""
    s = Sk(77); c, rx, ry = K7.mouth(op); s.ell((c[0], c[1]), rx * .30 * gr, ry * .34 * gr, col, .30 * gr ** .5, .5, .4, .05, -9., .1, 40);
    for i in range(7): s.loop(c, rx * (.80 - .07 * i), ry * (.80 - .06 * i), .16, (RED, PNK, WINE, RED, ORG, RED, PNK)[i], 1.7, .07, z=-1.6 - 1.1 * i)
    return s.out()
def mouthat(op, th): m = np.array([0, K7.mouth(op)[0][1]]) * .47 + [0, .85]; c, n = math.cos(th), math.sin(th); return np.array([m[0] * c - m[1] * n, m[0] * n + m[1] * c])
def sprinkle(t, th, n, r0=1.1, seed=7, k=1., per=.62, vmax=17):
    """眼泪：在甩出去的那一刻是什么方向就往什么方向飞，所以甩成一个风车"""
    s = Sk(seed); r = np.random.default_rng(seed)
    for i in range(n):
        s.n_(); ph = r.random(); v = r.uniform(7, vmax); da = r.normal() * .55; w = r.uniform(.14, .42); sd = 1 if i % 2 else -1; q = (t / per + ph) % 1; age = q * per; a = th(t - age) + math.pi / 2 - sd * (.95 + da); u = np.linspace(max(age - .085, 0), age, 6); X = np.outer(r0 + v * u, P2(a)); s.put(np.column_stack([X, .3 + 2.0 * u]), w * k * np.array([.3, 1.1, .9]) * (1 - q ** 4), (WHT, BLU, WHT, '#9FE3FF', BLU)[i % 5])
    return s.out()
def scuff(R, th, t0, t, cam, tick, cs, seed=91):
    """鞋跟在地上蹭出来的圈"""
    s = Sk(seed); T = np.linspace(t0, t, 40); A = np.array([th(q) for q in T])
    for i in range(26): s.n_(); r = s.r.uniform(2.6, 4.7); o = s.r.uniform(-.55, .55) - math.pi / 2 + (math.pi if i % 5 == 0 else 0); m0, m1 = sorted(s.r.uniform(0, 1, 2)); m1 = max(m1, m0 + .15); a = np.interp(np.linspace(m0, min(m1, 1), 24), np.linspace(0, 1, 40), A) + o; s.put(np.column_stack([np.cos(a) * r * (1 + .02 * np.sin(a * 5)), np.sin(a) * r, np.full(24, -.1)]), s.r.uniform(.08, .26), cs[i % len(cs)])
    draw(R, s.out(), cam, 3, .01, .8, .6)
# ================= 35.14–38.05 =================
A1 = 35.14; C4 = [c[1] for c in CH(4)]; H1 = BT(35.4, 37.4); W1 = [A8(q) for q in C4[:3]] + [37.93]
def kk1(t): i = sum(q <= t for q in H1); return i + (min((t - H1[i - 1]) / .15, .999) if i else min(max((t - A1) / .2, 0), .999))
def th1(t): return .55 - sum((.62 if i % 4 != 3 else 1.0) * (1 - math.exp(-max(t - q, 0) / .09)) for i, q in enumerate(H1)) - .35 * (t - A1)
def op1(t): return .45 + .55 * max([math.exp(-(t - q) / .5) for q in W1[:3] if t > q] or [0.]) + .55 * ss(37.35, 37.62, t) + .14 * max([rise(t - q, .1) for q in H1 if t > q] or [0.])
def cry(R, t):
    tick = int(t * 12 + 1e-6)
    if t > 37.92:
        from o2 import motherpage
        o = motherpage(R, t); word(R, t, tick, CH(4)[3][0], W1[3], 38.66, 4.5, -1.3, 3.5, RED, -.07, (0, 0), 203, zc=o[0][2]); return o
    op = op1(t); dv = ss(37.46, 37.93, t); th = th1(t); hit = max([rise(t - q, .12) for q in H1 if t > q] or [0.]); m = mouthat(op, th); d = 12.6 - .9 * hit + 6 * (1 - ss(A1, A1 + .22, t)) ** 2; q = dv ** 1.7; d = d * (1 - q) + (-3.75) * q; g = min(dv * 1.6, 1); cam = Eye(m[0] * g, m[1] * g, d, 0, 0, .05 * math.sin(t * 7) + (-.5 * q))
    R.bg = '#FF4F9A' if t < A1 + .12 else '#00AEEF'; ground(R, '#00AEEF', ss(A1, A1 + .15, t) if t < A1 + .15 else 1, .5, 41, .62, .92) if d >= 1.5 else None
    scuff(R, th1, A1 + .1, t, cam, tick, (WHT, BLU, '#7FD8FF')) if t > 35.5 else None
    draw(R, sprinkle(t, th1, 90), cam, tick, .02); ground(R, WINE, 1, 1.2, 43, .62, .92) if d < 1.5 else None; D = tant(t, th, kk1(t), op, (.3 * math.sin(t * 9), .2), 0., WHT, 1 + 3.2 * ss(37.78, 37.90, t)); draw(R, D, cam, tick, .030)
    P = [(-5.75, 1.75, 3.7, INK, -.06), (5.7, 1.9, 3.3, INK, .06), (-5.75, -1.95, 3.7, INK, .05), ]
    for j, (x, y, sz, c, ro) in enumerate(P): word(R, t, tick, CH(4)[j][0], W1[j], 37.52, x, y, sz, c, ro, m, 200 + j, hit, .04 * math.sin(t * 30) * hit)
    return (0, 0, 1, 0), R.bg
# ================= 111.77–114.5 =================
A2 = 111.77; C21 = [c[1] for c in CH(21)]; H2 = BT(111.8, 114.2); W2 = [A8(C21[0]), 112.95, A8(C21[2]), 114.27]; ZK, SK_ = -8.2, .36
def kk2(t): i = sum(q <= t for q in H2); return i + (min((t - H2[i - 1]) / .15, .999) if i else 0)
def th2(t): return .35 + sum((.62 if i % 4 != 3 else 1.0) * (1 - math.exp(-max(t - q, 0) / .09)) for i, q in enumerate(H2)) + .35 * (t - A2)
def old(t, op):
    """大人脸上多出来的：抬头纹、眼袋、胡茬、领带"""
    s = Sk(33); c, rx, ry = K7.mouth(op)
    b = .2 - .35 * op - 3.9 - .35 * op; s.l([(-1.5, b + .45), (0, b - .5), (1.5, b + .45)], .24, INK, 3, .06, False); T_ = [(-.42, b - .35), (.42, b - .35), (.30, b - 1.0), (.80, b - 3.), (-.80, b - 3.), (-.30, b - 1.0)]; s.scr(T_, BLU, .3, .6, .6, .1); s.l(T_ + T_[:1], .16, INK, 3, .05, False)
    for sx, r, yy in ((-1.35, .98, 1.55), (1.40, 1.36, 1.75)):
        for k in range(3): s.l([(sx - r * .9, yy + .3 * op - r * (.80 + .2 * k)), (sx, yy + .3 * op - r * (1.22 + .2 * k)), (sx + r * .9, yy + .3 * op - r * (.78 + .2 * k))], .09, RED if k else INK, 1, .04)
    for i in range(90):
        s.n_(); a = s.r.uniform(math.pi * 1.02, math.pi * 1.98); f = s.r.uniform(.80, .99); x, yy = 3.4 * math.cos(a) * f, .2 - .35 * op + 4.1 * math.sin(a) * f
        if ((x - c[0]) / (rx + .25)) ** 2 + ((yy - c[1]) / (ry + .25)) ** 2 < 1: continue
        s.l([(x, yy), (x + s.r.normal() * .08, yy - s.r.uniform(.16, .34))], .085, INK, 1, .01)
    return s.out()
def cry2(R, t):
    tick = int(t * 12 + 1e-6); pop = max([math.exp(-(t - q) / .5) for q in W2 if t > q] or [0.]); hit = max([rise(t - q, .12) for q in H2 if t > q] or [0.]); sw = (1 if sum(q <= t for q in H2) % 2 else -1) * (1 - 2 * math.exp(-max(t - max([q for q in H2 if q <= t] or [0]), 0) / .07)); op = .70 + .40 * pop + .30 * hit; opk = op1(35.4 + (t - 112.9) % 1.2) if t < 114.0 else 1.0 + .4 * ss(114., 114.3, t); D1 = ss(112.90, 113.24, t); D2 = ss(114.10, 114.50, t); th = th2(t); mk = mouthat(opk, th) * SK_; am = K7.mouth(op)[0]
    ctr = np.array([am[0], am[1] + .25]); dk = ZK + (12.6 - .9 * hit) * SK_; d0 = 14.6 - .9 * hit + 5 * (1 - ss(A2, A2 + .2, t)) ** 2; q1 = D1 ** 1.3; q2 = D2 ** 1.7; d = d0 * (1 - q1) + dk * q1; d = d * (1 - q2) + (ZK - 1.05) * q2; g = min(D1 * 1.5, 1); p = np.array([0, -.95]) * (1 - g) + ctr * g; p = p * (1 - min(D2 * 1.6, 1)) + (ctr + mk) * min(D2 * 1.6, 1); cam = Eye(p[0], p[1], d, .05 * math.sin(t * 5) * (1 - D1), 0, .05 * math.sin(t * 7) + .5 * q2)
    R.bg = '#FF5FA8' if t < 111.95 else '#00AEEF' if t < 113.08 else '#4A0016'
    if t < 113.16: ground(R, '#00AEEF', min((t - 111.75) / .17, 1), .5, 41, .62, .92)
    if D1 > .3: ground(R, '#6A0A22', min((D1 - .3) / .4, 1), 1.2, 43, .62, .92)
    if D1 < .98: draw(R, tf(K7.face(t, op, 0, 1.15, (0, .1), 5), 1, .02 * math.sin(t * 17) + .075 * sw), cam, tick, .03); draw(R, tf(old(t, op), 1, .02 * math.sin(t * 17) + .075 * sw), cam, tick, .02)
    KD = tf(tant(t, th, kk2(t), opk, (0, .2), 0., RED, 1 + 3.2 * ss(114.33, 114.46, t)), SK_, 0, ctr[0], ctr[1], ZK)
    s = Sk(66); s.ell((ctr[0], ctr[1]), 1.7, 1.9, '#4A0016', .4, .55, .3, .1, ZK - .4, .1) if D1 < .9 else None
    if s.P: draw(R, s.out(), cam, 3, .01)
    draw(R, tf(sprinkle(t, th2, 70), SK_, 0, ctr[0], ctr[1], ZK), cam, tick, .02); draw(R, KD, cam, tick, .030)
    P = [(-5.9, 1.9, 3.7, INK, -.06, 112.98), (5.9, 1.7, 3.5, WHT, .06, 113.62), (-5.75, 1.6, 3.8, WHT, .05, 114.12), (5.2, -1.2, 3.4, WHT, -.07, 115)]
    for j, (x, y, sz, c, ro, en) in enumerate(P): word(R, t, tick, CH(21)[j][0], W2[j], en, x, y, sz, c, ro, (0, -1), 210 + j, hit, .04 * math.sin(t * 30) * hit)
    return (0, 0, 1, 0), R.bg
def buy2(R, t):
    from buy import buy
    o = buy(R, t); word(R, t, int(t * 12 + 1e-6), CH(21)[3][0], W2[3], 114.80, 5.2, -1.2, 3.4, INK, -.07, None, 213, zc=o[0][2]); return o
