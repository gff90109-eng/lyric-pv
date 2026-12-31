# -*- coding: utf-8 -*-
"""0–14.62 秒，第六遍。鼓是一条稳的律动（咚—哒—咚咚咚—哒），画面就跟着它：一声鼓一件事，做完就停。
0      一根红线不抬笔，画出一只大人的手，和手里牵着的他（open5.intro，没动）。
2.79   咚：手把他拎走。3.46 哒：倒攥着他，头朝下按在天上。他是她手里的一支蜡笔。
3.94   咚咚咚：大。哒：提笔，停。5.51 风。8.24 吹。镜头不绕不推，换字的时候平移一格。云是被这只手划出来的风带跑的。
10.97  手松开。他攥着最后一捺的尾巴掉下去，穿过云，11.65 哒，摔在一圈空凳子当中。
11.99  滚鼓：响一下坐下一个。他往左够、往右够，都有人了。13.70 一屁股坐在正中间，全场扭头。"""
from open5 import *; from open5 import _a; import open5 as O; from act import RUN; import wax
CX6, CY6, CS6, PAN = (-.55, 9.05, 18.65), .05, 6.9, 9.6
HT6 = dict(大=[(3.94, .14), (4.16, .20), (4.49, .18)], 风=[(5.51, .17), (6.19, .32), (6.68, .13), (6.88, .12)], 吹=[(8.24, .11), (8.58, .15), (8.92, .10), (9.41, .13), (9.61, .15), (9.95, .18), (10.28, .18)])
GL = [(c, ch, j, smooth(m * CS6 * 1.04 + [CX6[c], CY6], 5), a - .02, a - .02 + d) for c, ch in enumerate('大风吹') for j, (m, (a, d)) in enumerate(zip(strokes(MED[ch], ch, (4, 6, 5)[c], .55), HT6[ch]))]
A0 = math.radians(109); S6 = 1.22; LT = 3.02                                 # 笔杆子斜多少；他多大；头发尖到屁股底下多远
def along(q, f):
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); return np.array([np.interp(f * L[-1], L, q[:, i]) for i in (0, 1)])
_e = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 2.0                            # 一落下就最快，越走越慢，停住
REST6 = [(CX6[0] + 5.35, -2.0), (CX6[1] + 5.35, -2.0), (CX6[2] + 5.6, -1.9)]
SHK = [7.39, 7.56, 7.72]                                                     # 写完“风”，抖三下蜡笔渣
def _move(a, b, t, t0, t1, h, w=1.8):
    x = min(max((t - t0) / (t1 - t0), 0), 1); x = x ** w / (x ** w + (1 - x) ** w); a, b = np.asarray(a), np.asarray(b); return a + (b - a) * x, h * math.sin(math.pi * x)
def tip6(t):
    """笔尖（他的头发尖）在哪、抬多高"""
    g0 = GL[0]
    if t < 3.46: x = min(max((t - 3.24) / .22, 0), 1) ** 2.2; return g0[3][0] + np.array([-.6, 11.5]) * (1 - x), 0.
    if t < g0[4]: e = t - 3.46; q = ss(3.78, 3.92, t); return g0[3][0] + np.array([math.cos(e * 26), math.sin(e * 26)]) * .10 * math.exp(-e / .25) - np.array([.35, 0]) * q * (1 - ss(3.905, 3.92, t)), 0.
    k = max(i for i, g in enumerate(GL) if t >= g[4]); g = GL[k]
    if t < g[5]: return along(g[3], _e((t - g[4]) / (g[5] - g[4]))), 0.
    e = g[3][-1]; last = k + 1 == len(GL) or GL[k + 1][0] != g[0]
    if not last: n = GL[k + 1]; t0 = max(g[5], n[4] - .16); p, h = _move(e, n[3][0], t, t0, n[4], .22 + .04 * np.linalg.norm(n[3][0] - e)); return p, h
    r = np.array(REST6[g[0]]); u0 = (4.80, 7.02, 10.50)[g[0]]                # 提笔：正好在那一声“哒”上
    if t < u0: return e, 0.
    x = snap(t - u0, 2.6, .72); p = e + (r - e) * x; h = .55 * min(x, 1)
    if g[0] < 2:
        n = GL[k + 1]; t0 = n[4] - .335
        if t > t0: q, h2 = _move(r, n[3][0], t, t0, n[4], .5, 2.2); y = (t - t0) / .335; return q, .55 * (1 - y) ** 1 + h2 * .8
    return p, h
def _sim():
    """笔杆子有惯性：手先走，停了还要晃一晃"""
    T = np.arange(3.0, 11.6, 1 / 240); a, w, vx = A0, 0., 0.; A = []; p = tip6(T[0])[0]
    for t in T:
        q = tip6(t)[0]; v = (q[0] - p[0]) * 240; p = q; vx += (np.clip(v, -45, 45) - vx) * .07; to = A0 - .0085 * vx; f = 2 * math.pi * 4.2; w += (f * f * (to - a) - 2 * .38 * f * w) / 240; a += w / 240; A.append(a)
    return T, np.array(A)
ST6, SA6 = _sim()
def cam6(t):
    k = kick(t, .06) + .7 * snare(t, .05); x = PAN * (ss(5.155, 5.49, t) + ss(7.885, 8.224, t)); q = ss(10.46, 10.74, t); z = 1.; y = 0.
    x = x + (11.35 - x) * q; z = 1 + (.535 - 1) * q; y = .55 * q; pu = np.zeros(2)
    for c, ch, j, m, a, b in GL:
        e = t - a
        if 0 <= e < .5: d = m[-1] - m[0]; pu += d / (np.linalg.norm(d) + 1e-6) * .16 * math.exp(-e / .07)
    e = t - 3.46; pu += np.array([0, -.34]) * math.exp(-e / .08) * (e >= 0)
    return np.array([x, y]) + pu / z, z * (1 + .008 * k)
CLD6 = [(-5.9, 3.75, 4.6, 1), (6.4, 3.95, 3.4, 2), (-6.6, -3.6, 3.8, 3), (.9, -4.35, 4.4, 4), (10.4, 4.25, 3.4, 5), (15.4, 3.6, 3.0, 6), (8.2, -4.3, 5.0, 7), (14.6, -3.9, 3.2, 8), (20.2, 4.35, 4.0, 9), (25.6, 3.5, 4.2, 10), (18.6, -4.4, 4.4, 11), (25.0, -4.2, 4.6, 12), (2.2, 7.4, 6., 13), (13.5, 7.9, 7., 14), (23., 7.6, 5.5, 15), (4.2, -7.0, 6.5, 16), (15.5, -7.2, 6.5, 17), (27., -7.2, 5., 18), (-4.5, 7.8, 5., 19), (-3.5, -7.4, 5., 20)]
def clouds6(R, t, c, z):
    for x, y, w, sd in CLD6:
        g = snap(t - 2.93 - .02 * (sd % 7), 3.2, .5); d = 1.0 + .10 * (sd % 3)
        if t < 2.93 + .02 * (sd % 7): continue
        p = np.array([x + .22 * (t - 6) * (1 + .3 * (sd % 3)), y]); o = np.zeros(2)
        for _, ch, j, m, a, b in GL:                                          # 手一划，风就从那儿起
            e = t - a
            if 0 <= e < 2.2: dd = m[-1] - m[0]; L = np.linalg.norm(dd); near = math.exp(-np.linalg.norm(p - (m[0] + m[-1]) / 2) / 7.); o += dd / L * (.45 + .13 * L) * near * (1 - math.exp(-e / .06)) * math.exp(-e / .55)
        e = t - 3.46
        if 0 <= e < 1.5: q = p - GL[0][3][0]; o += q / np.linalg.norm(q) * .8 * (1 - math.exp(-e / .04)) * math.exp(-e / .30)
        q = c + (p + o - c) * (1 + .12 * (sd % 3)) if z > .9 else p + o; n0 = len(R.S); cloud(R, w * max(g, .02), sd); D_ = np.tile(q, 2).astype(np.float32); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + D_) for A in R.S[n0:]]
def streaks(R, t):
    """这一划带起来的风"""
    for k, (_, ch, j, m, a, b) in enumerate(GL):
        e = t - a - .01
        if not 0 <= e < .34: continue
        r = np.random.default_rng(k + 11); d = m[-1] - m[0]; L = np.linalg.norm(d); d = d / L; n = np.array([-d[1], d[0]]); mid = (m[0] + m[-1]) / 2
        for i in range(9):
            o = r.uniform(.7, 4.2) * (1 if i % 2 else -1); s0, sp, l = r.uniform(-5, 0), r.uniform(20, 36), r.uniform(1.6, 4.); x = s0 + sp * (1 - math.exp(-e / .16)) * .5 + np.linspace(0, 1, 9) * l * min(e / .05, 1); g = 1 - ss(.16, .34, e); R.line(mid + np.outer(x, d) + np.outer(o + .16 * np.sin(x * 1.1 + i), n), r.uniform(.05, .11) * g + .001, '#FFFFFF', 1.05, taper=.35, seed=r.random())
def ink6(R, t):
    """字。红的，是他的头发蹭出来的"""
    for c, ch, j, m, a, b in GL:
        if t < a: continue
        f = _e((t - a) / (b - a)); w = CS6 * (.128, .112, .100)[c]; e = t - a; w = w * (1 + .30 * math.exp(-e / .07)); R.line(m, w, RED, 1.15, jit=.012, b=f, h=.95, seed=.1 + j * .17); R.line(m + [.05, -.03], w * .66, RED, 1.25, jit=.03, b=f, h=1., seed=.5 + j * .13)
        if e < .3: crumbs(R, m[0], e, 1.0, RED, j)
        if 0 < t - b < .3: crumbs(R, m[-1], t - b, 1.1, RED, j + 20)
def cap(R, Q, w, o=.115):
    Q = smooth([np.asarray(q, float) for q in Q], 5); R.line(Q, w + o * 1.5, RED, 1.25, seed=.31, h=1.2); R.line(Q, w - o * .7, PAP, 1.45, seed=.4, h=.7)
def arm6(R, at, op, sh, g):
    """手背和胳膊：在他后头"""
    W = at(2.75, 1.10); d = np.asarray(sh, float) - W; Ld = np.linalg.norm(d); d = d / Ld; n = np.array([-d[1], d[0]]); x = np.array([0, .8, 2.2, 4.5, 8., 16., 26.]); h = np.array([.60, .52, .56, .68, .80, 1.05, 1.4]) * g; L = smooth(W + np.outer(x * g, d) + n * h[:, None], 5); Q = smooth(W + np.outer(x * g, d) - n * h[:, None], 5); R.fill(np.vstack([L, Q[::-1]]), PAP, w=.42, gap=.5, pr=1.25, ov=0, ang=.8, seed=.3)
    for q in (L, Q): R.line(q, .20, RED, 1.2, seed=.31, h=1.25, jit=.01)
    H = smooth([at(1.72, .30), at(1.72, .92), at(2.05, 1.38), at(2.6, 1.62), at(3.15, 1.52), at(3.48, 1.05), at(3.50, .30)], 5); R.fill(H, PAP, w=.30, gap=.5, pr=1.35, ov=0, ang=.8, seed=.35); K = len(H); R.line(H[:int(K * .42)], .19, RED, 1.2, seed=.33, h=1.2); R.line(H[int(K * .74):], .19, RED, 1.2, seed=.36, h=1.2)
def fist6(R, at, op, g):
    """四根指头从那边包过来，大拇指压在上头。op 松开几成"""
    for i in range(4):
        u = 3.26 - .43 * i; q = [at(u + .04, 1.18), at(u + .07, .45), at(u, -.30), at(u - .05, -.66 + .06 * (i % 2))]; o = [at(u + .10, 1.18), at(u + .55 * op, 1.35 + .1 * i), at(u + .9 * op + .1 * i, 1.9 + .1 * i), at(u + 1.0 * op + .18 * i, 2.5)]; cap(R, [a * (1 - op) + b * op for a, b in zip(q, o)], .40 * g)
    q = [at(2.25, 1.28), at(1.86, .82), at(1.66, .20), at(1.70, -.22)]; o = [at(2.25, 1.28), at(1.7, 1.25), at(1.2, 1.0), at(.85, .75)]; cap(R, [a * (1 - op) + b * op for a, b in zip(q, o)], .46 * g)
def crayonkid(R, t, c, z):
    """手里攥着的他。头发是笔尖"""
    tp, h = tip6(t); a = float(np.interp(t, ST6, SA6)); v = (tip6(t + .008)[0] - tip6(t - .008)[0]) / .016; sp = float(np.linalg.norm(v)); sh = max([math.exp(-(t - q) / .07) for q in SHK if 0 <= t - q < .5] or [0.]); u = P2(a); vv = np.array([-u[1], u[0]]); pr = math.exp(-max(t - 3.46, 0) / .09) * (t >= 3.46); s = S6 * (1 + .09 * h); tp = tp + u * (h * .55 - .55 * sh); g = s
    at = lambda x, y: tp + (u * x + vv * y) * g; shd = np.array([c[0] - 7.5, 21.]) if z > .9 else np.array([tp[0] - 8.5, 21.]); op = ss(10.965, 11.06, t); up = u * 0
    if t > 10.97: e = t - 10.97; up = np.array([-.35, 1.]) * 16 * max(e - .08, 0) ** 1.5; tp0 = tp; at = lambda x, y: tp0 + up + (u * x + vv * y) * g; shd = shd + up
    if t < 11.6: arm6(R, at, op, shd, g)
    # 他
    d = -u; e_ = np.array([d[1], -d[0]]); lv = np.array([v @ e_, v @ d]) * .022; lv = lv / max(np.linalg.norm(lv) / .8, 1); r = STAND.copy(); w_ = t * 17; r[[EL, ER]] = [(-.86, 1.25), (.86, 1.25)]; r[[HL, HR]] = [(-1.30, 1.75), (1.30, 1.75)]; am = .10 + .22 * min(sp / 20, 1) + .3 * sh; r[HL] += np.array([math.sin(w_), math.cos(w_ * .9)]) * am; r[HR] += np.array([math.cos(w_ * 1.1), math.sin(w_)]) * am
    r[[HL, HR]] -= lv; r[[EL, ER]] -= lv * .5; r[[FL, FR]] = [(-.42 + .22 * math.sin(w_), -.95), (.42 + .22 * math.sin(w_ + 2), -.98)]; r[[KL, KR]] = [(-.22, -.28), (.22, -.28)]; r[[FL, FR]] -= lv * .35; r[HEAD, 1] -= .30 * pr
    drop = max(t - 11.04, 0)
    if drop > 0: q = ss(11.04, 11.24, t); r = r * (1 - q) + hang(t) * q; b = math.atan2(d[1], d[0]); b = b + (math.pi / 2 + (2 * math.pi if b > math.pi / 2 else 0) - 2 * math.pi * (b > math.pi / 2) - b) * q; d = P2(b); e_ = np.array([d[1], -d[0]]); y0 = -50 * drop ** 2; ctr = tp + u * (LT - 1.) * s; o = ctr + [0, y0] - d * 1. * s
    else: o = tp + u * LT * s
    P = put(r, o, d, s); V = np.zeros((12, 2)); V[HEAD] = v * .55 + (np.array([0, 9.]) * min(drop * 8, 1) * -1 if drop else 0)
    rest = (4.9 < t < 5.2) or (7.1 < t < 7.9) or t > 10.6; lk = v / (sp + 1e-6) if sp > 3 else np.array([-1., .1]) if rest else np.array([.2, -1.]); md, gp = 'scream', .45 + .45 * min(sp / 25, 1) + .4 * pr
    if t > 7.05 and t < 8.2: md, gp = 'grin', 0. if sh < .3 else .3
    if 8.2 <= t < 10.3: md, gp = 'ha', .55 + .4 * min(sp / 25, 1)
    if 10.62 < t < 11.02: md, gp, lk = 'grin', 0., np.array([-1., .2])
    if 11.02 <= t < 11.10: md, gp, lk = 'flat', 0., np.array([0, -1.])
    if t >= 11.10: md, gp, lk = 'scream', .95, np.array([0, -1.])
    if t > 10.46: e = GL[-1][3][-1]; h_ = P[HL]; x = np.linspace(0, 1, 40)[:, None]; q = e + (h_ - e) * x + np.array([0, -1.]) * np.sin(np.pi * x) * .5 * (1 - ss(11.0, 11.15, t)); R.line(q, np.interp(x[:, 0], [0, .05, .12, 1], [.52, .34, .20, .17]), RED, 1.25, seed=.31, h=1.25)
    kid(R, P, V, HSTY, s, md, (float(lk[0]), float(lk[1])), gp, 0, 1.35, stool=False, hs=1.1, fist='L' if t > 10.46 else '', turn=0., blink=False, sq=.9 * pr)
    if t < 11.6: fist6(R, at, op, g)
    for q in SHK: [R.line([tp + [r_[0] * 1.2, -.2 - r_[1] - 9 * (t - q) ** 2], tp + [r_[0] * 1.2, -.42 - r_[1] - 9 * (t - q) ** 2]], .13, RED, 1.2) for r_ in np.random.default_rng(int(q * 100)).uniform(-1, 1, (7, 2)) * [1, .4]] if 0 <= t - q < .5 else None
    if 0 <= t - 3.46 < .5: crumbs(R, GL[0][3][0], t - 3.46, 2.2, RED, 5); crumbs(R, GL[0][3][0], t - 3.46, 3.0, '#FFFFFF', 6)
    if t >= 3.46 and t < 4.0: R.line([GL[0][3][0], GL[0][3][0] + [.05, 0]], .9 * min(1, .7 + (t - 3.46)), RED, 1.2, jit=.03)
    return P
def yank(R, t):
    """咚。手一收，他就离了地"""
    e = max(t - 2.786, 0); d = np.array([-.62, .785]); o = d * (.55 * snap(e, 6., .5) + 95 * max(e - .05, 0) ** 2.0); q = min(e / .05, 1); st = STAND.copy(); st[HL], st[EL] = [(-1.16, 1.95), (-.66, 1.45)]; r = st.copy(); w = e * 40; r[[FL, FR]] = [(.10 + .25 * math.sin(w), -1.02), (.62 + .25 * math.sin(w + 1), -.92)]; r[[KL, KR]] = [(-.02, -.22), (.32, -.18)]; r[HR], r[ER] = (1.15, 1.7 + .2 * math.sin(w)), (.85, 1.1); r[HIP] += [.12, .02]; r[HEAD] += [.12, -.05]; r = st * (1 - q) + r * q; tl = -.30 * q; P = put(r, O0, (math.sin(tl), math.cos(tl)), S0); P = P + (H0 - P[HL]) + o; n0 = len(R.S)
    R.fill(ARMP + o, PAP, w=.42, gap=.5, pr=1.25, ov=0, ang=.8, seed=.3); R.line(smooth(ARM_IN + [_a(2.12, .04)] + FING[:1], 7) + o, .20, RED, 1.2, seed=.31, h=1.25, jit=.01); V = np.zeros((12, 2)); V[HEAD] = -d * 14 * q; kid(R, P, V, HSTY, S0, 'scream', (-.5, .8), .9 * q, 0, 1.35, stool=False, hs=1.1, fist='L', turn=0., blink=False); R.line(ARMF + o, .20, RED, 1.2, seed=.33, h=1.25, jit=.01)
def sky6(R, t):
    e = t - T1; R.bg = SKY5; c, z = cam6(t)
    if t > 10.97:                                                            # 掉
        q = ss(10.99, 11.24, t); tp, _ = tip6(t); y0 = -50 * max(t - 11.04, 0) ** 2; to = np.array([tp[0] - .7, tp[1] + 2.2 + y0]); c = c * (1 - q) + to * q; z = z * (1 - q) + 1.08 * q
    sh = shake(R, t, .02, z); cam = (c[0] + sh[0], c[1] + sh[1], z, 0.)
    if e < .30: flood(R, PAP, 1, .3, seed=9, cam=cam)
    raw, wax.RAW = wax.RAW, 0; flood(R, SKY5, min((e + .03) / .20, 1), 1.45, seed=11, cam=(cam[0], cam[1], z * .97, 0)); wax.RAW = raw; clouds6(R, t, np.array([c[0], 0.]), z); streaks(R, t); ink6(R, t)
    if t < 3.20: yank(R, t)
    if t > 3.22: crayonkid(R, t, c, z)
    if t > 11.14:                                                            # 一头扎进云里
        q = ss(11.14, 11.48, t); f = lambda A, x, y: (A.__setitem__((slice(None), slice(0, 6)), A[:, 0:6] / z), A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.tile(np.array([x / z + cam[0], y / z + cam[1]], np.float32), 2)))
        if t > 11.34: flood(R, '#FFFFFF', ss(11.34, 11.47, t), .1, seed=5, cam=cam, pr=1.)
        for j in range(24):
            w_ = 6.6 + 1.6 * (j % 3); x, y = -8.6 + 3.4 * (j % 6) + (j // 6) * 1.1, -9.0 - 3.0 * (j // 6) + 1.0 * math.sin(j * 2.1) + 15.5 * q ** 1.15; n0 = len(R.S); cloud(R, w_, j + 3); [f(A, x, y) for A in R.S[n0:]]
    return cam, SKY5
# ================= 一圈凳子 =================
Z6 = .82; SL, SRR = 4, 6                                                     # 他先够左边哪把，再够右边哪把（下面按位置找）
SL = int(np.argmin([np.linalg.norm(p - [-5.6, .4]) for p in RS])); SRR = int(np.argmin([np.linalg.norm(p - [5.6, -1.6]) for p in RS]))
H6 = [(11.99, 2), (12.20, 1), (12.33, 1), (12.51, 1), (12.84, 3), (13.01, 2), (13.19, 2), (13.37, 3), (13.47, 1)]
def _ord():
    o = [i for i in O.ORD5 if i not in (SL, SRR)]; return o[:4] + [SL] + o[4:] + [SRR]
T6 = seated(H6, _ord())
def him6(t):
    """→ 屁股在哪（页面）、姿势、歪多少、脸"""
    y0 = -1.02 / Z6; tilt = 0.; L = RS[SL] - RD[SL] * 1.7; Q = RS[SRR] - RD[SRR] * 1.7; sit = STAND.copy(); sit[HIP] = [0, -.38]; sit[CHEST] = [0, .42]; sit[HEAD] = [0, 1.30]; sit[[KL, KR]] = [(-.55, -.02), (.55, -.02)]; sit[[FL, FR]] = [(-.98, -.56), (.98, -.56)]; sit[[HL, HR]] = [(-.92, .62), (.80, -.42)]; sit[[EL, ER]] = [(-.72, .15), (.68, .08)]
    def bop(r, e): r = r.copy(); q = .6 * math.exp(-e / .08) * math.cos(e * 28); r[HEAD, 1] -= q * .7; r[CHEST, 1] -= q * .4; return r
    def run(a, b, t0, t1):
        x = min((t - t0) / (t1 - t0), 1); f = x * x * (3 - 2 * x) * .5 + x * .5; p = a + (b - a) * f; dst = np.linalg.norm(b - a) * f; sg = 1 if b[0] > a[0] else -1; r = gait(dst / stride(RUN['A'], RUN['st']) * 1.05, **RUN); r = r + [0, .37]; k = ss(.70, .95, x); r[HR] = r[HR] * (1 - k) + np.array([1.45, 1.35]) * k; r[HL] = r[HL] * (1 - k) + np.array([1.35, 1.05]) * k; return p, flip(r, sg), sg
    c = np.array([0., y0]); up = STAND.copy(); up[[HL, HR]] = [(-.78, .55), (.62, .05)]; up[[EL, ER]] = [(-.66, .92), (.62, .80)]
    if t < 11.65: return c, hang(t), .0, 'scream', .9, (0, -1)
    if t < 12.10: e = t - 11.65; x = math.sin((t - 11.72) * 13); return c, bop(sit, e), 0., 'scream' if e < .12 else 'flat', .8 * math.exp(-e / .10), (x, .2)
    if t < 12.18: q = ss(12.10, 12.18, t); return c, sit * (1 - q) + up * q, -.15 * q, 'scream', .3, (-1, .2)
    if t < 12.51: p, r, sg = run(c, L, 12.18, 12.51); return p, r, 0., 'scream', .5, (-1, .2)
    if t < 12.68: e = t - 12.51; r = up.copy(); r[[HL, HR]] = [(-1.0, 1.9), (.9, 1.9)]; r[[EL, ER]] = [(-.8, 1.3), (.8, 1.3)]; b = snap(e, 4., .5); return L + np.array([.9, 0]) * b, r, .38 * math.exp(-e / .10), 'scream', .9, (-1, .1)     # 有人了
    if t < 13.45: p, r, sg = run(L + [.9, 0], Q, 12.68, 13.45); return p, r, 0., 'scream', .55, (1, -.1)
    if t < 13.70: x = (t - 13.45) / .25; r = hang(t); p = Q + (c - Q) * x + [0, 1.9 * 4 * x * (1 - x)]; return p, r, -2 * math.pi * x, 'scream', 1., (0, -.5)
    e = t - 13.70; r = keyed(t, [(13.7, bop(sit, e)), (14.24, up)], 4., .5) + idle(t) * .5 * (t > 14.4); x = math.sin((t - 13.95) * 6.3); return c, r, 0., 'flat', .7 * math.exp(-e / .12), (x * .95 if t > 13.95 else 0, .1)
def land6(R, t):
    k = kick(t, .07) + .8 * snare(t, .06); roll = max([math.exp(-(t - q) / .06) * (.6 + .2 * n) for q, n in H6 if 0 <= t - q < .4] or [0.]); bang = math.exp(-max(t - 13.70, 0) / .10) * (t >= 13.70); thud = math.exp(-max(t - 11.65, 0) / .09) * (t >= 11.65); hit = min(bang + thud, 1.); z = (Z6 + (O.ZB - Z6) * snap(t - 14.35, 2.6, .8) * (t > 14.35)) * (1 + .042 * roll + .10 * bang + .05 * thud); s = R.rng.normal(size=2) * (.10 * hit + .055 * roll) / z; cam = (s[0], s[1] - .16 * hit, z, 0.); R.bg = PAP; page(R, [], t, cam, PAP); disc(R); R.bg = YEL5
    pos, r, tl, mood, gp, lk = him6(t); f = min(max((t - 11.50) / .15, 0), 1); sc = .82 / Z6 * (1 + 3.4 * (1 - f) ** 1.3); hd = pos + np.array([0, 1.8 * sc])
    def ln(i):
        e = t - T6[i]; o = .30 * roll * (e > .05); return o + 1.1 * bang + .85 * thud * 0 + 1.0 * snap(t - 14.37, 4., .5) * (t > 14.37)
    AIR = [i for i in range(16) if -.15 < t - T6[i] < 0]; ringkids(R, t, T6, hd, only=[i for i in range(16) if i not in AIR], gape=lambda i: .8 * bang if t > 13.6 else .55 * math.exp(-max(t - T6[i], 0) / .18) if T6[i] <= t else 0., lean=ln, mood=lambda i: 'ha' if t < 13.7 and i % 3 else 'grin')
    for i in AIR: seat(R, RS[i], -RD[i], .92, .075)
    for i in range(16):
        if T6[i] < 90: crumbs(R, RS[i], t - T6[i], 1.25, '#FFFFFF', i)
    P = put(r, pos, (math.sin(tl), math.cos(tl)), sc); slackline(R, P[HL], t, ss(11.66, 11.9, t) * (1 - .6 * (12.2 < t < 13.6)), .155, end=np.array([-8.6, 5.6]) / .60)
    for q, w in ((11.65, 2.4), (13.70, 3.2)): crumbs(R, np.array([0, -1.02 / Z6 - .5]), t - q, w, '#FFFFFF', int(q)); crumbs(R, np.array([0, -1.02 / Z6 - .5]), t - q - .02, w * .7, RED, 7)
    V = np.zeros((12, 2)); V[HEAD] = [0, 9] if t < 11.65 else [0, 0]; kid(R, P, V, HSTY, sc, mood, lk, gp, 0, 1.3, stool=False, hs=1.1, fist='L', blink=14.10 < t < 14.16, sq=.9 * hit); crumbs(R, RS[SRR] - RD[SRR] * .9, t - 13.47, 1.8, '#FFFFFF', 5); crumbs(R, RS[SL] - RD[SL] * .9, t - 12.51, 1.6, '#FFFFFF', 5)
    for i in AIR:                                                           # 人从我们头顶一个个砸下来，砸在凳子上
        f_ = (t - T6[i] + .15) / .15; k_ = 1 + 5.5 * (1 - f_) ** 1.25; n0 = len(R.S); O.ringkids(R, t, np.zeros(16), hd, only=[i], gape=lambda j: .9, mood='ha'); A = np.concatenate(R.S[n0:]); del R.S[n0:]; c_ = np.tile(RS[i] + RD[i] * .2, 2); A[:, 0:4] = (A[:, 0:4] - c_) * k_ + c_ + np.tile(RD[i] * 2.2 * (1 - f_), 2); A[:, 4:8] *= k_; R.S.append(A.astype(np.float32))
    return cam, PAP
def open6(R, t): return intro(R, t) if t < T1 else sky6(R, t) if t < 11.49 else land6(R, t) if t < 14.62 else blow5(R, t)
