# -*- coding: utf-8 -*-
"""198.30–220.97 秒，第五遍的后半个结尾之前。
198.30 天上那三个大字一笔一笔收回去，他被一路拽回她手里。鼓一响，还是头一张画。
199.28 众人围观：一根根手指头从纸边上杵进来，全指着那两只手。谁也没碰他。
207.62 松手：他自己把手抽出来。线绷直，断了，剩一截在他拳头里。
208.70 一人一支蜡笔给他上色：衣服、裤子、脸、缺的那只鞋、黑边、两团腮红。唱到句尾，那张笑嘴是他自己画的。
211.95 鼓响一下，脸凑近一点。都在等。
214.08 他念出第一个字。没人应。又一声。第三声，跟他们一模一样。
215.86 天是蓝的，地是黄的，一个个从镜头上头蹦过去，他在里头。
218.07 天上又掉下来一个。最后一把凳子，是他抢的。"""
from lib import *; from act import *; from deep import *; from p1 import hermite, Z3
import open5; from open5 import *; from open5 import _a; from o1 import crayon; from who4 import bigface; from photo5 import stub5
from last5 import ME5, NEW, SIT5, headback, tail, fade, ang, openhand, drawhand
C38, C39, C40, C41, C42, C43 = ([c[1] for c in CH(i)] for i in range(38, 44))
# ================= 倒回去 =================
# 先把“大风吹”三个字完整亮出来，再一个字一个字收回去，最后收到她手心里
RW5 = [(197.44, 10.93), (197.60, 10.80), (197.95, 10.35), (198.32, 8.30), (198.47, 7.60), (198.72, 5.70), (198.95, 4.10), (199.05, 3.45), (199.15, 2.79)]
CR5 = [(197.44, 38.5, 0, 8.2, 15., 12), (197.62, 23.5, 0, 7.4, 36., 12), (198.00, 23.0, 0, 7.3, 35.5, 12), (198.47, 18.5, 0, 7.3, 33., 12), (198.75, 12., 0, 6.6, 27., 12), (198.95, 4.2, 0, 2.6, 18.5, 12), (199.07, .1, 0, .1, 12.4, 12), (199.16, 0, 0, 0, 12, 12)]
def back5(R, t):
    ts = float(np.interp(t, [q[0] for q in RW5], [q[1] for q in RW5])); v = hermite(CR5, t); k = kick(t, .05) + .7 * snare(t, .05); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * k * v[3] / 14; return fly5(R, ts, Cam3(v[:3] + sh, v[3] * (1 - .03 * k), 1.5708, 0, 0, v[4]), 195.40 - (t - 195.40) * 1.6)
# ================= 千夫所指 =================
def cap5(R, a, b, r, c, ink=INK, w=.07):
    """一节圆头的东西：手指头"""
    a, b = np.asarray(a, float), np.asarray(b, float); R.line([a, b], 2 * r + 2 * w, ink, 1.2); R.line([a, b], 2 * r, c, 1.35)
SLV = {0: ('#0A5BFF', 'bars'), 1: ('#FF7A00', 'dots'), 2: ('#00A862', None), 3: ('#B026FF', None), 4: ('#FF4FA0', None), 5: ('#00B8D9', 'bars'), 6: ('#7BD100', 'plaid'), 9: ('#00C2B8', 'zig'), 13: ('#FF7A00', None), 14: ('#FF5FA8', 'dots'), 12: ('#8EE000', 'dots'), 11: ('#9A3BFF', 'bars')}
def sleeve(R, at, a, i, s, far):
    """袖子：顺着胳膊一把一把涂出来的，涂不满，也涂出去"""
    from scrawl import Sk, Eye, draw
    col, pat = SLV[i]; S_ = Sk(500 + i); q = [at(2.05, -.50), at(4.5, -.86), at(far, -1.75), at(far, 1.75), at(4.5, .86), at(2.05, .50)]; S_.scr(q, col, .40 * s, .74, a, .30, 0, .45, 5); S_.scr(q, col, .30 * s, 1.5, a + .12, .10, 0, .3, 5); hw = lambda x: .50 + (x - 2.05) * .14
    if pat == 'bars': [S_.l([at(x, -hw(x) * 1.05), at(x + .10, 0), at(x - .04, hw(x) * 1.05)], .28 * s, '#FFFFFF', 1, .05 * s) for x in np.arange(2.95, far, 1.05)]
    elif pat == 'dots': [S_.spir(at(x, y * hw(x) * 1.3), .15 * s, .13 * s, '#FFFFFF', 1.8) for j, x in enumerate(np.arange(2.9, far, .80)) for y in ((-.45, .45) if j % 2 else (.02,))]
    elif pat == 'zig': S_.l(np.array([at(x, (.55 if j % 2 else -.55) * hw(x)) for j, x in enumerate(np.arange(2.6, far, .5))]), .16 * s, '#FFE100', 2, .06 * s, False)
    elif pat == 'plaid': [S_.l([at(x, -hw(x)), at(x, hw(x))], .12 * s, '#0B7A53', 1, .05 * s) for x in np.arange(2.7, far, .8)]; [S_.l([at(2.15, y), at(far, y * 2.6)], .12 * s, '#0B7A53', 1, .06 * s) for y in (-.25, .25)]
    for z in (q[:3], q[3:]): S_.l(z, .13 * s, INK, 2, .07 * s)
    draw(R, S_.out(), Eye(), int(getattr(R, 'now', 0) * 12 + 1e-6), .020)
def pointer(R, tip, a, i, s=1., sd=1, far=11., bend=0.):
    """一只指着的手，袖子从画外头伸进来。tip 指尖；a 从指尖往胳膊那头的方向；sd 大拇指在哪边"""
    col = SLV[i][0]; sk = STY[i][2]; u = P2(a); v = np.array([-u[1], u[0]]) * sd; at = lambda x, y: np.asarray(tip, float) + (u * x + v * (y + bend * max(x - 2.2, 0) ** 2 * .02)) * s; w = .075 * s; sleeve(R, at, a, i, s, far)
    R.line([at(1.70, 0), at(2.25, 0)], .74 * s, INK, 1.2); R.line([at(1.66, 0), at(2.25, 0)], .60 * s, sk, 1.35); R.line([at(2.12, -.52), at(2.12, .52)], w * 3.4, INK, 1.2); R.line([at(2.12, -.50), at(2.12, .50)], w * 1.7, col, 1.3)
    e = ell(at(1.42, -.06), .50 * s, .47 * s, u, 16); R.line(np.vstack([e, e[:1]]), w * 1.8, INK, 1.2); cap5(R, at(1.30, .20), at(.16, .20), .165 * s, sk, w=w * .9); R.fill(e, sk, w=.20 * s, gap=.45, pr=1.35, ov=0)
    for k, y in enumerate((-.10, -.33, -.52)): cap5(R, at(1.02 + .05 * k, y), at(1.36, y), (.135, .13, .11)[k] * s, sk, w=w * .75)
    cap5(R, at(1.62, .30), at(1.10, .40), .125 * s, sk, w=w * .8); R.line([at(1.45, .05), at(1.50, .22)], w * .8, INK, 1.1)
    R.line(smooth([at(.15, .30), at(.05, .24), at(.05, .16), at(.14, .10)], 4), w * .7, INK, 1.)                                     # 指甲
HB5 = np.array([-.15, .95])                                                 # 两只手在哪
#  什么时候杵进来、指尖停在哪、从哪个方向来、谁、大拇指哪边
_AD = np.array([(-1.2, 4.0), (-.9, 4.3), (-.6, 4.8), (-.25, 4.9), (0, 4.75), (.30, 4.75), (.55, 4.5), (.85, 3.85), (1.15, 2.95), (1.45, 2.35), (1.75, 2.2), (2.0, 2.35), (2.6, 2.2), (2.9, 2.05), (3.3, 2.1), (3.6, 1.9), (4.0, 1.9), (4.45, 2.7), (5.1, 4.0)])
_OR = [(1, .10), (2, 1.45), (3, -.60), (4, .80), (5, -.22), (6, 1.86), (7, .46), (8, 3.02), (9, 1.14), (9.5, -.44), (10, .27), (11, 2.74), (11.5, -.05), (12, .63), (13, 1.64), (13.5, -.78), (14, .98), (15, 1.80), (15.5, .18), (16, 1.30), (17, -.33), (18, 2.88), (18.5, .55), (19, 1.98), (19.5, .02), (20, -.55), (21, .72), (21.5, -.15), (21.8, 3.34), (22, 3.62), (22.5, 1.54), (23, 4.02), (23.5, -1.0), (24, 4.5), (24.5, .36)]
_WH = [0, 1, 13, 2, 3, 4, 6, 5, 11, 1, 14, 9, 6, 13, 0, 2, 12, 4, 3, 5, 1, 11, 9, 14, 0, 6, 13, 2, 4, 1, 3, 5, 12, 9, 11]
# 每一拍杵进来一根，越往后越密：什么时候、指尖停在哪、从哪个方向来、谁、大拇指哪边
PNT = [(199.15 + n * BEAT, tuple(HB5 + P2(a) * (float(np.interp(a, _AD[:, 0], _AD[:, 1])) + .35 * ((k * .618) % 1) + .25 * (k > 14))), a, _WH[k], 1 if k % 2 else -1) for k, (n, a) in enumerate(_OR)]
def lean5(t):
    """每杵进来一根，他就往那边的反方向躲一下"""
    v = np.zeros(2)
    for q, p, a, i, sd in PNT:
        e = t - q
        if 0 < e < .7: v -= P2(a) * [1, .45] * .34 * math.exp(-e / .11) * math.cos(e * 22) * min(e / .02, 1)
    return v
def one5(t): q = np.array(ONE, float); w = np.exp(-((q[:, 0] - 1.95) / 1.5) ** 2) * np.clip((q[:, 1] + 3.4) / 3.6, 0, 1.3); return q + w[:, None] * lean5(t)
def pun5(t): return max([math.exp(-(t - q) / .09) * min((t - q) / .02, 1) for q, *_ in PNT if 0 <= t - q < .8] or [0.])
KB5 = [(q, v) for q, v in K if v > .7]
def jab(t, j): return min((kick(t, .085) if j % 2 else snare(t, .085)) * 1.0 + .35 * (snare(t, .085) if j % 2 else kick(t, .085)), 1.2)      # 一声咚一半人指，一声哒另一半人指
Z5 = [(199.10, 0, 0, 1.), (199.3, 0, 0, 1.02), (201.4, .10, .05, 1.06), (203.2, .35, .28, 1.18), (205.5, .55, .55, 1.36), (207.0, .70, .72, 1.70), (207.6, .75, .72, 1.86), (208.05, .80, .40, 1.72), (208.40, .95, .05, 1.55), (208.85, 1.95, -.12, 1.03), (211.9, 1.95, -.10, 1.05)]
def camP(t):
    v = hermite(Z5, t); k = kick(t, .07) + .6 * snare(t, .05); s = shake(None, t, .028, v[2]); g = (1 - ss(207.3, 207.7, t)); n = int((t - 199.15) / BEAT + 1e-6); return (v[0] + s[0], v[1] + s[1], v[2] * (1 + .016 * k + .060 * pun5(t) * g), .045 * (1 if n % 2 else -1) * pun5(t) * g)
def dots(R, t):
    """头一张画里的那张脸：两个点一道弯。眼睛一根手指头一根手指头地看过去，弯慢慢直了"""
    c, r = O0 + np.array([0, 2.0]) * S0 + lean5(t) * 1.2, .62 * S0 * 1.1; at = lambda x, y: c + np.array([x, y]) * r; L = [q for q in PNT if q[0] <= t]; lk = np.zeros(2)
    if L: q0, p, a, i, sd = L[-1]; d = np.array(p) + P2(a) * 1.0 - c; d = d / np.linalg.norm(d); pv = np.zeros(2) if len(L) < 2 else (lambda z: z / np.linalg.norm(z))(np.array(L[-2][1]) + P2(L[-2][2]) - c); e = ss(q0 + .03, q0 + .12, t); lk = pv * (1 - e) + d * e
    if t > 206.95: e = ss(206.95, 207.1, t); d = HB5 - c; lk = lk * (1 - e) + d / np.linalg.norm(d) * e
    m = 1 - ss(200.4, 202.6, t) - .75 * ss(203.6, 206.4, t); jit_ = .02 * math.sin(t * 47) * ss(204.5, 206.5, t); ey = 1 + .25 * ss(201.5, 204, t)
    for x in (-.36, .36): p = at(x + lk[0] * .16, .12 + lk[1] * .15); R.line([p, p + [.004, .04]], .30 * ey, RED, 1.3) if not (201.28 < t < 201.34 or 204.98 < t < 205.04) else R.line([p - [.15, 0], p + [.15, 0]], .12, RED, 1.2)
    W = .38 - .08 * (1 - max(m, 0)); R.line(smooth([at(-W + jit_, -.42 + .12 * m), at(-.12, -.42 - .09 * m + jit_), at(.14, -.42 - .09 * m - jit_), at(W + jit_, -.42 + .13 * m)], 6), .15, RED, 1.2)
W5 = {38: [(-6.35, -1.2, 2.9), (-4.0, -1.5, 2.9), (-1.75, -1.35, 2.8)], 39: [(-6.45, -.95, 2.55), (-4.35, -.85, 2.55), (-2.25, -.95, 2.55), (-5.5, -3.0, 2.4), (-3.3, -2.95, 2.4)], 40: [(-6.6, -.95, 2.25), (-4.8, -.95, 2.25), (-3.1, -1.1, 2.2), (-6.3, -3.0, 2.35), (-4.2, -2.95, 2.35), None], 41: [(-6.5, -2.5, 2.8), (-4.2, -2.7, 2.8), (-2.0, -2.5, 2.8)]}
def lyr(R, li, t, cam, off=None, c=INK, sz=1.):
    """写在左下角那块白的上头；换下一句就甩走"""
    from cry9 import word
    x, y, z, _ = cam
    for j, (ch, q, b) in enumerate(CH(li)):
        if W5[li][j] is None: continue
        X, Y, s = W5[li][j]; word(R, t, int(t * 12 + 1e-6), ch, q + .06, off or 999, X, Y, s * sz, c, .07 * math.sin(j * 2.6 + li), (-10, -3.5), 300 + li * 7 + j, pun5(t), .03 * math.sin(t * 9 + j), (-9, 2), zc=z, oc=(x, y))
def finger5(R, tip, a, i, s, sd, t):
    """一只指着的手：一把颜色涂出来的，跟高潮里缠他的胳膊是同一种线"""
    from scrawl import Sk, Eye, draw
    col, pat = SLV[i]; u = P2(a); v = np.array([-u[1], u[0]]) * sd; at = lambda x, y: np.asarray(tip, float) + (u * x + v * y) * s; S_ = Sk(520 + i)
    fin = [at(0, .02), at(.9, .0), at(1.7, .10), at(2.6, .10)]; hull = [at(2.15, -.78), at(2.05, .30), at(2.35, .66), at(3.0, .62), at(5, 1.0), at(14, 2.2), at(14, -2.2), at(5, -1.0), at(3.0, -.70), at(2.5, -.86)]
    S_.l(fin, .78 * s, '#FFFFFF', 1, 0); S_.l([at(2.5, -.08), at(5, 0), at(14, 0)], np.array([1.9, 2.4, 4.8]) * s, '#FFFFFF', 1, 0, False)      # 垫一层白，跟后头的分开
    S_.scr(hull, col, .34 * s, .62, a + 1.25, -.05, 0, .12, 5); S_.scr([at(3.2, -.7), at(3.2, .7), at(14, 2.2), at(14, -2.2)], col, .36 * s, .8, a + .10, .0, 0, .3, 5); S_.l(fin, .44 * s, col, 3, .05 * s); S_.l([at(.16, .16), at(.02, .02), at(.16, -.13)], .07 * s, INK, 1, .01 * s)
    for k, y in enumerate((-.22, -.48, -.72)): S_.l([at(2.7, y + .05), at(1.98 + .09 * k, y + .04), at(1.94 + .09 * k, y - .12), at(2.6, y - .15)], .17 * s, col, 2, .02 * s); S_.l([at(2.75, y - .02), at(2.2, y + .10), at(1.86 + .09 * k, y - .02), at(1.98 + .09 * k, y - .17), at(2.5, y - .15)], .06 * s, INK, 1, .015 * s)
    S_.l([at(3.0, .52), at(2.3, .64), at(1.75, .46)], .30 * s, col, 2, .03 * s); S_.l([at(2.8, .72), at(2.2, .82), at(1.62, .56), at(1.72, .33), at(2.4, .42)], .06 * s, INK, 1, .015 * s)
    if pat == 'bars': [S_.l([at(x, -.62 - (x - 2) * .13), at(x + .1, 0), at(x, .62 + (x - 2) * .13)], .24 * s, '#FFFFFF', 1, .05 * s) for x in np.arange(3.1, 13, 1.0)]
    elif pat == 'dots': [S_.spir(at(x, y), .15 * s, .13 * s, '#FFFFFF', 1.8) for j, x in enumerate(np.arange(3.0, 13, .8)) for y in ((-.42, .42) if j % 2 else (.02,))]
    elif pat == 'zig': S_.l([at(x, .5 if j % 2 else -.5) for j, x in enumerate(np.arange(2.8, 13, .5))], .16 * s, '#FFE100', 2, .06 * s, False)
    elif pat == 'plaid': [S_.l([at(x, -.8), at(x, .8)], .12 * s, '#0B7A53', 1, .05 * s) for x in np.arange(3, 13, .8)]
    draw(R, S_.out(), Eye(), int(t * 12 + 1e-6) + i, .024)
def arms5(R, t, cam):
    out_ = ss(207.70, 208.30, t)
    for j, (q, p, a, i, sd) in enumerate(PNT):
        e = t - q + .05
        if e <= 0 or out_ >= 1: continue
        k = snap(e, 3.8, .5); w = 6.5 * (1 - k) - .115 * np.linalg.norm(np.array(p) - HB5) * jab(t, j) * (e > .2) + .05 * math.sin(t * 5 + j) + 9 * out_ ** 1.6 - .20 * ss(205.5, 207.4, t); p = HB5 + (np.array(p) - HB5) * cam[2] ** -.42 + P2(a) * w; finger5(R, p, a + .03 * math.sin(t * 3 + j * 2), i, 1.22, sd, t)
def point5(R, t):
    cam = camP(t); R.bg = PAP; page(R, [], t, cam, PAP); arms5(R, t, cam); wb = .012 + .02 * ss(204, 207, t); O_ = one5(t); R.fill(O_, PAP, w=.5, gap=.5, pr=1.2, ov=0, ang=.7, seed=.3); R.line(O_, .20, RED, 1.2, jit=wb, seed=.31, h=1.25); dots(R, t); lyr(R, 38, t, cam, 201.36); lyr(R, 39, t, cam, 203.08); lyr(R, 40, t, cam, 206.56)
    return cam, PAP
# ================= 松手：他自己把手抽出来 =================
def lerpc(a, b, k): return rgb(a) * (1 - k) + rgb(b) * k
def pull_hand(t):
    """他的拳头在哪（页面）"""
    K_ = [(207.60, *H0), (207.72, *(H0 + [.10, -.12])), (207.82, *(H0 + [.16, -.20])), (207.92, .30, .20), (208.02, .75, -.75), (208.14, .95, -1.05), (208.28, .92, -1.0), (208.37, 1.22, -1.62), (208.46, .95, -1.05), (208.60, 1.40, -1.30), (208.75, 1.42, -1.30)]; return hermite(K_, t)
SNAP = 208.37
def letgo(R, t):
    cam = camP(t); R.bg = PAP; page(R, [], t, cam, PAP); arms5(R, t, cam); lyr(R, 41, t, cam, 208.62, c=RED)
    h = pull_hand(t); e = t - SNAP; r = STAND.copy() + idle(t) * .3; tug = ss(207.86, 208.0, t) * (1 - ss(SNAP, SNAP + .1, t)); bk = math.exp(-max(e, 0) / .10) * (e > 0); r[HEAD] += [.16 * tug + .20 * bk, -.05 * tug]; r[CHEST, 0] += .10 * tug + .12 * bk; r[HIP, 0] -= .06 * tug; r[FL] += [-.22 * tug, 0]; r[KL] += [-.12 * tug, .02]; P = put(r, O0, (0, 1), S0); P[HL] = h; el = P[CHEST] + np.array([-.55, .02]) * S0; P[EL] = (P[CHEST] + h) / 2 * (1 - ss(207.9, 208.6, t)) + el * ss(207.9, 208.6, t) + np.array([0, -.12]) * S0
    lk = nrm(h - P[HEAD]) if t < 208.5 else np.array([-.4, -.8]); V = np.zeros((12, 2)); V[HEAD] = [10 * bk, 0]
    # 她的手
    if t < 207.90: R.fill(ARMP, PAP, w=.42, gap=.5, pr=1.25, ov=0, ang=.8, seed=.3)
    kid(R, P, V, HSTY, S0, 'flat' if t < 208.0 else 'scream', lk, .30 * tug + .35 * bk, 0, 1.35 + .15 * tug, stool=False, hs=1.1, fist='L', turn=-.35 * (1 - ss(208.4, 208.6, t)), blink=False)
    if t < 207.90: R.fill(ARMP, PAP, w=.42, gap=.5, pr=1.25, ov=0, ang=.8, seed=.3); R.line(smooth(ARM_IN + [_a(2.12, .04)] + FING[:1], 7), .20, RED, 1.2, seed=.31, h=1.25, jit=.01); R.line(ARMF, .20, RED, 1.2, seed=.33, h=1.25, jit=.01)
    else:
        b = .20 * math.exp(-(t - 207.90) / .12) - .35 * bk - 9.5 * ss(SNAP + .02, SNAP + .40, t) ** 1.5; drawhand(R, openhand(b, .04 * math.sin(t * 9), 0.)); f = np.array(_a(1.95 + b, .10))
        if e < 0: u = np.linspace(0, 1, 26)[:, None]; d = h - f; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6); R.line(f + d * u + n * np.sin(u * 9 + t * 70) * .05 * np.sin(u * np.pi) + np.array([0, -.35 * (1 - ss(207.92, 208.02, t))]) * np.sin(u * np.pi), .155, RED, 1.25, seed=.31, h=1.2)
        else:                                                               # 断了：她那头弹回去
            x = np.linspace(0, 1, 16); R.line(f + np.stack([x * 1.5 * math.cos(-.9 + e * 9), x * 1.5 * math.sin(-.9 + e * 9) + .18 * np.sin(x * 8 - t * 50)], 1), .155, RED, 1.25, seed=.31)
    if e >= 0: whip(R, h, t, e)
    knuck(R, h, h - P[EL], S0, .085 * S0, HSTY[2], HSTY[5]) if t > 207.90 else None; crumbs(R, h * .6 + np.array(_a(1.9, 0)) * .4, e, 1.5, RED, 4) if 0 < e < .4 else None
    return cam, PAP
def nrm(v): return np.asarray(v, float) / (np.linalg.norm(v) + 1e-9)
def whip(R, h, t, e, s=S0):
    """他手里剩的一截，甩一下，垂下来"""
    x = np.linspace(0, 1, 16); q = math.exp(-e / .16); a = -math.pi / 2 * (1 - q) + 2.4 * q + .5 * q * math.sin(e * 40); R.line(np.asarray(h) + np.stack([np.cos(a + .5 * np.sin(x * 4 + e * 6) * x), np.sin(a + .5 * np.sin(x * 4 + e * 6) * x)], 1) * x[:, None] * 1.02 * s, .10 * s, RED, 1.25, seed=.31)
# ================= 一人一支蜡笔 =================
def zig(x0, x1, y0, y1, n, a=0., seed=1):
    """来回涂：涂得有点出格"""
    r = np.random.default_rng(seed); y = np.linspace(y1, y0, n); c = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); q = np.array([((x1 if i % 2 else x0) + r.normal() * .07, y[i] + r.normal() * .03) for i in range(n)]) - c; ca, sa = math.cos(a), math.sin(a); return smooth(np.stack([q[:, 0] * ca - q[:, 1] * sa, q[:, 0] * sa + q[:, 1] * ca], 1) + c, 5)
TC = dict(shirt=208.70, pants=208.98, skin=209.32, shoe=209.68, ink=210.02, rouge=211.03, grin=211.43)
SKN = ME5[2]
#  哪一块、从几点涂到几点、怎么涂、什么颜色、笔多粗、谁的手、笔往哪边斜、胳膊从哪边来
JOB = [('shirt', 208.68, 208.96, zig(-.72, .74, .20, 1.22, 9, .18, 1), ME5[0], .20, 4, .75, (8.5, 1.6)), ('pants', 208.96, 209.24, zig(-.46, .48, -.60, .40, 8, -.2, 2), ME5[1], .17, 6, 2.5, (-8.5, -2.4)), ('skin', 209.30, 209.62, zig(-.74, .76, 1.36, 2.66, 10, .25, 3), SKN, .21, 13, .9, (8.6, 3.2)), ('shoe', 209.66, 209.92, zig(-.52, -.06, -.80, -.58, 5, 0, 4), RED, .12, 9, 3.9, (-6.5, -7.))]
def tob(p): return O0 + np.asarray(p, float) * S0
def grip5(R, p, a, col, i, frm, s=1.):
    """一只攥着蜡笔的手。p 笔尖，a 笔身，frm 胳膊从屏幕哪儿来（页面坐标）"""
    crayon(R, p, a, col, .60 * s); c = np.asarray(p, float) + P2(a) * 1.42 * s; d = np.asarray(frm, float) - c; b = math.atan2(d[1], d[0]); u = P2(b); v = np.array([-u[1], u[0]]); at = lambda x, y: c + (u * (x - 1.42) + v * y) * s; sk = STY[i][2]; w = .075 * s; sleeve(R, at, b, i, s, 11.); R.line([at(1.70, 0), at(2.25, 0)], .74 * s, INK, 1.2); R.line([at(1.66, 0), at(2.25, 0)], .60 * s, sk, 1.35); R.line([at(2.12, -.52), at(2.12, .52)], w * 3.4, INK, 1.2); R.line([at(2.12, -.50), at(2.12, .50)], w * 1.7, SLV[i][0], 1.3); e = ell(c, .50 * s, .47 * s, u, 16); R.line(np.vstack([e, e[:1]]), w * 1.8, INK, 1.2); R.fill(e, sk, w=.20 * s, gap=.45, pr=1.35, ov=0); ua = P2(a); va = np.array([-ua[1], ua[0]])
    for k in range(4): z = c + ua * (-.34 + .22 * k) * s; cap5(R, z - va * .26 * s, z + va * .24 * s, .10 * s, sk, w=w * .75)
def styP(t):
    """涂到哪儿了：→ 样式"""
    d = lambda k, n: t > next(q for q in JOB if q[0] == k)[2] - .02 if n is None else t > n; x = ('band',) + (() if d('shoe', None) else ('bare',)) + (('cheek',) if t > 211.26 else ()); return (ME5[0] if d('shirt', None) else '#FFFFFF', ME5[1] if d('pants', None) else HSTY[1], SKN if d('skin', None) else HSTY[2], ME5[3], 0), dict(ME_, x=x, pat='bars' if t > 210.52 else 'none', shoe='#E3182D')
def poseP(t):
    r = STAND + idle(t) * .4; r[HL], r[EL] = [-.34, 1.00], [-.80, .68]; hd = ''
    for q, dx in ((208.70, -.10), (208.98, .09), (209.32, -.12), (209.68, .06)): e = t - q; z = math.exp(-e / .10) * math.cos(e * 30) * (e > 0); r[[HEAD, CHEST, HL, EL, HR, ER], 0] += dx * z * np.array([1.2, .8, .8, .8, .8, .8])
    r[HEAD] += np.random.default_rng(int(t * 24)).normal(size=2) * .02 * (t < 210.0); q = ss(211.30, 211.42, t) * (1 - ss(211.86, 212.05, t)); m = ss(211.43, 211.74, t); tip = np.array([-.42 + .84 * m, 1.72 - .16 * math.sin(math.pi * m)]); r[HR] = r[HR] * (1 - q) + (tip + [.34, -.40]) * q; r[ER] = r[ER] * (1 - q) + np.array([.98, .92]) * q; bh = ss(211.66, 211.92, t); r[HL] = r[HL] * (1 - bh) + np.array([-.04, .60]) * bh + np.array([-.45, 0]) * math.sin(math.pi * bh); r[EL] = r[EL] * (1 - bh) + np.array([-.72, .70]) * bh; hd = 'L' if bh > .55 else ''; return r, hd, tip, q
def heroP(R, t, md, lk, gp, eye, turn=None, blink=False, r=None, hd=None):
    r0, h0, tip, q = poseP(t); r = r0 if r is None else r; hd = h0 if hd is None else hd; P = put(r, O0, (0, 1), S0); st, who = styP(t)
    def go(ink): kid(R, P, np.zeros((12, 2)), Sty((*st, ink), who), S0, md, lk, gp, 0, eye, stool=False, hs=1.08, fist='L', hide=hd, turn=turn, blink=blink)
    if t < TC['ink']: go(HSTY[5])
    elif t > 211.0: go(INK)
    else:                                                                   # 黑边：绕着他描一圈，描到哪黑到哪
        sd = int(R.rng.integers(1 << 30)); n0 = len(R.S); R.rng = np.random.default_rng(sd); go(HSTY[5]); A = R.S[n0:]; del R.S[n0:]; R.rng = np.random.default_rng(sd); go(INK); B = R.S[n0:]; del R.S[n0:]; c = tob((0, .95)); lim = (t - TC['ink']) / .95 * 2 * math.pi
        for a, b in zip(A, B):
            if len(a) != len(b): R.S.append(b); continue
            m = (a[:, 0:2] + a[:, 2:4]) / 2 - c; an = (math.pi / 2 - np.arctan2(m[:, 1], m[:, 0] * 1.6)) % (2 * math.pi); R.S.append(np.where((an < lim)[:, None], b, a))
    if hd == '': tail(R, P[HL], S0, 0, t, 0., .72); knuck(R, P[HL], P[HL] - P[EL], S0, .085 * S0, st[2], HSTY[5] if t < 210.9 else INK)
    return P, tip, q
def row42(R, t, cam):
    """众人起哄：是他在说。头一个字还是红的，说到最后一个，黑了"""
    x, y, z, _ = cam
    for j, (ch, q, b) in enumerate(CH(42)):
        if t < q - .02: continue
        k = t - q; g = 1 - ss(211.98, 212.16, t)
        if g <= 0: continue
        han(R, ch, (-6.65 + 2.22 * j) / z + x, (3.40 + .08 * math.sin(j * 2.3)) / z + y, 1.95 / z * (1 + .35 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), lerpc(RED, INK, min(j / 5.2, 1) ** .8), rot=.06 * math.sin(j * 2.2), seed=3, wt=.118, keep=True, pr=1.15 * g - .5 * (1 - g))
def paint5(R, t):
    cam = camP(t); R.bg = PAP; page(R, [], t, cam, PAP); row42(R, t, cam)
    for n, t0, t1, Z_, col, w, i, a, frm in JOB:                            # 涂出格的，留在他底下
        if t >= t1 - .02: R.line(tob(Z_) if False else O0 + Z_ * S0, w * S0, col, 1.05, seed=.2, jit=.012)
    lk = (.7, -.2) if t < 208.98 else (-.6, -.8) if t < 209.30 else (0, .3) if t < 209.7 else (-.5, -.9) if t < 210.02 else (math.cos(math.pi / 2 - (t - 210.02) * 6.6), math.sin(math.pi / 2 - (t - 210.02) * 6.6)) if t < 211.0 else (0, 0) if t < 211.6 else (-.9, .1) if t < 211.78 else (.9, .1); md = 'flat' if t < 211.72 else 'grin'
    P, tip, q = heroP(R, t, md, lk, 0., 1.35, blink=209.34 < t < 209.62 or 211.05 < t < 211.10)
    for n, t0, t1, Z_, col, w, i, a, frm in JOB:
        e = (t - t0) / (t1 - t0)
        if not -.6 < e < 1.7: continue
        Q = O0 + Z_ * S0; g = min(max(e, 0), 1); k = min(int(g * (len(Q) - 1)), len(Q) - 1); R.line(Q, w * S0, col, 1.25, b=g, seed=.2, jit=.012) if 0 < e < 1 - .02 / (t1 - t0) else None
        off = max(-e, 0) ** 1.2 * 9 + max(e - 1, 0) ** 1.3 * 10; f = np.array(frm) * 2.6 + [1.95, 0]; p = Q[k] + nrm(f - Q[k]) * off; grip5(R, p, a + .10 * math.sin(t * 40), col, i, f)
    if 209.92 < t < 211.10:                                                 # 描黑边的那支
        g = min(max((t - TC['ink']) / .95, 0), 1); an = math.pi / 2 - g * 2 * math.pi; p = tob((math.cos(an) * .92, .98 + math.sin(an) * 1.78)); off = 7 * ss(210.02, 209.92, t) if t < 210.02 else 9 * ss(210.97, 211.12, t); f = p + P2(-.28 - .22 * math.sin(an)) * 22; grip5(R, p + nrm(f - p) * off, -.05 - .45 * math.sin(an), INK, 12, f)
    for sd, t0 in ((-1, 211.03), (1, 211.20)):                              # 两团腮红
        e = t - t0
        if -.12 < e < .30: c = tob((.40 * sd, 1.72)); a_ = e * 40; p = c + P2(a_) * .14 * (e > 0); off = 7 * (1 - ss(-.12, 0, e)) + 9 * ss(.14, .30, e); f = c + np.array([sd * 24, -4.]); grip5(R, p + nrm(f - p) * off, (.35 if sd > 0 else math.pi - .35), '#FF6F9A', (0, 11)[sd > 0], f)
        if e > .02 and t < 211.30: R.line(O0 + (np.array([.40 * sd, 1.72]) + np.stack([np.cos(np.linspace(0, 14, 40)), np.sin(np.linspace(0, 14, 40))], 1) * np.linspace(.03, .15, 40)[:, None]) * S0, .10 * S0, '#FF6F9A', 1.0, b=min(e / .16, 1))
    if q > .02:                                                             # 笑是他自己画上去的
        m = ss(211.43, 211.74, t)
        if 211.43 < t < 211.74: x = np.linspace(-.42, .42, 24); R.line(O0 + np.stack([x, 1.66 - .17 * np.cos(x / .42 * math.pi / 2)], 1) * S0, .095 * S0, INK, 1.3, b=m)
        th = ss(211.80, 212.05, t); p = tob(tip) + np.array([2.6, 3.4]) * th + np.array([0, -5.]) * th * th; h = P[HR]; d = h - tob(tip); crayon(R, p, math.atan2(d[1], d[0]) + 9 * th, INK, .40); knuck(R, h, P[HR] - P[ER], S0, .085 * S0, SKN, INK) if th < .05 else None
    return cam, PAP
# ================= 都在等 =================
STEPZ = [(211.95, 1.22), (212.27, 1.40), (212.79, 1.60), (213.13, 1.80), (213.46, 1.98), (213.98, 2.16)]
FACE5 = [(211.95, 0, (-7.0, -.6), (.22, 1), 2.35), (212.10, 13, (7.1, -.3), (-.20, 1), 2.35), (212.27, 1, (-3.75, -4.75), (.10, 1), 2.0), (212.44, 7, (3.9, -4.7), (-.12, 1), 2.05), (212.79, 10, (-7.2, -4.9), (.35, 1), 2.1), (213.13, 9, (7.35, -4.7), (-.34, 1), 2.1), (213.46, 3, (.05, -5.35), (.0, 1), 1.75)]
HDP = tob((0, 2.0))
def camW(t):
    """鼓响一下，凑近一点"""
    z = 1.05; a = 0.
    for q, v in STEPZ: z = z + (v - z) * snap(t - q, 2.6, .62) if t > q else z
    z = z * (1 + .10 * snap(t - C43[0], 3, .5) * (t > C43[0]) * 0 + .05 * math.exp(-max(t - C43[1], 0) / .12) * (t > C43[1])); q = ss(211.90, 212.2, t); w = t - C43[2]
    if w > -.04: z = z * (1 - .20 * snap(w + .04, 2.4, .5)) * (1 + .10 * math.exp(-max(w, 0) / .10))
    c = np.array([1.95, -.10]) * (1 - q) + (HDP + np.array([0, 1.02 / z])) * q; s = shake(None, t, .022 + .07 * math.exp(-max(w, 0) / .3) * (w > 0), z); return (c[0] + s[0], c[1] + s[1], z, .02 * math.sin(t * 37) * math.exp(-max(w, 0) / .25) * (w > 0))
def uni(t):
    """第三声往后，所有人笑成一个样：鼓响一下，一起仰一下"""
    return max([math.exp(-(t - q) / .13) for q, v in KB5 if C43[2] - .02 <= q <= t] + [math.exp(-max(t - C43[2], 0) / .20) * (t > C43[2] - .02)] + [0.])
LP = 216.43                                                                 # 头一个蹦起来的，从这儿起跳
def wait5(R, t):
    w3 = t - C43[2]; cam = camW(t); x, y, z, _ = cam; R.bg = PAP; page(R, [], t, cam, PAP); row42(R, t, cam)
    if w3 > -.03: [flood(R, YEL5, min((w3 + .03) / .17, 1) if k == 0 else min(max(w3 - .04, 0) / .2, 1), a_, seed=sd, w=1.4, pr=1.1, cam=(x, y, z * .95, 0)) for k, (a_, sd) in enumerate(((.35, 7), (1.5, 9)))]; R.bg = YEL5
    al = snap(w3, 3.2, .5) if w3 > 0 else 0.; beat = uni(t)
    for n, t0, t1, Z_, col, w, i, a, frm in JOB: R.line(O0 + Z_ * S0, w * S0, col, 1.05, seed=.2, jit=.012)
    # 三个字：头一声是红的、小的；第三声跟他们的一样黑、一样大
    for j, (X, Y, sz, c) in enumerate(((-6.55, 3.15, 1.7, RED), (-3.75, 2.95, 2.55, lerpc(RED, INK, .55)), (4.25, 2.12, 4.6, INK))):
        k = t - C43[j]
        if k > -.02: X, Y = X * (1 - .05 * al) , Y; han(R, CH(43)[j][0], X / z + x, (Y + (.05 * math.sin(t * 31 + j) if j == 0 and k < .5 else 0)) / z + y, sz / z * (1 + .35 * math.exp(-max(k - .08, 0) / .06) * (k > .08)), min((k + .02) / (.16 if j == 0 else .10), 1), c, rot=(-.10, .07, -.05)[j] + .03 * math.sin(t * 30) * al, seed=3 + j, wild=1., wt=.125, keep=True)
    # 他
    g = max(.42 * math.exp(-max(t - C43[0], 0) / .13) * (t > C43[0] - .02), .72 * math.exp(-max(t - C43[1], 0) / .17) * (t > C43[1] - .02)); L = [q for q, v in KB5 if q <= t]; n = len(L); lk = (.95 * (1 if n % 2 else -1), -.15) if t < 213.9 else (0, -.05); r, hd, tip, q = poseP(t)
    if w3 < 0: md, gp, ey = ('ha', max(g, .1), 1.45) if g > .10 else ('grin', 0., 1.40 + .10 * ss(213, 214, t)); lk = (.95, .0) if C43[0] + .18 < t < C43[0] + .36 else (-.95, .0) if C43[0] + .36 < t < C43[1] - .02 else lk; r[HEAD, 1] += .10 * g
    else: md, gp, ey = 'ha', .50 + .50 * beat, 1.2; r[HEAD, 1] += .06 + .17 * beat; r[CHEST, 1] += .10 * beat; lk = (0, 0)
    P, _, _ = heroP(R, t, md, lk, gp, ey, turn=0. if w3 > 0 else None, r=r)
    if 212.6 < t < C43[2]: dn = ss(212.9, 213.9, t); c = P[HEAD] + np.array([-.60, .30 - .55 * dn]) * S0; a = np.linspace(0, 2 * np.pi, 11)[:-1]; R.fill(c + np.stack([.07 * np.sin(a) * (1 - .55 * np.cos(a)), .12 * np.cos(a)], 1) * S0, '#0AA5FF', w=.06, gap=.45, pr=1.3, ov=0)
    # 他们：先是一张张脸板着，等；第二声过后，嘴角一个个翘起来；第三声全笑
    for m, (q, i, p, d, s) in sorted(enumerate(FACE5), key=lambda z_: -z_[1][2][1]):
        e = t - q
        if e <= 0: continue
        p = np.array(p); u = p / np.linalg.norm(p); k = snap(e, 3.2, .55); near = .34 * sum(ss(z0, z0 + .06, t) for z0, _ in STEPZ if z0 > q); wv = p + u * (5.5 * (1 - k) - near * .55) + [0, .05 * math.sin(t * 4 + m)]; md, gp, lk = 'flat', 0., (-np.sign(p[0]) * .95 if abs(p[0]) > 1 else 0, .35 if p[1] < -3 else .0); up = 214.83 + (.17, .0, .34, .52, .17, .40, .30)[m]
        if t > up: md = 'grin'
        if w3 > 0: b = beat; md, gp = 'ha', .50 + .50 * b; wv = wv + u * (.5 if p[1] > -3 else 0.) * al + [0, .42 * b + ((.80 if abs(p[0]) > 6 else 1.55 if abs(p[0]) > 1 else .55) * al if p[1] < -3 else 0.)]
        bigface(R, t, i, wv / z + [x, y], np.array(d) + [.03 * math.sin(t * 3 + m), 0], s / z, md, lk, gp, 1, turn=-.35 * np.sign(p[0]) if abs(p[0]) > 1 else 0.)
    if t > LP: leap2d(R, t, cam)
    return cam, YEL5 if w3 > .15 else PAP
def star(ph=0.):
    """蹦起来：两手两脚全张开"""
    r = STAND.copy(); r[[HL, HR]] = [(-1.18, 2.05 + .1 * math.sin(ph)), (1.18, 2.15 + .1 * math.cos(ph))]; r[[EL, ER]] = [(-.95, 1.35), (.95, 1.40)]; r[[FL, FR]] = [(-1.0, -.30), (.95, -.42)]; r[[KL, KR]] = [(-.62, .08), (.60, .04)]; return r
def leap2d(R, t, cam):
    """头一个蹦起来的：蓝白道道的衣服越来越近，糊满镜头；他从镜头上头过去，衣服底下露出来的已经是另一片天"""
    x, y, z, _ = cam; e = (t - LP) / .26; s = 1.6 * math.exp(2.85 * min(e, 1) + .9 * max(e - 1, 0)); yc = -7.2 * (1 - min(e * 1.25, 1)) ** 1.6 + 62 * max(e - .98, 0) ** 1.15; P = put(star(t * 20), np.array([-2.0 * (1 - min(e, 1)) + .4, yc - .72 * s]) / z + [x, y], (.10 * max(1 - e, 0), 1), s / z); kid(R, P, np.zeros((12, 2)), STY[0], s / z, 'ha', (0, 0), .9, 0, 1.1, stool=False, hs=1.08, fist='L')
# ================= 天是蓝的，地是黄的 =================
LEAP = [(216.92, 6, -1.7), (217.05, 1, 1.5), (217.22, 9, -.5), (217.40, 10, 1.6), (217.55, 4, -1.6), (217.72, 13, 1.1), (218.07, -1, .0)]
FC5 = [(-9, 26, 9.5, 8, 1), (3, 30, 12.5, 10, 2), (13, 26, 8.5, 8, 4), (-20, 32, 13, 11, 6), (22, 34, 14, 11, 5), (-4, 40, 20, 13, 3), (9, 44, 24, 14, 7), (-15, 42, 26, 14, 8), (0, 50, 34, 16, 9), (18, 48, 32, 15, 2)]
def frun(ph, k):
    """迎面跑过来"""
    a, b = math.sin(ph), math.cos(ph); r = STAND.copy(); r[FL] = [-.24, -.66 + .52 * max(a, 0)]; r[KL] = [-.36, -.08 + .30 * max(a, 0)]; r[FR] = [.24, -.66 + .52 * max(-a, 0)]; r[KR] = [.36, -.08 + .30 * max(-a, 0)]; r[[HL, HR]] = [(-.72 - .10 * a, .95 + .55 * a), (.72 - .10 * a, .95 - .55 * a)]; r[[EL, ER]] = [(-.88, .80 + .15 * a), (.88, .80 - .15 * a)]; r[HEAD] = [.12 * a, 2.0 + .05 * abs(b)]; r[CHEST, 0] += .05 * a; r[:, 1] += .12 * abs(b); return r
def field5(R, t):
    up = ss(217.80, 218.20, t); k = kick(t, .07) + .6 * snare(t, .05); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .035 * k; eye = np.array([.0, -1.2, 1.15]) + sh; c = Cam3(eye + [0, 10, 0], 10., 1.5708 + .10 + 1.15 * up * up * (3 - 2 * up) - .02 * k, 0, .03 * math.sin(t * 5), 10.); f = c.F; c = Cam3(eye + f * 10, 10., 1.5708 + .10 + 1.15 * up * up * (3 - 2 * up) - .02 * k, 0, .03 * math.sin(t * 5), 10.)
    R.bg = SKY5; D = Deep(R, c, None); flood(R, SKY5, 1, .3, seed=5, cam=(0, 0, .97, 0), pr=1.1); flood(R, SKY5, 1, 1.6, seed=8, cam=(0, 0, .97, 0), pr=1.0, w=1.4); D.add(9e6, D.take(0)); hz = c.p(np.array([0, 4000., 0.]))[0][1]
    for x, y, z, w, sd in FC5:
        b = np.array([x + (t - 216) * .5, y, z]); d = c.d(b)
        if d < 2: continue
        n0 = len(R.S); cloud(R, w, sd); D.card(n0, (0, 0), b, c.X, c.Y, key=5e6 + d)
    if hz > -6:                                                             # 地
        q = np.array([(-9.5, hz + .10), (9.5, hz - .10), (9.5, -6), (-9.5, -6)]); n0 = len(R.S); R.fill(q, YEL5, w=.7, gap=.48, pr=1.2, ov=0, ang=.06, seed=.3); R.fill(q - [0, .12], '#FFC814', w=.8, gap=.6, pr=1.0, ov=0, ang=.5, seed=.6); D.add(4e6, D.take(n0))
        for j in range(26):                                                 # 往镜头跑的路上，地上的一道道
            y = ((j * 1.35 - (t - 215) * 11) % 35.) ; x0 = (-1) ** j * (1.6 + (j * 1.7) % 9); D.line3(np.array([[x0, y - .6, .01], [x0 * .985, y + .6 + y * .08, .01]]), .16, '#FF9A00', key=3.9e6, pr=1.1)
    for q, i, x in sorted(LEAP, key=lambda z: -z[0]):
        d = 11.0 * (q - t) - .35; T = q - .46; u = (t - T) / .46; h = 0.
        if d > 46 or d < -.55: continue
        top = 3.4 if i >= 0 else 4.6
        if u > 0: h = top * (1 - (1 - min(u, 1.35)) ** 2) * (1 if u < 1 else 1.);
        ph = t * 2 * math.pi / (BEAT * 1.0) + i * 1.3; a = ss(0, .35, u); r = frun(ph, i) * (1 - a) + star(t * 18 + i) * a; b = np.array([x * (1 + .25 * max(u, 0)) + .25 * math.sin(d * .5 + i), d, h]); n0 = len(R.S); P = put(r, (0, 0), (.16 * math.sin(ph) * (1 - a) + .22 * a * np.sign(x or 1) * -1, 1)); bb = .5 + .5 * math.sin(t * 17 + i); kid(R, P, np.zeros((12, 2)), ME5 if i < 0 else STY[i], 1., 'ha', (0, 0), .45 + .5 * bb, 0, 1.15, stool=False, hs=1.08, fist='L'); D.card(n0, (0, -.68), b, c.X, (Z3(0, 0, 1) * (1 - up) + c.Y * up), shade=('#E89A00', (.10, .30)) if h < 3 and up < .3 else None)
    D.flush()
    if t > 217.88: newfall(R, t, c, up)
    if t < LP + .52: leap2d(R, t, (0, 0, 1, 0))
    return (0, 0, 1, 0), SKY5
def newfall(R, t, c, up=1.):
    """天上掉下来的那个：先是一个小白点，越来越近，从镜头边上过去"""
    u = max(t - 217.98, 0) / .46
    d = 46 * (1 - u) ** 1.25 + 1.5; s = 11. / d; p = np.array([.25 + .9 * math.sin(u * 3), 1.0 - 1.2 * u]) + np.array([.0, .4]) * (1 - u) + np.array([0, 10.5 * (1 - up)]); r = hang(t); P = put(r, p + np.array([0, -1.0]) * s, (.10 * math.sin(t * 9), 1), s); V = np.zeros((12, 2)); h = P[HL]; q = smooth(np.array([h, h + np.array([.1, 1.2]) * s, h + np.array([-.35, 3.0]) * s, h * .3 + np.array([-.6, 4.4]), np.array([-.9, 6.5])]), 8); R.line(q, np.linspace(.13 * s, .05, len(q)), RED, 1.25, seed=.31, h=1.2); kid(R, P, V, NEW, s, 'scream', (0, -.8), .7 + .2 * math.sin(t * 25), 0, 1.35, stool=False, hs=1.1, fist='L', blink=False)
    q = ss(218.24, 218.44, t)
    if q > 0:                                                               # 一头扎进云里
        for j in range(24): w_ = 6.6 + 1.6 * (j % 3); x, y = -8.6 + 3.4 * (j % 6) + (j // 6) * 1.1, -9.0 - 3.0 * (j // 6) + 1.0 * math.sin(j * 2.1) + 15.5 * q ** 1.15; n0 = len(R.S); cloud(R, w_, j + 3); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.array([x, y, x, y], np.float32)) for A in R.S[n0:]]
        if q > .8: flood(R, '#FFFFFF', (q - .8) / .2, .1, seed=5, cam=(0, 0, 1, 0), pr=1.)
# ================= 最后一把凳子，是他抢的 =================
W_TS = [(218.42, 11.50), (218.66, 11.76), (220.62, 13.30), (220.80, 13.47), (220.99, 13.71)]
HITE = [(218.58, 2), (218.92, 2), (219.26, 2), (219.42, 2), (219.61, 1), (219.77, 2), (220.12, 1), (220.28, 1), (220.50, 1), (220.62, 1)]; ORDE = [1, 12, 4, 9, 14, 0, 2, 11, 15, 8, 3, 10, 13, 5, 7]
STE = np.full(16, 99.); _k = 0
for _q, _n in HITE:
    for _j in range(_n): STE[ORDE[_k]] = _q + .02 * _j; _k += 1
STE[6] = 220.80
SEATW = [9, 4, 13, 7, 2, 8, -1, 6, 3, 1, 11, 5, 14, 0, 10, 12]                  # 每把凳子上是谁；6 号位子以后是他
def rimpos(a):
    """沿着圈外头跑：a 是第几把凳子（小数）→ 脚站哪、朝外"""
    i = int(math.floor(a)) % 16; f = a - math.floor(a); S = RS[i] * (1 - f) + RS[(i + 1) % 16] * f; d = nrm(RD[i] * (1 - f) + RD[(i + 1) % 16] * f); return S, d
def late5(R, t, z):
    """他：别人都坐下了，他还在圈外头跑，眼睛盯着最后那一把"""
    if t < 218.62 or t > 220.80 - .17: return
    a0 = 6 + 12.6 * (1 - ss(218.55, 220.70, t)) ** 1.12; S, d = rimpos(a0); u = -d; v = np.array([-u[1], u[0]]); o = S + d * (1.45 - .5 * ss(220.35, 220.62, t)); S2, _ = rimpos(a0 - .1); sg = 1 if (S2 - S) @ np.array([u[1], -u[0]]) > 0 else -1; r = gait(a0 * 1.35, g=0., **RUN); P = put(r, o, u, .97, sg); lk = nrm(RS[6] - P[HEAD]); kid(R, P, np.zeros((12, 2)), ME5, 1.0, 'scream', lk, .55 + .3 * math.sin(t * 20), 0, 1.4, stool=False, hs=1.08, fist='R', turn=.5 * sg, toe=sg, blink=False)
PHI = 2.09                                                                  # 落地那一刻镜头已经转了多少；剩下的在 finale 里转完
def fallend(R, t):
    ts = float(np.interp(t, [q[0] for q in W_TS], [q[1] for q in W_TS])); z = zoom5(ts); k = kick(t, .07) + .6 * snare(t, .05); s = shake(R, t, .03, z); got = t > 220.80; u = min(max((t - 220.80) / .17, 0), 1); e = u ** 1.6
    p = fall_scr(ts); pos, sc, tl = p[:2] / z, p[2] / z, p[3]; tl = tl if not got else -math.pi * u; cam = (s[0] * (1 - e) + (pos[0] + 0.) * e, s[1] * (1 - e) + (pos[1] - .5 * sc) * e, z * (1 + .015 * k) * (1 + 1.35 * e), PHI * e); R.bg = PAP; page(R, [], t, cam, PAP); disc(R, k=1 + 1.1 * e); R.bg = YEL5; look = pos + np.array([0, 1.8 * sc])
    for q_ in range(16): n_ = len(R.S); ringkids(R, t, STE, look, only=(q_,), mood=lambda i: 'ha' if got or (i + int(t / BEAT)) % 3 == 0 else 'grin', gape=lambda i: (.6 + .4 * math.sin(t * 19 + i)) if got else .7 * max(snare(t, .2), kick(t, .15)) * ((i + int(t / BEAT)) % 3 == 0), sty=lambda i: ME5 if SEATW[i] < 0 else STY[SEATW[i]]); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.tile((RD[q_] * 5.0 * e).astype(np.float32), 2)) for A in R.S[n_:]] if e > 0 else None        # 镜头扎下去，圈往外让开
    late5(R, t, z)
    for i in range(16):
        if STE[i] < 90: crumbs(R, RS[i] + RD[i] * 5.0 * e, t - STE[i], 1.1 if i != 6 else 2.2, '#FFFFFF', i)
    fl = math.cos(math.pi * u); r = hang(t) * (1 - e) + SIT5 * e; r = r * [fl if abs(fl) > .12 else math.copysign(.12, fl), 1]; P = put(r, pos, (math.sin(tl), math.cos(tl)), sc); a_ = 2.55 + 1.65 * e; slackline(R, P[HL], t, 0 if not got else .6 * e, .155 * sc ** .5 * (1 + .5 * (1 - ss(11.6, 13., ts))), end=np.array([-8.6, 5.6]) / z if not got else pos + P2(a_) * 10.3 / z); V = np.zeros((12, 2)); V[HEAD] = [0, -9]
    if fl > 0: kid(R, P, V, NEW, sc, 'scream', (0, -.6) if ts < 13.2 else (.2, -1.), .7 + .2 * math.sin(t * 25), 0, 1.3, stool=False, hs=1.1, fist='L', blink=False)
    else: kid(R, P, np.zeros((12, 2)), NEW, sc, stool=False, noface=True, fist='L'); headback(R, P, NEW, sc)
    if ts < 11.78:
        q = ss(11.50, 11.78, ts)
        for j in range(14): a = j * 2.399; rr = (1.5 + 10.5 * q ** 1.3 + .5 * (j % 4)) / z; w_ = (7.5 - 3.5 * q) / z; n0 = len(R.S); cloud(R, w_, j + 3); D_ = np.array([math.cos(a) * rr * 1.2, math.sin(a) * rr * .8 - w_ * .2], np.float32); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.tile(D_, 2)) for A in R.S[n0:]]
    return cam, PAP
def end5(R, t):
    if t < 199.15: return back5(R, t)
    if t < 207.62: return point5(R, t)
    if t < 208.68: return letgo(R, t)
    if t < 211.95: return paint5(R, t)
    if t < LP + .27: return wait5(R, t)
    if t < 218.42: return field5(R, t)
    if t < 220.97: return fallend(R, t)
    from last5 import finale; return finale(R, t)
