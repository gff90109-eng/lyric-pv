# -*- coding: utf-8 -*-
"""119.55–125.10 第二次：他举着妈妈编的那把凳子。
鼓一响，旁边砸下来一个大一倍的人，举着包；镜头往后一退，又砸下来一个大一倍的，举着车；再退，举着学区房；再退，举着自己的孩子，孩子举着一百分。
每退一步，刚才那整张画就成了新画脚底下的一小块。举高——然后一头扎回他身上：他还在最底下那张白纸上，举着凳子。"""
from shop9 import *; from shop9 import bld; from o5 import hero, stand, stool1, C23; from grown import man, DIG; from ring3 import AGE; from photo5 import pull, xf
from buy import grip1, GND; ORG, SKY = K7.ORG, K7.SKY
BR = lambda n: 2.786 + n * 60 / 176; bt = lambda a: 2.786 + round((a - 2.786) / (60 / 176)) * 60 / 176
LAND = [bt(120.06), bt(120.74), bt(121.42), bt(122.44)]
#       谁  站哪     多大   颜色  朝哪边看
MEN = [(5, 4.3, 2.45, YEL, -1), (6, -10.6, 5.4, PNK, 1), (0, 15., 10., SKY, -1), (9, -111., 21., ORG, 1)]
KEYC = [(0., 1.), (-.6, .52), (-5., .228), (3., .098), (-38., .0485)]                       # 每一层镜头：中心 x、缩放
X0, S0 = grip1(119.5)[0] - 2.15, 1.18
def ycam(z): q = min(max((1 - z) / .3, 0), 1); return (GND + 3.9 / z) * q
def zoomto(c0, c1, e):
    """往后退：看着是匀着退，不是中间猛一下"""
    z = math.exp(math.log(c0[1]) * (1 - e) + math.log(c1[1]) * e); w = (1 / z - 1 / c0[1]) / (1 / c1[1] - 1 / c0[1]) if c0[1] != c1[1] else e; return (c0[0] + (c1[0] - c0[0]) * w, z)
PL = 124.12
def camb(t):
    c = KEYC[0]
    for n, q in enumerate(LAND):
        if t > q: e = 1 - math.exp(-(t - q) / .085); c = zoomto(c, KEYC[n + 1], e)
    c = (c[0], c[1] * (1 + .05 * ss(122.9, PL, t)))
    if t > PL - .03: u = np.clip((t - PL + .03) / .36, 0, 1); e = u * u * (3 - 2 * u); c = zoomto(c, (X0 + 1.2, .86), e)
    if t > 124.78: u = ss(124.78, 125.12, t); c = zoomto(c, (X0, .52), u)
    return c
def hopb(t, k=0, a=.32):
    """炫耀：踩着拍子一人一下往上顶"""
    if not 122.70 < t < PL: return 0.
    n = round((t - 2.786) / (60 / 176) - .5); e = (t - BR(n)) / .26; return a * (1. if (n + k) % 2 == 0 else .35) * 4 * e * (1 - e) if 0 < e < 1 else 0.
def flat9(A, q):
    """落地压扁再弹起来（脚底是 0）"""
    A[:, [1, 3]] *= 1 - q; A[:, [0, 2]] *= 1 + .6 * q
def paper100(R, c, a, s, t):
    q = np.array([(-.62, -.44), (.62, -.44), (.62, .44), (-.62, .44)]) * s; co, si = math.cos(a), math.sin(a); f = lambda P: np.asarray(P, float) @ np.array([[co, si], [-si, co]]) + c; R.fill(f(q), '#FFFFFF', w=.14 * s, gap=.5, pr=1.25, ov=0); ring(R, f(np.vstack([np.linspace(q[i], q[(i + 1) % 4], 5)[:-1] for i in range(4)])), .05 * s, INK, 2, .01)
    for k, d in enumerate('100'): [R.line(f(np.array(g) * .62 * s + [(-.34 + .33 * k) * s, .05 * s]), .075 * s, RED, 1.3, seed=.2 * k) for g in DIG[d]]
    [R.line(f(np.array([(-.42, -.30 - .08 * k), (.44, -.27 - .08 * k)]) * s), .05 * s, RED, 1.2) for k in range(2)]
def giant(R, t, n):
    i, x, s, col, sd = MEN[n]; q = LAND[n]; e = t - q; tk = tick_(t)
    if e < -.17: return
    n0 = len(R.S); u = min((e + .17) / .17, 1); y = 7.5 * (1 - u * u); h = hopb(t, n, .30); sq = .24 * math.exp(-max(e, 0) / .07) * math.cos(max(e, 0) * 24) * (e >= 0) + .10 * hitp(t, [BR(m) for m in range(352, 357)], .07) * (122.7 < t < PL); up = h * .9
    P = stand((0, 0), (.02 * math.sin(t * 6 + n), 1), 1., r={HL: (-.72, 2.95 + up), HR: (.72, 2.95 + up), EL: (-1.05, 2.1 + up * .5), ER: (1.05, 2.1 + up * .5)}); tp = (P[HL] + P[HR]) / 2; a = .05 * math.sin(t * 9 + n * 2)
    if n == 0: thing(R, 'bag', tp[0], tp[1] + 1.12, a, 1.55)
    elif n == 1: thing(R, 'car', tp[0], tp[1] + 1.38, a, 2.0)
    elif n == 2:
        S_ = Sk(72); S_.at(tp[0], tp[1] + .30, .46, a * .5); bld(S_, t); draw(R, S_.out(), Eye(), tk, .016)
        for j, (ch, ta) in enumerate(((CH(23)[4][0], C23[4] + .10), (CH(23)[5][0], C23[5] + .06))): word(R, t, tk, ch, ta, 200, tp[0] + (-2.15 + 4.3 * j) * .46, tp[1] + .30 + (2.95 - .15 * j) * .46, 1.5, INK, (-.04, .05)[j], (tp[0], tp[1] + .6), 260 + j, 0)
    else:
        r = STAND.copy(); w = math.sin(t * 9); r[[FL, FR]] = [(-.30 + .12 * w, -.62), (.30 + .12 * w, -.58)]; r[[HL, HR]] = [(-.55, 2.72), (.55, 2.72)]; r[[EL, ER]] = [(-.92, 1.7), (.92, 1.7)]; p = put(r, (tp[0], tp[1] + .42), (0, 1), .74); kid(R, p, np.zeros((12, 2)), STY[2], .74, 'flat', (0, .1), 0, 0, 1.25, stool=False, hs=1.12); paper100(R, (p[HL] + p[HR]) / 2 + [0, .34], .05 * math.sin(t * 7), 1.55, t); [knuck(R, p[g], (0, -1), .74, .06, STY[2][2], INK) for g in (HL, HR)]
    man(R, P, np.zeros((12, 2)), i, AGE[i], 1., 'grin', (sd * .75, -.55 if t < 122.6 else .2), .75 * hitp(t, LAND[n:n + 1] + ([BR(m) for m in range(352, 357)] if t < PL else []), .16), 0, 1.12); A = pull(R, n0); flat9(A, sq); A[:, [1, 3]] += y + h; A = xf(A, s, 0, x, GND); R.S.append(A.astype(np.float32))
    if 0 < e < .4: m0 = len(R.S); [crumbs(R, np.array([d, .05]), e, 1.5, WHT, n * 3 + j) for j, d in enumerate((-.4, .4))]; B = pull(R, m0); R.S.append(xf(B, s, 0, x, GND).astype(np.float32)) if len(B) else None
def flung(t):
    """每砸下来一个，脚底下的都被震得蹦起来"""
    y = 0.
    for n, q in enumerate(LAND): e = (t - q) / (.36 + .05 * n); y += (1.1, 2.6, 4., 6.)[n] * 4 * e * (1 - e) if 0 < e < 1 else 0
    return y
def me9(R, t):
    dn = ss(124.70, 125.05, t); fp = np.array([X0, GND + flung(t) + hopb(t, 1, .5)]); jx = math.exp(-max(t - 124.42, 0) / .1) * math.sin((t - 124.42) * 30) * .10 * (t > 124.42); P = stand(fp, (.08 * (1 - ss(119.7, 120, t)) + jx, 1), S0); sp = P[HEAD] + [0, 1.95 + .12 * hitp(t, [BR(m) for m in range(343, 357)], .1) - .0 * dn]; P[HL], P[HR] = sp + [-.42, -.42], sp + [.42, -.42]; P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [-.35, 0], (P[CHEST] + P[HR]) / 2 + [.35, 0]
    lk = (0, 1) if t < 120.0 else (.9, .8) if t < 120.7 else (-.9, .9) if t < 122 else (0, .9) if t < 124.45 else (.95, .75) if t < 124.68 else (-.95, .75) if t < 124.92 else (0, -.3); stool1(R, sp, .05 * math.sin(t * 9), 1.75, t); hero(R, P, 'grin' if t < 120.05 or 122.7 < t < 124.1 else 'flat', lk, .5 * hitp(t, LAND, .25), 1.25, S0)
_GR = {}
def patch(R, k, col):
    """第 k 层的整张底色：退远了就是一块涂过的方块"""
    if k not in _GR: n0 = len(R.S); ground(R, col, 1, (.35, .5, -.4, .75, -.6)[k], 60 + k, .62, .90 if k else .7); _GR[k] = pull(R, n0)
    x, z = KEYC[k]; A = _GR[k].copy(); A[:, 0:8] /= z; A[:, [0, 2]] += x; A[:, [1, 3]] += ycam(z); R.S.append(A.astype(np.float32))
def brag9(R, t):
    n = sum(t >= q for q in LAND); x, z = camb(t); hit = hitp(t, LAND, .10); s = shake(R, t, .03 + .16 * hit, z); yy = ycam(z) + ss(124.78, 125.12, t) * (GND + 1.1 / .52 - ycam(.52)); cam = (x + s[0], yy + s[1], z, .03 * hit * (1 if n % 2 else -1)); cols = [WHT] + [m[3] for m in MEN]; R.bg = cols[n]; oc = (x, yy); tk = tick_(t)
    for k in range(n, -1, -1): patch(R, k, cols[k])
    W = [C23[0] + .06, C23[1] + .05, C23[2] + .06, C23[3] + .07]; h = hitp(t, [BR(m) for m in range(343, 357)], .1)
    # 字占着的地方，正好是下一个人砸下来的地方
    for ch, a, en, px, py, sz, c, ro in ((CH(23)[0][0], W[0], LAND[0] - .03, 2.4, .3, 5.8, INK, .06), (CH(23)[1][0], W[1], LAND[1] - .03, -5.2, .9, 4.6, INK, -.06), (CH(23)[2][0], W[2] + .03, LAND[2] - .03, -5.4, .6, 4.2, WHT, -.05), (CH(23)[3][0], W[3], LAND[2] - .03, 5.2, .6, 4.6, WHT, .05), (CH(23)[6][0], BR(352) - .02, 124.10, 1.55, 2.75, 3.3, WHT, -.06), (CH(23)[7][0], C23[7] + .06, 124.12, 5.55, 2.8, 3.3, WHT, .06), (CH(23)[8][0], C23[8] + .32, 124.92, 2.9, 1.3, 3.2, INK, .07)):
        word(R, t, tk, ch, a, en, px, py, sz, c, ro, None, 262 + int(a * 7) % 40, h, zc=z, oc=oc, fly=(3, -5) if en < 122 else (9, 3), ex=1.5 if en < 122 else 3.2, dt=.11 if en < 122 else .15)
    for k in range(min(n, 3), -1, -1): giant(R, t, k)
    p = (t - 124.94) / .15
    if p > 0: n0 = len(R.S); ground(R, '#FFD400', min(p, 1), -.35, 66, .62, .9); A = pull(R, n0); A[:, 0:8] /= z * .96; A[:, [0, 2]] += x; A[:, [1, 3]] += yy; R.S.append(A.astype(np.float32)); R.bg = '#FFD400' if p > 1 else R.bg
    me9(R, t); return cam, R.bg
