# -*- coding: utf-8 -*-
"""0–14.62 秒，第八遍：还是一层套一层往里走，但是不挖洞。下一样东西要么本来就在那儿，要么是这样东西自己变的。
2.79  他张嘴，镜头冲到他嘴跟前（就是他自己那张嘴，脸憋红了）。3.46 哒：牙咬上，缺牙的缝里有只眼睛在瞄。
3.94  眼睛。黑眼珠里映着一圈手。4.16 一圈手都在够一只风车。4.49 风车转成一片黄。4.83 哒：刹住，五根骨架就是“大”。
5.51  一头撞进“大”的红里，红里冲出来一张鼓着腮帮子的脸。6.19 哒：吹。嗓子眼里是一台电风扇。
6.68  电风扇，6.88 贴上去。7.39 刹住：方框和叶片就是“风”。7.55、7.72 抖两下。
8.24  撞进“风”的红里，是一桌酒席。8.92 哒：碰杯，汤晃起来。9.41 掉进汤里。9.61 汤面上映着一圈低头的人。9.95 都鼓起腮帮子。10.28 哒：吹。
10.97 从“口”掉下去，黄的就是地。他从我们头顶掉下来，11.65 摔在一圈空凳子当中。"""
import math, numpy as np
from zoom7 import *; from zoom7 import _s, _in; import zoom7 as Z7
# ---------------- 字拆成笔画，好让东西变成它 ----------------
def _st(ch, size, seed): return [smooth(np.asarray(m, float) * size * 1.04, 4) for m in strokes(MED[ch], ch, seed, .75)]
DA = [m + [0, -.15] for m in _st('大', 9.5, 4)]; _d = np.linalg.norm(DA[0][:, None] - DA[1][None], axis=2); _i, _j = np.unravel_index(_d.argmin(), _d.shape); XD = (DA[0][_i] + DA[1][_j]) / 2      # 横和撇交叉的地方
LIMB = [np.vstack([XD, DA[0][_i + 1:]]), np.vstack([XD, DA[1][:_j][::-1]]), np.vstack([XD, DA[0][:_i][::-1]]), np.vstack([XD, DA[1][_j + 1:]]), np.vstack([XD, DA[2]])]        # 右胳膊、头、左胳膊、左腿、右腿
FE = _st('风', 10.2, 6); _d = np.linalg.norm(FE[2][:, None] - FE[3][None], axis=2); _i, _j = np.unravel_index(_d.argmin(), _d.shape); XF = (FE[2][_i] + FE[3][_j]) / 2
CH_ = _st('吹', 9.6, 5); KOU = np.mean(np.vstack(CH_[:3]), axis=0)
def mix(a, b, u): return rs(a) * (1 - u) + rs(b) * u
def stroke(s, q, w, c=RED, off=.10): s.l(q, w, c, 1, 0, False); s.l(q, w * .62, c, 2, off, False)
# ---------------- 一层一层 ----------------
def eye8(t, e):
    """缝里先是一只乱瞄的眼睛；冲到跟前，黑眼珠里映着一圈手"""
    b, f = Sk(11), Sk(12); lk = np.array([1.9 * math.sin((t - 2.8) * 9) , .5 * math.sin((t - 2.8) * 5)]) * (1 - ss(3.70, 3.82, t)); o = 1 + .16 * wob(e, 26, .08); up = snap(t - 3.06, 2.8, .5) if t < 3.8 else 1.; b.at(0, -5.5 * (1 - up), max(up, .01)); disk(b, (0, 0), 6.7, WHT, .9)
    for i in range(26): b.n_(); a = i / 26 * 6.283 + b.r.normal() * .08; b.l([P2(a) * 6.5, P2(a + .08) * 5.6, P2(a - .05) * b.r.uniform(4.3, 5.0)], .13, RED, 1, .06)
    disk(b, lk, 3.9 * o, YEL, .6)
    for i in range(60): b.n_(); a = i / 60 * 6.283 + b.r.normal() * .04; b.l([lk + P2(a) * 2.1 * o, lk + P2(a + .1) * 3.0 * o, lk + P2(a) * b.r.uniform(3.4, 4.2) * o], b.r.uniform(.16, .32), (RED, ORG, INK, YEL, RED, WHT)[i % 6], 1, .04)
    b.loop(lk, 4.0 * o, None, .28, INK, 4.2, .04); disk(b, lk, 2.25 * o, INK, .5); b.loop((0, 0), 6.75, None, .55, INK, 4.2, .03); f.l([lk + [-1.5, 1.35], lk + [-1.0, 1.75]], .42, WHT, 2, .05); return b, f
def pinda(t, e):
    """风车：五瓣黄纸，五根红骨架。转成一片黄，刹住就是“大”"""
    b, f = Sk(31), Sk(32); T = 4.83 - .03; u = _in(t, T - .055, T, 1.6); k = t - T; ro = (T - t) * 15 + 14 * max(T - .16 - t, 0) if t < T else 0.; R_ = 6.9; g = 1 - u; sc = 1 + .22 * wob(k, 26, .07) if k > 0 else 1.; ro2 = .05 * wob(k, 30, .1) if k > 0 else 0.; cx = XD * u
    if t < T + .02:
        q = ss(.05, .20, e)
        if q > 0:                                                            # 越转越满：转出一片黄
            for i in range(30): b.n_(); r = b.r.uniform(1., 12.) * q; a = b.r.uniform(0, 6.283) + ro * .9; w = np.linspace(0, b.r.uniform(1.0, 1.9), 14); b.put(np.stack([np.cos(a + w) * r, np.sin(a + w) * r, np.zeros(14)], 1), 1.5 * q, (YEL, YEL, YEL, ORG, YEL)[i % 5])
        for i in range(5):
            a = ro + i * 1.2566; P = np.array([P2(a) * .3, P2(a - .03) * R_ * .62, P2(a + .06) * R_, P2(a + .42) * R_ * .95, P2(a + .80) * R_ * .66, P2(a + .9) * 1.5]); b.scr(P, YEL, .6, .6, a + .9, .02, 0, .1); b.scr(P, YEL, .55, .8, a + 2.2, .02, 0, .1)
            if g > .05: b.l(list(P) + [P[0]], .26 * g, INK, 2, .08, False)
        for i in range(14): b.n_(); r = b.r.uniform(7.2, 10.5); a = b.r.uniform(0, 6.283) + ro * .7; w = np.linspace(0, b.r.uniform(.3, .7), 9); b.put(np.stack([np.cos(a + w) * r, np.sin(a + w) * r, np.full(9, 1.)], 1), b.r.uniform(.14, .36) * g + .003, WHT)
    c, n = math.cos(ro2) * sc, math.sin(ro2) * sc
    for i in range(5):
        a = ro + (i * 1.2566); sp = np.stack([np.linspace(0, R_ * .97, 12)] * 2, 1) * P2(a) + np.outer(np.sin(np.linspace(0, 3.14, 12)) * .25, P2(a + 1.571)); q = mix(sp, LIMB[i], u); q = q @ np.array([[c, n], [-n, c]]); stroke(b, q, (.62 + .63 * u), RED, .06 + .12 * u)
    if g > .05: b.loop((0, 0), .55 * g, None, .5 * g, INK, 3, .06, z=.1)
    if k >= 0: burst(b, k, 4.6)
    return b, f
def blow8(t, e):
    b, f = Sk(51), Sk(52); q = t - 6.19; pf = ss(5.55, 6.10, t) if q < 0 else .15 + .85 * math.exp(-q / .22); bl = _s(q, .40); wd_ = 1 + .10 * pf; H = (0, .15); C = (0, -2.05); inh = pf * (q < 0)
    disk(b, H, 6.1 * wd_, WHT, .8, 4.75); b.loop(H, 6.15 * wd_, 4.8, .42, INK, 4.2, .035)
    for k in range(5): n = 10; b.l([(-6.4 + 12.8 * i / (2 * n) + .12 * math.sin(i * 5 + k), 3.0 - 2.1 * abs(i / n - 1) ** 2.2 + (0 if i % 2 == 0 else 1.9 + .6 * math.sin(i * 1.7 + k * .5) - .5 * inh)) for i in range(2 * n + 1)], .56, INK, 1, .14, False)
    for sx in (-1, 1): c = (sx * 4.0 * wd_, -1.35); r = 1.15 + .95 * pf; b.spir(c, r, .38, PNK, 5, .95, .1, .3, 0, sx * 1.2); b.loop(c, r * 1.06, r, .20, RED, 2.6, .05, z=.4)
    for sx in (-1, 1):
        c = np.array([sx * 2.05, 1.30])
        if q < 0: rr = 1.12 + .28 * pf; disk(b, c, rr, WHT, .3); b.loop(c, rr, None, .22, INK, 4.2, .05, z=.2); b.spir(c + [0, -.2 * pf], .55, .24, INK, 3, 1, .05, .3)
        else: b.l([c + [sx * 1.0, .75], c + [-sx * .75, .05], c + [sx * 1.0, -.65]], .40, INK, 3, .07, False)
        b.l([c + [-sx * .9, 1.55 - .3 * bl], c + [sx * .1, 1.95], c + [sx * 1.2, 1.35 + .5 * inh]], .42, INK, 3, .08)
    b.l([(.12, .55), (-.42, -.25), (.30, -.32)], .30, INK, 3, .06); disk(b, C, 1.62 + .25 * bl, INK, .4)
    f.loop(C, 1.62 + .30 * bl + .12 * inh, 1.48 + .30 * bl, .56, RED, 3.4, .05, z=.5); f.loop(C, 1.95 + .30 * bl, 1.80 + .30 * bl, .16, WINE, 2.4, .05, z=.5)
    if q > 0:
        for i in range(74):
            f.n_(); a = f.r.uniform(0, 6.283); sp = f.r.uniform(2.2, 8.5); d0 = f.r.uniform(0, .20); u = np.clip((q - d0) / .16 - np.linspace(0, .55, 10), 0, 1.25)
            if u.max() <= 0: continue
            z = u * 11.5; r = .5 + sp * u ** 1.3 * .8; X = C[0] + np.cos(a + .5 * u) * r * 1.2; Y = C[1] * (1 - .6 * u) + np.sin(a + .5 * u) * r; f.put(np.stack([X, Y, z], 1), f.r.uniform(.05, .16), (WHT, SKY, WHT, YEL, WHT, BLU)[i % 6])
    return b, f
def fanfeng(t, e):
    """嗓子眼里的电风扇，方的。刹住：框是几，叶片是叉"""
    b, f = Sk(61), Sk(62); T = 7.39 - .03; u = _in(t, T - .05, T, 1.6); k = t - T; g = 1 - u; sh = (wob(t - 7.55, 34, .09) - wob(t - 7.72, 34, .11) * 1.2) if t > 7.55 else 0.; sc = 1 + (.20 * wob(k, 26, .07) if k > 0 else 0) + .08 * (_s(t - 7.55, .06) + _s(t - 7.72, .06)); ro2 = (.05 * wob(k, 30, .1) if k > 0 else 0) + .10 * sh; v = 17. + 12 * ss(6.88, 7.0, t); an = (t - T) * v * .6 if t < T else 0.; W_, H_ = 6.7, 4.05
    fq = _in(t, 6.80, 6.865, 1.8); ex = (1 + 1.3 * ss(-.05, .03, k)) * (1 + .7 * (1 - fq)) + .05 * wob(t - 6.865, 30, .07) * (t > 6.865); P = [(-W_ * ex, -H_ * ex), (W_ * ex, -H_ * ex), (W_ * ex, H_ * ex), (-W_ * ex, H_ * ex)]; [b.scr(P, WHT, .7, g_, a_, -.12, 0, .05) for g_, a_ in ((.55, .3), (.7, 1.7))] if k < .10 and fq > 0 else None
    if g > .05: disk(b, (0, 0), 3.95, SKY, .6)
    if g > .05:
        for i in range(26): b.n_(); r = b.r.uniform(1.0, 3.7); a = b.r.uniform(0, 6.283) + an * 1.6; w = np.linspace(0, b.r.uniform(.5, 1.3), 10); b.put(np.stack([np.cos(a + w) * r * 1.1, np.sin(a + w) * r, np.zeros(10)], 1), b.r.uniform(.2, .55) * g, (WHT, BLU, WHT, YEL)[i % 4])
    c, n = math.cos(ro2) * sc, math.sin(ro2) * sc; M_ = np.array([[c, n], [-n, c]])
    fr = [np.array([(-W_, H_), (-W_ - .05, 0), (-W_, -H_)]) * (1 + .7 * (1 - fq)), np.array([(-W_, H_), (0, H_ + .05), (W_, H_), (W_ + .05, 0), (W_, -H_)]) * (1 + .7 * (1 - fq))]
    if fq > 0: stroke(b, mix(fr[0], FE[0], u) @ M_, .62 + .48 * u, RED, .06 + .12 * u); stroke(b, mix(fr[1], FE[1], u) @ M_, .62 + .48 * u, RED, .06 + .12 * u)
    if g > .05 and fq > .9: b.l([(-W_, -H_), (W_, -H_)], .62 * g, RED, 3, .06); [b.loop((x, -H_ - .05), .42, None, .22 * g, INK, 3, .06) for x in (-4.6, -3.2)]
    for i, m in enumerate((FE[2], FE[3])):                                    # 叶片：先胖后瘦
        a0 = (.98, 2.42)[i]; a = a0 + an; x = np.linspace(-1, 1, 24)[:, None]; bl = x * P2(a) * 3.55 * [1.08, 1.] + np.sin(x * math.pi) * .35 * P2(a + 1.571); q = mix(bl if P2(a0)[1] * (m[0] - m[-1])[1] < 0 else bl[::-1], m, u) @ M_; stroke(b, q, (1.75 * g + 1.08 * u), RED, .10)
        if g > .3: w = np.linspace(0, .5, 8); [b.put(np.stack([np.cos(a + s_ - w) * r * 1.08, np.sin(a + s_ - w) * r, np.zeros(8)], 1), .5 * g, RED) for s_ in (0, math.pi) for r in (3.1, 2.2, 1.4)]
    x = 1 + 1.8 * ss(-.02, .22, k); g2 = 1 - ss(.02, .20, k)                   # 网罩：刹住的时候崩开
    if g2 > .02:
        for r in (1.3, 2.35, 3.3): f.loop((0, 0), r * 1.08 * x, r * x, .13 * g2, INK, 2.4, .03, z=.5)
        for i in range(16): a = i * .3927 + .1; f.l([P2(a) * .8 * x * [1.08, 1], P2(a + .12) * 2.2 * x * [1.08, 1], P2(a) * 3.85 * x * [1.08, 1]], .11 * g2, INK, 1, .03)
        f.loop((0, 0), 4.0 * 1.08 * x, 3.9 * x, .34 * g2, INK, 3.4, .03, z=.5); disk(f, (0, 0), .72 * g2, YEL, .3); f.loop((0, 0), .8 * g2, None, .2 * g2, INK, 3, .05, z=.5)
    if k >= 0: burst(b, k, 4.6)
    for q in (7.55, 7.72): burst(b, t - q, 4.5, BLU, 22) if 0 <= t - q < .6 else None
    return b, f
def table8(t, e):
    b, f = table7(t, e); q = t - 8.92; s = Sk(97); disk(s, (0, 0), 1.62, YEL, .4); w = .05 + .15 * _s(q, .3)
    for i in range(12): s.n_(); a = i * .5236 + t * (3 + 7 * ss(8.92, 9.2, t)); u = np.linspace(0, 1, 9); r = 1.5 * np.exp(-u * 1.3); s.put(np.stack([np.cos(a + u * 1.6) * r, np.sin(a + u * 1.6) * r, np.zeros(9)], 1), .16, (ORG, WHT, ORG, RED)[i % 4])
    for L in 'PWCB': getattr(b, L).extend(getattr(s, L))
    f.loop((0, 0), 1.7 * (1 + .05 * wob(q, 30, .1)), None, .34, INK, 3.4, .04); return b, f
def head8(s, x, y, r, rot, skin, hc, kind, g, pf, z=0.):
    """低头的脑袋；pf 鼓腮帮子"""
    if pf <= .02: head7(s, x, y, r, rot, skin, hc, kind, g, z, (0, -.8)); return
    head7(s, x, y, r, rot, skin, hc, kind, 0., z, (0, -.8)); s.at(x, y, r, rot, z + .05); a = np.linspace(0, 6.283, 20, endpoint=False); s.scr(np.stack([np.cos(a) * .72, -.45 + np.sin(a) * .42], 1), skin, .22, .55, .3, 0, 0, .1); s.scr(np.stack([np.cos(a) * .72, -.45 + np.sin(a) * .42], 1), skin, .2, .7, 1.8, 0, 0, .1)
    for k in (-1, 1): s.spir((k * .62, -.40), (.24 + .10 * pf), .12, PNK, 3, .95, .1, .1, 0, k); s.loop((k * .62, -.40), .28 + .10 * pf, None, .07, RED, 2.2, .05)
    s.ell((0, -.62), .16, .17, INK, .12, .6, .3, 0); s.loop((0, -.62), .20, .21, .13, RED, 3, .06); s.at()
def soup8(t, e):
    """汤：转着转着静下来，映出一圈低头的人；一起吹"""
    b, f = Sk(101), Sk(102); q = 1 - ss(9.58, 9.72, t); a0 = (t - 9.41) * 8.5
    if q > .02:
        for i in range(54): b.n_(); a = 6.283 * i / 12 + b.r.normal() * .12 + a0 * (1 + .1 * (i % 5)); r0 = b.r.uniform(2, 12); u = np.linspace(0, 1, 16); r = np.maximum(r0 * np.exp(-u * b.r.uniform(.6, 1.2)), .3); b.put(np.stack([np.cos(a + u * 1.9) * r, np.sin(a + u * 1.9) * r, np.zeros(16)], 1), b.r.uniform(.2, .62) * np.linspace(1.2, .4, 8) * q, (ORG, WHT, ORG, RED, WHT, ORG, PNK)[i % 7])
    for i in range(5): r = ((t - 9.55) * 5 + i * 1.7) % 8.5; b.loop((0, 0), r * 1.35, r, .16 * (1 - q) * (1 - r / 9) + .002, (WHT, ORG)[i % 2], 2.2, .03)
    if t > 9.50:
        x = 1 - math.exp(-max(t - 9.56, 0) / .035) + .10 * wob(t - 9.60, 26, .10) * (t > 9.6); pf = ss(9.86, 9.95, t); k = t - 10.25; out_ = snap(k, 2.6, .6) if k > 0 else 0.; pf = pf * (1 - .55 * ss(0, .12, k)); n = 9
        for i in [k_ for k_ in range(n) if k_ % 2] + [k_ for k_ in range(n) if k_ % 2 == 0]:
            a = 6.283 * i / n + .35 + .03 * math.sin(t * 9 + i); r = 3.05 + .25 * (i % 2) + 5.5 * (1 - x) - .12 * pf * (k < 0) + 1.75 * out_; s = b if i % 2 else f; sk, hc, kd = HD7[i]; u = P2(a); rr = np.array([1.85, 1.]) * r; s.l([np.append(u * rr + u * 1.4, -.6), np.append(u * rr + u * 6., -.8)], 2.3, (BLU, RED, GRN, PNK, ORG, VIO, SKY, RED, BLU)[i], 3, .12)
            head8(s, rr[0] * u[0], rr[1] * u[1], 1.62 + .12 * math.sin(t * 13 + i * 2) + .06 * pf, a - 1.571 + .10 * math.sin(t * 11 + i * 1.7), sk, hc, kd, .55 + .45 * abs(math.sin(t * 14 + i * 1.3)), pf, .4 * (i % 3))
            if -.06 < k < .30:                                                # 一人一口气，全吹到当中
                for j in range(6): f.n_(); u_ = np.clip((k + .06) / .10 - f.r.uniform(0, .5) - np.linspace(0, .5, 8), 0, 1); p0, p1 = rr * u * .72, f.r.normal(size=2) * .9; f.put(np.column_stack([p0 + (p1 - p0) * u_[:, None], np.full(8, 1.2)]), f.r.uniform(.08, .22) * (1 - ss(.10, .30, k)) + .002, (WHT, SKY, WHT)[j % 3])
        if k > -.03:
            g = min(max((k + .03) / .05, .01), 1); sc = g * (1 + .30 * wob(max(k - .02, 0), 26, .07)); s2 = Sk(705)
            for m in CH_: stroke(s2, m * sc, .100 * 9.6 * sc, RED, .17)
            for L in 'PWCB': getattr(f, L).extend(getattr(s2, L))
            burst(f, max(k, 0), 4.6, WHT)
    return b, f
#  哪一声、画什么、底色、涂的方向、往哪儿钻、那儿本来露出多大一块（0＝看不见，是撞进红色里）
LAY = [(2.786, mouth7, PNK, .3, (.10, .95), 2.0), (3.94, eye8, INK, -.5, (0, 0), 2.1), (4.16, hands7, INK, .9, (0, 0), 2.2), (4.49, pinda, YEL, .35, tuple(XD), 0),
       (5.51, blow8, RED, -.6, (0, -2.05), 1.5), (6.68, fanfeng, WHT, -.35, tuple(XF), 0), (8.24, table8, RED, .6, (0, 0), 0), (9.41, soup8, YEL, -.8, tuple(KOU), 0), (10.965, None, YEL, .4, (0, 0), 0)]
HL = [q[0] - EARLY for q in LAY]; HL[0] = 2.786
UNDER = {3: INK, 5: INK}                                                     # 刚冲进来的时候，底下还是上一层那个黑
def cam8(t):
    i = max(k for k in range(len(HL)) if t >= HL[k]); e = t - HL[i]; T = (HL[i + 1] if i + 1 < len(HL) else 11.6) - HL[i]; g = math.exp(-e / TAU) if i else 0.; word_ = max(t - {3: 4.83, 5: 7.39, 7: 10.28}.get(i, 99), 0); cr = 2.4 * min(e / min(T, 1.1), 1) ** .8 * (1 - ss(0, .10, word_)); d = 12.9 + 47 * g - cr - .9 * word_; o = -np.array(LAY[i - 1][4] if i else (0, 0)) * GAP / 12 * g
    if i == 5: d += 5.5 * (1 - ss(6.80, 6.865, t))                             # 风扇：6.68 先看见整台，6.88 贴上去
    x = _in(t, HL[i + 1] - PRE, HL[i + 1], 1.8) if i + 1 < len(HL) else 0.; d = d * (1 - x) + .5 * x; o = o + np.array(LAY[i][4]) * x ** .5
    for q, a in ((3.455, .10), (6.19, .10), (7.03, .06), (7.55, .05), (7.72, .05), (8.92, .12), (9.61, .08), (9.95, .12)): d *= 1 - a * _s(t - q, .08) * (HL[i] < q)
    return i, d, o, e
def layer8(R, t, i, d, o, tick, depth=0):
    h, fn, bg, ang, hc, hr = LAY[i]
    if fn is None: return
    e = max(t - HL[i], 0.); eye = Eye(o[0], o[1], d); b, f = fn(t if i in (1,) else max(t, h - EARLY), e); b, f = [q.out() if q.P else None for q in (b, f)]; sc = 12 / d
    if b: draw(R, b, eye, tick + i * 3, .030 if depth == 0 else .02)
    if hr and depth < 2:                                                     # 本来就在里头的东西
        c = (np.array(hc) - o) * sc; r = hr * sc; n0 = len(R.S)
        if r > .4 and t > 3.06: layer8(R, t, i + 1, d + GAP, o - np.array(hc) * (12 + GAP) / 12, tick, depth + 1); clipd(R, n0, c, r) if r < 13 else None
    if f: draw(R, f, eye, tick + i * 3 + 1, .030 if depth == 0 else .02)
def tunnel8(R, t):
    tick = int(t * 12 + 1e-6); i, d, o, e = cam8(t); R.bg = LAY[i][2]; und = i in UNDER and e < (.22 if i == 3 else .72); R.bg = UNDER[i] if und else R.bg; ground(R, R.bg, 1, LAY[i][3], 39 + i, .66, .80); sh = np.random.default_rng(int(t * 60)).normal(size=2) * .16 * math.exp(-e / .06); layer8(R, t, i, d, o + sh, tick)
    if i: rush(R, t, i, d, o, e, tick)
    return (0, 0, 1, 0), R.bg
def intro8(R, t):
    """镜头冲到他嘴跟前。就是他自己那张嘴，脸一下憋红"""
    if t < 2.55: return O.intro(R, t)
    x = float(np.clip((t - 2.55) / (2.775 - 2.55), 0, 1)); g = ss(2.55, 2.70, t); rr = FR * (.10 + .50 * g); k0 = rr * 1.003 / 7.2; k1 = 12 / 12.9; k = math.exp(math.log(k0) + (math.log(k1) - math.log(k0)) * x ** 2.3); z = k * 7.2 / rr; m = 1.003 * MC * (1 - ss(0, 1, x ** 1.3)); c = MC - m / z; O.page(R, [], t, (0, 0, 1, 0), O.PAP); O.oneline5(R, 2.75); n0 = len(R.S)
    p = ss(2.70, 2.775, t)
    if p > 0: s = Sk(6); s.scr([(-8.8, -5.2), (8.8, -5.2), (8.8, 5.2), (-8.8, 5.2)], PNK, .66, .80, .3, .1, 0, .3, 7); n = max(int(p * len(s.P)), 1); D = tuple(q[:n] for q in s.out()); draw(R, (D[0] / z + np.array([*c, 0]), D[1] / z, D[2], D[3]), Eye(), 0, .0)
    b, f = mouth7(2.80, 9.); q = k / z
    for D in (b.out(), f.out()): draw(R, (D[0] * q + np.array([*MC, 0]), D[1] * q, D[2], D[3] * q), Eye(), int(t * 12), .02)
    return (c[0], c[1], z, 0), O.PAP
def floor8(R, t):
    """黄的就是地。他从我们头顶掉下去"""
    e = t - 10.965 + EARLY; x = float(np.clip(e / (11.645 - 10.965 + EARLY), 0, 1)); z = O6.Z6 * (.80 + .20 * x); cam = (0, 0, z, 0.); R.bg = O.PAP; O.page(R, [], t, (0, 0, 1, 0), O.PAP); O.disc(R); O.ringkids(R, t, O6.T6, (0, 0)); R.bg = O.YEL5
    y = ss(0, .16, e); r = O.hang(t); q = 1 - x; sc = (.82 + 4.4 * q ** 1.5) / z; tl = -1.1 * q * math.sin(t * 5); p = np.array([.4 * math.sin(t * 6) * q, -1.02 - 1.2 * q + 8.5 * (1 - y)]) / z; P = O.put(r, p, (math.sin(tl), math.cos(tl)), sc); V = np.zeros((12, 2)); V[O.HEAD] = [0, 14]; O.slackline(R, P[O.HL], t, 0., .155 / z * O6.Z6 * (1 + q), end=np.array([-8.6, 5.6]) / z); O.kid(R, P, V, O.HSTY, sc, 'scream', (0, -.8), .95, 0, 1.35, stool=False, hs=1.1, fist='L', turn=0., blink=False); return cam, O.PAP
def open8(R, t): return intro8(R, t) if t < HL[0] else tunnel8(R, t) if t < HL[-1] else floor8(R, t) if t < 11.645 else O6.land6(R, t) if t < 14.62 else O.blow5(R, t)
