# -*- coding: utf-8 -*-
"""高潮：一团乱涂的线。哭出来，变成脸、妈妈、发条、田字格、眼睛、手，最后全缠在他身上，他一口吼断。"""
import math, numpy as np
from scrawl import *
RED, INK, WHT, YEL, BLU, PNK, ORG, GRN, SKY, VIO, WINE = '#E3122D', '#1A1030', '#FFFDF6', '#FFD900', '#0A3CFF', '#FF3D93', '#FF6A00', '#00B368', '#12A5FF', '#7B2BFF', '#5A0018'
LINE = [RED, INK, BLU, PNK, ORG, GRN, SKY, VIO, WHT, YEL]
def mouth(op): return np.array([0, -.75 - .75 * op]), 1.15 + 1.25 * op, .25 + 1.95 * op
def face(t, op=1., wind=0., tear=1., look=(0, 0), seed=3, hair=1.):
    """他的脸。红的是线，白的是没涂满的纸"""
    s = Sk(seed); c, rx, ry = mouth(op); st = .55 * op; H = 3.9 + .35 * op; cy = .2 - .35 * op
    s.ell((0, cy), 3.45, H, WHT, .62, .74, .9, .25); s.ell((.3, cy), 3.2, H - .2, WHT, .5, 1.1, 2.2, .2)
    s.ell((-2.35, -.6 - st * .5), .85, .7, PNK, .20, 1.0, .5, .5, .05, .6); s.ell((2.45, -.3 - st * .5), .9, .75, PNK, .20, 1.0, 2.5, .5, .05, .6)
    s.loop((0, cy), 3.5, H + .05, .19, RED, 5.6, .055)
    hy = cy + H * .72                                                   # 头发：一把锯齿，来回划三遍
    for k in range(4): n = 9; q = [(-3.1 + 6.2 * i / (2 * n) + .1 * math.sin(i * 7 + k), hy - 1.0 * abs(i / n - 1) ** 2 + (0 if i % 2 == 0 else (1.5 + .7 * math.sin(i * 2.3 + k * .4)) * hair ) + 0 * k) for i in range(2 * n + 1)]; q = np.array(q); q[:, 0] += wind * np.maximum(q[:, 1] - hy, 0) * .5; s.l(q, .24, RED, 1, .10, False)
    for sx, r, y in ((-1.35, .98, 1.55), (1.40, 1.36, 1.75)):               # 一只小眼，一只大眼
        y += .30 * op; e = np.array([sx, y]); s.ell(e, r, r, WHT, .4, .6, .7 + sx, .0, .25); s.loop(e, r, r * 1.03, .14, INK, 4.2, .075, z=.3); q = e + np.array(look) * r * .35; s.spir(q, r * (.50 - .10 * op), .15, RED if sx > 0 else INK, 3.6, 1, .02, .35, a0=t * 0)
        s.l([e + (-r * 1.05, r * (1.25 + .15 * op)), e + (0, r * 1.55 - .25 * op), e + (r * 1.1, r * (1.15 + .1 * op) + (.35 if sx < 0 else .2))][::1], .26, INK, 3, .09)
    s.l([(.0, .75), (.35, .2), (-.12, .12)], .14, RED, 2, .05)
    a = np.linspace(0, 6.283, 40, endpoint=False); lip = np.stack([c[0] + np.cos(a) * rx, c[1] + np.sin(a) * ry * (1 - .12 * np.cos(2 * a))], 1)
    s.scr(lip, WINE, .5, .55, .3, .0, .02, .1); s.scr(lip, INK, .42, .85, 1.5, -.1, .02, .1)
    for i, col in enumerate((RED, PNK, RED, ORG)): f = .86 - .20 * i; s.loop(c, rx * f, ry * f, .13, col, 1.8, .06, z=-.8 - 1.5 * i)          # 嗓子眼，一圈圈往里
    s.ell((c[0], c[1] - ry * .66), rx * .55, ry * .26, PNK, .26, .8, .2, .1, .05)
    s.loop(c, rx, ry, .34, RED, 4.2, .045, z=.15)
    for x, w, h in ((-.52, .34, .52), (-.08, .30, .40), (.40, .42, .62)): X = c[0] + x * rx * 1.05; Y = c[1] + ry * math.sqrt(max(1 - x * x, 0)) * .98; hh = h * (.4 + .6 * op); P = [(X - w, Y), (X + w, Y + .02), (X + w * .85, Y - hh * 1.5), (X - w * .8, Y - hh * 1.35)]; s.scr(P, WHT, .2, .6, .2, 0, .2, .1); s.l(P + P[:1], .10, INK, 2, .05, False)
    for x, w, h in ((-.30, .30, .38), (.34, .34, .45)): X = c[0] + x * rx; Y = c[1] - ry * math.sqrt(1 - x * x) * .98; hh = h * (.4 + .6 * op); P = [(X - w, Y), (X + w, Y), (X + w * .8, Y + hh * 1.3), (X - w * .8, Y + hh * 1.5)]; s.scr(P, WHT, .2, .6, .2, 0, .2, .1); s.l(P + P[:1], .10, INK, 2, .05, False)
    if tear > 0:                                                         # 眼泪：一把一把往外甩的蓝线
        for sx, r, y in ((-1.35, .98, 1.55), (1.40, 1.36, 1.75)):
            for i in range(15): s.n_(); d = 1 if sx > 0 else -1; q = s.r.uniform(-.2, 1.) ; v = s.r.uniform(2.6, 5.6) * tear; h = s.r.uniform(.2, 2.6) * tear; u = np.linspace(0, 1, 12); ph = (t * 2.3 + s.r.random()) % 1; X = sx + d * r * .55 + d * v * u; Y = y + .30 * op - r * .3 + h * u * 1.7 - (4.0 + 1.6 * q) * u * u * (1 + .3 * tear); Y += .10 * np.sin(u * 14 - t * 26 + i); s.put(np.stack([X, Y, .5 + 2.2 * u * s.r.random()], 1), s.r.uniform(.12, .30) * np.array([.5, 1., 1.3, 1.1]), (BLU, SKY, BLU, WHT, BLU)[i % 5])
    return s.out()

# ---------- 他整个人 ----------
def guy(s, J, op=.8, look=(0, 0), hs=1., spin=None, tilt=0., back=False, w=1.):
    """J：头 胸 胯 左肘 左手 右肘 右手 左膝 左脚 右膝 右脚（按 s.at 的坐标）"""
    H, C, B, EL_, HL_, ER_, HR_, KL_, FL_, KR_, FR_ = [np.asarray(q, float) for q in J]
    for k, f in ((KL_, FL_), (KR_, FR_)): s.l([B, k, f], .26 * w, RED, 2, .035); s.l([f + (-.10, .0), f + (.22, -.02)], .22 * w, RED, 2, .02)
    ax = C - B; n = np.array([ax[1], -ax[0]]) / (np.linalg.norm(ax) + 1e-6); up = ax / (np.linalg.norm(ax) + 1e-6); Q = [C + up * .18 - n * .30, C + up * .18 + n * .30, B + n * .44 - up * .10, B - n * .44 - up * .10]; s.scr(Q, WHT, .24, .7, .4, .15, .02, .2); s.l(Q + Q[:2], .10 * w, RED, 3, .045, False)
    for e, h, d in ((EL_, HL_, -1), (ER_, HR_, 1)):
        P = [C + n * d * .28 + up * .05, e, h]; s.l(P, .24 * w, WHT, 2, .02); s.l(P, .10 * w, RED, 3, .055); v = h - e; a = math.atan2(v[1], v[0])
        for q in (-.7, -.2, .3, .8): s.l([h, h + P2(a + q) * .27], .09 * w, RED, 1, .02)
    u = (H - C) / (np.linalg.norm(H - C) + 1e-6); a = math.atan2(u[1], u[0]) - math.pi / 2 + tilt; c, m = math.cos(a), math.sin(a); g = lambda x, y: H + np.array([x * c - y * m, x * m + y * c]) * hs
    s.l([C + up * .1, H - u * .5 * hs], .16 * w, RED, 2, .03); al = np.linspace(0, 6.283, 30, endpoint=False); s.scr([g(.80 * math.cos(q), .86 * math.sin(q)) for q in al], WHT, .26 * hs, .6, .8 + a, .1, .05, .2); z = [(-.72 + 1.44 * i / 12, .55 + (.0 if i % 2 == 0 else .62 + .22 * math.sin(i * 2.1))) for i in range(13)]
    [s.l([g(*q) for q in z], .12 * w, RED, 1, .05, False) for _ in range(3)]; s.loop(H, .82 * hs, .88 * hs, .10 * w, RED, 3.4, .055, z=.05, rot=a)
    if back: return
    for x, r in ((-.33, .23), (.33, .33)):
        e = g(x + .1 * look[0], .20 + .1 * look[1]); s.scr([e + P2(q) * r * hs for q in al], WHT, .16 * hs, .5, .3, .0, .1, .1); s.loop(e, r * hs, r * hs, .06 * w, INK if x < 0 else RED, 2.8, .06, z=.12)
        if spin is None: s.spir(e + np.array(look) * r * .35 * hs, r * .45 * hs, .07 * w, INK if x < 0 else RED, 2.4, 1, .02, .14)
        else: s.spir(e, r * .85 * hs, .05 * w, INK, 2.6, 1, .02, .14, a0=spin * (1 if x < 0 else -1))
    mc = g(.0 + .12 * look[0], -.36 - .08 * op); mx, my = (.18 + .16 * op) * hs, (.05 + .30 * op) * hs; s.scr([mc + np.array([math.cos(q) * mx, math.sin(q) * my]) for q in al], INK, .16 * hs, .6, .3 + a, .0, .1, .1); s.loop(mc, mx, my, .09 * w, RED, 2.6, .06, z=.14, rot=a)
    s.l([mc + (-.10 * hs, my * .8), mc + (-.09 * hs, my * .35)], .09 * hs, WHT, 1, .01); s.l([mc + (.10 * hs, my * .8), mc + (.11 * hs, my * .30)], .10 * hs, WHT, 1, .01)
# ---------- 喊：侧脸，声音是从嘴里喷出去的线 ----------
def yellp(t, op=1., n=64, seed=11):
    s = Sk(seed); o = op; T = [(-5.0, 3.9), (-3.4, 3.3), (-2.45, 2.2), (-2.15, 1.75), (-1.35, 1.75), (-1.75, 1.05), (-1.15, .72 + .2 * o), (-1.55, .35), (-2.9, -.2)]; L = [(-3.1, -.7), (-2.0, -1.55 - .9 * o), (-1.35, -1.75 - 1.1 * o), (-1.35, -2.25 - 1.1 * o), (-1.75, -2.6 - 1.1 * o), (-2.9, -3.3 - .8 * o), (-4.2, -3.5 - .3 * o), (-4.6, -5.6)]; K = [(-7.3, -5.6), (-7.5, -3.0), (-8.0, -.6), (-7.6, 2.0), (-6.4, 3.4), (-5.0, 3.9)]; m0 = np.array([-2.6, -.75 - .4 * o])
    s.scr(smooth(T + L + K, 5), WHT, .60, .74, .7, .2); s.scr([(-1.6, .4), (-3.4, -.1), (-3.6, -.9), (-1.7, -1.9 - .8 * o)], WINE, .4, .6, .4, .1); s.ell((-4.3, -.9), .9, .8, PNK, .22, 1., .4, .5, .02, .6)
    cs = (WHT, YEL, WHT, BLU, WHT, PNK, WHT, INK, YEL, WHT)
    for i in range(n): s.n_(); q = (i + s.r.uniform(-.4, .4)) / n * 2 - 1; ph = (s.r.random() + t * 2.6) % 1; u = np.linspace(0, 1, 16); X = m0[0] + .4 + (13.5 * o) * u; sp = .55 + 5.4 * u ** 1.1; Y = m0[1] + q * sp + .28 * u * np.sin(u * 13 - t * 34 + i * 2.4) * (1 + u); s.put(np.stack([X, Y, u * s.r.uniform(-2, 5)], 1), s.r.uniform(.10, .34) * np.array([.35, .8, 1.3, 1.6]), cs[i % 10])
    [s.l(q, .22, RED, 1, .05) for q in (T, T, T, L, L, L, K, K, K)]
    for k in range(4): q = [(-7.9 + 5.2 * i / 14 - 1.0 * (i % 2), (1.9 + 1.9 * math.sin(math.pi * min(i / 14 * .62 + .12, 1)) + (0 if i % 2 == 0 else 1.5 + .4 * math.sin(i * 2 + k)))) for i in range(15)]; s.l(q, .24, RED, 1, .11, False)
    e = np.array([-3.55, 1.45]); [s.l(q, .24, INK, 3, .06) for q in ([e + (-.75, .55), e + (.35, .0)], [e + (-.75, -.45), e + (.35, .0)], [e + (-.9, 1.05), e + (.55, .75)])]
    for i in range(12): s.n_(); u = np.linspace(0, 1, 10); v = s.r.uniform(2.5, 5); s.put(np.stack([e[0] - .7 - v * u, e[1] - .1 + 1.8 * s.r.random() * u - 3.4 * u * u, u], 1), s.r.uniform(.12, .26) * np.array([.5, 1, 1.2]), (BLU, SKY, BLU)[i % 3])
    for x, h in ((-1.75, .5), (-2.25, .42)): s.l([(x, .30 + .1 * o), (x - .05, -.15), (x + .30, -.12), (x + .32, .35)], .13, WHT, 3, .03, False)
    s.l([(-1.75, -1.6 - .85 * o), (-1.85, -1.15 - .8 * o), (-2.1, -1.2 - .75 * o)], .13, WHT, 3, .03, False); return s.out()
# ---------- 妈妈：别的颜色都没了，只剩一根红线，画得越急越准 ----------
_MM = None
def mama(t, flip=1, grow=1., at=(0, 0), run=0., seed=21):
    global _MM
    import one
    s = Sk(seed); q = one.mother1(t) + [.0, .35]; q = q * [flip, 1] * grow + at; N = 26
    for k in range(3):
        off = nz(np.random.default_rng(40 + k), 2400, 60, .055); of2 = nz(np.random.default_rng(50 + k), 2400, 60, .055)
        for i in range(N): a, b = i * 2400 // N, min((i + 1) * 2400 // N + 1, 2400); s.put(np.stack([q[a:b, 0] + off[a:b] * (k > 0), q[a:b, 1] + of2[a:b] * (k > 0)], 1), (.20, .11, .09)[k], RED)
    h = np.array([-4.3 * flip, -.75]) * grow + at; w = .35 * math.sin(t * 13); sw = -flip * (.75 * run) + .10 * math.sin(t * 8); s.at(h[0], h[1] - .1, .92 * grow ** .5, sw); guy(s, [(0, -1.45), (0, -2.25), (.05, -3.1), (-.75, -1.6), (-.15, -.05), (.65, -1.55), (.18, -.02), (-.35, -3.7 + .2 * w), (-.75 - .6 * run, -4.1 + w), (.4, -3.65 - .2 * w), (.55 - .8 * run, -4.2 - w)], .8, (0, .7), 1.); return s.out()
# ---------- 玩具：背上插着一把发条，他就是那个玩具 ----------
def key(t, ang=0., step=0., seed=31):
    s = Sk(seed); bow = lambda a, r: np.stack([np.full(len(a), 0.), np.cos(a) * r, np.sin(a) * r], 1); X0 = 1.15
    a = np.linspace(0, 6.283, 24); ca, sa = math.cos(ang), math.sin(ang); R3 = lambda x, y: np.stack([np.full_like(y, 0) + x, y * ca, y * sa], 1)
    # 发条：杆子、两个大圈（真的绕着杆子转）
    for k in range(5): s.n_(); x = np.linspace(.4, 3.3, 8); s.put(np.stack([x, .10 * (k - 2) + .03 * np.sin(x * 4 + k), .1 * np.cos(k) * np.ones(8)], 1), .20, (INK, ORG, YEL, ORG, INK)[k])
    for d in (1, -1):
        for k in range(7): s.n_(); al = a + s.r.uniform(0, 6); f = 1 + nz(s.r, 24, 5, .05); r = 1.0 + .12 * (k % 4); x = 4.5 + np.cos(al) * 1.12 * r * f; y = d * (1.55 + np.sin(al) * 1.35 * r * f); s.put(R3(x, y), .24, (ORG, YEL, INK, YEL, ORG, INK, YEL)[k])
        for k in range(9): s.n_(); y = d * (.55 + .24 * k); x = 4.5 + np.array([-1, 1]) * math.sqrt(max(1 - ((abs(y) - 1.55) / 1.35) ** 2, .05)) * .9; s.put(R3(x + nz(s.r, 2, 2, .06), np.array([y, y + .16])), .22, YEL if k % 3 else ORG)
    L = math.sin(step * math.pi); q = 1 if int(step) % 2 == 0 else -1; q *= (1 - abs(1 - 2 * (step % 1)) ** 6 * 0); st = math.cos(step * math.pi); s.at(-.35, .15 + .22 * abs(L), 2.05, .12 * st)
    guy(s, [(-.12, 1.45), (0, .62), (0, -.42), (-.75, .35 + .5 * st), (-1.35, .55 + 1.0 * st), (.70, .30 - .5 * st), (-.55 + 1.6 * (.5 - .5 * st), .2 - .9 * st), (-.45 - .15 * st, -1.05 + .20 * max(st, 0)), (-.75 - .10 * st, -1.75 + .5 * max(st, 0)), (.30 - .15 * st, -1.05 + .20 * max(-st, 0)), (.05 - .1 * st, -1.75 + .5 * max(-st, 0))], .55 + .3 * abs(L), (-.3, 0), 1.12, spin=ang * 1.0); return s.out()
# ---------- 跑：腿抡成一团，头顶上一大团 ----------
def run(t, ph=0., ball=(1.0, 3.1, 0.), br=2.2, seed=41):
    s = Sk(seed)
    for i in range(46): s.n_(); y = s.r.uniform(-5, 5); x = 11 - ((t * s.r.uniform(30, 52) + s.r.random() * 26) % 26); L = s.r.uniform(2.5, 8); s.put([(x, y, -1.5), (x + L * .5, y + .08, -1.5), (x + L, y, -1.5)], s.r.uniform(.10, .34), (WHT, YEL, INK, WHT)[i % 4])
    o = np.array([.9, -3.0])
    for d in (0, math.pi):                                                # 腿：抡圆了，前头实后头虚
        for k in range(7): a = -ph + d + k * .36; s.l([o + (.1, 1.3), o + P2(a) * 1.1 + (.35, .55), o + P2(a) * 1.75], .36 * (1 - .11 * k), RED if k < 4 else PNK, 1, .05); f = o + P2(a) * 1.75; s.l([f, f + P2(a - 1.3) * .62], .36 * (1 - .11 * k), RED if k < 4 else PNK, 1, .03)
    s.spir(o, 1.95, .13, WHT, 3.0, 1, .1, .5, a0=-ph); s.spir(o, 2.1, .10, INK, 1.6, 1, 1.0, .5, a0=-ph * 1.2)
    for i in range(9): s.n_(); u = ((t * 5 + i / 9) % 1); s.loop((-.6 - 4.5 * u, -4.2 + 1.2 * u * s.r.random()), .22 + .5 * u, None, .13, WHT, 1.5, .12, a0=t * 9)
    s.at(.95, -1.75, 1.62, -.22); guy(s, [(.10, 1.62), (0, .82), (0, 0), (-.72, 1.55), (-.62, 2.55), (.72, 1.50), (.75, 2.55), (0, -.1), (0, -.1), (0, -.1), (0, -.1)], 1., (.7, .1), 1.05); s.at()
    s.at(0, 0, 1, 0, ball[2]); bal(s, np.array(ball[:2]), br * (1 + .04 * math.sin(t * 40)), t, ph, 34); s.at(); return s.out()
def bal(s, c, r, t, ph, n=20, cs=(BLU, INK, PNK, ORG, SKY, RED, VIO)):
    for i in range(n): s.n_(); q = r * s.r.uniform(.45, 1.05); s.loop(c + s.r.normal(size=2) * r * .16, q, q * s.r.uniform(.55, 1.), .20, cs[i % len(cs)], 1.35, .10, a0=ph * .5 + i * 1.7, z=.4, rot=ph * .35 + i * 1.3)
# ---------- 学校：田字格。他得把自己折成一个方块字 ----------
def cage(t, sq=0., slam=(1., 1.), seed=51):
    """三格：左右写字，中间关着他。sq 一格缩多紧；slam 横线、竖线甩进来多少"""
    s = Sk(seed); G = GRN; W = 2.62; q = W * (1 - .13 * sq); H_ = 2.62 * (1 - .13 * sq); X = [-q - 2 * W, -q, q, q + 2 * W]; fc = {(-2, 1): PNK, (-1, 1): SKY, (0, 1): YEL, (1, 1): ORG, (2, 1): VIO, (-2, -1): ORG, (-1, -1): YEL, (0, -1): PNK, (1, -1): SKY, (2, -1): GRN, (-2, 0): SKY, (2, 0): PNK}
    cx = lambda i: 0 if i == 0 else (abs(i) * 2 * W - (W - q) * 1.) * (1 if i > 0 else -1)
    for (i, j), c in fc.items(): x, y = cx(i), j * (H_ + W + .04); w = W * .96; k = slam[0] if j else slam[1]; s.at((x + 14 * (1 - k) * (1 if j >= 0 else -1)), y, 1, 0, -.2); s.scr([(-w, -w), (w, -w), (w, w), (-w, w)], c, .52, .86, .3 + .5 * ((i * 3 + j) % 4), .0, 0, .25)
    s.at()
    for z, w in ((-5.5, .13), (0, .24)):
        for y in (-H_ - 2 * W, -H_, H_, H_ + 2 * W): d = 1 if y > 0 else -1; x0 = 24 * (1 - slam[0]) * d; s.l([(-13 + x0, y, z), (-4 + x0, y + .05, z), (4 + x0, y - .04, z), (13 + x0, y, z)], w, G, 3 if z == 0 else 2, .07)
        for x in X: d = 1 if x > 0 else -1; y0 = 16 * (1 - slam[1]) * d; s.l([(x, -8 + y0, z), (x + .05, -2 + y0, z), (x - .04, 2 + y0, z), (x, 8 + y0, z)], w, G, 3 if z == 0 else 2, .07)
    for x in (-q, q):
        for y in (-H_, H_): s.l([(x, y, 0), (x * 1.02, y, -2.5), (x, y, -5.5 * min(slam))], .15, G, 2, .05)
    for i in (-1, 1):
        for k in range(6): u = -W * .9 + 1.8 * W * k / 6; s.l([(cx(i) + u, 0, -.1), (cx(i) + u + .42, .02, -.1)], .07, G, 2, .03); s.l([(cx(i), u, -.1), (cx(i) + .02, u + .42, -.1)], .07, G, 2, .03)
    s.at(0, 0, 1.52, .035 * math.sin(t * 52) * sq); b, h = q / 1.52 - .10, H_ / 1.52 - .12                                                              # 人：歪着头顶住天花板，手脚撑着四个角
    guy(s, [(-.42, h - .95), (.22, .02), (.40, -.80), (-1.0, -.35), (-b, -h + .55), (1.05, .60), (b, h - .45), (-.55, -.45), (-b * .62, -h + .1), (b * .95, -.25), (b * .72, -h + .1)], .5 + .5 * sq, (.35, -.25), 1.0, tilt=.42 + .12 * sq); return s.out()
# ---------- 炫耀：一只大眼睛，睫毛全是伸手要的胳膊 ----------
def hand(s, p, a, k, c, w=.2, spread=1., z=0.):
    for q, L in ((-.75, .62), (-.32, .95), (.05, 1.0), (.42, .92), (1.05, .60)): s.l([(*p, z), (*(p + P2(a + q * spread * .8) * L * k * .55), z), (*(p + P2(a + q * spread) * L * k), z)], w, c, 2, .03 * k)
    s.spir(p, .30 * k, w, c, 1.6, 1, .05, .1)
def gaze(t, o=1., look=(0, 0), sh=0., sp=0., seed=61):
    s = Sk(seed); a = np.linspace(0, math.pi, 30); top = np.stack([-7.4 * np.cos(a), .1 + 3.75 * o * np.sin(a) ** .8], 1); bot = np.stack([7.4 * np.cos(a), -.1 - 3.35 * o * np.sin(a) ** .85], 1); ps = np.vstack([top, bot]); s.scr(ps, WHT, .62, .72, .25, -.1, 0, .1)
    I = np.array(look, float); Ri = min(2.75, .2 + 3.2 * o); s.ell(I, Ri, Ri, ORG, .4, .7, .3, 0, .05)
    for i in range(64): s.n_(); q = 6.283 * i / 64 + s.r.normal() * .04 + sp; r0, r1 = Ri * s.r.uniform(.30, .5), Ri * s.r.uniform(.82, 1.08); s.l([I + P2(q) * r0, I + P2(q + .08) * (r0 + r1) / 2, I + P2(q) * r1], s.r.uniform(.10, .22), (YEL, RED, INK, YEL, ORG, WHT)[i % 6], 1, .04)
    s.loop(I, Ri, Ri, .17, INK, 4.2, .045); s.ell(I, Ri * .56, Ri * .56, INK, .36, .55, 1.2, .1, .1, .2); s.ell(I, Ri * .5, Ri * .5, INK, .36, .6, .1, .1, .1, .2)
    s.at(I[0], I[1] - .22, .52 * min(o, 1.05), 0, .3); guy(s, [(0, .95), (0, .1), (0, -.75), (-.8, 1.0), (-.5, 2.15), (.8, 1.0), (.5, 2.15), (-.3, -1.3), (-.45, -1.9), (.3, -1.3), (.45, -1.9)], .8, (0, .5), .95, w=1.15); s.at()
    for i in range(16): s.n_(); d = 1 if i % 2 else -1; y = s.r.uniform(-1.6, 1.8) * o; x0 = 6.9 - abs(y) * .9; s.l([(d * x0, y), (d * (x0 - .9), y + s.r.normal() * .25), (d * (x0 - s.r.uniform(1.4, 2.4)), y * .8 + s.r.normal() * .3)], .07, RED, 1, .05)
    for q, n in ((top, 4), (bot, 3)): s.l(q[::4], .34 if n == 4 else .24, INK, n, .09)
    for i in range(9): q = .10 + .80 * i / 8; j = int(q * 29); p = top[j]; d = math.pi - q * math.pi + (.5 - q) * -.35 + .26 * math.sin(t * 13 + i * 1.9); L = (1.9 + .35 * math.sin(i * 2.7) + .3 * math.sin(t * 13 + i)); e = p + P2(d) * L * .55 + P2(d + 1.57) * .22 * math.sin(i * 3 + t * 7); h = p + P2(d) * L; c = LINE[(i * 3 + 1) % 7]; c = INK if c == ORG else c; s.l([p, e, h], .34, c, 3, .06); hand(s, h, d + .3 * math.sin(t * 11 + i), .80, c, .15)
    for i in range(6): q = .16 + .68 * i / 5; j = int(q * 29); p = bot[j]; d = -q * math.pi + .1 * math.sin(t * 8 + i * 2.3); L = 1.15 + .2 * math.sin(i * 1.7); h = p + P2(d) * L; c = LINE[(i * 2 + 2) % 7]; c = INK if c == ORG else c; s.l([p, p + P2(d) * L * .5, h], .30, c, 3, .06); hand(s, h, d, .7, c, .14)
    return s.out()
# ---------- 合影：一条条胳膊伸进来，绕着他缠 ----------
ARM = [(-5.5, 7.5, BLU), (9.5, -1.2, YEL), (-4.5, -7.5, GRN), (9.6, 4.6, SKY), (9.8, 3.0, WHT), (0.6, -7, VIO), (9.5, .8, INK), (-1.5, -7.5, YEL), (6.5, -7, SKY), (.2, 7, GRN), (9.4, -3.9, BLU), (-2.6, 7.5, WHT), (9.8, -2.6, VIO), (9.8, 1.8, ORG)]
def arms(t, k=2., o=(0, 0), pull=0., op=1., seed=71):
    """k：缠上来几条胳膊（可以是半条）；pull：勒多紧"""
    s = Sk(seed); o = np.array(o, float); wb = .05 * math.sin(t * 47) * (.4 + pull); s.at(o[0] + wb, o[1], 1.55, .05 * math.sin(t * 8)); f = .25 * math.sin(t * 17); guy(s, [(0, 1.75 + .1 * pull), (0, .75), (0, -.45), (-.62, .2), (-.35, -.35), (.62, .2), (.35, -.35), (-.35, -1.15), (-.55 + f, -1.95), (.35, -1.15), (.55 + f, -1.9)], op, (0, .3), 1.12); s.at()
    for i in range(min(int(math.ceil(k)), len(ARM))):
        x, y, c = ARM[i]; g = min(k - i, 1); p0 = np.array([x, y]); hy = o[1] + 1.15 - 2.6 * ((i * .618) % 1); d = 1 if x < o[0] else -1; rx, ry = (1.35 - .30 * pull) * (1 + .12 * math.sin(i * 2)), .42; tn = 1.6 + .5 * (i % 2); m = 60; a = np.linspace(0, 6.283 * tn, m); a0 = math.pi if d > 0 else 0; cx = o[0] + rx * np.cos(a0 - d * a); cy = hy + ry * np.sin(a0 - d * a) + .30 * np.linspace(-1, 1, m) * (1 if i % 2 else -1); cz = .1 + 1.2 * np.sin(a) * d * (1 if d > 0 else 1) * 0 + 1.0 * -np.sin(a0 - d * a); st = np.array([cx[0], cy[0]]); md = (p0 + st) / 2 + np.array([0, (1 if i % 2 else -1) * (1.3 * (1 - pull) + .3 * math.sin(t * 9 + i))]); lead = smooth(np.array([p0, md, st]), 14); L = np.vstack([np.column_stack([lead, np.full(len(lead), .6)]), np.column_stack([cx, cy, cz])[1:]]); L = L[:max(int(len(L) * g), 3)]
        for w, off, cc in ((.62, 0, c), (.20, .20, c), (.16, -.22, c)):
            for z0 in range(0, len(L) - 1, 22): s.n_(); q = L[z0:z0 + 23].copy(); q[:, 1] += off; s.put(q, w, cc)
        e = L[-1]; v = L[-1] - L[-3]; hand(s, e[:2], math.atan2(v[1], v[0]), .95, c, .20, .9, e[2] + .1)
    return s.out()
