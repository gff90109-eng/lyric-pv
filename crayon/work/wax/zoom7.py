# -*- coding: utf-8 -*-
"""0–14.62 秒，第七遍：从他嘴里钻进去，一圈套一圈，镜头只往前，不回头。
0–2.79  一根红线不抬笔，画出一只大人的手和他（open5.intro）。最后一刻他张嘴。
咚＝穿过一层；哒＝那一层自己在你脸上动一下（牙咬上、一口气吹过来、杯子撞上）。
第一句：嘴 →（哒，咬上，缺一颗牙）→ 眼睛 → 一圈手指头 → 风车 →（哒）大
第二句：鼓着腮帮子的脸 →（哒，吹）→ 伞 → 钟 → 风，抖两下
第三句：酒桌 →（哒，碰杯）→ 漩涡 → 一圈低头看你的脑袋 → 大喇叭 →（哒）吹
10.97   钻进“吹”的那个口，最里头是白纸，一圈空凳子。他从我们头顶掉下去，11.65 摔在正中间。后面是抢座（open6.land6）。"""
import math, numpy as np
from knot7 import *; from scrawl import *; from song import kick, snare, ss
from kid import MED, strokes, flood
import open5 as O, open6 as O6
from act import snap
GAP, TAU, EARLY = 60., .031, .042                                      # 提前这么多穿过去，正好在鼓点上落稳
_s = lambda e, d=.1: math.exp(-e / d) if e >= 0 else 0.
def _in(t, a, b, p=2.2): return float(np.clip((t - a) / (b - a), 0, 1)) ** p
def wob(e, f=24, d=.09): return math.exp(-e / d) * math.cos(e * f) if e >= 0 else 0.
def disk(s, c, r, col, w=.55, ry=None): s.ell(c, r * .97, (ry or r) * .97, col, w, .60, .4, -.08, 0, .1); s.ell(c, r * .97, (ry or r) * .97, col, w * .9, .70, 1.9, -.08, 0, .1); s.loop(c, r * .93, (ry or r) * .93, w * .6, col, 1.6, .02)
def word(ch, size, col=RED, seed=4, ro=0., wt=.118):
    s = Sk(700 + seed); c, n = math.cos(ro), math.sin(ro)
    for m in strokes(MED[ch], ch, seed, .75): q = smooth(np.asarray(m, float) * size * 1.04, 4) @ np.array([[c, n], [-n, c]]); s.l(q, wt * size, col, 1, 0, False); s.l(q, wt * size * .62, col, 2, .018 * size, False)
    return s
# ---------------- 一层一层 ----------------  每个返回（后面的线，前面的线）
def mouth7(t, e):
    b, f = Sk(1), Sk(2); q = _in(t, 3.38, 3.455, 2.5) if t < 3.455 else 1 + .10 * wob(t - 3.455, 40, .06); op = 1 + .08 * wob(e); rx, ry = 7.2 * op, 4.15 * op
    b.ell((0, 0), rx, ry, WINE, .7, .55, .3, .0); b.ell((0, 0), rx * .97, ry * .97, INK, .6, .8, 1.5, -.1)
    for i, c in enumerate((RED, PNK, RED, ORG)): k = .84 - .15 * i; b.loop((0, .1), rx * k, ry * k, .22, c, 2.6, .05, z=-1 - 1.5 * i)
    b.ell((.2, -2.9), 3.7, 1.35, PNK, .45, .7, .2, .1, .3); b.l([(.2, -1.9), (.3, -2.8), (.2, -3.7)], .16, RED, 2, .08)
    for sg in (1, -1):
        X = [-5.9, -4.35, -2.75, -1.15, 1.35, 2.95, 4.5, 5.95] if sg > 0 else [-5.6, -4.1, -2.5, -.85, .8, 2.45, 4.0, 5.5]
        for i, x in enumerate(X):
            if sg > 0 and i == 3: x -= .15
            w = (.80, .84, .88, .72, .72, .88, .82, .78)[i]; Y = sg * 4.0 * op * math.sqrt(max(1 - (x / 7.35) ** 2, .02)); L0 = (.8, 1.15, 1.3, 1.5, 1.25, 1.4, 1.0, .8)[i]; tip = sg * (.02 + .10 * math.sin(i * 2.7)); L = L0 * (1 - q) + (abs(Y) - tip * sg) * q; y1 = Y - sg * L; P = [(x - w, Y + sg * .35), (x + w, Y + sg * .3), (x + w * .92, y1 + sg * .12), (x + w * .3, y1), (x - w * .5, y1 + sg * .05), (x - w * .9, y1 + sg * .2)]
            f.scr(P, WHT, .40, .55, .2 + .1 * i, .0, .5, .08); f.scr(P, WHT, .36, .7, 1.4, .0, .5, .08); f.l(P + P[:1], .19, INK, 3, .07, False)
    f.loop((0, 0), rx + .25, ry + .25, .85, RED, 3.2, .03, z=.7); f.loop((0, 0), rx + .5, ry + .55, .30, WINE, 1.6, .03, z=.8); return b, f
def eye7(t, e):
    b, f = Sk(11), Sk(12); o = 1 + .22 * wob(e, 26, .08); disk(b, (0, 0), 4.5, WHT, .8)
    for i in range(18): b.n_(); a = i / 18 * 6.283 + b.r.normal() * .1; b.l([P2(a) * 4.4, P2(a + .10) * 3.7, P2(a - .06) * b.r.uniform(2.9, 3.4)], .11, RED, 1, .06)
    disk(b, (0, 0), 2.75 * o, YEL, .5)
    for i in range(54): b.n_(); a = i / 54 * 6.283 + b.r.normal() * .04; b.l([P2(a) * 1.7 * o, P2(a + .1) * 2.2 * o, P2(a) * b.r.uniform(2.4, 3.0) * o], b.r.uniform(.12, .24), (RED, ORG, INK, YEL, RED, WHT)[i % 6], 1, .04)
    b.loop((0, 0), 2.85 * o, None, .22, INK, 4.2, .04); f.loop((0, 0), 1.72 * o, None, .30, INK, 3.2, .04); f.loop((0, 0), 4.5, None, .42, INK, 5.2, .035, z=.4)
    for i in range(15): a = math.pi * (.08 + .84 * i / 14); L = 1.5 + .5 * math.sin(i * 2.3); f.l([P2(a) * 4.6, P2(a - .05) * (4.6 + L * .6), P2(a - .16 * math.cos(a) * 2) * (4.6 + L)], .40, INK, 2, .08)
    return b, f
def hands7(t, e):
    b, f = Sk(21), Sk(22); cs = (YEL, RED, WHT, GRN, ORG, SKY, PNK); n = 13; j = 1.5 * math.exp(-e / .05) + .35 * wob(e - .03, 30, .1)
    for i in range(n):
        a = 6.283 * i / n + .13 * math.sin(i * 5.1); c = cs[(i * 3) % 7]; r0 = 2.15 + .55 * (i % 2) + j * (1 + .5 * (i % 3)); u, v = P2(a), P2(a + 1.571); z = .5 * (i % 3); s = b if i % 2 else f; at = lambda x, y: np.append(u * (r0 + x) + v * y, z)
        for w, col in ((1.75, INK), (1.40, c)): s.l([at(2.3, 0), at(5., .25 * math.sin(i)), at(12., .6 * math.sin(i))], w, col, 2, .05)
        for w, col in ((1.02, INK), (.70, c)): s.l([at(.15, .32), at(1.1, .36), at(2.3, .32)], w, col, 1, .02)
        for w, col in ((2.2, INK), (1.85, c)): s.l([at(1.95, -.12), at(2.6, 0)], w, col, 1, 0)
        for k in range(3): s.l([at(1.55, -.05 - .42 * k), at(1.30, -.18 - .42 * k), at(1.55, -.40 - .42 * k), at(2.2, -.42 - .42 * k)], .15, INK, 2, .04)
        s.l([at(.12, .20), at(.02, .34), at(.14, .50)], .13, INK, 2, .02)
    return b, f
def pin7(t, e):
    b, f = Sk(31), Sk(32); a0 = -t * 9 - 3.5 * (1 - math.exp(-e / .12)); cs = (RED, YEL, BLU, WHT, PNK, ORG); R_ = 6.6
    for i in range(6):
        a = a0 + i * 6.283 / 6; P = np.array([P2(a) * .8, P2(a - .02) * R_ * .62, P2(a + .10) * R_, P2(a + .50) * R_ * .93, P2(a + .88) * R_ * .60, P2(a + .80) * 1.4]); b.scr(P, cs[i], .55, .62, a + .9, .05, 0, .12); b.scr(P, cs[i], .5, .85, a + 2.2, .05, 0, .12); b.l(list(P) + [P[0]], .24, INK, 3, .08, False); b.l([P2(a + .08) * R_ * .96, P2(a + .22) * R_ * .55, P2(a + .3) * 1.2], .15, INK, 2, .06)
    for i in range(16): b.n_(); r = b.r.uniform(6.9, 9.5); a = b.r.uniform(0, 6.283) + a0 * .6; u = np.linspace(0, b.r.uniform(.25, .6), 9); b.put(np.stack([np.cos(a + u) * r, np.sin(a + u) * r, np.full(9, 1.)], 1), b.r.uniform(.12, .3), WHT)
    f.loop((0, 0), 1.45, None, .42, INK, 3.4, .04); return b, f
def da7(t, e):
    k = 1 + .30 * wob(e, 26, .07); b = word('大', 10.6 * k, RED, 4, .05 * wob(e, 30, .1)); burst(b, e, 4.6); return b, Sk(42)
def burst(s, e, r, c=INK, n=26):
    """字砸下来，四周崩出去的线"""
    g = 1 - math.exp(-e / .07); w = .46 * math.exp(-max(e - .10, 0) / .16)
    for i in range(n): s.n_(); a = 6.283 * i / n + s.r.normal() * .08; r0 = r * (.55 + .45 * g) + 1.2 * g * s.r.uniform(.2, 1.); s.l([P2(a) * r0 * [1.55, .86], P2(a) * (r0 + s.r.uniform(1., 2.6) * (1.2 - g * .5)) * [1.55, .86]], w * s.r.uniform(.5, 1.1) + .01, (c, WHT, c, RED)[i % 4], 1, 0, False)
def blow7(t, e):
    b, f = Sk(51), Sk(52); q = t - 6.19; pf = ss(5.55, 6.10, t) if q < 0 else .15 + .85 * math.exp(-q / .22); bl = _s(q, .40); wd_ = 1 + .10 * pf; H = (0, .15); C = (0, -2.05); inh = pf * (q < 0)
    disk(b, H, 6.1 * wd_, WHT, .8, 4.75); b.loop(H, 6.15 * wd_, 4.8, .34, RED, 5.2, .035)
    for k in range(5): n = 10; b.l([(-6.4 + 12.8 * i / (2 * n) + .12 * math.sin(i * 5 + k), 3.0 - 2.1 * abs(i / n - 1) ** 2.2 + (0 if i % 2 == 0 else 1.9 + .6 * math.sin(i * 1.7 + k * .5) - .5 * inh)) for i in range(2 * n + 1)], .56, INK, 1, .14, False)
    for sx in (-1, 1): c = (sx * 4.0 * wd_, -1.35); r = 1.15 + .95 * pf; b.spir(c, r, .38, PNK, 5, .95, .1, .3, 0, sx * 1.2); b.loop(c, r * 1.06, r, .20, RED, 2.6, .05, z=.4)
    for sx in (-1, 1):
        c = np.array([sx * 2.05, 1.30])
        if q < 0: rr = 1.12 + .28 * pf; disk(b, c, rr, WHT, .3); b.loop(c, rr, None, .22, INK, 4.2, .05, z=.2); b.spir(c + [0, -.2 * pf], .55, .24, INK, 3, 1, .05, .3)
        else: b.l([c + [sx * 1.0, .75], c + [-sx * .75, .05], c + [sx * 1.0, -.65]], .40, INK, 3, .07, False)
        b.l([c + [-sx * .9, 1.55 - .3 * bl], c + [sx * .1, 1.95], c + [sx * 1.2, 1.35 + .5 * inh]], .42, INK, 3, .08)
    b.l([(.12, .55), (-.42, -.25), (.30, -.32)], .30, INK, 3, .06)
    f.loop(C, 1.55 + .25 * bl + .12 * inh, 1.40 + .25 * bl, .56, RED, 3.4, .05, z=.5); f.loop(C, 1.85 + .25 * bl, 1.70 + .25 * bl, .16, WINE, 2.4, .05, z=.5)
    if q > 0:
        for i in range(74):
            f.n_(); a = f.r.uniform(0, 6.283); sp = f.r.uniform(2.2, 8.5); d0 = f.r.uniform(0, .20); u = np.clip((q - d0) / .16 - np.linspace(0, .55, 10), 0, 1.25)
            if u.max() <= 0: continue
            z = u * 11.5; r = 1.1 + sp * u ** 1.3 * .8; X = C[0] + np.cos(a + .5 * u) * r * 1.2; Y = C[1] * (1 - .6 * u) + np.sin(a + .5 * u) * r; f.put(np.stack([X, Y, z], 1), f.r.uniform(.05, .16), (WHT, SKY, WHT, YEL, WHT, BLU)[i % 6])
    return b, f
def umb7(t, e):
    b, f = Sk(61), Sk(62); k = .35 + .65 * (1 - math.exp(-e / .035)) + .10 * wob(e, 30, .06); a0 = .2 - t * 1.2; cs = (RED, WHT, YEL, WHT, RED, WHT, YEL, WHT)
    for i in range(8):
        a = a0 + i * 6.283 / 8; w = 6.283 / 8; P = np.array([P2(a) * .8, P2(a) * 6.0 * k, P2(a + w * .28) * 5.45 * k, P2(a + w * .5) * 5.3 * k, P2(a + w * .72) * 5.45 * k, P2(a + w) * 6.0 * k, P2(a + w) * .8]); b.scr(P, cs[i], .55, .62, a + 1.9, .02, 0, .1); b.scr(P, cs[i], .5, .85, a + .5, .02, 0, .1)
    for i in range(8): a = a0 + i * 6.283 / 8; w = 6.283 / 8; b.l([P2(a) * 1.3, P2(a) * 6.45 * k], .28, INK, 2, .05, False); b.l([P2(a) * 6.0 * k, P2(a + w * .28) * 5.45 * k, P2(a + w * .5) * 5.3 * k, P2(a + w * .72) * 5.45 * k, P2(a + w) * 6.0 * k], .26, INK, 3, .06)
    f.loop((0, 0), 1.55, None, .34, INK, 3.4, .04); return b, f
def clock7(t, e):
    b, f = Sk(71), Sk(72); disk(b, (0, 0), 4.5, WHT, .7); b.loop((0, 0), 4.55, None, .50, INK, 5.2, .03); b.loop((0, 0), 4.95, None, .3, RED, 3.2, .03); sn = 1 - math.exp(-max(t - 7.03, 0) / .03) + .25 * wob(t - 7.03, 34, .08) * (t > 7.03)
    for i in range(12): a = i * 6.283 / 12; b.l([P2(a) * (3.25 if i % 3 == 0 else 3.6), P2(a) * 4.15], .50 if i % 3 == 0 else .26, INK, 2, .04, False)
    for L, w, c, sp in ((4.0, .42, INK, 14.), (2.9, .62, RED, 5.)): a = 1.571 - e * sp - .9 * sn; b.l([P2(a) * 1.3, P2(a) * L], w, c, 3, .06, False); b.l([P2(a + .16) * (L - .75), P2(a) * (L + .25), P2(a - .16) * (L - .75)], w * .8, c, 2, .04, False)
    for sx in (-1, 1): b.l([(sx * 2.4, 4.3), (sx * 3.3, 5.6)], .5, INK, 2, .05); b.loop((sx * 3.0, 5.2), 1.3, .95, .5, YEL, 4, .06, z=.4); b.loop((sx * 3.0, 5.2), 1.45, 1.1, .2, INK, 2.4, .05, z=.5)
    f.loop((0, 0), 1.5, None, .42, RED, 3.4, .04); return b, f
def feng7(t, e):
    sh = wob(t - 7.55, 34, .09) - wob(t - 7.72, 34, .11) * 1.2; k = 1 + .30 * wob(e, 26, .07) + .08 * (_s(t - 7.55, .06) + _s(t - 7.72, .06)); b = word('风', 10.2 * k, RED, 6, .05 * wob(e, 30, .1) + .10 * sh, .108); burst(b, e, 4.6)
    for q in (7.55, 7.72): burst(b, t - q, 4.5, BLU, 22) if 0 <= t - q < .6 else None
    return b, Sk(82)
def table7(t, e):
    b, f = Sk(91), Sk(92); q = t - 8.92; disk(b, (0, 0), 5.9, WHT, .8); b.loop((0, 0), 5.95, None, .40, INK, 4.2, .03); b.loop((0, 0), 5.3, None, .16, BLU, 3.2, .03); jp = .22 * _s(q, .10); cs = (GRN, ORG, PNK, YEL, SKY, GRN, ORG)
    for i in range(7): a = 6.283 * (i + .5) / 7 + .12; p = P2(a) * 4.0 * (1 + jp * .3); r = .98 + .12 * (i % 2); disk(b, p, r, WHT, .3); b.loop(p, r, None, .17, INK, 3.4, .05); b.spir(p, r * .66, .24, cs[i], 3.6, .85, .1, .2, 0, i); b.l([p + P2(i * 1.7) * .4, p - P2(i * 1.7) * .4], .16, RED if cs[i] != RED else YEL, 2, .1)
    x = _in(t, 8.74, 8.915, 2.6) if q < 0 else 1 - .22 * (1 - math.exp(-q / .10)) + .03 * wob(q, 30, .1); cs = (BLU, PNK, GRN, ORG, VIO, YEL, SKY)
    for i in range(7):
        a = 6.283 * i / 7 + .12; u, v = P2(a), P2(a + 1.571); r0 = 8.2 * (1 - x) + 2.35 * x; at = lambda y, w=0., z=1.4: np.append(u * (r0 + y) + v * w, z)
        for w, c in ((1.5, INK), (1.15, cs[i])): f.l([at(1.6), at(4.5, .3), at(13., .8)], w, c, 2, .05)
        for w, c in ((1.45, INK), (1.12, WHT)): f.l([at(.65), at(1.35)], w, c, 1, 0)
        c0 = u * r0; f.zz = 1.8; f.ell(c0, 1.05, 1.05, WHT, .34, .55, a, -.05, 1.8); f.loop(c0, 1.10, None, .22, INK, 3.4, .04, z=1.9); f.ell(c0, .66, .66, YEL, .28, .55, a, -.05, 1.92); f.loop(c0, .70, None, .10, ORG, 2.4, .06, z=1.95); f.zz = 0
        for k in range(4): y_ = -.78 + .52 * k; f.l([at(1.45, y_, 2.), at(.72 + .10 * abs(k - 1.5), y_ * .94, 2.)], .56, INK, 1, 0); f.l([at(1.45, y_, 2.02), at(.76 + .10 * abs(k - 1.5), y_ * .94, 2.02)], .36, WHT, 2, .015)
    if 0 <= q < .5:
        for i in range(34): f.n_(); a = f.r.uniform(0, 6.283); v = f.r.uniform(3., 9.); u = q / .30 - np.linspace(0, .25, 6); u = np.clip(u, 0, 2); r = 1.9 + v * u * (1 - .25 * u); f.put(np.stack([np.cos(a) * r, np.sin(a) * r, 2 + 6 * u * (1 - .4 * u)], 1), f.r.uniform(.08, .20) * (1 - ss(.18, .36, q)) + .005, (YEL, WHT, ORG, YEL)[i % 4])
    f.loop((0, 0), 1.6, None, .22, INK, 3., .05); return b, f
def drain7(t, e):
    b, f = Sk(101), Sk(102); a0 = t * 8.5
    for i in range(60):
        b.n_(); a = 6.283 * i / 12 + b.r.normal() * .12 + a0 * (1 + .1 * (i % 5)); r0 = b.r.uniform(3, 11); u = np.linspace(0, 1, 16); r = r0 * np.exp(-u * b.r.uniform(.5, .95)); r = np.maximum(r, 1.4); b.put(np.stack([np.cos(a + u * 1.9) * r, np.sin(a + u * 1.9) * r, np.zeros(16)], 1), b.r.uniform(.22, .70) * np.linspace(1.2, .5, 8), (WHT, SKY, WHT, INK, SKY, WHT, BLU)[i % 7])
    for i, r in enumerate((3.4, 4.6, 5.6, 4.0, 6.4)):                        # 卷进去的：凳子、鞋、球……
        a = a0 * 1.15 + i * 1.33; p = P2(a) * r; c = (RED, YEL, PNK, ORG, GRN)[i]; b.at(p[0], p[1], .9 + .1 * r / 5, a * 1.3, .5)
        if i in (0, 3): b.l([(-.8, .5), (.8, .5)], .42, c, 3, .06); [b.l([(x, .45), (x * 1.15, -.8)], .26, c, 2, .05) for x in (-.6, .6)]; b.l([(-.65, -.15), (.65, -.15)], .16, c, 2, .05)
        elif i == 1: b.spir((0, 0), .8, .30, c, 4); b.loop((0, 0), .85, None, .16, INK, 2.4, .05)
        elif i == 2: b.l([(-.8, .4), (-.7, -.4), (.8, -.45), (.75, -.1), (0, .05), (-.15, .5), (-.8, .4)], .30, c, 3, .06)
        else: b.l([(-.7, -.7), (-.7, .3), (0, 1.0), (.7, .3), (.7, -.7), (-.7, -.7)], .26, c, 3, .06, False)
        b.at()
    f.loop((0, 0), 1.5, None, .30, WHT, 3.2, .05); return b, f
def head7(s, x, y, r, rot, skin, hc, kind, g, z=0., lk=(0, 0), op=1.):
    """一个脑袋，头顶朝外，低头看你"""
    s.at(x, y, r, rot, z); s.ell((0, 0), 1.0, 1.05, skin, .24, .60, .6, .1, 0, .15); s.ell((0, 0), .97, 1.0, skin, .22, .8, 2.0, .05, 0, .15); s.loop((0, 0), 1.03, 1.08, .085, INK, 4.2, .04)
    if kind == 0: [s.l([(-1.05 + 2.1 * i / 14, .55 + .35 * math.sin(math.pi * i / 14) + (0 if i % 2 == 0 else .62)) for i in range(15)], .16, hc, 1, .06, False) for k in range(4)]
    elif kind == 1: s.scr([(-1.12, .15), (-1.05, .95), (-.4, 1.4), (.4, 1.4), (1.05, .95), (1.12, .15), (.85, .55), (0, .70), (-.85, .55)], hc, .22, .7, .1, .15); s.l([(-1.0, .5), (-.5, .62), (0, .56), (.5, .64), (1.0, .5)], .16, hc, 3, .06)
    elif kind == 2: [s.loop((k * 1.15, .75), .42, .42, .16, hc, 4, .12) for k in (-1, 1)]; s.l([(-.95, .5), (-.5, 1.05), (0, .85), (.5, 1.05), (.95, .5)], .24, hc, 4, .07)
    elif kind == 3: [s.loop((-.8 + .4 * i, .95 + .18 * math.sin(i * 1.5)), .30, .28, .13, hc, 3, .12) for i in range(5)]
    else: [s.l([(-.3 + .3 * i, 1.0), (-.42 + .42 * i, 1.5)], .10, hc, 2, .05) for i in range(3)]
    for k, (ex, er) in enumerate(((-.40, .30), (.40, .36))): c = np.array([ex, .22]); s.ell(c, er, er, WHT, .12, .6, .4, 0); s.loop(c, er, None, .065, INK, 3.2, .06); s.l([c + np.array(lk) * er * .4, c + np.array(lk) * er * .4 + [.02, .02]], .20, INK, 1, 0)
    a = np.linspace(0, math.pi, 9); W = .58; q = [(-W, -.22)] + [(-math.cos(k) * W, -.24 - math.sin(k) * (.18 + .55 * g)) for k in a] + [(W, -.22)]; s.scr(q, WINE, .13, .6, .2, 0); s.l([(-W, -.24), (0, -.28), (W, -.24)], .15, WHT, 1, .01); s.l(q + [q[0]], .085, RED, 3, .03); s.loop((-.72, -.18), .16, None, .09, PNK, 2.4, .1); s.loop((.74, -.18), .16, None, .09, PNK, 2.4, .1); s.at()
HD7 = [(WHT, INK, 0), ('#FFD9B8', RED, 2), ('#FFE3CF', INK, 1), (YEL, BLU, 3), (WHT, ORG, 4), ('#FFD9B8', INK, 2), ('#FFC2A0', VIO, 0), (WHT, INK, 3), ('#FFE3CF', GRN, 1), (WHT, PNK, 0)]
def heads7(t, e):
    b, f = Sk(111), Sk(112); n = 9; x = 1 - .45 * math.exp(-e / .05) + .10 * wob(e - .02, 26, .10)
    for i in [k for k in range(n) if k % 2] + [k for k in range(n) if k % 2 == 0]:
        a = 6.283 * i / n + .35 + .03 * math.sin(t * 9 + i); r = 3.05 + .25 * (i % 2) + 5 * (1 - x); s = b if i % 2 else f; sk, hc, kd = HD7[i]; u = P2(a); rr = np.array([1.85, 1.]) * r; s.l([np.append(u * rr + u * 1.4, -.6), np.append(u * rr + u * 6., -.8)], 2.3, (BLU, RED, GRN, PNK, ORG, VIO, SKY, RED, BLU)[i], 3, .12); head7(s, u[0] * r * 1.85, u[1] * r, 1.62 + .12 * math.sin(t * 13 + i * 2), a - 1.571 + .10 * math.sin(t * 11 + i * 1.7), sk, hc, kd, .55 + .45 * abs(math.sin(t * 14 + i * 1.3)), .4 * (i % 3), (0, -.8))
    return b, f
def horn7(t, e):
    b, f = Sk(121), Sk(122); v = .16 * math.sin(t * 150) * math.exp(-e / .25); k = 1 + v + .15 * wob(e, 28, .07)
    for i in range(22): a = 6.283 * i / 22; r0 = 6.0 + (e * 16 + i * .37) % 1.0 * 1.2; b.l([P2(a) * r0, P2(a + .05) * (r0 + .8), P2(a - .04) * (r0 + 1.6), P2(a + .03) * (r0 + 2.6)], .34, (YEL, WHT, PNK)[i % 3], 2, .05, False)
    disk(b, (0, 0), 5.3 * k, SKY, .8); b.loop((0, 0), 5.35 * k, None, .5, INK, 5.2, .03)
    for i in range(20): a = 6.283 * i / 20; b.l([P2(a) * 5.0 * k, P2(a + .03) * 2.6], .18, BLU if i % 2 else WHT, 2, .05)
    for r, c, w in ((4.3, WHT, .30), (3.4, INK, .22), (2.7, RED, .42)): b.loop((0, 0), r * (1 + v * 1.6), None, w, c, 3.6, .035, z=-.6 * (5 - r))
    f.loop((0, 0), 1.75 * (1 + v), None, .40, INK, 4.2, .04); return b, f
def chui7(t, e):
    k = 1 + .30 * wob(e, 26, .07); b = word('吹', 10.0 * k, RED, 5, .05 * wob(e, 30, .1), .100); burst(b, e, 4.6, WHT); return b, Sk(132)
def none7(t, e): b = Sk(141); disk(b, (0, 0), 4.6, '#FFD400', .8, 3.0); [b.l([P2(i * .3927) * [3.7, 2.2], P2(i * .3927) * [4.2, 2.6]], .5, RED, 1, 0) for i in range(16)]; return b, Sk(142)                # 白纸当中远远一个黄圆盘，一圈红凳子
#  哪一声、画什么、底色、涂的方向、洞在哪、洞多大
LAY = [(2.786, mouth7, PNK, .3, (.10, .95), 1.9), (3.94, eye7, SKY, -.5, (0, 0), 1.75), (4.16, hands7, VIO, .9, (0, 0), 1.75), (4.49, pin7, GRN, -.2, (0, 0), 1.5), (4.83, da7, YEL, .35, (.10, -2.75), 1.22),
       (5.51, blow7, ORG, -.6, (0, -2.05), 1.55), (6.68, umb7, BLU, 1.2, (0, 0), 1.6), (6.88, clock7, PNK, .2, (0, 0), 1.5), (7.39, feng7, WHT, -.35, (0, -.35), 1.02),
       (8.24, table7, RED, .6, (0, 0), 1.6), (9.41, drain7, BLU, -.8, (0, 0), 1.5), (9.61, heads7, YEL, .2, (0, 0), 1.75), (9.95, horn7, VIO, .8, (0, 0), 1.7), (10.28, chui7, SKY, -.3, (-3.55, .30), .95), (10.965, none7, WHT, .4, (0, 0), 1.)]
HL7 = [q[0] - EARLY for q in LAY]; WD7 = (4, 8, 13)
PRE = .07
def cam7(t):
    """→ 在第几层、离它多远、眼睛偏多少"""
    i = max(k for k in range(len(HL7)) if t >= HL7[k]); e = t - HL7[i]; T = (HL7[i + 1] if i + 1 < len(HL7) else 11.6) - HL7[i]; g = math.exp(-e / TAU); d = 12.9 + 47 * g - (1.3 if i in WD7 else 2.6) * min(e / T, 1) ** .8; o = -np.array(LAY[i - 1][4] if i else (0, 0)) * GAP / 12 * g; x = _in(t, HL7[i + 1] - PRE, HL7[i + 1], 1.8) if i + 1 < len(HL7) else 0.; d = d * (1 - x) + .5 * x; o = o + np.array(LAY[i][4]) * x ** .5
    for q, a in ((3.455, .10), (6.19, .10), (7.03, .04), (7.55, .05), (7.72, .05), (8.92, .12)): d *= 1 - a * _s(t - q, .08) * (HL7[i] < q)
    return i, d, o, e
_bk = {}
def clipd(R, n0, c, r):
    """只留洞里头的"""
    for k in range(n0, len(R.S)): A = R.S[k]; m = (A[:, 0:2] + A[:, 2:4]) / 2 - c; R.S[k] = A[np.hypot(m[:, 0], m[:, 1]) < r]
def layer(R, t, i, d, o, tick, depth=0):
    if i >= len(LAY): return
    h, fn, bg, ang, hc, hr = LAY[i]; e = max(t - HL7[i], 0.); eye = Eye(o[0], o[1], d); b, f = fn(max(t, h), e); b, f = [q.out() if q.P else None for q in (b, f)]; sc = 12 / d
    if b: draw(R, b, eye, tick + i * 3, .030 if depth == 0 else .02)
    if i + 1 < len(LAY) and depth < 2:
        c = (np.array(hc) - o) * sc; r = hr * sc; col = LAY[i + 1][2]; n0 = len(R.S)
        if r > 13: ground(R, col, 1, LAY[i + 1][3], 40 + i, .66, .80)
        elif r > .05: s = Sk(200 + i); s.ell(c, r, r, col, max(r * .30, .03), .55, .4, .0, 0, .05); s.ell(c, r, r, col, max(r * .26, .03), .7, 1.8, .0, 0, .05); draw(R, s.out(), Eye(), tick, .01)
        n0 = len(R.S)
        if r > .5: layer(R, t, i + 1, d + GAP, o - np.array(hc) * (12 + GAP) / 12, tick, depth + 1); clipd(R, n0, c, r * .97) if r < 13 else None
    if f: draw(R, f, eye, tick + i * 3 + 1, .030 if depth == 0 else .02)
def rush(R, t, i, d, o, e, tick):
    """穿过去的时候，从脸旁边擦过去的风"""
    if e > .26: return
    s = Sk(300 + i); g = (1 - ss(.10, .26, e))
    for k in range(34): s.n_(); a = s.r.uniform(0, 6.283); r = s.r.uniform(4.5, 11); z = s.r.uniform(-8, 46); L = s.r.uniform(5, 16); s.put([(math.cos(a) * r * 1.3, math.sin(a) * r, z), (math.cos(a + .03) * r * 1.3, math.sin(a + .03) * r, z + L)], s.r.uniform(.05, .16) * g + .002, (WHT, WHT, INK, YEL, WHT, RED)[k % 6])
    draw(R, s.out(), Eye(o[0], o[1], d), tick, .0)
def tunnel(R, t):
    tick = int(t * 12 + 1e-6); i, d, o, e = cam7(t); R.bg = LAY[i][2]; ground(R, R.bg, 1, LAY[i][3], 39 + i, .66, .80); sh = np.random.default_rng(int(t * 60)).normal(size=2) * .16 * math.exp(-e / .06); layer(R, t, i, d, o + sh, tick); rush(R, t, i, d, o, e, tick); return (0, 0, 1, 0), R.bg
# ---------------- 头：他张嘴 ----------------
F0 = O.O0 + np.array([0, 2.0]) * O.S0; FR = .62 * O.S0 * 1.1; MC = F0 + np.array([.03, -.40]) * FR
def intro7(R, t):
    if t < 2.55: return O.intro(R, t)
    x = _in(t, 2.57, 2.742, 2.6); z = 1.003 * (1 - x) + 26 * x; c = MC * min(x * 1.0 + ss(2.56, 2.71, t) * .85, 1); O.page(R, [], t, (0, 0, 1, 0), O.PAP); O.oneline5(R, 2.75); g = ss(2.55, 2.68, t); s = Sk(5); rr = FR * (.10 + .42 * g)
    s.ell(MC, rr * 1.12, rr, WINE, rr * .5, .5, .3, 0, 0, .05); [s.ell(MC, rr * 1.02, rr * .92, LAY[0][2], rr * .4, .5, a_, 0, 0, .05) for a_ in (1.4, .3, 2.2)] if z > 2.2 else None; s.loop(MC, rr * 1.15, rr * 1.02, .16, RED, 3.2, .04); draw(R, s.out(), Eye(), int(t * 12), .01); return (c[0], c[1], z, 0), O.PAP
# ---------------- 尾：最里头是一圈空凳子 ----------------
def well(R, t):
    """白的。远远一个黄点，扑面过来，是一圈空凳子；他从我们头顶掉下去"""
    e = t - 10.965 + EARLY; x = float(np.clip(e / (11.645 - 10.965 + EARLY), 0, 1)); z = O6.Z6 * (.12 + .88 * x ** 2.6); k = kick(t, .06); cam = (0, 0, z, 0.); R.bg = O.PAP; O.page(R, [], t, (0, 0, 1, 0), O.PAP); O.disc(R); O.ringkids(R, t, O6.T6, (0, 0)); R.bg = O.YEL5
    pos = np.array([0, -1.02 / O6.Z6]); y = ss(0, .16, e); r = O.hang(t); q = 1 - x; sc = (.82 + 3.6 * q ** 1.7) / z; tl = -1.1 * q * math.sin(t * 5); p = np.array([.4 * math.sin(t * 6) * q, -1.02 + (1. * q - 2.0 * q) + 7.5 * (1 - y)]) / z; P = O.put(r, p, (math.sin(tl), math.cos(tl)), sc); V = np.zeros((12, 2)); V[O.HEAD] = [0, 14]; O.slackline(R, P[O.HL], t, 0., .155 / z * O6.Z6 * (1 + q), end=np.array([-8.6, 5.6]) / z); O.kid(R, P, V, O.HSTY, sc, 'scream', (0, -.8), .95, 0, 1.35, stool=False, hs=1.1, fist='L', turn=0., blink=False)
    s = Sk(77)
    for j in range(40): s.n_(); a = s.r.uniform(0, 6.283); r_ = s.r.uniform(5, 10); u = (e * 2.4 + s.r.random()) % 1; s.l([P2(a) * r_ * (.55 + 1.0 * u) * [1.3, 1], P2(a) * r_ * (.75 + 1.3 * u) * [1.3, 1]], s.r.uniform(.05, .16) * (1 - x) ** .5 * math.sin(math.pi * u) + .002, (SKY, RED, YEL, BLU, PNK, SKY)[j % 6], 1, 0, False)
    D = s.out(); draw(R, (D[0] / z, D[1] / z, D[2], D[3]), Eye(), int(t * 12), .0); return cam, O.PAP
def open7(R, t): return intro7(R, t) if t < HL7[0] else tunnel(R, t) if t < 10.965 - EARLY else well(R, t) if t < 11.645 else O6.land6(R, t) if t < 14.62 else O.blow5(R, t)
