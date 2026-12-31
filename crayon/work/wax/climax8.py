# -*- coding: utf-8 -*-
"""177.06–199.15 高潮，按音乐重排（d043）。
唱的十二小节：每小节 咚 咚 哒 咚，画面砸在第一下上，最后那声“咚”把线甩散，正好落在下一小节第一下。中间跟着“咚”“哒”左右甩头。
193.36 “吧”：钻进他嘴里，黑一瞬。193.70 吉他铺满：天炸开，一口一个字吼满屏。196.43 吉他抽空：拉到最远，飘着。198.47 滚鼓：红线一把收走。"""
import math, numpy as np
import knot7 as K7, g2, end5, open5
from knot7 import *; from scrawl import *
from song import kick, snare, ss
from kid import MED, strokes, flood
from roar6 import WD
BAR1, BAR, HALF = 177.34, 60 / 176 * 4, 60 / 176 * 2; BOOM, END = 193.70, 199.15; D2 = lambda q: 1 - (1 - np.clip(q, 0, 1)) ** 3
# 字对齐到鼓：对齐软件给的时刻普遍早 .08 秒，收到最近的十六分音符上
A8 = np.array([BOOM + round((a + .06 - BOOM) / (BAR / 8)) * BAR / 8 for _, a, _ in WD])
HB = [(BAR1 + n * BAR + o, s, k) for n in range(12) for o, s, k in ((0, 1., 1), (BAR / 4, .45, 0), (BAR / 2, .85, -1), (BAR * .75, .5, 0))]
HT8 = np.array([h[0] for h in HB])
def rise(e, d): return 0. if e < 0 else min(e / .025, 1) * math.exp(-e / d)
def pop(t, a, d=.13): return rise(t - a, d)
def punch(t, d=.14): return sum(s * rise(t - h, d) for h, s, k in HB if 0 <= t - h < 1.)
def lean(t):
    """甩头：第一下往左砸，军鼓往右甩，到位过一点再弹回来"""
    L = [(h, k) for h, s, k in HB if k and h <= t]
    if not L: return 0.
    h, k = L[-1]; e = t - h; p = -k if len(L) > 1 else 0; return k + (p - k) * math.exp(-e / .085) * math.cos(e * 15)
def bob(t): return -sum(s * math.exp(-(t - h) / .13) * math.sin((t - h) * 19) for h, s, k in HB if 0 <= t - h < .9)
# ---------- 每一段自己的动作 ----------
def s_face(t): return K7.face(t, .95 + .45 * punch(t, .2) + .40 * ss(177.4, 178.3, t) + .5 * pop(t, 178.50, .4), lean(t) * 1.2, .8 + .7 * ss(177.34, 178.3, t), (.35 * lean(t), .2))
def s_yell(t): return K7.yellp(t, .85 + .40 * punch(t, .2) + .25 * ss(178.7, 179.7, t) + .4 * pop(t, 179.72, .3))
def s_mum(t): return K7.mama(t, 1, .92 + .05 * punch(t) + .06 * ss(180.06, 181.4, t), (.7, -.1))
def s_pull(t): g = punch(t, .16); return K7.mama(t, -1, 1.02, (-.7 + .9 * ss(181.43, 182.6, t) + .5 * g, .55 + .25 * lean(t)), 1.1 + .7 * g)
_KH = [(h, s) for h, s, k in HB if 182.7 < h < 185.3]
def wind_(t): return sum(s * D2((t - h) / .16) for h, s in _KH if t > h)                       # 鼓敲一下，发条拧一把
def s_key(t): a = wind_(t) + 2.2 * ss(184.2, 185.0, t); return K7.key(t, a * math.pi * .55 + .3, a * 1.35)
def ph7(t): return 21 * (t - 185.0) + 22 * max(t - 185.86, 0)
def s_run(t): v = max(t - 186.50, 0); q = D2(v / .3) * (v > 0); y = 3.0 + .9 * punch(t, .1) + 1.0 * math.exp(-((t - 186.36) / .10) ** 2); return K7.run(t, ph7(t), (.9 - 1.0 * q, y * (1 - q) + .2 * q, 7.2 * q), 2.15 - .25 * q)
def s_cage(t): return K7.cage(t, 1.0 * D2((t - 187.55) / .10) * (t > 187.55) + .45 * punch(t, .1) * (t > 186.9), (1., 1.))
def eyeo(t): return max(.03, (.80 + .16 * punch(t, .16) + .16 * ss(188.3, 189.6, t)) * (1 - ss(190.19, 190.285, t)) + .06 * math.sin(t * 80) * ss(190.2, 190.3, t))
def s_gaze(t): return K7.gaze(t, eyeo(t), (1.15 * lean(t) * ss(188.5, 188.6, t) * (1 - ss(189.5, 189.6, t)), .25 * bob(t)), 0, t * 2.2)
KA = [q for q in ((190.60, 0.), (190.97, 2.)) ] + [q for i, (a, v) in enumerate(((191.32, 4.), (191.64, 6.), (192.0, 8.), (192.33, 10.), (192.68, 11.), (193.01, 14.))) for q in ((a - .02, (2., 4., 6., 8., 10., 11.)[i]), (a + .10, v))]
def armo(t): return np.array([3.1 + .75 * lean(t), -.2 + .35 * bob(t)])
def s_arms(t): return K7.arms(t, float(np.interp(t, [q[0] for q in KA], [q[1] for q in KA])), armo(t), ss(191., 193.2, t) + .3 * punch(t, .1), .6 + .5 * punch(t, .15))
def tint(D, k):
    """线都是大家的颜色"""
    P, W, C, B = D; C = C.copy(); red = np.where((C[:, 0] > .5) & (C[:, 1] < .1) & (C[:, 2] < .1))[0]; ps = [rgb(q) for q in (RED, BLU, PNK, INK, YEL, SKY, GRN, RED)]
    for n, i in enumerate(red):
        if n / max(len(red), 1) < k: C[i] = ps[(n * 5) % 8]
    return P, W, C, B
def s_last(t): q = ss(193.36, BOOM, t); return tint(K7.face(t, 1.5 + .7 * q, math.sin(t * 30), 1.2 + q, (0, .2), 9), .85)
# (落在哪一下, 画什么, 底色, 涂的方向, 提前多久甩散, 转多少)
P4 = BAR / 4
SN = [(177.34, s_face, YEL, .35, .30, 2.6), (178.70, s_yell, ORG, -.5, P4, -1.6), (180.06, s_mum, WHT, 1.2, P4, 1.8), (181.43, s_pull, SKY, .12, P4, -2.2), (182.79, s_key, PNK, .75, P4, 2.4), (185.52, s_run, GRN, -.10, P4, -2.0), (186.88, s_cage, WHT, 1.4, P4, 1.8), (188.25, s_gaze, VIO, -.75, P4, 2.2), (190.97, s_arms, ORG, .30, P4, -1.8), (193.36, s_last, BLU, .9, .17, 1.8)]
GX = [(184.15, YEL, -.9), (189.61, PNK, .5), (192.33, RED, -.6)]
GL = sorted([(a, c, g) for a, _, c, g, _, _ in SN] + GX)
# ---------- 镜头：每一段只干一件事，慢慢往里压 ----------
CK = [(177.0, 0, 0, 21, .0, 0, 0), (177.34, 0, -.1, 13.2, .10, 0, 0), (178.34, 0, -.7, 10.6, -.12, .05, 0), (178.52, 0, -1.8, 5.0, 0, 0, 0), (178.66, 0, -2.2, 3.4, 0, 0, -.10),
      (178.72, .1, 0, 14.0, .32, 0, 0), (179.80, 1.0, -.1, 11.0, -.18, 0, 0), (180.06, .2, .2, 13.8, .0, 0, 0), (181.30, .1, .2, 12.3, .12, 0, 0), (181.43, .2, .2, 13.2, -.34, 0, .08), (182.60, .9, .1, 11.6, .18, .04, -.04),
      (182.79, .4, .1, 13.6, .60, 0, 0), (184.10, .1, .1, 12.8, .06, .02, 0), (184.15, 0, .1, 12.8, .04, 0, 0), (185.10, -.1, .1, 11.8, -.34, -.04, 0), (185.52, .3, .2, 12.8, .26, 0, .06), (186.40, .1, .3, 11.6, .02, -.06, -.02), (186.70, 0, .4, 12.6, 0, -.1, 0),
      (186.88, 0, 0, 14.6, .46, .14, .06), (188.10, 0, 0, 10.9, -.18, -.04, 0), (188.25, 0, 0, 14.4, .0, 0, 0), (189.55, 0, 0, 11.6, .0, 0, 0), (190.18, 0, 0, 10.8, .0, 0, 0), (190.29, 0, 0, 14.6, 0, 0, 0), (190.60, 0, 0, 13.4, 0, 0, 0),
      (190.97, .1, 0, 13.4, .16, 0, 0), (192.33, .2, 0, 12.2, -.08, 0, 0), (193.20, 1.0, 0, 9.6, -.16, 0, .05), (193.36, 0, -.35, 13.4, 0, 0, 0), (193.46, 0, -.5, 12.4, 0, 0, 0), (193.685, 0, -2.2, 1.5, 0, 0, .25), (193.72, 0, -2.2, 1.3, 0, 0, .3)]
_ct = np.array([c[0] for c in CK]); _cv = np.array([c[1:] for c in CK], float)
def herm(ct, cv, t):
    i = int(np.clip(np.searchsorted(ct, t) - 1, 0, len(ct) - 2)); u = np.clip((t - ct[i]) / (ct[i + 1] - ct[i]), 0, 1); d = np.diff(cv, axis=0) / np.diff(ct)[:, None]
    def sl(j):
        if j in (0, len(ct) - 1): return np.zeros(cv.shape[1])
        a, b = d[j - 1], d[j]; return np.where(a * b > 0, 2 * a * b / (a + b + np.where(a + b == 0, 1, 0)), 0.)
    h = ct[i + 1] - ct[i]; u2, u3 = u * u, u * u * u; return (2 * u3 - 3 * u2 + 1) * cv[i] + (u3 - 2 * u2 + u) * h * sl(i) + (3 * u2 - 2 * u3) * cv[i + 1] + (u3 - u2) * h * sl(i + 1)
def cam8(t): x, y, d, yw, pt, ro = herm(_ct, _cv, t); g = 1 - ss(193.4, 193.5, t); return Eye(x, y, d * (1 - .085 * punch(t) * g), yw + .03 * lean(t) * g, pt, ro + .060 * lean(t) * g, 12., (0, .20 * bob(t) * g))
# ---------- 字：也是这团线里的几笔，从该出来的地方甩出来，用完再甩走 ----------
_W = {}
def wd(ch, seed):
    if (ch, seed) not in _W:
        s = Sk(900 + seed); S = strokes(MED[ch], ch, 30 + seed, 1.15); w = .104 if len(S) < 8 else .086 if len(S) < 9 else .072 if len(S) < 12 else .064
        for m in S: q = smooth(np.asarray(m, float) * 1.06, 3); s.l(q, w, WHT, 1, 0, False); s.l(q, w * .62, WHT, 2, .022, False)
        _W[ch, seed] = s.out()
    return _W[ch, seed]
WP = {0: (0, -1.35, 4.2, WHT, .05, None, None), 1: (0, -1.7, 5.6, WHT, -.06, None, 178.62), 2: (3.4, -.2, 6.0, INK, -.05, (-2.4, -1), None), 3: (3.6, -.3, 7.0, INK, .08, (-2.4, -1.4), None),
      4: (-5.9, 2.6, 3.3, RED, -.08, (2, 2), 180.61), 5: (-2.4, 2.8, 3.3, RED, .06, (2, 2), 180.61), 6: (-6.0, 2.6, 3.5, RED, -.05, (2, 2), 181.31), 7: (-2.3, 2.8, 3.7, RED, .07, (2, 2), 181.31), 8: (2.0, 2.8, 3.5, WHT, .05, (-3, 2), 182.33), 9: (5.7, 2.1, 3.3, WHT, -.06, (-3, 2), 182.33), 10: (.6, -2.7, 3.6, WHT, .08, (-3, 0), 182.33),
      11: (-5.4, .1, 4.8, WHT, -.08, (3, 0), None), 12: (-5.4, .2, 4.8, WHT, .06, (3, 0), None), 13: (-5.4, .1, 4.8, WHT, -.05, (3, 0), None), 14: (-5.4, .0, 5.0, RED, .10, (3, 0), 184.80), 15: (-4.9, .8, 5.0, WHT, -.10, (2, 0), 186.06), 16: (5.7, -.9, 4.5, WHT, .06, (0, 0), 186.06), 17: (-4.9, .3, 5.4, WHT, .06, (1, 3), None), 18: (0, 0, 6.0, WHT, -.06, None, 186.78),
      19: (-5.0, .1, 4.3, INK, -.03, (-9, 4), 188.12), 20: (5.0, .0, 4.3, INK, .04, (9, -4), 188.12), 21: (-5.4, .1, 3.6, INK, -.05, (0, 0), 190.17), 22: (5.3, .1, 3.7, INK, .05, (0, 0), 190.17), 23: (0, 0, 5.2, WHT, 0, None, 190.17),
      24: (-4.2, 0, 5.4, WHT, -.06, (3, 0), None), 25: (-4.2, 0, 5.4, WHT, .07, (3, 0), None), 26: (-4.2, 0, 5.4, WHT, -.07, (3, 0), None), 27: (-4.2, 0, 5.4, WHT, .05, (3, 0), None), 28: (-5.2, 1.0, 4.3, WHT, -.05, (3, 0), 193.30), 29: (-2.0, -1.1, 4.6, WHT, .06, (3, 0), 193.30), 30: (0, -1.4, 5.6, WHT, -.04, None, 193.9)}
def words(R, t, tick, cam):
    for j, (ch, _, ln) in enumerate(WD):
        a = A8[j]; x, y, S, c, ro, src, end = WP[j]; end = end or (A8[j + 1] - .14 if j + 1 < len(WD) else BOOM)
        if not a - .12 < t < end + .15: continue
        P, W, C, B = wd(ch, j); k = t - a; S = S * (1 + .20 * math.exp(-max(k, 0) / .06) * math.cos(max(k, 0) * 26) * (k > 0) + .07 * punch(t, .1) * (k > .1)); ro = ro + .05 * lean(t) * (k > .05)
        if j == 30: q = ss(193.47, 193.66, t); S *= (1 - q) ** 1.5 + .001; y = y * (1 - q) - .2 * q
        cc, n = math.cos(ro) * S, math.sin(ro) * S; Q = np.stack([x + P[..., 0] * cc - P[..., 1] * n, y + P[..., 0] * n + P[..., 1] * cc, np.zeros(P.shape[:2])], -1); D = (Q, W * S, np.tile(rgb(c), (len(P), 1)), np.full(len(P), .8)); o = np.array([x, y, 0]); s0 = np.array([*(src or (x, y)), 0.])
        if k < 0: A = ((Q - o) * .10 + s0, D[1] * .3, D[2], D[3]); D = swirl8(A, D, (k + .12) / .12, 5 + j, .9, .3, .5, (x, y))
        elif t > end: u = (t - end) / .15; Z = (Q - o) * 3.2 + o + np.array([9 if x >= 0 else -9, 3., 0]) * (abs(x) > 1); D = swirl8(D, (Z, D[1] * .3, D[2], D[3]), u * .8, 5 + j, 1.6, 1.2, .6, (x, y))
        draw(R, D, Eye(sh=cam.sh * .8), tick * 1 + j, .012, 1.25, 1.1)
# ---------- 底色 ----------
def grounds(R, t, L):
    k = max([i for i, q in enumerate(L) if t >= q[0] - .10] or [0]); p = (t - L[k][0] + .10) / .13
    if p < 1 and k > 0: ground(R, L[k - 1][1], 1, L[k - 1][2], 20 + k - 1)
    R.bg = L[k][1]
    if L[k][1] == WHT: ground(R, WHT, min(p, 1), L[k][2], 20 + k, .7, .7)
    else: ground(R, L[k][1], min(p, 1), L[k][2], 20 + k, .60, .98)
def bake(R, n0, cam):
    """把前一段画好的东西按它自己的镜头搬到屏幕坐标里"""
    x, y, z, r = cam; A = np.concatenate(R.S[n0:]).astype(np.float64); del R.S[n0:]; c, n = math.cos(r) * z, math.sin(r) * z
    for q in (0, 2): X, Y = A[:, q] - x, A[:, q + 1] - y; A[:, q], A[:, q + 1] = X * c - Y * n, X * n + Y * c
    A[:, 4:8] *= z; m = np.abs(A[:, :4]).max(1) < 60; R.S.append(A[m].astype(np.float32))
def wind0(t):
    """一开始：满纸的风"""
    s = Sk(5)
    for i in range(130): s.n_(); r = s.r.uniform(4.5, 13); a = s.r.uniform(0, 6.283) + t * 4.5 * 6 / r; u = np.linspace(0, s.r.uniform(.5, 1.3), 14); f = r * (1 - .18 * u); s.put(np.stack([np.cos(a + u) * f * 1.25, np.sin(a + u) * f, np.full(14, s.r.uniform(-2, 3))], 1), s.r.uniform(.12, .5), LINE[i % 9])
    return s.out()
def tangle(R, t):
    k = max([i for i, q in enumerate(SN) if t >= q[0] - q[4]] or [0]); a, fn, bg, g, T, sp = SN[k]; u = (t - a + T) / T; tick = int(t * 12 + 1e-6)
    if k == 0 and t < 177.36:
        n0 = len(R.S); cam, b = g2.reveal(R, min(t, 177.235)); bake(R, n0, cam) if len(R.S) > n0 else None; p = (t - 177.20) / .14
        if p > 0: ground(R, YEL, min(p, 1), .35, 20, .8, .7)
        R.bg = YEL
    else: grounds(R, t, GL)
    if t > 193.55: ground(R, INK, ss(193.57, 193.66, t), .3, 5, 1.2, .5, 1.2)
    cam = cam8(t); D = fn(t); c0 = cam.e[:2]
    if u < 1: A = SN[k - 1][1](t) if k else wind0(t); D = swirl8(A, D, u, 60 + k, sp, .55, .40, (c0[0], c0[1]))
    elif t - a < .5: e = t - a; z = 1 + .11 * math.exp(-e / .075) * math.cos(e * 24); P = D[0].copy(); P[..., :2] = c0 + (P[..., :2] - c0) * z; D = (P, D[1] * z, D[2], D[3])
    draw(R, D, cam, tick, .030); words(R, t, tick, cam); return (0, 0, 1, 0), R.bg
# ================= 193.70–199.15 天：一镜到底，四小节 =================
# 她的手在原点（跟第一张画同一个位置），三个字往右上排开。镜头从“大”走到“吹”，拉到最远，再一把收回原点
CX8 = [np.array([13., 8.2]), np.array([23., 8.6]), np.array([33., 8.2])]; SZ = 8.2; CHT = [194.38, 195.06, 195.75]; FAR, ROLL = 196.43, 198.47
HS = [(193.70, 1.5), (194.04, .4), (194.38, 1.1), (194.72, .4), (195.06, 1.15), (195.40, .4), (195.75, 1.1), (196.09, .4), (196.43, .7), (197.11, .45), (197.44, .25), (197.79, .55), (197.95, .25), (198.32, .3), (198.47, .5), (198.63, .3), (198.71, .3), (198.81, .3), (198.89, .3), (198.97, .35), (199.05, .4)]
def pu8(t, d=.14): return sum(s * rise(t - h, d) for h, s in HS if 0 <= t - h < 1.)
def wall(t): return (1 - ss(196.36, 196.80, t)) * min((t - BOOM) / .02 + .5, 1)                  # 吉他铺满的时候是 1
SK = [(193.70, 13, 7.7, 6.0, 0), (193.80, 13, 7.6, 13.6, .05), (194.20, 13, 7.7, 15.6, .02), (194.38, 15.2, 7.6, 14.6, -.05), (194.84, 15.4, 7.5, 15.8, -.02), (195.06, 25.2, 7.9, 14.6, .05), (195.53, 25.4, 7.8, 15.8, .02), (195.75, 35.2, 7.6, 14.6, -.05), (196.20, 35.0, 7.6, 16.0, -.02), (196.90, 24.5, 6.8, 29.5, .015), (197.79, 23.2, 6.4, 33.5, -.02), (198.44, 22.4, 6.2, 34.5, .0), (198.72, 17.5, 5.0, 29.0, .02), (198.95, 6.0, 1.6, 18.0, .03), (199.12, .15, .05, 12.2, .0), (199.16, 0, 0, 12., 0)]
_st = np.array([c[0] for c in SK]); _sv = np.array([c[1:] for c in SK], float)
def camS(t):
    x, y, d, r = herm(_st, _sv, t); p = pu8(t); w = wall(t); j = int(np.searchsorted([193.7, 194.38, 195.06, 195.75, 196.43], t, 'right')); sg = 1 if j % 2 else -1; e = t - [193.7, 193.7, 194.38, 195.06, 195.75, 196.43][j]; b = -sum(s * math.exp(-(t - h) / .13) * math.sin((t - h) * 19) for h, s in HS if 0 <= t - h < .9)
    return Eye(x, y, d * (1 - .07 * p * (.35 + .65 * w)), .10 * math.sin((t - 193.7) * 1.1), 0, r + sg * .04 * w * (1 - 2 * math.exp(-e / .085) * math.cos(e * 15)), 12., (0, .22 * b * (.4 + .6 * w)))
_rc = np.random.default_rng(12); CL8 = [(x + _rc.uniform(-2, 2), y + _rc.uniform(-1.6, 1.6), z, k * _rc.uniform(.8, 1.25), i) for i, (x, y, z, k) in enumerate([(-6, 4, -4, 1.8), (4, 11, -9, 2.6), (6, 3, -3, 1.6), (13, 15, -8, 2.6), (12, 1.5, -2, 1.7), (18.5, 5, -6, 2.), (19, 13.5, -4, 2.), (25, 1, -3, 2.1), (28, 15.5, -9, 3.), (28.5, 5., -7, 2.), (36, 2, -2, 1.9), (39, 12.5, -5, 2.4), (44, 6, -7, 2.8), (33, 18, -11, 3.4), (48, 14, -10, 3.4), (20, -5, -5, 2.6), (34, -5.5, -7, 3.), (8, -6, -6, 2.4), (-4, 14, -10, 3.2), (46, -4, -9, 3.4), (22, 20, -13, 4), (6, 20, -13, 3.8), (-7, -4.6, -2, 1.5), (7.5, -3.2, -1, 1.2), (-9, 1.5, -6, 2.)])]
_PF = {}
def puff(i):
    if i not in _PF:
        s = Sk(660 + i); s.ell((0, .1), 1.25, .55, WHT, .34, .7, .2, .1)
        for dx, dy, r in ((-.95, .05, .48), (-.30, .45, .62), (.50, .38, .55), (1.05, .0, .42)): s.spir((dx, dy), r, .20, WHT, 3.2, .85, .06, 0, a0=i + dx); s.loop((dx, dy), r, r * .85, .07, '#8FD4FF', 1.4, .08)
        _PF[i] = s.out()
    return _PF[i]
def cat8(L): return tuple(np.concatenate([q[k] for q in L]) for k in range(4))
def clouds8(t, m):
    """云。他吼一口，近的往外闪，再飘回来"""
    L = []
    for x, y, z, k, i in CL8:
        P, W, C, B = puff(i); c = np.array([x - (t - 196) * (.5 + .1 * (i % 3)), y + .10 * math.sin(t * 2 + i)]); v = c - m; r = np.linalg.norm(v) + 1e-6; im = sum(s * (1 - math.exp(-(t - h) / .06)) * math.exp(-(t - h) / .45) for h, s in HS if 0 <= t - h < 2) * wall(t); op = 1 - math.exp(-(t - BOOM) / .10); c = c + v / r * (im * 5.5 / (1 + r * .16)) + v / r * 14 * (1 - op) * 0; k = k * (.35 + .65 * op) * (1 + .10 * im); L.append((np.stack([c[0] + P[..., 0] * k, c[1] + P[..., 1] * k, P[..., 2] + z], -1), W * k, C, B))
    return cat8(L)
def glyph(j, t):
    """一个字，八米高，三遍粗线。吼出来以后像旗一样被风扯着"""
    ch = '大风吹'[j]; P, W, C, B = wd(ch, 70 + j); S = SZ; Q = np.stack([CX8[j][0] + P[..., 0] * S, CX8[j][1] + P[..., 1] * S, np.zeros(P.shape[:2])], -1); w = wall(t); a = .10 + .22 * w; X, Y = Q[..., 0], Q[..., 1]; Q[..., 1] += a * np.sin(X * .55 - t * (4 + 6 * w)) ; Q[..., 0] += a * .6 * np.sin(Y * .7 + t * (3 + 5 * w)); Q[..., 2] = 1.2 * a * np.sin(X * .45 - t * 4 + Y * .2); return Q, W * S * 1.12, np.tile(rgb(RED), (len(P), 1)), B * 1.4
def path8(j): return smooth([CX8[j], CX8[j] * [.75, .42], (8.5, .2), (3.2, -.35), HAND], 12)
HAND = np.array([.55, -.35])
def glyphs(R, t, m, cam, tick):
    for j in range(3):
        a = CHT[j]
        if t < a - .15: continue
        D = glyph(j, t); c3 = np.array([*CX8[j], 0.]); r0 = (198.80, 198.62, 198.45)[j]
        if t < a: A = ((D[0] - c3) * .06 + [m[0], m[1], .5], D[1] * .25, D[2], D[3]); D = swirl8(A, D, (t - a + .15) / .15, 30 + j, .8, .25, .5, tuple(CX8[j]))
        else: e = t - a; z = 1 + .24 * math.exp(-e / .09) * math.cos(e * 22) + .05 * pu8(t, .1); D = ((D[0] - c3) * z + c3, D[1] * z, D[2], D[3])
        if t > r0:                                                        # 滚鼓：拆成一根线，抽走
            u = np.clip((t - r0) / .32, 0, 1); q = path8(j); L = np.linspace(0, 1, len(q)); n = len(D[0]); r = np.random.default_rng(j); h = np.clip(u ** 1.6 * 1.25 - r.uniform(0, .18, n), 0, 1)[:, None]; s = np.clip(h + np.linspace(0, .20, M)[None], 0, 1); Z = np.stack([np.interp(s, L, q[:, 0]), np.interp(s, L, q[:, 1]) + .12 * np.sin(s * 40 - t * 50), np.zeros_like(s)], -1); e = np.clip(u * 2.2 - r.uniform(0, .5, n), 0, 1)[:, None] ** 1.5; D = (D[0] * (1 - e)[..., None] + Z * e[..., None], D[1] * (1 - e) + .14 * e, D[2], D[3])
            if u >= 1: continue
        draw(R, D, cam, tick + j, .03, 1.2, 1.2)
def stream(t, m):
    """吉他铺满：声音从他嘴里往四面八方一直喷，又粗又直，喷满整张天"""
    w = wall(t)
    if w <= .02: return None
    s = Sk(301); N = 190; hit = .70 + .85 * pu8(t, .20)
    for i in range(N):
        s.n_(); q = 6.283 * (i + s.r.uniform(-.6, .6)) / N; ph = ((t - BOOM) * s.r.uniform(1.5, 2.5) + s.r.random()) % 1; op = min((t - BOOM + .02) / .12, 1); r0 = (2.4 + 24 * ph ** 1.15) * op; l = s.r.uniform(5, 13) * (.35 + .8 * ph) * op; x = np.linspace(0, 1, 9); a = q + .022 * np.sin(x * 6 + i - t * 16); z = s.r.uniform(-4., 1.5); s.put(np.column_stack([m[0] + np.cos(a) * (r0 + l * x), m[1] + np.sin(a) * (r0 + l * x), z * ph + 0 * x - .3]), s.r.uniform(.2, 1.35) * w * hit * (.12 + x ** .8) * min(ph * 5, 1) * min((1 - ph) * 4, 1), (WHT, WHT, YEL, WHT, PNK, WHT, '#5FD0FF', WHT, YEL, WHT, '#5FD0FF', ORG)[i % 12])
    return s.out()
def breeze(t, cam):
    """吉他抽空：只剩几道慢慢走的风"""
    s = Sk(302); w = (1 - wall(t)) * (1 - ss(198.5, 198.7, t)) + 2.2 * ss(198.5, 198.8, t)
    for i in range(26): s.n_(); y = s.r.uniform(-9, 23); v = s.r.uniform(5, 10) if t < ROLL else 0; x = 48 - ((t - 196) * s.r.uniform(5, 9) + 40 * max(t - ROLL, 0) + s.r.random() * 56) % 60; L = s.r.uniform(3, 8); u = np.linspace(0, 1, 14); s.put(np.column_stack([x + L * u, y + .35 * np.sin(u * 7 + i), np.full(14, -1.)]), .12 * w * np.sin(np.pi * u) + .01, WHT)
    return s.out()
A_ = np.array([(0, 1.20), (0, .50), (0, -.35), (-1.12, .24), (-.86, -.52), (1.12, .24), (.86, -.52), (-.58, -.60), (-.32, -1.15), (.58, -.60), (.32, -1.15)])
B_ = np.array([(0, 1.98), (0, .98), (0, -.10), (-1.0, 1.25), (-1.65, 2.05), (1.0, 1.25), (1.65, 2.05), (-.60, -.72), (-1.15, -1.40), (.60, -.72), (1.15, -1.40)])
F_ = np.array([(.10, 1.75), (0, .82), (.10, -.22), (-.85, 1.15), (-1.55, 1.25), (.80, 1.25), (1.35, 1.75), (-.30, -.90), (-.75, -1.45), (.50, -.80), (.65, -1.55)])
FLOAT = np.array([25.2, .6])
HP = [(193.70, 13, 6.9, .7), (193.76, 13, 5.7, 2.75), (194.08, 13, 5.6, 2.35), (194.20, 13.4, 5.6, 2.2), (194.38, 20.0, 5.0, 1.5), (194.86, 20.4, 5.0, 1.5), (195.06, 30.0, 5.2, 1.5), (195.55, 30.4, 5.2, 1.5), (195.75, 40.0, 5.0, 1.5), (196.20, 40.0, 5.0, 1.5), (196.40, 40.2, 3.6, 1.5), (196.75, 37.5, .6, 1.6), (197.20, 30.5, -.1, 1.6), (197.79, FLOAT[0], FLOAT[1], 1.6), (198.40, FLOAT[0] - .9, .6, 1.6)]
_ht = np.array([c[0] for c in HP]); _hv = np.array([c[1:] for c in HP], float)
def him8(t):
    """→ 画、手腕在哪、嘴在哪"""
    x, y, s = herm(_ht, _hv, min(t, 198.40)); w = wall(t); H_ = [193.70, 194.38, 195.06, 195.75]; j = max([i for i, h in enumerate(H_) if t >= h - .02] or [0]); e = t - H_[j]; nx = H_[j + 1] if j < 3 else 196.6; b = min(max(e + .02, 0) / .04, 1) * (1 - .92 * ss(.26, .58, e) * (j < 3)) if t < 196.0 else 1.; b += .10 * math.sin(t * 38) * w * b; f = ss(196.30, 196.85, t); J = A_ * (1 - b) + B_ * b; J = J * (1 - f) + (F_ + .10 * np.sin(np.arange(22).reshape(11, 2) * 1.7 + t * 2.6)) * f
    sp = (.20 * (1 if j % 2 else -1) * b * (j > 0) + (.9 * math.exp(-((t - nx + .10) / .07) ** 2) if j < 3 and j >= 0 and t > 194.2 else 0) * -1) * (1 - f) + f * (.95 + .28 * math.sin((t - 196.4) * 1.5)); op = (.25 + 1.15 * b + .08 * math.sin(t * 60) * w) * (1 - f) + f * (.22 + .10 * math.sin(t * 4.4)); look = (-.35 * (j > 0), .45) if f < .5 else (.1, .5)
    if t > 197.79: k = t - 197.79; x -= .55 * math.exp(-k / .15) * math.sin(k * 22); sp += .25 * math.exp(-k / .2) * math.sin(k * 18)
    if t > 198.40:                                                        # 被拽回去
        u = np.clip((t - 198.42) / .70, 0, 1) ** 2.4; P0 = np.array([x, y]); q = smooth([P0, P0 * [.62, .55], (7.5, -.1), (2.55, -.72)], 14); L = np.linspace(0, 1, len(q)); x, y = np.interp(u, L, q[:, 0]), np.interp(u, L, q[:, 1]); g = ss(198.42, 198.62, t); s = s * (1 - u) + 1.05 * u; sp = sp * (1 - g) + 1.5 * g; J = J * (1 - g) + g * np.array([(0, 1.65), (0, .75), (0, -.45), (-.45, 1.5), (-.12, 2.55), (.5, 1.45), (.12, 2.5), (-.2, -1.15), (-.35 + .15 * math.sin(t * 40), -1.95), (.2, -1.15), (.35 + .15 * math.sin(t * 40 + 2), -1.95)]); op = op * (1 - g) + 1.0 * g; look = (0, .5)
    S_ = Sk(88); S_.at(x, y, s, sp, .6); guy(S_, J, op, look, 1.12 + .10 * b * (1 - f)); R_ = lambda p: np.array([x + (p[0] * math.cos(sp) - p[1] * math.sin(sp)) * s, y + (p[0] * math.sin(sp) + p[1] * math.cos(sp)) * s]); return S_.out(), R_((J[4] + J[6]) / 2 if t > 198.5 else J[4]), R_(J[0] - [0, .4])
def rope8(R, t, h, cam, tick):
    """那根红线：197.79 从左下角甩上来缠住他的手腕，绷直，拽"""
    x = ss(197.60, 197.79, t)
    if x <= 0: return
    sag = 2.6 * (1 - ss(197.75, 197.86, t)) + .5 * (1 - ss(198.40, 198.52, t)); u = np.linspace(0, 1, 60); p = HAND + (h - HAND) * u[:, None]; p[:, 1] += (-sag * 4 * u * (1 - u)) + np.sin(u * 13 - t * 34) * .9 * (1 - ss(197.76, 197.95, t)) * np.sin(np.pi * u) + .10 * np.sin(u * 30 - t * 60) * np.exp(-max(t - 197.79, 0) / .25); m = max(int(60 * x), 2); s = Sk(93)
    for i in range(3): s.n_(); s.put(np.column_stack([p[:m], np.full(m, .7)]), (.30, .20, .16)[i] * (1 - .35 * ss(198.7, 199.1, t)), RED)
    if x >= 1: a = np.linspace(0, 15, 40); s.put(np.column_stack([h[0] + np.cos(a) * .34, h[1] + np.sin(a) * .26, np.full(40, .8)]), .15, RED)
    draw(R, s.out(), cam, tick, .02, 1.2, 1.2)
_ARM = None
def arm8():
    """她的手，跟第一张画一个位置"""
    global _ARM
    if _ARM is None:
        s = Sk(94); s.zz = .9; s.scr(np.clip(open5.ARMP, -40, 40), WHT, .42, .6, .8, .0, .9, .1); q = smooth(open5.ARM_IN + [open5._a(2.12, .04)] + open5.FING[:1], 7)
        for L in (q, open5.ARMF):
            m = np.abs(L).max(1) < 30; L = L[m]; n = max(len(L) // 24, 1)
            for i in range(n): a, b = i * len(L) // n, min((i + 1) * len(L) // n + 1, len(L)); [s.l(np.column_stack([L[a:b], np.full(b - a, .9)]), w, RED, 1, .012 * k, False) for k, w in enumerate((.20, .12))]
        _ARM = s.out()
    return _ARM
def torn(R, t, tick):
    """缠着他的胳膊、那张脸：全崩出去"""
    e = t - BOOM
    if e > .55: return
    L = [s_last(BOOM - .02), s_arms(193.30)]; P, W, C, B = cat8(L); r = np.random.default_rng(8); k = r.random(len(P)) < .62; P, W, C, B = P[k], W[k], C[k], B[k]; n = len(P); o = np.array([0, -.8, 0]); m = P.mean(1) - o; d = m / (np.linalg.norm(m, axis=1, keepdims=True) + .3) + r.normal(size=(n, 3)) * [.4, .4, .1]; d[:, :2] /= np.linalg.norm(d[:, :2], axis=1, keepdims=True) + 1e-6; d[:, 2] = r.uniform(.0, .35, n); a = np.linspace(0, 1, M); x = np.maximum(e + .035 - .05 * a[None] * r.uniform(.3, 1.6, n)[:, None], 0); g = 46 * x + 50 * x ** 2; Q = P * (1 - .5 * np.minimum(e * 8, 1)) + d[:, None] * g[..., None]; draw(R, (Q, W * (1 + 1.2 * e), C, B * 1.5), Eye(), tick, .03)
def sky8(R, t):
    tick = int(t * 12 + 1e-6); R.bg = '#0AA5FF'; ground(R, R.bg, 1, -.25, 31, .66, .93); cam = camS(t); H, hd, m = him8(t); draw(R, clouds8(t, m), cam, tick, .03); draw(R, breeze(t, cam), cam, tick, .02) if t > 196.3 else None
    st = stream(t, m); draw(R, st, cam, tick, .02) if st is not None else None; glyphs(R, t, m, cam, tick); rope8(R, t, hd, cam, tick)
    if t > 197.5: draw(R, arm8(), cam, tick, .02)
    draw(R, H, cam, tick, .026); torn(R, t, tick); return (0, 0, 1, 0), R.bg
# ================= 199.15 砸回纸上 =================
def land(R, t):
    """满场的鼓和吉他一起回来：整张画被砸得一颤"""
    cam, bg = end5.end5(R, t); e = t - END
    if e < .9:
        q = .20 * math.exp(-e / .13) * math.cos(e * 26); A = np.concatenate(R.S).astype(np.float64); R.S.clear(); y0 = -4.0
        for k in (1, 3): A[:, k] = y0 + (A[:, k] - y0) * (1 - q)
        for k in (0, 2): A[:, k] = A[:, k] * (1 + .55 * q)
        A[:, 1] += .25 * math.exp(-e / .1) * math.sin(e * 40); A[:, 3] += .25 * math.exp(-e / .1) * math.sin(e * 40); R.S.append(A.astype(np.float32)); s = Sk(95)
        for i in range(46):
            s.n_(); an = s.r.uniform(.05, 3.09); v = s.r.uniform(5, 17); x = 1.9 + s.r.normal() * .8 + math.cos(an) * v * e; y = -3.9 + math.sin(an) * v * e - 17 * e * e; L = s.r.uniform(.08, .30) * (1 - e / .9)
            if e > .012: a = s.r.uniform(0, 6) + e * 12; s.put([(x, y, 0), (x + math.cos(a) * L, y + math.sin(a) * L, 0)], s.r.uniform(.08, .26) * (1 - e / .9), RED if i % 4 else INK)
        draw(R, s.out(), Eye(), 1, 0.) if s.P else None
    return cam, bg
def climax(R, t): return tangle(R, t) if t < BOOM else sky8(R, t) if t < END else land(R, t)
