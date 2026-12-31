# -*- coding: utf-8 -*-
"""一张嘴里吐出另一张嘴。每一张都单独画，占满一整屏，不盖章。
每个函数：f(R, op, e, t) → 嘴的轮廓。坐标就是一屏：x±8，y±4.5。op 嘴张多大（0–1.2），e 这张脸出来多久了"""
from giant import *
from kid import face, hair, headline, fingers
W, Y_, OG, RD_, PK5, GR, CY, BL, PU = '#FFFDF6', '#FFD400', '#FF7A00', '#E3122D', '#FF2F86', '#00A862', '#12BFD0', '#1B49FF', '#7A1FD1'
def dk(c, k=.72): a = np.array(rgb(c)) * k; return '#%02X%02X%02X' % tuple(int(np.clip(q, 0, 1) * 255) for q in a)
def lt(c, k=.35): a = np.array(rgb(c)); a = a + (1 - a) * k; return '#%02X%02X%02X' % tuple(int(np.clip(q, 0, 1) * 255) for q in a)
def rr(cx, cy, w, h, r=.6, n=7, sk=0.):
    """圆角方块。sk 上窄下宽"""
    P = []; r = min(r, w / 2, h / 2)
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): P += [(cx + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * k / n)), cy + sy * (h / 2 - r) + r * math.sin(math.radians(a0 + 90 * k / n))) for k in range(n + 1)]
    P = np.array(P); P = np.vstack([np.linspace(P[i], P[(i + 1) % len(P)], max(int(np.linalg.norm(P[(i + 1) % len(P)] - P[i]) / .5), 1), endpoint=False) for i in range(len(P))]); P[:, 0] = cx + (P[:, 0] - cx) * (1 - sk * (P[:, 1] - cy) / h); return P
def el(cx, cy, rx, ry, n=40, a=0.): t = np.linspace(0, 2 * np.pi, n + 1)[:-1]; x, y = np.cos(t) * rx, np.sin(t) * ry; c, s = math.cos(a), math.sin(a); return np.stack([cx + x * c - y * s, cy + x * s + y * c], 1)
def sq(cx, cy, rx, ry, k=.10, n=56): t = np.linspace(0, 2 * np.pi, n + 1)[:-1]; m = 1 - k * np.cos(4 * t); return np.stack([cx + np.cos(t) * rx * m, cy + np.sin(t) * ry * m], 1)
def cl(P, n=5): P = np.asarray(P, float); Q = smooth(np.vstack([P[-2:], P, P[:3]]), n); return Q[2 * n:2 * n + len(P) * n]                       # 封口的软曲线
def F(R, P, c, w=.36, an=.8, pr=1.3, two=True, seed=.3): R.fill(P, c, w=w, gap=.42, pr=pr, ov=0, ang=an, seed=seed); R.fill(P, c, w=w * .9, gap=.5, pr=pr * .9, ov=0, ang=an + 1.2, seed=seed + .2) if two else None
def O(R, P, w=.17, c=INK, k=2): ring(R, P, w, c, k, .012, pr=1.25)
def SH(R, P, c, L=(.7, -.7), dep=1.1, w=.24, an=.9, pr=1.05):
    """背光那一边用深一号的笔排一层线"""
    P = np.asarray(P, float); T = np.roll(P, -1, 0) - np.roll(P, 1, 0); N = np.stack([T[:, 1], -T[:, 0]], 1); N = N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9); c0 = P.mean(0); N *= np.sign(((P - c0) * N).sum(1).mean()); L = np.asarray(L, float) / np.linalg.norm(L); d = N @ L; k = np.where(d > .05)[0]
    if len(k) < 3: return
    g = np.where(np.diff(k) > 1)[0]; k = np.roll(k, -(g[0] + 1)) if len(g) else k; A = P[k]; B = A - L * (dep * np.clip(d[k], 0, 1) ** .7)[:, None]; R.fill(np.vstack([A, B[::-1]]), c, w=w, gap=.62, pr=pr, ov=0, ang=an, seed=.4)
def HI(R, a, b, w=.2, c='#FFFFFF', bend=.25): a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; n = np.array([-d[1], d[0]]); R.line(smooth([a, (a + b) / 2 + n * bend, b], 6), w, c, 1.2, taper=.3)
def eye(R, c, rx, ry, look=(0, 0), pu=.42, col=W, pc=INK, lid=0., lc=None, w=.15, lash=0, sg=1):
    c = np.asarray(c, float); E = el(*c, rx, ry, 30); F(R, E, col, w=.24); O(R, E, w); r = min(rx, ry) * pu; q = c + np.asarray(look, float) * [rx - r, ry - r] * .8; F(R, el(*q, r, r, 20), pc, w=.16); R.line([q + [-.32 * r, .36 * r], q + [-.28 * r, .40 * r]], .5 * r, W, 1.35)
    if lid > 0: L = np.array([c + [math.cos(a) * rx * 1.06, math.sin(a) * ry * 1.08] for a in np.linspace(0, np.pi, 14)]); L = np.vstack([L, c + [-rx * 1.02, ry * (1 - 1.5 * lid)], c + [rx * 1.02, ry * (1 - 1.5 * lid)]]); F(R, L, lc, w=.2); R.line(L[-2:], w, INK, 1.25)
    for k in range(lash): a = math.pi / 2 - sg * (.25 + .42 * k); d = P2(a); R.line([c + d * [rx, ry], c + d * [rx + .5, ry + .5]], w, INK, 1.25)
def brow(R, a, b, w=.34, up=.25, c=INK): a, b = np.asarray(a, float), np.asarray(b, float); R.line(smooth([a, (a + b) / 2 + [0, up], b], 6), w, c, 1.3)
def gob(R, M, c, e, t, lip=None, lw=.42, dark=.62, k=5):
    """嘴里头：声音一圈圈往外推，中间黑下去"""
    if lip: R.line(np.vstack([M, M[:2]]), lw * 1.5, INK, 1.25); R.line(np.vstack([M, M[:2]]), lw, lip, 1.3)
    F(R, M, c, w=.30, an=.5); m = M.mean(0); R.fill(m + (M - m) * .55, dk(c, dark), w=.26, gap=.42, pr=1.25, ov=0, ang=.6); ph = (e * 1.5 + 1 - math.exp(-e / .12)) % 1
    for j in range(k): x = (j + ph) / k; L = m + (M - m) * (.12 + .84 * x ** 1.2); R.line(np.vstack([L, L[:2]]), .07 + .15 * x, lt(c, .22) if j % 2 else dk(c, .8), 1.05, jit=.012)
    if not lip: O(R, M, .19)
def tongue(R, M, c='#FF6E8E', w=.5, h=.26, dx=0.):
    lo = M[:, 1].min(); m = M.mean(0); hh = np.ptp(M[:, 1]); ww = np.ptp(M[:, 0]); T_ = cl([(m[0] - ww * w * .5 + dx, lo + .12), (m[0] - ww * w * .34 + dx, lo + hh * h), (m[0] + dx, lo + hh * h * .86), (m[0] + ww * w * .34 + dx, lo + hh * h), (m[0] + ww * w * .5 + dx, lo + .12)], 5); F(R, T_, c, w=.22, an=.3); SH(R, T_, dk(c, .8), dep=.4, w=.16); R.line([(m[0] + dx, lo + hh * h * .8), (m[0] + dx * .6, lo + .25)], .09, dk(c, .7), 1.1)
TC_ = '#FFE3A8'                                                          # 牙比字黄一点，白的只留给字
def tooth(R, x, y, w, h, c=None):
    c = c or TC_; P = np.array([(x - w / 2, y), (x + w / 2, y), (x + w * .42, y + h), (x - w * .42, y + h)]); P = np.vstack([np.linspace(P[i], P[(i + 1) % 4], 4, endpoint=False) for i in range(4)]); F(R, P, c, w=.17); O(R, P, .11)
def jet(R, p, v, e, w=.5, g=9., T=1.1, c=(BL, '#4F8BFF'), t=0.):
    """一股眼泪：粗的一道，里头有亮的，外头溅几滴"""
    x = np.linspace(0, T * min(e / .22, 1), 26); P = np.asarray(p, float) + np.outer(x, v) + np.stack([0 * x, -g * x * x / 2 + .05 * np.sin(x * 22 - t * 30)], 1); W_ = w * (.55 + 1.0 * x / T); R.line(P, W_ + .16, dk(c[0], .62), 1.25); R.line(P, W_, c[0], 1.3); R.line(P + [0, w * .16], W_ * .42, c[1], 1.25)
    for o in range(3): f = (t * 2.4 + o / 3) % 1; i = int(f * 20); R.line(P[i:i + 5] + [.02, w * .22], .10, W, 1.2, taper=.3)
# ================= 他，还有圈里那些人 =================
def cup(R, p, g, s, sk, sh, ink):
    """拢在嘴边喊的手"""
    at = lambda x, y: np.asarray(p, float) + np.array([-g * x, y]) * s; A = np.array([at(-.55, -5.), at(-.45, -1.0), at(.75, -1.0), at(.9, -5.)]); F(R, A, sh, w=.3); O(R, A, .2, ink); Hd = cl([at(-.55, -.95), at(-.75, .4), at(-.45, 1.7), at(.15, 2.45), at(.75, 2.3), at(.95, 1.5), at(.85, .3), at(1.25, -.1), at(1.15, -.6), at(.65, -.95)], 6); F(R, Hd, sk, w=.28); O(R, Hd, .18, ink); [R.line(smooth([at(-.42 + .36 * k, .5 + .1 * k), at(-.30 + .38 * k, 1.3 + .1 * k), at(-.02 + .32 * k, 1.95 + .12 * k)], 4), .13, ink, 1.1) for k in range(3)]
MS = {0: lambda op: cl([(-1.25, .05), (0, .22 + .16 * op), (1.25, .05), (1.02, -.25 - .55 * op), (0, -.35 - .75 * op), (-1.02, -.25 - .55 * op)], 9),
      1: lambda op: sq(0, -.18 * op, .36 + .58 * op, .12 + .82 * op, .03, 56), 6: lambda op: rr(0, -.15 * op, 1.9, .25 + 1.35 * op, .18),
      4: lambda op: cl([(-.95, .1 + .22 * op), (0, .02 + .16 * op), (.95, .1 + .22 * op), (.55, -.3 - .5 * op), (0, -.4 - .85 * op), (-.55, -.3 - .5 * op)], 9),
      13: lambda op: cl([(-1.35, .30), (-.5, .12 + .1 * op), (.5, .12 + .1 * op), (1.35, .30), (.95, -.3 - .5 * op), (0, -.35 - .68 * op), (-.95, -.3 - .5 * op)], 8),
      12: lambda op: cl([(-1.0, .0), (-.5, .22 + .2 * op), (0, .0 + .05 * op), (.5, .22 + .2 * op), (1.0, .0), (.75, -.2 - .65 * op), (0, -.3 - .82 * op), (-.75, -.2 - .65 * op)], 7)}
def kidhead(R, op, e, t, i=-1, hands=0, mc=None, sty=None, tilt=0.):
    """大头：眉眼挤到上头，下半张脸全是嘴"""
    sty = (HSTY if i < 0 else STY[i]) if sty is None else sty; T_ = who_(sty, i); sh, tr, sk, hc, hk, ink = sty; r = 4.25; u = np.array([math.sin(tilt), math.cos(tilt)]); v = np.array([u[1], -u[0]]); c = np.array([0, -.35]); hd = T_['hd']; nod = .35 * math.exp(-e / .10) * math.cos(e * 32)
    b = np.array([(-6.5, -9), (-5.0, -5.2), (-1.6, -4.3), (1.6, -4.3), (5.0, -5.2), (6.5, -9)]); F(R, b, sh, w=.4); O(R, b, .2, ink)                   # 肩膀
    if hk == 1: hair(R, c, u, r, hk, hc, .20, np.array([.5 * math.sin(t * 13), .6 * op]), *hd[:2])
    if 'ears' in T_['x'] or i < 0:
        for g in (-1, 1): E = el(*(c + (v * g * 1.04 * hd[0] - u * .02) * r), .22 * r, .27 * r, 22); F(R, E, sk); O(R, E, .19, ink); R.line(smooth([c + (v * g * 1.10 * hd[0] + u * .08) * r, c + (v * g * 1.17 * hd[0] - u * .02) * r, c + (v * g * 1.08 * hd[0] - u * .12) * r], 4), .13, ink, 1.1)
    H = headline(c, r, u, hd, 60); y = (H - c) @ u / r; H = H - np.outer(np.clip(.15 - y, 0, 1) ** 1.2 * (.62 * op), u) * r * .5; H = H + np.outer(np.sign((H - c) @ v) * np.exp(-((y + .35) / .4) ** 2) * .10 * op * r, v); F(R, H, sk, w=.38); SH(R, H, '#FFB9A0' if i >= 0 else '#FFC4C4', dep=1.3, w=.26); O(R, H, .22, ink); hair(R, c, u, r, hk, hc, .20, np.array([.35 * math.sin(t * 13), .5 * op]), *hd[:2]) if hk != 1 else None
    q = c + u * r * ((.36 if i < 0 else .47) + .05 * op); face(R, q, u, r * .80, 'flat', (.15 * math.sin(t * 5), .1), 1.18 + .18 * op, 0, 0, ink, .20, T=T_, skin=sk, turn=0., blink=False); R.S.pop()
    M = c - u * r * ((.34 if i < 0 else .12) + .13 * op) + ((MS[i](op) * r * (.92 if i == 1 else .78) * [1 if i != 13 else .92, 1.18] if i in MS else sq(0, 0, r * (.50 + .16 * op), r * (.10 + .44 * op), .07)) @ np.array([v, u])); mc = mc or RD_; gob(R, M, mc, e, t, lip='#C80F26' if i < 0 else dk(RD_, .85), lw=.30); m = M.mean(0); tongue(R, M, dx=.12 * math.sin(t * 50))
    top = M[:, 1].max(); mt = T_['mouth']; X = {'gap': (-1.0, 1.05), 'buck': (-.45, .45), 'shark': (-1.7, -.85, 0, .85, 1.7), 'teeth': (-1.35, -.45, .45, 1.35), 'big': (-.9, 0, .9)}.get(mt, (-.8, .15))
    for x in X:
        if op < .3: break
        up = M[M[:, 1] > m[1]]; k_ = np.argsort(up[:, 0]); yy = float(np.interp(m[0] + x, up[k_, 0], up[k_, 1])); x = m[0] + x
        if mt == 'shark': Z = np.array([(x - .42, yy + .08), (x + .42, yy + .08), (x, yy - .95)]); F(R, Z, TC_, w=.15); O(R, np.vstack([np.linspace(Z[a], Z[(a + 1) % 3], 4, endpoint=False) for a in range(3)]), .11)
        else: tooth(R, x, yy + .1, .72 if mt != 'buck' else .86, -(.62 if mt != 'buck' else 1.0))
    if hands:                                                            # 两只手拢在嘴边喊
        w_ = np.ptp(M[:, 0]) / 2
        for g in (-1, 1): cup(R, m + np.array([g * (w_ + 1.0 + .15 * math.sin(t * 40)), -.6 + nod]), g, 1.05, sk, sh, ink)
    return M
def him(R, op, e, t):
    M = kidhead(R, op, e, t, -1, mc=BL); [jet(R, (s * 3.3, 1.9), (s * 5.5, 3.6), e, .34, 11., .9, t=t + s) for s in (-1, 1)]; return M
def baby(R, op, e, t):
    """叫妈妈的时候，他是这么大的"""
    sh = .12 * math.sin(t * 44); H = cl([(-4.9, .2), (-4.3, 2.6), (-2.2, 4.0), (0, 4.35), (2.2, 4.0), (4.3, 2.6), (4.9, .2), (5.3, -1.7), (4.0, -3.7 - .5 * op), (0, -4.5 - .7 * op), (-4.0, -3.7 - .5 * op), (-5.3, -1.7)], 6)
    for g in (-1, 1): p = np.array([g * 6.35, -2.6 + .9 * abs(math.sin(t * 19 + g))]); R.line([p + [g * 1.2, -4], p], 1.7, RED, 1.25); R.line([p + [g * 1.2, -4], p], 1.35, W, 1.3); K_ = el(*p, 1.05, .95, 26); F(R, K_, W); O(R, K_, .19, RED); [R.line(smooth([p + [x, .55], p + [x + .04, .1], p + [x - .06, -.25]], 4), .13, RED, 1.2) for x in (-.5, 0, .5)]       # 两只攥着的小拳头
    for g in (-1, 1): E = el(g * 5.0, .1, .75, 1.0, 22); F(R, E, W); O(R, E, .19, RED)
    F(R, H, W, w=.4); SH(R, H, '#FFC9C9', dep=1.5, w=.28); O(R, H, .22, RED); R.line(smooth([(0, 4.3), (.2, 5.1), (1.0, 5.2), (1.0, 4.5), (.45, 4.55), (.5, 5.6)], 6), .20, RED, 1.3)
    for g in (-1, 1): x = g * 2.1; R.line(smooth([(x + g * 1.05, 2.75 + sh), (x, 2.35), (x - g * .75, 2.0 + sh * .5)], 4), .30, RED, 1.35); R.line(smooth([(x + g * 1.05, 1.45 - sh), (x, 1.75), (x - g * .75, 2.0 + sh * .5)], 4), .30, RED, 1.35); R.line(smooth([(g * 3.9 + .3 * (z % 2), .5 - .16 * z) for z in range(6)], 3), .22, '#FF6F9C', 1.1); jet(R, (g * 3.2, 1.9), (g * 6.2, 4.6), e, .55, 12., .85, t=t + g)
    M = cl([(-2.9, -.2 + .55 * op), (0, .25 + .85 * op), (2.9, -.2 + .55 * op), (3.35, -1.6), (2.4, -2.1 - 1.55 * op), (0, -2.3 - 1.75 * op), (-2.4, -2.1 - 1.55 * op), (-3.35, -1.6)], 7); F(R, M, '#FFFFFF', w=.34); O(R, M, .34, RED, 3); m = M.mean(0); [R.line(np.vstack([m + (M - m) * k, m + (M[:2] - m) * k]), .07, '#FFB9B9', 1.) for k in (.9, .78)]; tooth(R, .7, M[:, 1].min() + .12, .95, .9); return M
def momp(R, op, e, t):
    """嘴的最里头是一张没涂颜色的纸，妈妈在那儿"""
    lib_mom(R, (-1.75, -1.85), .86, w=.24, jit=.02, b=min(.35 + e / .20, 1), lean=.02 * math.sin(t * 7)); return el(-1.75, -1.85, 1.2, 1.2)
from lib import mom as lib_mom
# ================= 玩具 =================
def robot(R, op, e, t):
    B = rr(0, .3, 11.4, 8.3, 1.0); jy = -1.35 * op
    for g in (-1, 1):
        s = [(g * (2.6 + .16 * (-1) ** k), 4.3 + .16 * k + .02 * k * math.sin(t * 30)) for k in range(6)]; R.line(smooth(s, 3), .14, INK, 1.2); q = np.array(s[-1]) + [.1 * math.sin(t * 30), .35]; on = int(t * 9 + g) % 2; F(R, el(*q, .42, .42, 18), (RD_, Y_)[on], w=.2); O(R, el(*q, .42, .42, 18), .13)
        E = rr(g * 6.35, .7, 1.4, 3.1, .3); F(R, E, OG); O(R, E); [R.line([(g * 6.35 - .5, y), (g * 6.35 + .5, y)], .11, INK, 1.2) for y in (-.1, .5, 1.1, 1.7)]
    F(R, B, CY, w=.40); SH(R, B, '#0A8D9E', dep=1.5); HI(R, (-5.0, 3.9), (-5.1, .6), .26, bend=.04); O(R, B, .22)
    [(F(R, el(x, y, .2, .2, 12), '#E9F6F6', w=.12, two=False), O(R, el(x, y, .2, .2, 12), .09, k=1)) for x in (-5.0, 5.0) for y in (3.8, -3.2)]
    E = el(-2.7, 2.35, 1.45, 1.4, 30); F(R, E, W); O(R, E, .19); [R.line([np.array([-2.7, 2.35]) + P2(a) * 1.02, np.array([-2.7, 2.35]) + P2(a) * 1.28], .10, INK, 1.2) for a in np.linspace(.3, np.pi - .3, 7)]; a = 2.6 - 2.1 * op + .12 * math.sin(t * 60); R.line([(-2.7, 2.35), np.array([-2.7, 2.35]) + P2(a) * 1.0], .19, RD_, 1.3); F(R, el(-2.7, 2.35, .24, .24, 12), INK, w=.13)       # 左眼是表
    E = rr(2.75, 2.35, 2.7, 2.5, .3); F(R, E, Y_ if op > .5 else '#FFB000'); O(R, E, .19); q = np.linspace(0, 13, 44); R.line(np.stack([2.75 + .075 * q * np.cos(q + t * 14), 2.35 + .075 * q * np.sin(q + t * 14)], 1), .13, INK, 1.2)                      # 右眼是个转的灯
    [(F(R, el(x, 4.0, .18, .18, 12), c, w=.12, two=False), O(R, el(x, 4.0, .18, .18, 12), .08, k=1)) for x, c in ((-.45, RD_), (.05, GR), (.55, Y_))]; brow(R, (-4.2, 4.15), (-1.3, 3.75 - .3 * op), .30, 0); brow(R, (4.2, 4.15), (1.4, 3.75 - .3 * op), .30, 0)
    M = rr(0, -1.05 + jy * .55, 8.4, .8 + 4.0 * op, .35); L = rr(0, -1.05 + jy * .55, 9.3, 1.7 + 4.0 * op, .5); F(R, L, '#C9D6DA'); O(R, L, .19); gob(R, M, '#FF4A00', e, t); lo, hi = M[:, 1].min(), M[:, 1].max()
    for k in range(7): x = -3.6 + 1.2 * k; tooth(R, x, hi - .02, .98, -.62, '#9CCBD3'); tooth(R, x, lo + .02, .98, .55, '#9CCBD3')
    return M
def car(R, op, e, t):
    jit = .06 * math.sin(t * 70)
    for g in (-1, 1): T_ = rr(g * 5.5, -4.2, 2.0, 3.6, .6); F(R, T_, '#2A2540'); O(R, T_); [R.line([(g * 5.5 - .8, y), (g * 5.5 + .8, y + .2)], .12, '#6A6488', 1.1) for y in np.arange(-4.9, -2.9, .5) + (t * 9 % .5)]; q = rr(g * 6.9, 1.9 + jit, 1.5, 1.0, .4); F(R, q, RD_); O(R, q)
    C = cl([(-3.9, 1.4), (-3.3, 4.2), (0, 4.8), (3.3, 4.2), (3.9, 1.4)], 6); F(R, C, BL, w=.4); O(R, C, .2); G = np.array([(-3.5, 1.5), (-2.9, 3.75), (0, 4.15), (2.9, 3.75), (3.5, 1.5)]); G = np.vstack([np.linspace(G[i], G[(i + 1) % 5], 6, endpoint=False) for i in range(5)]); F(R, G, W); O(R, G, .17); [(F(R, el(x + .5 * math.sin(t * 5), 2.5 + .2 * op, .62, .75, 22), INK, w=.2), R.line([(x - .15 + .5 * math.sin(t * 5), 2.85), (x - .12 + .5 * math.sin(t * 5), 2.88)], .28, W, 1.35)) for x in (-1.45, 1.45)]; R.line([(0, 4.15), (0, 1.5)], .13, INK, 1.2); a = .5 * math.sin(t * 22); [R.line([(x, 1.5), (x + 2.2 * math.sin(a), 1.5 + 2.2 * math.cos(a))], .13, INK, 1.2) for x in (-1.7, 1.7)]                                    # 挡风玻璃里是眼睛，雨刮在扫
    B = cl([(-6.7, .6), (-5.2, 1.7), (0, 2.0), (5.2, 1.7), (6.7, .6), (6.9, -2.2), (5.6, -3.9), (0, -4.3 - .5 * op), (-5.6, -3.9), (-6.9, -2.2)], 7); F(R, B, BL, w=.4); SH(R, B, '#0A2BC0', dep=1.3); [R.line([(x, 1.75), (x * 1.05, 1.0)], .42, W, 1.25) for x in (-.55, .55)]; O(R, B, .22)
    for g in (-1, 1): E = el(g * 5.35, -.2, 1.2, 1.2, 28); F(R, E, '#FFE66B' if int(t * 11) % 2 else W); O(R, E, .24, '#C9D6DA', 2); O(R, el(g * 5.35, -.2, 1.35, 1.35, 28), .13); [R.line([np.array([g * 5.35, -.2]) + P2(a) * [g, 1] * 1.7, np.array([g * 5.35, -.2]) + P2(a) * [g, 1] * (2.5 + .4 * op)], .17, Y_, 1.2) for a in (.75, .25, -.25)]
    M = sq(0, -1.35 - .35 * op, 3.7, .5 + 1.95 * op, .13); gob(R, M, PU, e, t, lip='#DDE6EA', lw=.46); hi, lo = M[:, 1].max(), M[:, 1].min(); [tooth(R, x, hi - .25 * (abs(x) / 3.4) ** 2, .55, -.75, '#9CCBD3') for x in np.arange(-2.8, 2.9, .8)]; P = rr(0, lo - .55, 2.6, .75, .15); F(R, P, W); O(R, P, .13); R.line([(-.9, lo - .55), (.9, lo - .5)], .20, BL, 1.2); return M
def till(R, op, e, t):
    """收银机：抽屉弹出来就是嘴"""
    a = t * 9; R.line([(6.0, 1.0), (7.0, 1.0), (7.0 + .9 * math.cos(a), 1.0 + 1.4 * math.sin(a))], .32, INK, 1.25); K_ = el(7.0 + .9 * math.cos(a), 1.0 + 1.4 * math.sin(a), .5, .5, 18); F(R, K_, RD_); O(R, K_, .14)
    D_ = rr(0, 3.35, 8.2, 2.1, .35); F(R, D_, '#23305E'); O(R, D_, .2)
    for g in (-1, 1):                                                    # 眼睛是两个 ￥
        c = np.array([g * 1.9, 3.5 + .15 * math.exp(-e / .1)]); [R.line(p, .24, '#FFE100', 1.4) for p in ([c + [-.65, .75], c + [0, .05]], [c + [.65, .75], c + [0, .05]], [c + [0, .05], c + [0, -.8]], [c + [-.5, -.08], c + [.5, -.08]], [c + [-.5, -.42], c + [.5, -.42]])]
    B = rr(0, -.3, 11.6, 5.4, .6, sk=.16); F(R, B, Y_, w=.4); SH(R, B, '#E09A00', dep=1.3); O(R, B, .22); cs = (RD_, W, '#12BFD0', W, GR, W, PK5, W)
    for j in range(2):
        for k in range(8): x = -4.0 + 1.14 * k; y = 1.72 - .92 * j; dn = .16 * (int(t * 14) % 16 == j * 8 + k); K_ = el(x, y - dn, .42, .36, 16); F(R, el(x, y - .16, .42, .36, 16), INK, w=.2, two=False); F(R, K_, cs[(k + j * 3) % 8], w=.2, two=False); O(R, K_, .11, k=1)
    o = .7 + 2.85 * op; M = rr(0, -.72 - o * .5, 9.0, o, .3); L = rr(0, -.72 - o * .5 - .2, 10.4, o + .8, .4); F(R, L, OG); O(R, L, .2); gob(R, M, '#00935A', e, t); [R.line([(x, M[:, 1].min() + .05), (x, M[:, 1].min() + .75)], .17, W, 1.2) for x in (-2.7, -.9, .9, 2.7)]; F(R, el(0, L[:, 1].min() + .25, .55, .22, 16), W, w=.16); O(R, el(0, L[:, 1].min() + .25, .55, .22, 16), .1)
    r_ = np.random.default_rng(3)
    for k in range(11):                                                  # 硬币蹦出来
        q = max(e - .03 * k, 0); v = np.array([r_.uniform(-8, 8), r_.uniform(5, 11)]); p = np.array([r_.uniform(-3, 3), -.6]) + v * q + [0, -13 * q * q]; s = r_.uniform(.5, .85); f = abs(math.cos(q * 13 + k))
        if q > 0 and p[1] > -6: E = el(*p, s * max(f, .18), s, 22); F(R, E, '#FFE66B' if k % 3 else '#DDE6EA', w=.2); O(R, E, .13); R.line([p + [-.18 * f, s * .45], p + [-.18 * f, -s * .45]], .12, '#E09A00', 1.2) if f > .4 else None
    return M
def bear(R, op, e, t):
    """玩：玩具熊，嘴是撕开的线缝，棉花往外冒"""
    for g in (-1, 1): E = el(g * 4.2, 3.3, 1.75, 1.7, 30); F(R, E, '#FF6FAE'); O(R, E, .2); E = el(g * 4.2, 3.25, .95, .9, 24); F(R, E, '#FFC2DC'); O(R, E, .12, dk('#FF6FAE', .7))
    H = cl([(-5.6, -.4), (-4.9, 2.4), (-2.6, 4.0), (0, 4.3), (2.6, 4.0), (4.9, 2.4), (5.6, -.4), (4.8, -3.2), (2.4, -4.5 - .5 * op), (0, -4.8 - .5 * op), (-2.4, -4.5 - .5 * op), (-4.8, -3.2)], 6); F(R, H, '#FF7EB6', w=.4); SH(R, H, '#D9468A', dep=1.4); O(R, H, .22)
    Pt = rr(3.6, 2.9, 2.0, 1.7, .2); F(R, Pt, '#12BFD0'); [R.line([(x, 3.95), (x + .05, 3.55)], .13, INK, 1.2) for x in (2.9, 3.4, 3.9, 4.4)]; [R.line([(2.45, y), (2.85, y + .03)], .13, INK, 1.2) for y in (2.4, 2.9, 3.4)]; O(R, Pt, .11)                                                              # 补丁
    E = el(-2.35, 1.95, 1.05, 1.05, 28); F(R, E, INK); O(R, el(-2.35, 1.95, .78, .78, 24), .08, '#6A6488'); [R.line([(-2.35 + a, 1.95 + b), (-2.35 - a, 1.95 - b)], .13, W, 1.25) for a, b in ((.28, .28), (.28, -.28))]     # 一只扣子眼
    a = -1.25 + .45 * math.sin(t * 17); q = np.array([2.1, 2.3]) + P2(a) * (1.6 + .7 * op); R.line(smooth([(2.1, 2.5), (2.1 + .3 * math.sin(t * 17), 1.6), q], 5), .13, INK, 1.2); [R.line([(2.1 + x, 2.5 + y), (2.1 - x, 2.5 - y)], .13, INK, 1.2) for x, y in ((.22, .22), (.22, -.22))]; E = el(*q, .85, .85, 24); F(R, E, INK); [R.line([q + [a_, b_], q - [a_, b_]], .11, W, 1.25) for a_, b_ in ((.22, .22), (.22, -.22))]                # 另一只掉下来，吊着线晃
    N = el(0, 1.25 + .15 * op, .8, .5, 22); F(R, N, INK); HI(R, (-.35, 1.45 + .15 * op), (.1, 1.5 + .15 * op), .12)
    n = 26; a = np.linspace(0, 2 * np.pi, n + 1)[:-1]; z = 1 + .065 * np.where(np.arange(n) % 2, 1, -1) * (1 + .3 * np.sin(np.arange(n) * 2.3)); M = np.stack([np.cos(a) * 3.6 * z, -1.9 - .25 * op + np.sin(a) * (.25 + 2.15 * op) * z], 1); gob(R, M, '#5A1FD1', e, t); r_ = np.random.default_rng(5)
    for k in range(12):                                                  # 棉花
        an = r_.uniform(0, 6.283); f = min(e / .3, 1); p = M.mean(0) + P2(an) * [3.7, 2.5 * op] * (1.0 + r_.uniform(.0, .55) * f + .5 * max(e - .1, 0) * r_.random()); s = r_.uniform(.45, .9) * min(e / .1, 1); [R.line([p + P2(b) * s * .42, p + P2(b) * s * .45], s * 1.05, INK, 1.2) for b in np.arange(0, 6.2, 1.57)] ; [R.line([p + P2(b) * s * .42, p + P2(b) * s * .45], s * .85, W, 1.35) for b in np.arange(0, 6.2, 1.57)]
    [R.line([(x, 1.0 + .9 * op - .9 + .1 * math.sin(x * 5)), (x + .1, 1.0 + .9 * op - .3)], .12, INK, 1.2) for x in (-3.4, 3.3)]; return M
def frog(R, op, e, t):
    """具：铁皮青蛙，后头插着发条"""
    a = t * 8; c = np.array([7.0, 1.3]); R.line([(4.8, .6), c], .6, INK, 1.25); R.line([(4.8, .6), c], .36, '#C9D6DA', 1.3)
    for g in (-1, 1): E = el(c[0] - g * .25, c[1] + g * .95 * math.cos(a), .75, max(.85 * abs(math.cos(a)), .24), 22); F(R, E, '#DDE6EA'); O(R, E, .17)
    H = cl([(-6.0, -.9), (-5.0, 1.6), (-2.4, 2.5), (0, 2.2), (2.4, 2.5), (5.0, 1.6), (6.0, -.9), (5.2, -3.4 - .5 * op), (0, -4.6 - .5 * op), (-5.2, -3.4 - .5 * op)], 7); F(R, H, '#3CC83A', w=.4); SH(R, H, '#168A2C', dep=1.4); B = cl([(-4.0, -3.2 - .5 * op), (0, -2.6), (4.0, -3.2 - .5 * op), (3.0, -4.3 - .5 * op), (0, -4.5 - .5 * op), (-3.0, -4.3 - .5 * op)], 5); F(R, B, '#FFE66B'); O(R, H, .22)
    for x, y, s in ((-4.2, .9, .45), (-3.3, 1.7, .3), (4.1, 1.1, .38), (3.2, 1.7, .5), (0, 1.75, .34)): F(R, el(x, y, s, s * .8, 16), '#0E7D3C', w=.2)
    R.line([(0, 2.2), (0, 1.0)], .09, '#0E7D3C', 1.1); [(F(R, el(x, y, .13, .13, 10), '#FFE66B', w=.1, two=False), O(R, el(x, y, .13, .13, 10), .07, k=1)) for x, y in ((-.4, 1.9), (.4, 1.9), (-5.2, -.6), (5.2, -.6), (-4.8, -2.4), (4.8, -2.4))]
    for g in (-1, 1): c = np.array([g * 2.75, 3.25 + .25 * math.exp(-e / .1) * math.cos(e * 30)]); E = el(*c, 1.65, 1.55, 32); F(R, E, '#3CC83A'); O(R, E, .2); eye(R, c, 1.15, 1.1, (.5 * math.sin(t * 9), .2), .5, '#FFE100')
    M = cl([(-4.5, -.55 + .25 * op), (-2.2, .0 + .75 * op), (0, .1 + .85 * op), (2.2, .0 + .75 * op), (4.5, -.55 + .25 * op), (3.6, -1.1 - 1.7 * op), (0, -1.2 - 2.5 * op), (-3.6, -1.1 - 1.7 * op)], 7); gob(R, M, PK5, e, t, lip=RD_, lw=.34); tongue(R, M, RD_, .34, .34, .3 * math.sin(t * 20)); return M
def tiger(R, op, e, t):
    """啊：老虎。吼完把嘴闭上，腮帮子鼓起来憋气"""
    pf = 1 - min(op / .35, 1); C = '#FFB000'
    for g in (-1, 1): E = el(g * 4.1, 3.6, 1.5, 1.45, 28); F(R, E, C); O(R, E, .2); F(R, el(g * 4.1, 3.55, .75, .7, 20), PK5)
    H = cl([(-5.7 - .7 * pf, -.6), (-5.1, 2.2), (-2.8, 3.9), (0, 4.2), (2.8, 3.9), (5.1, 2.2), (5.7 + .7 * pf, -.6), (5.0 + .8 * pf, -3.2), (2.6, -4.6 - .5 * op), (0, -4.8 - .5 * op), (-2.6, -4.6 - .5 * op), (-5.0 - .8 * pf, -3.2)], 6); F(R, H, C, w=.4); SH(R, H, '#E86A00', dep=1.4); O(R, H, .22)
    for g in (-1, 1):
        for y, l in ((1.7, 1.5), (.5, 1.9), (-.8, 1.6), (-2.1, 1.3)): x0 = np.interp(y, [-2.1, 1.7], [5.2, 5.0]) + .5 * pf; R.line(smooth([(g * x0, y), (g * (x0 - l * .5), y + .22), (g * (x0 - l), y - .05)], 5), [.55, .42, .10], INK, 1.3)
    [R.line(P, .32, INK, 1.3, jit=.02) for P in ([(-.95, 3.75), (.95, 3.8)], [(-.75, 3.05), (.75, 3.1)], [(-1.1, 2.3), (1.1, 2.35)], [(0, 3.8), (.02, 2.3)])]
    for g in (-1, 1): E = cl([(g * 1.0, 1.3), (g * 1.9, 2.55 - .4 * op), (g * 3.6, 2.6), (g * 3.3, 1.1)], 6); F(R, E, W); O(R, E, .18); q = np.array([g * 2.35, 1.75]); F(R, el(*q, .5, .55, 20), GR); F(R, el(*q, .2, .5, 16), INK, w=.14); brow(R, (g * .7, 2.0 - .3 * op), (g * 3.9, 3.15), .42, .1)
    for g in (-1, 1): Z = el(g * 1.9, -.35, 2.1 + .5 * pf, 1.15 + .3 * pf, 26); F(R, Z, W); O(R, Z, .13); [R.line([(g * 2.6, -.2 - .3 * k), (g * (6.9 + .3 * math.sin(t * 40 + k)), .3 - .75 * k)], .11, INK, 1.2) for k in range(3)]
    N = cl([(-.95, .95), (0, 1.1), (.95, .95), (.3, .2), (-.3, .2)], 5); F(R, N, PK5); O(R, N, .16)
    M = cl([(-3.0, -.85), (-1.5, -.35 + .1 * op), (0, -.75 + .3 * op), (1.5, -.35 + .1 * op), (3.0, -.85), (2.9, -1.2 - 2.1 * op), (0, -1.2 - 3.0 * op), (-2.9, -1.2 - 2.1 * op)], 7); gob(R, M, '#B0002C', e, t)
    if op > .3: tongue(R, M, dx=.15 * math.sin(t * 50)); hi, lo = -.45, M[:, 1].min(); [(F(R, Z, TC_, w=.16), O(R, np.vstack([np.linspace(Z[a], Z[(a + 1) % 3], 5, endpoint=False) for a in range(3)]), .13)) for x, y, h in ((-2.0, hi, -1.5), (2.0, hi, -1.5), (-1.75, lo + .75, 1.1), (1.75, lo + .75, 1.1)) for Z in [np.array([(x - .42, y), (x + .42, y), (x, y + h)])]]; [tooth(R, x, -.52, .5, -.42) for x in (-.9, -.3, .3, .9)]
    return M
# ================= 学校 =================
def clock(R, op, e, t):
    rg = .16 * math.sin(t * 90)
    for g in (-1, 1): R.line([(g * 3.2, -3.6), (g * 4.6, -5.4)], .6, INK, 1.25); B = np.array([(g * 3.4 + 1.75 * math.cos(a) * 1. + rg, 3.45 + 1.35 * math.sin(a) + .1 * g * rg) for a in np.linspace(-.35, np.pi + .35, 22)]) ; M_ = np.array([[math.cos(-g * .55), -math.sin(-g * .55)], [math.sin(-g * .55), math.cos(-g * .55)]]); c = B.mean(0); B = (B - c) @ M_.T + c; F(R, B, Y_); SH(R, B, '#E09A00', dep=.6); O(R, B, .19); [R.line([(g * (5.6 + .5 * k), 3.9 + .5 * k), (g * (6.0 + .5 * k), 4.7 + .1 * k)], .16, W, 1.2) for k in range(2)]
    R.line([(0, 3.4), (.45 * math.sin(t * 90), 4.35)], .22, INK, 1.25); F(R, el(.45 * math.sin(t * 90), 4.4, .4, .3, 16), RD_, w=.2)
    C = el(0, -.35, 5.7, 4.75, 52); F(R, C, CY, w=.4); SH(R, C, '#0A8D9E', dep=1.0); O(R, C, .22); Dl = el(0, -.35, 4.85, 3.95, 48); F(R, Dl, W); O(R, Dl, .17)
    [R.line([np.array([0, -.35]) + P2(a) * [4.6, 3.7], np.array([0, -.35]) + P2(a) * [4.6, 3.7] * (.86 if k % 3 == 0 else .93)], .20 if k % 3 == 0 else .12, INK, 1.25) for k, a in enumerate(np.linspace(0, 6.283, 13)[:-1])]
    eye(R, (-1.75, 1.45), .95, 1.0, (.3 * math.cos(t * 30), .3 * math.sin(t * 30)), .36); eye(R, (1.75, 1.45), .95, 1.0, (.3 * math.cos(t * 30), .3 * math.sin(t * 30)), .36)
    M = sq(0, -1.75 - .1 * op, 2.4 + .9 * op, .3 + 1.75 * op, .06); gob(R, M, BL, e, t, lip=RD_, lw=.3); tongue(R, M, dx=.2 * math.sin(t * 40))
    c = np.array([0, .55]); [(R.line([c, c + P2(a) * l], w + .1, INK, 1.25), R.line([c, c + P2(a) * l], w, k, 1.3)) for a, l, w, k in ((1.9 - t * 17, 2.7, .26, RD_), (1.2 - t * 2.6, 1.8, .34, OG))]; F(R, el(*c, .34, .34, 14), INK, w=.18); return M                                                   # 针转疯了
def bag(R, op, e, t):
    """拿去：书包。拉链就是牙"""
    for g in (-1, 1): R.line(smooth([(g * 4.6, 3.0), (g * 7.0, 1.6), (g * 6.9, -2.4), (g * 5.0, -4.6)], 7), 1.05, INK, 1.25); R.line(smooth([(g * 4.6, 3.0), (g * 7.0, 1.6), (g * 6.9, -2.4), (g * 5.0, -4.6)], 7), .75, PU, 1.3)
    j = .25 * math.exp(-e / .1) * math.cos(e * 34); Ru = np.array([(-3.4, 2.5), (-2.5, 2.4), (-2.3, 5.4 + j), (-3.2, 5.5 + j)]); F(R, Ru, '#FFE66B', w=.24); O(R, np.vstack([np.linspace(Ru[a], Ru[(a + 1) % 4], 4, endpoint=False) for a in range(4)]), .14); [R.line([(-2.34 + .0 * y, y + j), (-2.75, y + j)], .09, INK, 1.1) for y in np.arange(3.2, 5.3, .3)]
    for x, c in ((2.3, RD_), (3.1, GR)): R.line([(x, 2.6), (x + .35, 5.0 - j)], .62, INK, 1.25); R.line([(x, 2.6), (x + .35, 5.0 - j)], .42, c, 1.3); R.line([(x + .35, 5.0 - j), (x + .42, 5.4 - j)], [.42, .08], '#FFE3CF', 1.3)
    B = rr(0, -.7, 11.4, 8.4, 2.0); F(R, B, OG, w=.4); SH(R, B, '#D14600', dep=1.4); O(R, B, .22); R.line(smooth([(-1.5, 3.4), (-1.3, 4.5), (1.3, 4.5), (1.5, 3.4)], 7), .62, INK, 1.25); R.line(smooth([(-1.5, 3.4), (-1.3, 4.5), (1.3, 4.5), (1.5, 3.4)], 7), .36, PU, 1.3)
    for g in (-1, 1): S_ = rr(g * 2.7, 2.0, 2.4, 2.2, .3); F(R, S_, '#FFE66B'); O(R, S_, .17); eye(R, (g * 2.7, 2.0), .82, .82, (.2 * math.sin(t * 11), .4), .45); brow(R, (g * 1.3, 2.85 - .2 * op), (g * 4.1, 3.4), .3, .05)
    St = el(0, 1.75, .8, .8, 22); a = np.linspace(np.pi / 2, np.pi / 2 + 4 * np.pi, 6); R.line(np.stack([np.cos(a) * .75, 1.75 + np.sin(a) * .75], 1), .16, W, 1.3)
    M = sq(0, -1.75 - .25 * op, 4.3, .25 + 2.0 * op, .09, 72); gob(R, M, '#00935A', e, t); m = M.mean(0); n = len(M)
    for k in range(0, n, 3): p = M[k]; d = p - M[k - 1]; d = np.array([-d[1], d[0]]); d = d / (np.linalg.norm(d) + 1e-9); d *= np.sign((m - p) @ d); R.line([p - d * .16, p + d * .42], .34, INK, 1.25); R.line([p - d * .12, p + d * .36], .20, '#FFE100', 1.35)
    z = M[0] + [.35, 0]; Z = rr(z[0] + .3, z[1] - .2, .8, 1.1, .2); F(R, Z, '#DDE6EA', w=.2); O(R, Z, .13); R.line([z + [.35, -.6], z + [.5 + .15 * math.sin(t * 20), -1.5]], .26, RD_, 1.3)
    Pp = np.array([(-1.6, -.3), (.9, .1), (1.2, -1.5), (-1.3, -1.9)]) * .8 + M.mean(0) + [-1.9 - 2.2 * min(e, .5), 2.4 * op + 2.0 * min(e, .5)]
    return M
def school(R, op, e, t):
    """学：校门是嘴"""
    for g in (-1, 1): R.line([(g * 7.2, -5), (g * 7.1, -1.6)], .55, '#7A3B00' if False else INK, 1.25); T_ = cl([(g * 7.3 + x, .2 + y) for x, y in ((-1.4, -1.2), (-1.7, .3), (-.8, 1.6), (.5, 1.7), (1.5, .6), (1.3, -1.1))], 5); F(R, T_, '#19A84A'); SH(R, T_, '#0B6E33', dep=.8); O(R, T_, .17)
    B = rr(0, -1.6, 12.2, 7.4, .15); F(R, B, '#FFF1D0', w=.4); SH(R, B, '#FFC98A', L=(1, -.2), dep=1.5); O(R, B, .2); w = .3 * math.sin(t * 12)
    Rf = np.array([(-6.7, 1.9), (0, 4.5), (6.7, 1.9)]); Rf = np.vstack([np.linspace(Rf[i], Rf[(i + 1) % 3], 12, endpoint=False) for i in range(3)]); F(R, Rf, RD_, w=.36); SH(R, Rf, '#A80C22', L=(.3, -1), dep=.6); O(R, Rf, .2); [R.line(smooth([(x - .5, y), (x, y - .22), (x + .5, y)], 4), .10, '#A80C22', 1.1) for y, xs in ((2.4, (-4.4, -3.2, 3.2, 4.4)), (3.0, (-2.6, 2.6)), (3.55, (-1.4, 1.4))) for x in xs]
    R.line([(0, 4.4), (0, 6.1)], .16, INK, 1.25); Fl = np.array([(0, 6.0), (.9, 6.1 + w * .3), (2.0, 5.8 - w * .4), (2.0, 5.0 - w * .4), (.9, 5.3 + w * .3), (0, 5.2)]); F(R, Fl, Y_, w=.22); O(R, Fl, .12); Ck = el(0, 3.05, .72, .72, 22); F(R, Ck, W); O(R, Ck, .15); R.line([(0, 3.05), (.0, 3.55)], .12, INK, 1.2); R.line([(0, 3.05), (.36, 2.9)], .12, INK, 1.2)
    for g in (-1, 1):                                                    # 窗户是眼睛，里头扒着人
        E = rr(g * 3.5, .75 + .1 * op, 3.0, 2.1, .12); F(R, E, '#8FE3FF'); O(R, E, .2); q = np.array([g * 3.5 + .4 * math.sin(t * 7), .62]); F(R, el(*q, .62, .7, 20), INK, w=.2); R.line([q + [-.16, .24], q + [-.13, .27]], .26, W, 1.35); R.line([(g * 3.5, 1.8), (g * 3.5, -.25)], .10, INK, 1.1); R.line([(g * 3.5 - 1.5, .75), (g * 3.5 + 1.5, .75)], .10, INK, 1.1); R.line([(g * 3.5 - 1.8, 1.95 - .2 * op * (1)), (g * 3.5 + 1.8, 1.95 + .1)], .3, INK, 1.25)
        for y in (-2.2, -4.0): E = rr(g * 5.0, y, 1.3, 1.1, .1); F(R, E, '#8FE3FF', w=.24); O(R, E, .14); R.line([(g * 5.0, y + .5), (g * 5.0, y - .5)], .08, INK, 1.1)
    h = .9 + 4.0 * op; a = np.linspace(0, np.pi, 24); y0 = -5.2; top = min(y0 + 1.0 + h, .3); M = np.vstack([np.stack([np.cos(a) * 3.1, top - 1.6 + np.sin(a) * 1.6], 1), np.stack([np.full(8, -3.1), np.linspace(top - 1.8, y0 + .8, 8)], 1), np.stack([np.linspace(-3.1, 3.1, 14)[1:-1], np.full(12, y0 + .8)], 1), np.stack([np.full(8, 3.1), np.linspace(y0 + .8, top - 1.8, 8)], 1)]); gob(R, M, '#8E1BD8', e, t, lip=OG, lw=.5)
    for x in np.arange(-2.4, 2.5, .8): yy = top - 1.6 + 1.6 * math.sqrt(max(1 - (x / 3.1) ** 2, 0)); R.line([(x, yy - .1), (x, yy - 1.05)], .22, INK, 1.25); R.line([(x, yy - .85), (x, yy - 1.35)], [.34, .05], INK, 1.3)                  # 铁门的尖
    return M
def horn(R, op, e, t):
    """校：操场上的大喇叭"""
    R.line([(3.4, -2.0), (5.6, -9)], 1.0, INK, 1.25); R.line([(3.4, -2.0), (5.6, -9)], .72, '#C9D6DA', 1.3); Bk = rr(3.7, 2.7, 3.6, 2.6, .5); F(R, Bk, '#0A8D9E'); O(R, Bk, .2); R.line(smooth([(5.4, 2.6), (6.8, 1.4), (6.0, -1.0), (8.6, -2.2)], 7), .19, INK, 1.25)
    s = 1 + .05 * math.sin(t * 60) * op; c = np.array([-.4, -.35]); C1 = el(*c, 6.0 * s, 4.55 * s, 60); F(R, C1, CY, w=.4); SH(R, C1, '#0A8D9E', dep=1.2); O(R, C1, .22)
    for k in range(18): a = 6.283 * k / 18 + .1; R.line([c + P2(a) * [5.7 * s, 4.3 * s], c + P2(a) * [4.45 * s, 3.4 * s]], .11, '#0A6E7C', 1.1)
    for g in (-1, 1): eye(R, (c[0] + g * 1.75, 3.45 + .2 * math.exp(-e / .1) * math.cos(e * 30)), 1.05, 1.0, (.3 * g * math.sin(t * 13), -.3), .42); brow(R, (c[0] + g * .6, 4.35 - .2 * op), (c[0] + g * 3.0, 4.75), .3, .05)
    M = el(*(c + [0, -.75]), 3.2 + .75 * op, .9 + 2.35 * op, 60); gob(R, M, RD_, e, t, lip='#EAF6F8', lw=.55, k=7)
    for g in (-1, 1):                                                    # 电闪一样的声音
        for m in range(2): q = np.array([g * (6.3 + .9 * m), 1.4 - 3.0 * m]); z = np.array([(0, 1.0), (.55, .1), (.1, .15), (.7, -1.1)]) * [g, 1] * (1 + .2 * math.sin(t * 40 + m)); R.line(q + z, .42, INK, 1.25); R.line(q + z, .24, Y_, 1.35)
    for k in range(2): p = np.array([(-6.3 - 2.0 * e, 3.4 + 2.2 * e), (-5.2 - 2.6 * e, 4.0 + 1.6 * e)][k]); f = math.sin(t * 34 + k); R.line(smooth([p + [-.8, .5 * f], p, p + [.8, .5 * f]], 5), .2, INK, 1.25)             # 惊飞的鸟
    return M
FEA = [(RD_, Y_), (PU, OG), (OG, W), (GR, Y_), (PK5, CY), (Y_, RD_), (CY, W), (OG, PU), (GR, PK5), (PU, Y_), (RD_, CY)]
def peacock(R, op, e, t):
    """炫：开屏"""
    f = 1 - math.exp(-e / .10) * math.cos(e * 16); c = np.array([0, -2.2])
    for k in sorted(range(11), key=lambda k: -abs(k - 5)):
        a = math.pi / 2 + (k - 5) * .285 * f + .02 * math.sin(t * 24 + k); d = P2(a); n = np.array([-d[1], d[0]]); L = 7.0 + .5 * math.sin(k * 2.2); q = c + d * L; Bl = cl([c + d * 1.5, c + d * L * .6 + n * .95, q + n * 1.05, q + d * 1.0, q - n * 1.05, c + d * L * .6 - n * .95], 5); F(R, Bl, ('#19B55A', '#0FA39A')[k % 2], w=.3); [R.line([c + d * z + n * 0, c + d * (z + .55) + n * g * .72], .10, '#0B6E4A', 1.1) for z in np.arange(3.6, L - .3, .75) for g in (-1, 1)]; O(R, Bl, .14, k=1); a1, b1 = FEA[k]; E = el(*q, .82, .95, 22, a - math.pi / 2); F(R, E, a1, w=.22); O(R, E, .12, k=1); F(R, el(*(q - d * .1), .46, .5, 16), b1, w=.18); F(R, el(*(q - d * .15), .2, .22, 12), INK, w=.13, two=False)
    N = cl([(-3.6, -.9), (-3.1, 1.5), (-1.6, 2.7), (0, 3.0), (1.6, 2.7), (3.1, 1.5), (3.6, -.9), (3.4, -3.4), (4.6, -6), (-4.6, -6), (-3.4, -3.4)], 6); F(R, N, '#0A5BFF', w=.38); SH(R, N, '#0838B8', dep=1.2); O(R, N, .21)
    for x in (-.7, 0, .7): q = np.array([x * 1.5 + .12 * math.sin(t * 20 + x), 4.25 - abs(x) * .3]); R.line([(x * .6, 2.9), q], .15, INK, 1.2); F(R, el(*q, .3, .34, 14), Y_, w=.16); O(R, el(*q, .3, .34, 14), .1, k=1)
    for g in (-1, 1): eye(R, (g * 1.6, 1.45 + .15 * op), .85, .8, (.2 * math.sin(t * 9), .1), .45, lid=.35, lc='#12BFD0', lash=3, sg=-g)
    M = cl([(-2.9, -1.35), (-1.6, .05 + .25 * op), (0, .3 + .35 * op), (1.6, .05 + .25 * op), (2.9, -1.35), (1.7, -1.7 - 1.75 * op), (0, -1.8 - 2.35 * op), (-1.7, -1.7 - 1.75 * op)], 7); gob(R, M, PK5, e, t, lip=Y_, lw=.62); tongue(R, M, RD_, .3, .3, .1 * math.sin(t * 40)); R.line([(-.3, .85 + .3 * op), (-.25, .87 + .3 * op)], .14, INK, 1.2); R.line([(.3, .85 + .3 * op), (.33, .87 + .3 * op)], .14, INK, 1.2); return M
def sun(R, op, e, t):
    """耀：太阳戴墨镜，镶一颗金牙"""
    pf = 1 - min(op / .35, 1)
    for k in range(16): a = 6.283 * k / 16 + t * .9; d = P2(a); n = np.array([-d[1], d[0]]); L = (3.2 if k % 2 else 2.0) * (1 + .18 * math.sin(t * 22 + k * 2)) * min(e / .12, 1.) * (1 - .5 * pf); c = np.array([0, -.25]); p = c + d * [5.0, 4.5]; Z = np.array([p + n * .75, p + d * L + n * .2 * math.sin(t * 15 + k), p - n * .75]); Z = np.vstack([np.linspace(Z[i], Z[(i + 1) % 3], 5, endpoint=False) for i in range(3)]); F(R, Z, OG if k % 2 else Y_, w=.28); O(R, Z, .16, k=1)
    H = sq(0, -.25, 5.2 + .4 * pf, 4.7, .0); F(R, H, Y_, w=.4); SH(R, H, '#FF9A00', dep=1.4); O(R, H, .22)
    for g in (-1, 1): R.line(smooth([(g * 4.0 + .3 * (z % 2) - .1, -.2 - .2 * z) for z in range(6)], 3), .30, OG, 1.1); G = cl([(g * .35, 2.35), (g * 2.0, 2.65), (g * 4.0, 2.4), (g * 3.7, .9), (g * 2.0, .55), (g * .6, 1.1)], 6); F(R, G, INK, w=.28); O(R, G, .16); HI(R, (g * 2.0 - .8, 1.5), (g * 2.0 - .3, 2.2), .22, bend=0); HI(R, (g * 2.0 - .3, 1.35), (g * 2.0 + .15, 1.95), .13, bend=0); R.line([(g * 3.9, 2.1), (g * 5.1, 2.3)], .24, INK, 1.3)
    R.line([(-.45, 2.0), (.45, 2.0)], .26, INK, 1.3)
    M = cl([(-3.7, -.3), (-1.8, -.35 + .2 * op), (0, -.4 + .25 * op), (1.8, -.35 + .2 * op), (3.7, -.3), (3.1, -1.0 - 2.1 * op), (0, -1.1 - 3.2 * op), (-3.1, -1.0 - 2.1 * op)], 7); gob(R, M, '#C4002F', e, t, lip=RD_, lw=.32)
    if op > .3: tongue(R, M, dx=.15 * math.sin(t * 30)); [tooth(R, x, -.33 + .15 * op, .78, -.66, '#FF9500' if k == 2 else TC_) for k, x in enumerate((-2.0, -1.2, -.4, .4, 1.2, 2.0))]; p = np.array([-.4, -.5]); [R.line([p - P2(a) * .7 * abs(math.sin(t * 9)), p + P2(a) * .7 * abs(math.sin(t * 9))], .12, W, 1.35, taper=.4) for a in (0, 1.57)]
    return M
def K0(R, op, e, t): return kidhead(R, op, e, t, 0, 1, mc='#0A5BFF')
def K1(R, op, e, t): return kidhead(R, op, e, t, 1, 0, mc=GR, tilt=.10)
def K6(R, op, e, t):
    M = kidhead(R, op, e, t, 6, 0, mc=PK5); import end5; q = 1 - math.exp(-e / .05) * math.cos(e * 30); end5.pointer(R, (3.4 + 2.6 * (1 - q), 1.2 + 2.2 * (1 - q)), -.42 + .05 * math.sin(t * 40), 6, 1.35, 1); return M
def K4(R, op, e, t): return kidhead(R, op, e, t, 4, 0, mc=PU, tilt=-.12)
def K13(R, op, e, t): return kidhead(R, op, e, t, 13, 0, mc='#E85D00')
def K12(R, op, e, t): return kidhead(R, op, e, t, 12, 1, mc=BL)
ALL = [him, baby, momp, robot, car, till, bear, frog, tiger, clock, bag, school, horn, peacock, sun, K0, K1, K6, K4, K13, K12]
BGS = dict(him='#A8002A', baby=BL, momp=W, robot=W, car='#FF4A00', till=PU, bear='#00935A', frog='#5A1FD1', tiger=PK5, clock='#B0002C', bag=BL, school='#00935A', horn='#8E1BD8', peacock=RD_, sun=PK5, K0='#C4002F', K1='#0A5BFF', K6=GR, K4=PK5, K13=PU, K12='#E85D00')
def sheet(R, t):
    """看图用：t 的整数部分选第几张"""
    f = ALL[int(t)]; bg = BGS[f.__name__]; R.bg = bg; flood(R, bg, 1, .3, seed=4, pr=1.1); f(R, 1., .3, t); return (0, 0, 1, 0), bg
