# -*- coding: utf-8 -*-
"""39.40–48.35 第一次：妈妈拽着他飞去玩具店 → 她一样一样扔给他 → 他顶着一摞跑去学校，路边的孩子看见了全追上来 → 刹住，学校里也探出脑袋 → 举高：底下一圈仰着的脸。
那些脸是冲着玩具来的，下一段的“朋友”就是他们。"""
from lib import *; from act import *; from o2 import TH_, TB, TOYS, TT, C5, C6, arm, MP, MS
from cry9 import word, tf, BT, rise; from scrawl import Sk, Eye, draw, ground, swirl8, rs as rs_; import knot7 as K7, photo5 as P5
from who4 import bigface
INK, WHT, YEL, PNK = K7.INK, K7.WHT, K7.YEL, K7.PNK
tick_ = lambda t: int(t * 12 + 1e-6)
def hitp(t, B, d=.12): return max([rise(t - q, d) for q in B if t > q] or [0.])
# ---------- 39.40–40.56 走出去 ----------
G1 = [C5[0] + .06, C5[1] + .06, C5[2] + .06]
def yank(t):
    """她迈开腿往右走，他横着飘在后头，全靠一只手挂着"""
    g = hitp(t, G1, .16); x = sum(1 - math.exp(-max(t - q, 0) / .10) for q in G1); h = np.array([-1.75 + .55 * x + .35 * g, -1.75 + .12 * abs(math.sin(t * 9.2))]); q = MOM.copy(); X, Y = q[:, 0].copy(), q[:, 1].copy(); ph = t * 18.4; f = np.clip((-1.45 - Y) / 1.1, 0, 1); sd = np.where(X < 2.5, 1, -1); q[:, 0] += sd * .85 * math.sin(ph) * f + np.maximum(Y, 0) * (.10 + .06 * g) - .22 * np.clip(-Y, 0, 1.6) * (1 + .4 * math.sin(ph)); q[:, 1] += np.maximum(sd * math.cos(ph), 0) * .55 * f; q = rs_(q * .80 + h, 26 * 40); s = Sk(13)
    for k in range(3): [s.l(q[i * 40:(i + 1) * 40 + 1], (.17, .10, .08)[k], RED, 1, (.0, .035, .05)[k], False) for i in range(26)]
    w = math.sin(t * 26); s.at(h[0], h[1], 1.18, -1.22 - .22 * g + .10 * math.sin(t * 11)); K7.guy(s, [(-.42, -1.45), (-.05, -2.25), (.05, -3.1), (-.95, -2.0), (-1.45, -1.3 + .3 * w), (.45, -1.25), (.02, -.05), (-.35, -3.75 + .25 * w), (-.55, -4.45 + .4 * w), (.45, -3.7 - .25 * w), (.65, -4.4 - .4 * w)], .75 + .5 * g, (.7, .5), 1.05, tilt=.55); return s.out()
def still_mom():
    s = Sk(12); q = rs_(MOM * MS + MP, 26 * 40)
    for k in range(2): [s.l(q[i * 40:(i + 1) * 40 + 1], .11, RED, 1, .012 * k, False) for i in range(26)]
    s.at(-2.35, -3.0, .98); K7.guy(s, [(0, 1.0), (0, .25), (0, -.45), (-.4, -.1), (-.35, -.5), (.45, .6), (.75, 1.6), (-.15, -.75), (-.18, -1.1), (.15, -.75), (.18, -1.1)], .1, (.6, .7), .95); return s.out()
def go(R, t):
    z = 1 + .03 * hitp(t, G1); s = shake(R, t, .05); cam = (0, 0, 1, 0); tk = tick_(t); R.bg = '#FF8A00' if t > 39.52 else WHT; e = (t - 39.40) / .14; ground(R, '#FF8A00', min(e, 1), .10, 44, .62, .92) if e > 0 else None; S_ = Sk(45)
    for i in range(34): S_.n_(); y = S_.r.uniform(-4.4, 4.6); L = S_.r.uniform(1.5, 6); v = 34 * S_.r.uniform(.7, 1.2) * (1 + .8 * hitp(t, G1)); x = 11 - ((t * v + S_.r.uniform(0, 30)) % 26); S_.put([(x, y, -1), (x + L * .5, y + .04, -1), (x + L, y, -1)], S_.r.uniform(.10, .34) * min(max(e, 0), 1), (WHT, YEL, WHT, '#FF2E63')[i % 4])
    draw(R, S_.out(), Eye(), tk, .01); cm = Eye(s[0], s[1], 12.2 / z, .12 * math.sin(t * 5), 0, .04 * math.sin(t * 8)); D = yank(t); u = (t - 39.40) / .16; D = swirl8(still_mom(), D, u, 9, .5, .15, .4, (-1, 0)) if u < 1 else D
    P = [(-6.1, 2.6, 3.4, WHT, -.08), (-2.9, 2.75, 3.4, WHT, .06), (5.5, 1.5, 4.4, WHT, -.05)]; h = hitp(t, G1)
    for j, (x, y, sz, c, ro) in enumerate(P): word(R, t, tk, CH(5)[j][0], G1[j], 40.60, x, y, sz, c, ro, (-2, 0), 230 + j, h)
    draw(R, D, cm, tk, .026); return cam, R.bg
# ---------- 40.56–43.2 拆礼物 ----------
SX = -.9
def buy1(R, t):
    e = t - 40.54; tl = ss(41.2, 43.0, t); z = 1. - .30 * tl; s = shake(R, t, .045, z); hb = sum(.10 * math.exp(-((t - q - .03) / .04) ** 2) for q in TT); cam = (-.35 * (1 - tl) + s[0], 2.3 * tl + s[1], z, 0); bg = page(R, [(39.0, '#FF8A00', .15), (40.54, '#A78BFF', .8)], t, cam); tk = tick_(t)
    H = [A + .06 for A in C5[3:]]; h = hitp(t, TT); P = [(2.75, 2.55, 3.3, WHT, -.05), (6.05, 2.75, 3.3, WHT, .05), (3.0, -.95, 3.3, WHT, .04), (6.1, -1.1, 3.0, WHT, -.07)]
    for j, (x, y, sz, c, ro) in enumerate(P): word(R, t, tk, CH(5)[3 + j][0], H[j], 43.12, x, y, sz, c, ro, (SX, 0), 233 + j, h, zc=z, oc=cam[:2])
    toss = sum(math.exp(-((t - q + .22) / .07) ** 2) for q in TT); mh = np.array([-4.55, -1.85 + .10 * toss]); mom(R, mh, .82, flip=-1, w=.15, jit=.012, lean=.05 * toss); p = np.array([SX, -4.1]); r = STAND.copy(); r[[HL, HR]] = [(-.75, 1.0), (.75, 1.0)]; r[[EL, ER]] = [(-.8, .6), (.8, .6)]; P_ = pose2(p + [0, .62 - hb], (0, 1), .95, r)[0]; P_[HEAD, 1] -= hb * 1.2; cord(R, mh, P_[HL], .40, .14, t=t); kid(R, P_, np.zeros((12, 2)), HSTY, .95, 'grin' if t > 41.3 else 'flat', (-.6 if t < 41.6 else 0, 1), .3 if t > 41.3 and snare(t, .2) > .2 else 0, 0, 1.25, stool=False, hs=1.08); y = P_[HL][1] + .12; hh = 0.
    for i in range(8):                                                   # 她从身后一样一样抛过来
        k = t - TT[i]; f = np.clip((k + .36) / .36, 0, 1); q = (hh + TB[i]) / 9; tg = np.array([SX + .05 * math.sin(t * 9 - i * .8) * q * 4, y + hh + TB[i]]); a = np.array([-9., 3.4]); sq = 1 - .25 * math.exp(-max(k, 0) / .07) * math.cos(max(k, 0) * 30) * (k > 0)
        if f > 0: pt = a * (1 - f) + tg * f + np.array([0, (1.6 + hh * .15) * 4 * f * (1 - f)]) if f < 1 else tg; toy(R, TOYS[i], pt[0], pt[1], .12 * math.sin(i * 2.4) + .03 * math.sin(t * 13 + i) * (f == 1) + 6.28 * (1 - f), 1 + (1 - sq) * .3, t)
        if 0 < k < .5: crumbs(R, np.array([SX, y + hh]), k, 1.4, WHT, i)
        hh += TH_[i] * .98
    return cam, bg
# ---------- 43.2–46.36 顶着跑 ----------
V0, T0, TB_ = 11.5, 43.2, 45.50; XE = V0 * (TB_ - T0) + V0 * .10; Xh = lambda t: V0 * (t - T0) if t < TB_ else V0 * (TB_ - T0) + V0 * .10 * (1 - math.exp(-(t - TB_) / .10))
GY = lambda x: -3.25 + (.38 * math.sin(.55 * x) + .20 * math.sin(1.3 * x + 1)) * (1 - ss(XE - 7, XE - 2.5, x)); HOP = BT(43.4, 45.4); SG = 1.05
def hop(t): q = [h for h in HOP if t >= h]; e = (t - q[-1]) / .30 if q else 9; return (1.15 if HOP.index(q[-1]) % 2 == 0 else .55) * 4 * e * (1 - e) if e < 1 else 0.
def base(t): x = Xh(t); return np.array([x, GY(x) + .68 * SG + hop(t)])
def himrun(t):
    x = Xh(t); st = ss(TB_ - .02, TB_ + .12, t); r = gait(x / (4.44 * SG), g=0., **{**RUN, 'lean': .30, 'head': -.12}); a = STAND.copy(); a[HEAD, 0] += .10; e = max(t - TB_, 0); bk = math.exp(-e / .16) * math.cos(e * 14) * st; a[[HEAD, CHEST, HIP], 0] += np.array([-.42, -.28, -.12]) * bk; a[[FL, FR], 0] += np.array([.45, .60]) * bk; r = r * (1 - st) + a * st; c = r[CHEST]; r[[HL, HR]] = c + np.array([(-.55, 1.66), (.60, 1.66)]); r[[EL, ER]] = c + np.array([(-.98, .72), (.98, .72)]); return base(t) + r * SG
def pile(R, B, t, s=.62, n=8, lag=.016, whip=lambda q: 0., pop=lambda i: 0.):
    """一摞。越往上越晚一点到，所以会甩"""
    h = 0.
    for i in range(n):
        u = t - lag * i; b = B(u); q = (h + TB[i] * s) / 8; w = whip(u) * q ** 1.5; toy(R, TOYS[i], b[0] + 8 * math.sin(w), b[1] + h + TB[i] * s - 8 * q * (1 - math.cos(w)) * .5 + pop(i), .12 * math.sin(i * 2.4) + .05 * math.sin(t * 13 + i) - w * 1.1, s, t); h += TH_[i] * s * .98
def whip9(t): e = t - TB_; return .10 * math.sin(t * 9.2) - .16 + (.16 + .95 * math.exp(-e / .28) * math.sin(min(e * 8.5, 12)) if e > 0 else 0)
RK = [(4, 43.62), (2, 44.02), (13, 44.36), (7, 44.74), (1, 45.06)]
def chaser(R, t, m):
    """路边的孩子：先傻看，看着它过去，然后追"""
    i, tp = RK[m]; xw = Xh(tp) + .2; off = 2.7 + 1.75 * m; g = ss(tp + .14, tp + .62, t); xf = Xh(t) - off - .9 * (1 - ss(TB_, TB_ + .5, t)) * 1. ; x = xw + max(xf - xw, 0) * g; run = g * (1 - ss(TB_ + .02 + .05 * m, TB_ + .2 + .05 * m, t)); s = (1.02, 1.12, .98, 1.08, 1.0)[m]; sd = 'LR'[m % 2]
    if abs(x - Xh(t)) > 13: return
    y = GY(x); a = behind9(STAND + idle(t, m), sd); lk = (float(np.clip((Xh(t) - x) / 3, -1, 1)), .9)
    if run > .02: r = gait(x / (4.44 * s) + m * .3, g=0., **RUN); c = r[CHEST]; k = (HR, ER) if sd == 'L' else (HL, EL); r = behind9(r, sd); r[k[0]] = c + [1.0, .75 + .15 * math.sin(t * 20 + m)]; r[k[1]] = c + [.62, .15]; a = a * (1 - run) + r * run
    e = t - TB_ - .10 - .05 * m; bump = math.exp(-e / .12) * math.sin(e * 20) * .30 if e > 0 else 0; a[[HEAD, CHEST], 0] += [bump * 1.4, bump]; h_ = math.exp(-max(t - tp - .02, 0) / .10) * (t > tp + .02); kid(R, put(a, (x, y + .68 * s + .25 * h_), (0, 1), s), np.zeros((12, 2)) + [8 * run, 0], STY[i], s, 'grin' if run > .5 or t > TB_ + .3 else 'flat', lk, .75 * ss(tp - .25, tp, t) * (1 - run * .6) * (1 if t < TB_ + .3 else .6 + .4 * snare(t, .16)), 0, 1.2, stool=False, hs=1.08, hide=sd)
def behind9(r, sd):
    from open5 import behind
    return behind(r, sd)
XS = XE + 7.6; YS = -3.3
def bld(s, t):
    """学校：画在 s 当前的坐标里，底边中点是原点"""
    W = [(-4.3, 0), (4.3, 0), (4.3, 4.3), (-4.3, 4.3)]; s.scr(W, WHT, .5, .62, .5, .1); s.scr(W, WHT, .5, .8, -.8, 0); RF = [(-5.1, 4.2), (5.1, 4.2), (2.9, 6.6), (-2.9, 6.6)]; s.scr(RF, '#FF2E63', .5, .62, .15, .15); s.l(RF + RF[:1], .20, INK, 3, .09, False); s.l(W + W[:1], .20, INK, 3, .08, False); D_ = [(-.85, 0), (.85, 0), (.85, 1.55), (-.85, 1.55)]; s.scr(D_, '#0A5BFF', .3, .7, 1.3, .1); s.l(D_ + D_[:1], .15, INK, 2, .05, False); s.l([(0, 6.6), (0, 8.7)], .16, INK, 2, .04, False); fl = [(0, 8.6), (1.0, 8.35 + .15 * math.sin(t * 15)), (1.9, 8.0 + .25 * math.sin(t * 15 + 1)), (0, 7.5)]; s.scr(fl, '#FF2E63', .24, .7, .2, .1); s.l(fl + fl[:1], .11, INK, 2, .04, False)
def school9(R, t):
    k = snap(t - 45.10, 2.6, .55); tk = tick_(t)
    for m, (i, x, y, dx, q, sc) in enumerate(((5, -5.55, 2.2, -.35, 45.70, 1.25), (11, -2.2, 7.4, -.20, 45.78, 1.35), (8, 1.1, 7.7, -.2, 45.92, 1.30), (9, 3.9, 6.6, .15, 46.02, 1.30), (12, 5.6, 2.3, .15, 46.1, 1.2))):
        e = snap(t - q, 3.6, .5)
        if e > 0: p = np.array([x * (.80 + .20 * e) if abs(x) > 5 else x, y - (2.6 * (1 - e) if abs(x) < 5 else 0)]); bigface(R, t, i, (XS + p[0], YS + p[1]), (dx, 1), sc, 'grin', (-.9, .4), .55 + .4 * snare(t, .16), 1, turn=-.3)
    s = Sk(71); s.at(XS, YS, 1., .015 * math.sin(t * 22) * hitp(t, HOP + [45.51, 45.86, 46.2], .2)); bld(s, t); draw(R, s.out(), Eye(), tk, .03); h = hitp(t, [45.51, 45.86, 46.2])
    for j, (ch, a) in enumerate(((CH(6)[4][0], C6[4] + .10), (CH(6)[5][0], C6[5] + .06))): word(R, t, tk, ch, a, 47, XS - 2.15 + 4.3 * j, YS + 2.95 - .15 * j, 3.1, INK, (-.04, .05)[j], (XS, YS + 1), 240 + j, h, fly=(0, 0))
CB = 46.36
def camrun(t):
    x = Xh(t); b = ss(44.9, 45.6, t); z = .66 - .02 * b + .02 * hitp(t, HOP); ox = 3.3 + .9 * b; oy = 2.25 + .1 * b; c = np.array([x + ox, oy, z]); e = ss(46.12, CB, t) ** 1.6; z1 = SM_ * .70 / SG; tg = np.array([XE, GY(XE) + 3.675 / z1, z1]); return c * (1 - e) + tg * e
SM_ = P5.SM
def run9(R, t):
    cx, cy, z = camrun(t); s = shake(R, t, .05, z); cam = (cx + s[0], cy + s[1], z, -.03 * (1 - ss(45.4, 45.6, t)) + .09 * math.exp(-max(t - TB_, 0) / .12) * (t > TB_)); page(R, [(43.18, '#16C15C', .1)], t, cam, '#A78BFF'); tk = tick_(t); sp = 1 - ss(45.40, 45.62, t); S_ = Sk(46)
    for i in range(30):
        S_.n_(); y = S_.r.uniform(-1.5, 8.); L = S_.r.uniform(2, 7) * sp; q = S_.r.uniform(.5, 1.2); x = cx + 14 - ((Xh(t) * q + S_.r.uniform(0, 40)) % 32)
        if L > .1: S_.put([(x, y, 0), (x + L * .5, y + .05, 0), (x + L, y, 0)], S_.r.uniform(.12, .42) * sp, (WHT, YEL, '#B6FF6E')[i % 3])
    draw(R, S_.out(), Eye(), tk, .02)
    for i in range(int((cx - 13) // 5), int((cx + 13) // 5) + 1): x = np.linspace(i * 5, i * 5 + 5.05, 9); g = np.array([GY(q) for q in x]); R.fill(np.vstack([np.stack([x, g], 1), [(i * 5 + 5.05, -8), (i * 5, -8)]]), '#FF8A00', w=.6, gap=.5, pr=1., ang=.05, seed=.2 + i * .37); R.line(np.stack([x, g], 1), .20, '#C85A00', 1., seed=i * .3, jit=.02)
    R.mark = len(R.S); h = hitp(t, HOP); W = [C6[0] + .08, C6[1] + .06, C6[2] + .06, C6[3] + .06]; X = [(-.1, 2.95, 2.7, -.08), (2.4, 3.1, 2.7, .07), (4.8, 2.95, 2.5, -.05), (7.0, 3.05, 2.3, .06)]
    for j, (x, y, sz, ro) in enumerate(X): word(R, t, tk, CH(6)[j][0], W[j], 45.02, x, y, sz, WHT, ro, (-3, -1), 236 + j, h, zc=z, oc=(cx, cy), fly=(9, 2))
    school9(R, t) if t > 45.0 else None; P = himrun(t); L0 = P[HL]; u = np.linspace(0, 1, 60); w = 1 - ss(45.5, 45.9, t); R.line(np.stack([L0[0] - u * 15, L0[1] - u * 3.6 + np.sin(u * 11 + t * 26) * .55 * w * u], 1), .16, RED, 1.15, seed=.31)
    for m in range(4, -1, -1): chaser(R, t, m)
    kid(R, P, np.zeros((12, 2)) + [9 * (t < TB_), 0], HSTY, SG, 'grin', (.9, .3), .35 * h, 0, 1.25, stool=False, hs=1.1)
    B = lambda q: base(q) + np.array([.05, (1.14 + 1.66) * SG + .12]) + np.array([0, .10 * hop(q)]); pile(R, B, t, .62 - .08 * ss(46.1, CB, t), whip=whip9)
    if t < TB_:                                                          # 脚底下蹬起来的土
        for q in HOP: crumbs(R, np.array([Xh(q) - .2, GY(Xh(q)) + .1]), t - q, 1.8, YEL, 3) if 0 < t - q < .45 else None
    else: [crumbs(R, np.array([XE - .3 + .5 * m, GY(XE) + .1]), t - TB_, 2.4, YEL, 5 + m) for m in range(2)] if t - TB_ < .5 else None
    return cam, '#16C15C' if t > 43.40 else '#A78BFF'
# ---------- 46.36–48.35 举高 ----------
XM, YM, SM = P5.XM, P5.YM, P5.SM; BC = [CB + .06] + BT(46.6, 47.95); CAMC = (XM, 1.25, .70, 0.)
CROWD = [(4, -11.2, -3.5, 1.75), (2, -8.7, -4.5, 1.65), (13, -6.3, -3.8, 1.60), (7, -4.05, -4.75, 1.45), (1, 2.15, -4.75, 1.45), (5, 4.4, -3.8, 1.6), (11, 6.85, -4.5, 1.65), (9, 9.4, -3.5, 1.75)]
WE9 = (47.90, 47.92, 48.02); WP9 = [(-4.6, 1.45, 4.5, YEL, -.09), (3.75, 1.5, 4.1, YEL, .07), (6.75, .75, 2.3, WHT, .1)]
def crowd9(R, t):
    n = sum(q <= t for q in BC); dn = 7 * ss(47.86, 48.22, t) ** 1.5
    for m in (0, 7, 2, 5, 1, 6, 3, 4):
        i, x, y, s = CROWD[m]; e = snap(t - CB - .03 * abs(m - 3.5), 3.2, .5)
        if e <= 0: continue
        d = np.array([(XM - x) * .035, 1.]); b = hitp(t, BC, .14) * (.55 if (m + n) % 2 else .25); p = np.array([x, y - 6 * (1 - e) - dn + b]); a = p + [np.sign(XM - x) * .9 * s, -.9 * s]; h = np.array([XM + np.sign(x - XM) * (2.0 + .30 * abs(x - XM)), -1.75 + .11 * abs(x - XM) + .8 * b + .2 * math.sin(t * 12 + m * 2)]) - [0, 6 * (1 - e) + dn * 1.6]
        arm(R, a, h, STY[i][0], STY[i][2], .30, t=t); bigface(R, t, i, p, d, s, 'grin', (np.sign(XM - x) * .55, 1.), .35 + .65 * ((m + n) % 2) * max(1 - (t - max([q for q in BC if q <= t] or [t])) / .3, 0), 1, turn=.3 * np.sign(XM - x))
def rays(R, t, tk):
    s = Sk(81); g = .55 + .75 * hitp(t, BC, .2); o = np.array([XM, 2.6])
    for i in range(64): s.n_(); a = 6.283 * (i + s.r.uniform(-.3, .3)) / 64; ph = (s.r.random() + (t - CB) * 1.5) % 1; r0 = 2.0 + 9 * ph; L = s.r.uniform(2.0, 5.5) * g * (.4 + ph); s.put([(*(o + K7.P2(a) * r0), 0), (*(o + K7.P2(a + .01) * (r0 + L * .5)), 0), (*(o + K7.P2(a) * (r0 + L)), 0)], s.r.uniform(.18, .55) * np.array([.25, .8, 1.2]) * min(ph * 5, 1) * (1 - ph ** 3) * (1 - ss(47.8, 47.95, t)), (YEL, WHT, YEL, '#FF8A00')[i % 4])
    draw(R, s.out(), Eye(), tk, .02)
def rebase(R, n0, a, b):
    """把镜头 a 底下画的东西挪到镜头 b 的坐标里，屏幕上看着不动"""
    from climax8 import bake
    bake(R, n0, a); A = R.S[-1]; A[:, 0:8] /= b[2]; A[:, [0, 2]] += b[0]; A[:, [1, 3]] += b[1]
def show9(R, t):
    z = .70 * (1 + .03 * hitp(t, BC)); s = shake(R, t, .05, z); cam = (XM + s[0], 1.25 + s[1], z, 0.); tk = tick_(t); p = (t - CB) / .16
    if p < 1: n0 = len(R.S); c, _ = run9(R, CB - .001); rebase(R, n0, c, CAMC)
    R.bg = '#16C15C' if p < 1 else '#FF2F86'; n0 = len(R.S); ground(R, '#FF2F86', min(p, 1), .4, 47, .62, .92); [A.__setitem__((slice(None), slice(0, 8)), A[:, 0:8] / .66 + np.array([XM, 1.25] * 2 + [0] * 4, np.float32)) for A in R.S[n0:]]
    rays(R, t, tk); R.mark = len(R.S); h = hitp(t, BC); W = [C6[6] + .09, C6[7] + .11, C6[8] + .01]; P = WP9
    for j, (x, y, sz, c, ro) in enumerate(P): word(R, t, tk, CH(6)[6 + j][0], W[j], WE9[j], x, y, sz, c, ro, (0, 0), 246 + j, h, zc=.70, oc=(XM, 1.25))
    e = [t - q for q in BC if t >= q]; e = e[-1] if e else 9; dp = .30 * math.exp(-e / .07) * (t < 47.8); up = lambda i: .55 * (i + 1) ** .55 * max(math.sin(min(max(e - .05 - .012 * i, 0) / .22, 1) * math.pi), 0) * .55 * (t < 47.8); r = STAND.copy(); r[[HL, HR]] = [(-.55, 2.78), (.55, 2.78)]; r[[EL, ER]] = [(-1.0, 1.85), (1.0, 1.85)]; r[[HL, HR, HEAD, EL, ER, CHEST], 1] -= np.array([1, 1, .7, .8, .8, .4]) * min(dp, .4); r[[HL, HR], 1] += .25 * up(0); P_ = put(r, (XM, YM + .68 * SM), (0, 1), SM); q = P_[HL]; R.line(smooth([q, q + [-.55, -1.5], q + [-1.0, -3.6], [XM - 2.6, -4.02], [XM - 5., -4.2], [-14, -3.9]], 9), .155, RED, 1.25, seed=.31, h=1.2, jit=.006); kid(R, P_, np.zeros((12, 2)), HSTY, SM, 'grin', (0, .8), .5 * (dp > .05), 0, 1.3, stool=False, hs=1.1); hy = YM + (.68 + 2.78) * SM - .22 * SM * min(dp, .4); b = 0.
    for m in range(8): y0 = hy + b + TB[m] * P5.TS5; b += TH_[m] * P5.TS5 * .98; q = (y0 - hy) / 7; toy(R, TOYS[m], XM + .05 * math.sin(t * 9 - m * .8) * q * 3, y0 + .06 + up(m), .12 * math.sin(m * 2.4) + .03 * math.sin(t * 13 + m), P5.TS5, t)
    crowd9(R, t); return cam, '#FF2F86'
def ph9(R, t):
    o = P5.photo5(R, t)
    if t < 48.25: crowd9(R, t); [word(R, t, tick_(t), CH(6)[6 + j][0], 46.5, WE9[j], x, y, sz, c, ro, (0, 0), 246 + j, 0, zc=.70, oc=(XM, 1.25)) for j, (x, y, sz, c, ro) in enumerate(WP9)]
    return o
def shop9(R, t): return go(R, t) if t < 40.54 else buy1(R, t) if t < 43.18 else run9(R, t) if t < CB else show9(R, t) if t < 47.95 else ph9(R, t)
