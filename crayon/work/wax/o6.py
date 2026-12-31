# -*- coding: utf-8 -*-
"""155–199.2 秒。轻的那遍：整页涂蓝，只能刮。妈妈的手放在他头上。他给自己刮了个朋友，又用蓝蜡笔把它涂没了。
吼的那遍：同一截蜡笔，一圈人、玩具、学校、那串大人，一个个涂掉；最后他自己成了大风"""
from o5 import *
C30, C31, C32, C33, C34, C35, C36, C37 = ([c[1] for c in CH(i)] for i in range(30, 38)); CREAM, PINK = '#FFF6D0', '#FF6A7E'; RAIN = ['#FFE100', '#FF8FC7', '#7BE04A', '#FFFFFF', '#FF9A3D', '#7FE0FF', '#FFE100', '#D9A6FF', '#FFFFFF']
# ---------------- 刮出来的线 155.9–177.2 ----------------
def scr(R, P, c=CREAM, w=.055, a=0., b=1., jit=.006): R.line(P, w * 2.1, '#0527B0', .9, a=a, b=b, h=.2, jit=jit); R.line(P, w, c, 1.4, a=a, b=b, h=.2, jit=jit)
def wire(R, P, s=1., mood='flat', look=(0, 0), gape=0., c=CREAM, p=1., hk=0, stub=True, eye=1., shut=0.):
    """只有轮廓的小人。p：刮到哪儿了"""
    k = lambda a, b: float(np.clip((p - a) / (b - a), 0, 1)); u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-6); v = np.array([u[1], -u[0]]); r = .62 * s * 1.1; at = lambda x, y: P[HEAD] + (v * x + u * y) * r; L = lambda Q, q, w=.055, col=c: scr(R, Q, col, w * s, b=q) if q > 0 else None
    H = ell(P[HEAD], r, r * .96, u, 30); L(np.vstack([H, H[:3]]), k(0, .28)); z = np.linspace(0, 1, 15); L(np.array([at(-1.0 + 2.0 * q, (1.5 if i % 2 else .72) - 1.0 * (2 * q - 1) ** 2 * .6) for i, q in enumerate(z)]), k(.28, .42))
    for x in (-.38, .38):
        if p > .46 and shut > .5: L(smooth([at(x - .24, .16), at(x - .10, .04), at(x + .10, .04), at(x + .24, .16)], 5), 1, .05); continue
        if p > .46: e = ell(at(x, .16), .24 * r * eye, .27 * r * eye, u, 14); L(np.vstack([e, e[:2]]), k(.46, .52), .045); q = at(x + look[0] * .11, .16 + look[1] * .12); R.line([q, q + [.01, 0]], .15 * r, c, 1.4)
    if p > .54:
        if mood == 'grin': up = np.array([at(x * .62, -.28 + .10 * x * x) for x in np.linspace(-1, 1, 9)]); dn = np.array([at(x * .58, -.66 + .34 * x * x) for x in np.linspace(-1, 1, 9)]); L(np.vstack([up, dn[::-1], up[:1]]), k(.54, .6), .045); [L([up[i], dn[i]], k(.58, .62), .032) for i in range(1, 8)]
        elif gape > .05: e = ell(at(0, -.46), (.10 + .10 * gape) * r, (.06 + .24 * gape) * r, u, 14); L(np.vstack([e, e[:2]]), 1, .045)
        else: L(smooth([at(-.2, -.46), at(0, -.42), at(.2, -.47)], 4), k(.54, .58), .045)
    b = P[CHEST] - P[HIP]; b = b / (np.linalg.norm(b) + 1e-6); n = np.array([b[1], -b[0]]); L(np.array([P[CHEST] + n * .24 * s, P[CHEST] - n * .24 * s, P[HIP] - n * .36 * s, P[HIP] + n * .36 * s, P[CHEST] + n * .24 * s]), k(.6, .74)); [L(smooth([P[q0], P[q1], P[q2]], 5), k(a, a + .08)) for q0, q1, q2, a in ((CHEST, EL, HL, .74), (CHEST, ER, HR, .80), (HIP, KL, FL, .86), (HIP, KR, FR, .92))]
def wstool(R, p, s, c=PINK, a=0., b=1.): scr(R, SPd[:85] * s + p, c, .06, a=a, b=b)
def cover(R, t, t0, c, rx, ry, seed=3, d=1.0, n=120):
    """用蓝蜡笔把刮出来的东西涂没"""
    p = float(np.clip((t - t0) / d, 0, 1))
    if p <= 0: return None
    m = _mess2(seed, n) * [rx, ry] + c; R.line(m, .30, BLUE, 1.3, b=p, h=1.4, jit=.012, seed=.8); return m[min(int(p * (len(m) - 1)), len(m) - 1)]
def _mess2(seed, n):
    r_ = np.random.default_rng(seed); g = np.linspace(-1, 1, n); x = np.where(np.arange(n) % 2, 1, -1) * np.sqrt(np.maximum(1 - g ** 2, .06)) * r_.uniform(.8, 1.08, n); return smooth(np.stack([x * .92 + g * .15, -g * .98 + x * .22], 1), 4)
def lyric(R, li, t, y, x0, dx, sz, fade, cam, cs=None):
    """指甲刮出来的字，细、轻；下一句来之前，被一笔蓝盖掉"""
    x, yy, z, r = cam
    for j, (ch, q, b) in enumerate(CH(li)):
        if t > q - .02: p = np.array([x0 + dx * j + (.55 if j > 3 and li == 30 else 0), y + .10 * math.sin(j * 2.1)]) / z + [x, yy]; c = RAIN[(j * 2 + li) % 9]; k = min((t - q + .02) / .30, 1); n0 = len(R.S); han(R, ch, p[0], p[1], sz / z, k, '#0527B0', rot=.06 * math.sin(j * 2.7), seed=li + j, wt=.085, keep=True, jit=.003); han(R, ch, p[0], p[1], sz / z, k, c, rot=.06 * math.sin(j * 2.7), seed=li + j, wt=.046, keep=True, jit=.004)
    n = len(CH(li)); e = ss(fade, fade + .75, t)
    if e > 0: X = np.linspace(x0 - 1.3, x0 + dx * n + .9, 34); P = np.stack([X, y + .80 * np.where(np.arange(34) % 2, 1, -1)], 1) / z + [x, yy]; R.line(smooth(P, 4), .85 / z, BLUE, 1.25, b=e, h=1.1, jit=.01); R.line(smooth(P + np.array([.2, .1]) / z, 4), .75 / z, BLUE, 1.3, b=e, h=1.2, jit=.01)
PO = np.array([-1.35, -3.9]); PS = .90; TALLM = stand_mum(); TALLM = TALLM * np.stack([np.full(len(TALLM), .96), np.where(TALLM[:, 1] < 0, 1.08, .90)], 1)                                                   # 从裙角起笔，最后才是手
QK = [(155.9, -.95, -1.2, 1.46), (159.3, -.9, -1.2, 1.52), (162.0, -.05, .52, .90), (166.4, -.10, .48, .92), (168.3, -.8, -1.2, 1.50), (168.8, -.75, -1.2, 1.50), (170.7, .25, -.60, 1.12), (174.6, .15, -.60, 1.14), (176.1, -.1, -.75, 1.2), (177.24, -1.25, -1.05, 2.0)]
def keys(K_, t):
    """镜头：两个位置之间慢起慢停"""
    if t <= K_[0][0]: return (*K_[0][1:], 0)
    for a, b in zip(K_, K_[1:]):
        if t < b[0]: x = ss(a[0], b[0], t); x = x * x if b is QK[-1] else x; return (a[1] + (b[1] - a[1]) * x, a[2] + (b[2] - a[2]) * x, math.exp(math.log(a[3]) * (1 - x) + math.log(b[3]) * x), 0)
    return (*K_[-1][1:], 0)
def quiet(R, t):
    e = t - 155.4; cam = keys(QK, t); z = cam[2]; bg = BLUE; R.bg = BLUE
    for an, sd in ((.25, 5), (1.7, 33)): flood(R, BLUE, 1, an, seed=sd, w=1.3, pr=1.0, cam=(0, 0, .95, 0))
    R.mark = len(R.S); br = .025 * math.sin(t * 2.3); st0 = PO + [0, .70 * PS]
    # 他：坐着；159.6 站起来……其实没站，是有只手放到他头上
    p = ss(155.9, 158.0, t); up = ss(158.1, 158.7, t) * 1; look = (.35 * up, .9 * up) if t < 168.95 else (.9 * ss(168.95, 169.2, t), .25 - .5 * ss(174.3, 174.6, t) * (1 - ss(174.9, 175.2, t))); sing = max([math.exp(-(t - q) / .22) * min((t - q) / .06, 1) for C in (C30, C31, C32, C33) for q in C if t > q] or [0]); r = sit(1.); r[[HL, HR]] = [(-.30, .42), (.30, .42)]; r[HEAD, 1] += br; r[HEAD, 0] += .04 * math.sin(t * 1.1); pat = 0.
    if 159.6 < t < 168: pat = .06 * sum(math.exp(-((t - q) / .16) ** 2) for q in (162.6, 163.32, 164.02, 164.7, 165.7, 166.4)); r[HEAD, 1] -= pat
    mv = ss(171.75, 172.9, t); so = st0 + [.0, 0]; P = pose2(so + [-.30 * mv, 0], (-.04 * mv, 1), PS, r)[0]                   # 往旁边挪一挪，让半张凳子
    fc = np.array([1.75, -3.9]); f0 = 168.7
    if t > f0 and t < 175.9:                                            # 手指头刮出一个朋友
        q = ss(168.78, 171.6, t); Pf = stand(fc, (.0, 1), 1.0); tip = [Pf[HEAD] + P2(t * 9) * .5, Pf[CHEST], Pf[HIP], Pf[FR]][min(int(q * 4), 3)]
        if q < 1: h = tip; P[HR] = P[HR] * .0 + np.array([min(h[0] - .5, 1.6), h[1]]); P[ER] = (P[CHEST] + P[HR]) / 2 + [0, .2]
        lf = (-1, -.15 - .55 * ss(172.9, 173.4, t)); wire(R, Pf, 1.0, 'grin', lf, 0, CREAM, q, eye=1.05)
    if 172.2 < t < 174.5: h = ss(172.3, 173.0, t) * (1 - ss(174.0, 174.45, t)); P[HR] = P[HR] * (1 - h) + np.array([.55, -2.15]) * h; P[ER] = (P[CHEST] + P[HR]) / 2 + [0, -.05]
    # 地上那截蓝蜡笔：24.6 秒掉的那半截。他用自己的右手去捡，不另长一条胳膊
    cp = np.array([.45, -4.0]); grab_ = ss(174.42, 174.72, t); pick = t > 174.72; hd, a_ = cp, .12; tip = cover(R, t, 175.02, fc + [0, 1.95], 1.05, 2.25, 4, .95, 90) if t > 175.02 else None
    if pick: u_ = ss(174.72, 175.02, t); hd = cp * (1 - u_) + (_mess2(4, 90)[0] * [1.05, 2.25] + fc + [0, 1.95]) * u_ if tip is None else tip; b2 = ss(176.0, 176.5, t); hd = hd * (1 - b2) + (P[CHEST] + [.95, .35]) * b2; a_ = .12 + 2.08 * u_ + .18 * math.sin(t * 38) * (tip is not None and b2 < .1) - .7 * b2
    g_ = hd + P2(a_) * .62 * 1.25
    if grab_ > 0: P[HR] = P[HR] * (1 - grab_) + g_ * grab_; P[ER] = P[ER] * (1 - grab_) + ((P[CHEST] + g_) / 2 + [0, -.2]) * grab_
    ga = ss(159.5, 162.5, t); gb = ss(165.9, 168.25, t); wstool(R, st0 + [0, -.0], 1.12, b=ss(157.3, 158.2, t))
    if ga > 0 and gb < 1:                                               # 凳子上那根线自己长出去，站起来，是她。手放在他头上
        hp = P[HEAD] + np.array([.12, .92 * PS - pat * .6]); M = TALLM + hp; n_ = 26; low = np.stack([np.linspace(st0[0] + .5, M[0, 0], n_), np.linspace(st0[1] - .68, M[0, 1], n_) + .13 * np.sin(np.linspace(0, 9.42, n_))], 1); Q = np.vstack([low[:-1], M]); scr(R, Q, PINK, .062, a=gb, b=ga)
    sh = 1. if 163.72 < t < 168.42 or 163.25 < t < 163.36 else 0.; wire(R, P, PS, 'flat', look if t < 168.3 else look, (.9 * sing if t < 172 else 0) * (1 - .55 * sh), CREAM, p, eye=1.0 + .5 * ss(176.0, 176.9, t) + .28 * math.exp(-max(t - 168.42, 0) / .5) * (t > 168.42), shut=sh)
    if t > 156.8: crayon(R, hd, a_, BLUE, .62, (0, 1.95))
    if pick: scr(R, ell(g_, .12, .12), CREAM, .06)
    lyric(R, 30, t, 3.25, -5.95, 1.55, 1.35, 159.35, cam); lyric(R, 31, t, 3.25, -6.2, 1.6, 1.4, 162.75, cam) if t > 159.4 else None; lyric(R, 32, t, 3.25, -6.6, 1.55, 1.4, 168.2, cam) if t > 163.2 else None; lyric(R, 33, t, 3.25, -5.0, 1.6, 1.4, 174.98, cam) if t > 168.6 else None
    return cam, bg
_mt0 = mountain
def mountain2(R, t):
    """山还在，一大把蓝从上头慢慢涂下来"""
    cam, bg = _mt0(R, t); p = ss(154.95, 156.0, t) * .999
    if p > 0: flood(R, BLUE, p, math.pi + .12, seed=5, w=1.5, pr=1.1, cam=(cam[0], cam[1], cam[2] * .97, 0)); flood(R, BLUE, max(p * 1.25 - .25, 0), math.pi - .3, seed=9, w=1.3, pr=1.1, cam=(cam[0], cam[1], cam[2] * .97, 0))
    if t > C30[0] - .02: han(R, CH(30)[0][0], cam[0] - 5.95 / cam[2], cam[1] + 3.25 / cam[2], 1.35 / cam[2], min((t - C30[0] + .02) / .30, 1), RAIN[3], seed=30, wt=.046, keep=True)
    return cam, bg
# ---------------- 吼 177.2–193.4 ----------------
def shout(R, li, t, pos, cam, size=5.4, c=BLUE, front=False, hold=1.0):
    """一次吼一个字，用的是蓝蜡笔"""
    C = CH(li); x, y, z, r = cam; n0 = len(R.S)
    for j, (ch, q, b) in enumerate(C):
        nx = C[j + 1][1] if j + 1 < len(C) else q + hold
        if q - .02 < t < nx + .02: k = t - q; px, py = pos(j); p = np.array([px, py]) / z + [x, y]; han(R, ch, p[0], p[1], size / z * (1 + .45 * math.exp(-max(k - .07, 0) / .05) * (k > .07)), min((k + .02) / .10, 1), c, rot=.10 * math.sin(j * 2.9) - r, seed=li + j, wild=1.35, wt=.125)
    onpaper(R, n0, front)
def blob(R, c, t, t0, rx, ry, seed=0, d=.16, w=.26, n=46, u=(0, 1)):
    p = float(np.clip((t - t0) / d, 0, 1))
    if p <= 0: return
    u = np.asarray(u, float); v = np.array([u[1], -u[0]]); m = _mess2(seed, n) * [rx, ry]; m = np.outer(m[:, 0], v) + np.outer(m[:, 1], u) + c; R.line(m, w, BLUE, 1.3, b=p, h=1.4, jit=.03, seed=.13 * seed % 1); R.line(m[::-1] + .06, w * .8, BLUE, 1.3, b=max(p * 2 - 1, 0), h=1.3, jit=.04, seed=.31)
VT = C34; VO = [(int(round(4 + k * 3)) % 16, int(round(4 + k * 3 + 8)) % 16) for k in range(8)]; HITT = np.full(16, 1e9)
_left = list(range(16)); VO = []
for k in range(8): a = [0, 8, 4, 12, 2, 10, 6, 14][k]; VO.append((a, a + 1)); HITT[a], HITT[a + 1] = VT[k], VT[k] + .10
HB = ('#FFFFFF', RED, '#FFF6EE', RED, 0, '#C80F26')
def smear(R, P, s, n, t=0):
    """溅到他自己身上的蓝"""
    r_ = np.random.default_rng(12)
    for q in range(n): a, b = (P[CHEST] * (1 - (q * .37) % 1) + P[HIP] * ((q * .37) % 1)) if q % 4 else P[[HR, HL, KR, KL][(q // 4) % 4]], r_.normal(size=2) * .10 * s; d = P2(.7 + r_.normal() * .3) * r_.uniform(.06, .20) * s; R.line([a + b - d, a + b + d], .13 * s, BLUE, 1.1)
def ring16(t, i, A=6.0, B=2.75): p, d = slot(o1.TH + o1.RHO, A, B); return p[i], d[i]
def rage1(R, t):
    """开头那一圈小孩，原班人马。他一个一个涂"""
    k = max([math.exp(-(t - q) / .10) for q in VT if t > q] or [0]); n = sum(t >= q for q in VT) - 1; j = max(n, 0); tg = lambda m: (ring16(t, VO[m][0])[0] + ring16(t, VO[m][1])[0]) / 2 * .60; q0 = VT[j]; nx = VT[j + 1] if j + 1 < 8 else 181.36; mv = ss(max(nx - .20, q0 + .08), nx, t); pos = tg(j) * (1 - mv) + (tg(j + 1) if j + 1 < 8 else tg(j)) * mv; hop = .9 * math.sin(math.pi * mv); z = .86 + .10 * k; s = shake(R, t, .06, z) + np.random.default_rng(int(t * 60)).normal(size=2) * .16 * k; cam = (pos[0] * .16 + s[0], pos[1] * .16 + s[1], z, .035 * math.sin(n * 2.4) * k); bg = page(R, [(177.20, '#FFD400', .3)], t, (0, 0, .84, 0), BLUE)
    shout(R, 34, t, lambda j: (0, -.1), (0, 0, .86, 0), 4.6, INK)
    for i in sorted(range(16), key=lambda i: -ring16(t, i)[0][1]):
        p, d = ring16(t, i); P = pose2(p + d * .14 * abs(math.sin((t - T0_) * math.pi / BEAT + i)), d, .90, REST)[0]; e = t - HITT[i]; lk = pos - P[HEAD]; lk = lk / (np.linalg.norm(lk) + 1e-6)
        if e < .16: kid(R, P, np.zeros((12, 2)), STY[i], .90 / .92, 'grin' if t < HITT[i] - .25 else 'scream', lk, .5 * snare(t, .15) if t < HITT[i] - .25 else .9, 0, 1.1 if t < HITT[i] - .25 else 1.4, hs=1.05)
        if e > 0: c = p + d * 1.0; blob(R, c, t, HITT[i], 1.0, 1.55, i, u=d); crumbs(R, c, e, 2.6, BLUE, i)
    c = pos + [0, hop]; h = tg(j) if False else ring16(t, VO[j][0])[0]; dr = ring16(t, VO[j][int(t > q0 + .10)])[0] + ring16(t, VO[j][0])[1] * 1.0; a0 = math.atan2(*(dr - c)[::-1]); P = pose2(c + [0, -.1], (math.cos(a0) * .30 * k, 1), .92, tall(1.))[0]; sw = .45 * math.sin(t * 55) * k; tip = c + P2(a0) * (1.3 + .9 * k) + P2(a0 + 1.57) * sw; ha = c + P2(a0) * .55 + [0, .4]; P[HR] = ha; P[HL] = ha + P2(a0) * -.45; P[ER] = (P[CHEST] + P[HR]) / 2 + [0, -.15]; P[EL] = (P[CHEST] + P[HL]) / 2 + [0, -.2]; P[FL] += [-.5 * mv, .5 * mv]; P[FR] += [.5 * mv, .3 * mv]; hero(R, P, 'scream', P2(a0), .55 + .45 * k, 1.35, .92, sty=HB); smear(R, P, .92, n + 1); crayon(R, tip, a0 + math.pi, BLUE, .85, (0, 1.95)); [R.line([P[f], P[f] + [.01, 0]], .20, HSTY[2], 1.3) for f in (HL, HR)]; return cam, bg
TX = C35; _g2 = np.arange(181., 185.4, 1 / 480); _v2 = 15. - 11.8 * np.array([ss(182.46, 182.62, q) * (1 - ss(183.03, 183.10, q)) for q in _g2]) + 9. * np.array([ss(183.05, 183.12, q) for q in _g2]); _x2 = np.cumsum(_v2) / 480; X2 = lambda q: float(np.interp(q, _g2, _x2) - np.interp(181.3, _g2, _x2)); TK = [('bag', 1.15, 13), ('clock', 1.2, 10), ('robot', 1.25, 9), ('car', 1.35, 6), ('school', 1.75, 0), ('plane', 1.7, 5), (None, 1., 7)]
def rage2(R, t):
    """骑着蜡笔追。第二遍副歌里举着大玩意儿超过他的大人，一个个被他追上。第五下他们拿房子顶住，顶了半秒，碎了；最后一下是一整摞人"""
    X = X2; x = X(t); k = max([math.exp(-(t - q) / .09) for q in TX if t > q] or [0]); ps = ss(182.5, 182.62, t) * (t < TX[4]); tw = ss(183.75, 184.15, t); big_ = math.exp(-max(t - TX[4], 0) / .16) * (t > TX[4]) + 1.3 * math.exp(-max(t - TX[6], 0) / .2) * (t > TX[6]); z = (.80 + .05 * k + .16 * ss(182.5, 183.05, t) * (t < TX[4]) + .10 * big_) * (1 - tw) + (.62 + .06 * k) * tw; s = shake(R, t, .06, z) + np.random.default_rng(int(t * 60)).normal(size=2) * (.14 * k + .05 * ps + .16 * big_); cam = (x + 1.6 + 1.0 * tw + s[0], .55 + .75 * tw + s[1], z, -.05 + .05 * math.sin(t * 5) - .06 * ps); bg = page(R, [(181.30, '#FF7A00', .1)], t, (cam[0], cam[1], z, 0) if t < 181.9 else (cam[0], cam[1], z * .92, 0), '#FFD400')
    for i in range(30): r_ = np.random.default_rng(i + 200); y = r_.uniform(-3.5, 8.5); L = r_.uniform(2, 6) * (1 - .8 * ps); x_ = x - 13 + ((r_.uniform(0, 28) - x * r_.uniform(.3, .9)) % 28); R.line([(x_, y), (x_ + L, y)], r_.uniform(.25, .6), (W_, Y_, '#FF2E63')[i % 3], .95, taper=.25)
    R.mark = len(R.S); n0 = len(R.S); gy = -3.4
    for j, (ch, q, b) in enumerate(CH(35)):
        if t > q - .02 and X(q) + 2.2 > x - 13: k_ = t - q; han(R, ch, X(q) + (3.4 if j < 6 else -.6), (3.75 if j < 6 else 4.9), (3.1 if j < 6 else 5.0) * (1 + .4 * math.exp(-max(k_ - .07, 0) / .05) * (k_ > .07)), min((k_ + .02) / .10, 1), BLUE, rot=.10 * math.sin(j * 2.9), seed=j, wild=1.3, wt=.12)
    onpaper(R, n0); u = np.linspace(0, 1, 60); bx = x + 2.6 - 18 * u
    for m in range(5): R.line(np.stack([bx, -3.0 - .55 * m + .22 * np.sin(bx * .9 + m) + .10 * np.sin(bx * 3.1 + m * 2)], 1), .62, BLUE, 1.25, h=1.3, seed=.17 * m)
    tip_ = lambda q: X(q) + 3.2
    for j in range(6, -1, -1):
        q = TX[j]; kx, sz, i = TK[j]; hx = tip_(q); e = t - q; Z0 = np.zeros((12, 2)); sc_ = 'scream' if t > q - .55 else 'grin'; gp = .6 + .4 * kick(t, .1) if t > q - .55 else 0
        if j in (0, 1, 2, 3, 5):                                        # 举着跑，回头看
            xx = hx + 7.5 * min(e, 0); P, tp = runner(R, (xx, gy), t, i, kx, 1.02, sz, j * 1.7); hold = np.array([tp[0], tp[1] + .8 * sz])
            if xx - x > 15 or xx - x < -14: continue
            if e < .10: thing(R, kx, hold[0], hold[1], .12 * math.sin(t * 15 + j), sz); man(R, P, Z0 + [8, 0], i, AGE[i], 1.02, sc_, (-1, .1), gp, 0, 1.15 + .2 * (t > q - .55), sw=-.4)
            if e > 0: blob(R, np.array([hx, -1.55]), t, q, 1.55, 2.2, j + 20, .12, .36, 40); crumbs(R, np.array([hx, -1.]), e, 3.4, BLUE, j)
            if 0 < e < 1.1: fl = hold + [(x - X(q)) * 1.02 + 4.5 * e, 19 * e - 6 * e * e]; thing(R, kx, fl[0], fl[1], -9 * e + .1 * j, sz); blob(R, fl + [.15 * sz, -.1], t, q, .42 * sz, .32 * sz, j + 50, .08, .16, 18)
        elif j == 4:                                                    # 房子当盾牌，三个人顶着
            xx = tip_(max(t, 182.52)) if e < 0 else hx; tr = .05 * math.sin(t * 70) * ps
            if xx - x > 15 or xx - x < -14: continue
            if e < .10:
                for m, w_ in enumerate((0, 3, 12)): P = stand((xx + 3.3 + 1.15 * m + tr, gy), (-.42 + .05 * math.sin(t * 40 + m), 1), 1.02); P[HL], P[HR] = np.array([xx + 2.2 + 1.15 * m, -1.7]), np.array([xx + 2.2 + 1.15 * m, -1.25]); P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [0, -.2], (P[CHEST] + P[HR]) / 2 + [0, .1]; P[FL] += [.55 + .1 * math.sin(t * 50 + m), 0]; P[KL] += [.3, 0]; man(R, P, Z0, w_, AGE[w_], 1.02, 'scream' if t > 182.5 else 'grin', (-1, 0), .5 + .5 * ps, 0, 1.2 + .25 * ps)
                thing(R, kx, xx + 1.55 + tr, -1.85 + tr, .10 * ps + tr, sz * (1 - .06 * ps * (1 + math.sin(t * 60)) * .5))
            if e > 0:
                for m, (ox, rx, ry) in enumerate(((1.4, 2.6, 2.3), (4.3, 2.3, 2.4))): blob(R, np.array([hx + ox, -1.4]), t, q + .05 * m, rx, ry, m + 24, .12, .42, 42)
                crumbs(R, np.array([hx + 1.5, -1.]), e, 6, BLUE, 4)
            if 0 < e < 1.2: fl = np.array([hx + 1.5, -1.8]) + [(x - X(q)) * 1.02 + 7 * e, 21 * e - 5 * e * e]; thing(R, kx, fl[0], fl[1], -7 * e, sz); blob(R, fl + [.4, -.3], t, q, .8, .6, 54, .08, .24, 22)
        else:                                                           # 一整摞人，从底下抽掉
            xx = hx + .4
            if xx - x > 17 or xx - x < -14: continue
            for m in range(4, -1, -1):
                w_ = (7, 11, 2, 14, 4)[m]; t1 = q + .055 * m; sway = .16 * m * math.sin(t * 6) * min(m, 3) / 3; c = np.array([xx + sway, gy + 1.95 * m])
                if t < t1 + .10: P = stand(c, (.05 * math.sin(t * 6 + m), 1), 1.0, r={HL: (-.75, 2.3), HR: (.75, 2.3), EL: (-.7, 1.5), ER: (.7, 1.5)} if m < 4 else {HL: (-1.0, 2.6), HR: (1.0, 2.6), EL: (-.9, 1.9), ER: (.9, 1.9)}); man(R, P, Z0, w_, AGE[w_], 1.0, 'scream' if t > q - .4 else 'grin', (-1, -.5), .6 + .4 * kick(t, .1) if t > q - .4 else 0, 0, 1.2)
                if t > t1: f = t - t1; blob(R, c + [.6 * m * f * 6 * min(f, .4), 1.6 - 1.2 * m * min(f, .5)], t, t1, 2.1, 1.7, m + 70, .10, .44, 40); crumbs(R, c + [0, 1.6], f, 5, BLUE, m + 7)
    jump = 2.3 * math.sin(math.pi * min(max(t - TX[6], 0) / .74, 1)); bob = .30 * abs(math.sin(t * 9.2)) * (1 - ps) + .5 * k; a = .10 + .14 * math.sin(t * 7) * (1 - ps) - .16 * ps + .30 * math.sin(math.pi * min(max(t - TX[6], 0) / .6, 1)); tip = np.array([x + 2.7 + .06 * math.sin(t * 80) * ps, -2.6 + bob * .3 + jump]); crayon(R, tip, math.pi - a, BLUE, 1.75, (0, 1.95)); ft = np.array([x + .55, -2.05 + bob * .3 + .2 + jump + .2 * ps]); r = tall(1.); r[[FL, FR]] = [(-.75, -.95), (.65, -.95)]; r[[KL, KR]] = [(-.62, -.05), (.62, -.05)]; r[HL] = (-1.15, 1.9 + .3 * math.sin(t * 17)); r[EL] = (-.7, 1.6); r[HR] = (1.10, 1.7 + .3 * math.cos(t * 15)); r[ER] = (.65, 1.4); r[:, 1] = np.where(r[:, 1] > .5, r[:, 1] - .18 - .15 * k, r[:, 1]); P = pose2(ft + [0, 1.0], (.32 + .25 * ps, 1), 1.0, r)[0]; hero(R, P, 'scream', (1, -.1), .75 + .25 * max(k, ps), 1.3 + .2 * ps, 1.0, Z0 + [14 * (1 - ps), 0], sty=HB); smear(R, P, 1., 9)
    if ps > 0: [R.line([tip + [.3, .2] + P2(b) * .5, tip + [.3, .2] + P2(b) * (1.1 + .5 * abs(math.sin(t * 50 + b * 3)))], .16, W_, 1.2) for b in np.linspace(.4, 2.6, 6)]
    return cam, bg
def rage3(R, t):
    """学校，三把涂掉。然后炫耀"""
    if t < C36[6]:
        go = min(t, 186.72); D = 21 * (go - 185.0); st = ss(186.6, 186.75, t); hk = max([math.exp(-(t - q) / .10) for q in C36[4:6] if t > q] or [0]); z = .76 + .06 * hk; s = shake(R, t, .06, z) + np.random.default_rng(int(t * 60)).normal(size=2) * .2 * hk; cam = (s[0], .9 + s[1], z, -.05 * (1 - st)); bg = page(R, [(185.0, '#16C15C', .1)], t, cam, '#FF7A00')
        for i in range(34): r_ = np.random.default_rng(i + 300); y = r_.uniform(-3.0, 7.0); L = r_.uniform(2, 7) * (1 - st) + .01; x = 13 - ((D * r_.uniform(.7, 1.6) + r_.uniform(0, 40)) % 30); R.line([(x, y), (x + L, y)], r_.uniform(.3, .7) * (1 - st) + .001, (W_, Y_, '#B6FF6E')[i % 3], .95, taper=.25)
        R.fill([(-14, -6.), (14, -6.), (14, -3.5), (-14, -3.5)], '#FF8A00', w=.6, gap=.5, pr=1., ang=.05, seed=.2); R.mark = len(R.S)
        if t > 185.9: thing(R, 'school', 5.6 + 17 * (1 - out(186.0, 186.72, t, 2.2)), -.3, .05 * hk * math.sin(t * 70), 3.7)
        px = -4.6 + 3.4 * st + 1.2 * ss(187.3, 187.5, t); u = np.linspace(0, 1, 40); bx = px - 1.0 - 14 * u; [R.line(np.stack([bx, -3.35 + .28 * m + .16 * np.sin(bx * 1.3 + m + D * 1.3)], 1), .42, BLUE, 1.25, h=1.3) for m in range(3)]
        for m, (q, c, rx, ry) in enumerate(((C36[4], (4.6, -.9), 3.9, 2.8), (C36[5], (6.0, 1.2), 4.4, 4.2), (C36[5] + .20, (5.4, .4), 5.2, 4.8))): blob(R, np.array(c), t, q, rx, ry, m + 40, .22, .62, 40); crumbs(R, np.array(c), t - q, 6, BLUE, m)
        if st < .5: P, tp = runner(R, (px, -3.75), t, 0, 0, 1.08, 1.); P[HL], P[HR] = P[CHEST] + [-.7, -.45], P[CHEST] + [-.95, -.75]; P[EL], P[ER] = P[CHEST] + [-.45, -.1], P[CHEST] + [-.6, -.3]; tip, a = P[HR] + [-.9, -1.15], .95
        else: sw = math.sin(t * 48) * .5 * hk; P = stand((px, -3.75 + 1.3 * hk), (.25, 1), 1.08); a = math.pi + .35 + sw; tip = P[CHEST] + P2(a - math.pi) * 2.2; P[HR] = P[CHEST] + P2(a - math.pi) * .95; P[HL] = P[CHEST] + P2(a - math.pi) * .6; P[ER], P[EL] = P[CHEST] + P2(a - math.pi) * .5 + [0, -.12], P[CHEST] + P2(a - math.pi) * .3 + [0, -.15]
        hero(R, P, 'scream', (1, .2), .7 + .3 * hk, 1.3, 1.08, np.zeros((12, 2)) + [12 * (1 - st), 0], sty=HB); smear(R, P, 1.08, 12); crayon(R, tip, a, BLUE, .95, (0, 1.95)); n0 = len(R.S)
        for j, (x, y, sz) in enumerate(((-6.0, 2.2, 2.7), (-3.2, 2.35, 2.7), (1.4, 2.3, 2.6), (4.2, 2.2, 2.6), (-5.8, 2.0, 3.7), (-2.0, 2.2, 3.7))):
            ch, q, b = CH(36)[j]
            if q - .02 < t and (j > 3 or t < C36[4] - .05): k_ = t - q; han(R, ch, x / z, y / z + .9, sz / z * (1 + .4 * math.exp(-max(k_ - .07, 0) / .05) * (k_ > .07)), min((k_ + .02) / .10, 1), BLUE, rot=.1 * math.sin(j * 2.9), seed=j, wild=1.3, wt=.12)
        onpaper(R, n0); return cam, bg
    e = t - C36[6]; k = kick(t, .10); z = .74 * (1 + .07 * k); s = shake(R, t, .08, z); cam = (s[0], 1.2 + s[1], z, .04 * math.sin(t * 9)); ph = -t * 1.6; cs = ['#FFE100', '#FFFFFF', '#FF2F86', '#FFFFFF']; R.bg = '#FFE100'
    for i in range(16): a, b = 2 * math.pi * i / 16 + ph, 2 * math.pi * (i + 1.04) / 16 + ph; r0 = 17 * min(e / .13, 1); c = np.array([0, 1.2]); R.fill(np.array([c + P2(a) * .1, c + P2(a) * r0, c + P2(b) * r0, c + P2(b) * .1]), cs[i % 4], w=.62, gap=.5, pr=1.05, ang=a + 1.35, seed=.1 * i, ov=0)
    R.mark = len(R.S); j = sum(1.3 * max(1 - ((t - q - .15) / .15) ** 2, 0) for q in C36[6:]); P = stand((0, -3.4 + j), (.10 * math.sin(t * 11), 1), 1.12, r={HL: (-1.0, 1.0), EL: (-.75, 1.4), HR: (.35, 3.1), ER: (.75, 2.3)}); a = math.pi / 2 + .25 * math.sin(t * 13); tip = P[HR] + P2(a) * 1.9; hero(R, P, 'scream', (0, .6), .6 + .4 * k, 1.35, 1.12, sty=HB); smear(R, P, 1.12, 14); crayon(R, tip, a + math.pi, BLUE, 1.15, (0, 1.95)); n0 = len(R.S)
    for m in range(10): q = P2(a) * 0 + tip + P2(t * 6 + m * .628) * (1.0 + .5 * k); R.line([q, q + P2(t * 6 + m * .628) * (.7 + .6 * k)], .22, BLUE, 1.2)
    for m, (x, y, q, sz) in enumerate(((-6.2, 1.0, C36[6], 6.2), (6.2, 1.0, C36[7], 6.2), (6.9, -2.6, C36[8], 3.6))):
        if t > q - .02: k_ = t - q; han(R, CH(36)[6 + m][0], x, y, sz * (1 + .4 * math.exp(-max(k_ - .07, 0) / .05) * (k_ > .07)), min((k_ + .02) / .10, 1), BLUE, rot=(-.12, .10, .1)[m], seed=m + 3, wild=1.3, wt=.12)
    onpaper(R, n0); return cam, '#FFE100'
WHO = [-1, 6, 3, 12, 0, 7, 5, 14, 2, 10, 9, 13]
def rage4(R, t):
    """那串一个按一个的大人。每吼一个字涂掉一个，自己长大一号"""
    S_ = 1.62; O = np.array([-7.4, -4.0]); n = sum(t > q for q in C37); tau = 0. + sum(out(q + .10, q + .30, t, 3) for q in C37) + .5 * ss(193.35, 193.6, t); k = max([math.exp(-(t - q) / .10) for q in C37 if t > q] or [0]); z = 1.; s = shake(R, t, .06) + np.random.default_rng(int(t * 60)).normal(size=2) * .18 * k; cam = (s[0], s[1], z, .02 * math.sin(n * 2.) * k); bg = page(R, [(190.40, '#FFE100', .2)], t, cam, '#FF2F86'); R.line([(-9, O[1] - .05), (9, O[1] - .05)], .3, '#FF7A00', 1.1, seed=.3); shout(R, 37, t, lambda j: (-5.3, 2.45), cam, 3.9)
    def P_of(k_): m = S_ ** (k_ - tau); sc = .80 * m; r = tall(1.); c = np.array([O[0] + 3.3 * m, O[1] + 1.05 * sc]); P = pose2(c, (-.16, 1), sc, r)[0]; P[FL, 1] = P[FR, 1] = O[1]; return P, sc, m
    for k_ in range(7, 0, -1):
        m = S_ ** (k_ - tau)
        if not .05 < m < 9: continue
        P, sc, m = P_of(k_); i = WHO[k_] if k_ < 11 else 0; dead = k_ <= n; q = C37[k_ - 1] if k_ <= 7 else 1e9; e = t - q; pv = P_of(k_ - 1)[0][HEAD]
        if e < .16:
            h = pv + [.08 * m, .47 * m / S_ + .06 * m] if k_ - 1 > n or n == 0 else P[CHEST] + np.array([-1.0, .9]) * sc; P[HL] = h; P[EL] = (P[CHEST] + h) / 2 + [-.10 * m, .1 * m]; P[HR] = P[HIP] + np.array([.55, .15]) * sc; P[ER] = (P[CHEST] + P[HR]) / 2 + [.35 * sc, .1 * sc]; man(R, P, np.zeros((12, 2)), i, AGE[i], sc, 'grin' if k_ > n + 1 or t < q - .30 else 'scream', (-.8, -.9), 0 if k_ > n + 1 or t < q - .3 else .9, 0, 1.15)
        if e > 0: blob(R, (P[HEAD] + P[FL]) / 2 + [0, .05 * m], t, q, 1.05 * m, 1.85 * m, k_ + 60, .15, .30 * m, 40); crumbs(R, P[CHEST], e, 3 * m, BLUE, k_)
    c = np.array([O[0] + 3.0, O[1] + 1.0 * k]); P = stand(c, (.22, 1), .84); tg = P[HEAD]; a = .75 + .35 * math.sin(t * 50) * k; tip = P[CHEST] + P2(a) * (1.7 + 1.1 * k); P[HR] = P[CHEST] + P2(a) * .85; P[HL] = P[CHEST] + P2(a) * .5; P[ER], P[EL] = P[CHEST] + P2(a) * .45 + [0, -.12], P[CHEST] + P2(a) * .25 + [0, -.15]; hero(R, P, 'scream', (.8, .7), .6 + .4 * k, 1.35, .84, sty=HB); smear(R, P, .84, 18); crayon(R, tip, a + math.pi, BLUE, .95, (0, 1.95)); return cam, bg
# ---------------- 他就是大风 193.4–199.2 ----------------
KW = [q for q, v in K if 193.4 < q < 199.2 and v > .8]
_g5 = np.arange(193, 200, 1 / 240); _a5 = np.cumsum([5.0 + 5.5 * ss(193.5, 196.5, q) - 9.0 * ss(198.9, 199.2, q) for q in _g5]) / 240; PH5 = lambda t: float(np.interp(t, _g5, _a5))
def storm(R, t):
    k = kick(t, .10); g = ss(193.4, 194.0, t); fill_ = ss(195.6, 199.0, t); ph = PH5(t); z = .80 * (1 + .05 * k) * (1 + .22 * ss(198.4, 199.1, t)); s = shake(R, t, .08, z); cam = (s[0], s[1], z, .16 * math.sin(t * 1.9) * (1 - ss(198.6, 199.1, t))); bg = page(R, [(193.36, '#FFD400', .4), (195.0, '#FF2F86', -.5), (196.36, '#00C98D', .9), (197.7, '#FFD400', -.3)], t, (0, 0, .74, 0), '#FF4F9A')
    r_ = np.random.default_rng(91)
    for j in range(74):                                                 # 蓝色的风：跟开头一样是乱涂的圈，只是现在从他手里出来
        q, w, ln, lp, p0, dr = r_.random(), r_.uniform(.16, .50), r_.uniform(1.2, 4.2), r_.uniform(3, 9), r_.uniform(0, 6.28), r_.uniform(.5, 1.1); c = BLUE if j % 9 < 7 else W_; cyc = ((t - 193.4) * dr * .55 + q) % 1 if j < 46 else q; rm = (2.7 + 8.8 * cyc) * g if j < 46 else (3.6 + 8.5 * q); al = 1. if j < 46 else float(np.clip(fill_ * 28 - (j - 46), 0, 1)); w = w * (.5 + 1.0 * cyc) * (1 if j < 46 else 2.4)
        if al <= 0: continue
        x = np.linspace(0, 1, 54); a = p0 - ph * (1.25 - .35 * cyc) + (1 - x) * ln * (1 if j < 46 else 1.7); r = rm * (.82 + .18 * x); lo = .10 + .16 * cyc; a2 = x * ln * lp + p0 + bk2(t) * .7; R.line(np.stack([np.cos(a) * r * 1.15 + np.cos(a2) * lo * 1.4, np.sin(a) * r * .72 + np.sin(a2) * lo], 1), w, c, 1.15, taper=.12, seed=j * .13, op=1, b=al, h=1.2)
    for i in range(16):                                                 # 涂掉的那些，全卷起来
        f = (i * .618) % 1; a = o1.TH[i] - ph * (.75 + .18 * f); r = 3.4 + 4.0 * f + .5 * math.sin(t * 2.3 + i) - .4 * k; c = np.array([math.cos(a) * r * 1.12, math.sin(a) * r * .66]) * (1 + .5 * (1 - g)); u = P2(a + .6 * math.sin(t * 5 + i)); ghost(R, c, u, .72 + .5 * ((i * .37) % 1), BLUE, t, i, 1., .3 + .7 * k, -c / (np.linalg.norm(c) + 1e-6), 1.1)
    for i, (kk, sz) in enumerate((('school', 1.0), ('robot', 1.0), ('car', 1.1), ('clock', .9), ('bag', .9), ('ball', 1.0))): a = i * 1.05 - ph * .95; r = 6.2 + .8 * math.sin(t * 1.7 + i * 2); thing(R, kk, math.cos(a) * r * 1.15, math.sin(a) * r * .68, -ph * 1.2 + i, sz)
    X = np.arange(14); a = X * .45 - ph * .85; r = 5.0 + .6 * np.sin(X * 1.9 + t * 2); stools(R, np.cos(a) * r * 1.12, np.sin(a) * r * .66, -ph * 1.4 + X, np.full(14, .95), t)
    for ch, t0, cc in (('大', 193.70, INK), ('风', 195.07, INK), ('吹', 196.43, INK)):       # 游戏的口令，现在轮到他喊
        if t0 - .02 < t < t0 + 1.12: k_ = t - t0; han(R, ch, 0, 0, 8.2 * (1 + .2 * math.exp(-max(k_ - .12, 0) / .06) * (k_ > .12)), min((k_ + .02) / .16, 1), W_, warp=o1.twist(t, t0 + .62), wt=.135, wild=1.2, keep=True)
    a = -ph * 1.0; f = math.cos(a); P = stand((0, -1.75 + .25 * k), (.10 * math.sin(t * 9), 1), 1.0); P[:, 0] = P[:, 0] * (.45 + .55 * abs(f)); h = np.array([math.cos(a), math.sin(a) * .42]); P[HR] = P[CHEST] + h * 1.1; P[ER] = P[CHEST] + h * .55; P[HL] = P[CHEST] - h * .9; P[EL] = P[CHEST] - h * .45; cr = lambda: crayon(R, P[HR] + h * 1.5, math.atan2(-h[1], -h[0]), BLUE, .95, (0, 1.95)); cr() if h[1] > 0 else None; hero(R, P, 'grin' if k < .3 and t > 197.3 else 'scream', (f, .2), .75 + .25 * k if not (k < .3 and t > 197.3) else 0, 1.35, 1.0, sty=HB if t < 196.4 else HBL); smear(R, P, 1., 24); cr() if h[1] <= 0 else None; return cam, bg
bk2 = lambda t: math.floor(t * 24); HBL = ('#FFFFFF', BLUE, '#FFF6EE', BLUE, 0, BLUE)
SC6 = [(154.93, mountain2), (155.98, quiet), (177.2, rage1), (181.3, rage2), (185.0, rage3), (190.40, rage4), (193.36, storm)]
