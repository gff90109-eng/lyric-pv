# -*- coding: utf-8 -*-
"""24.6–51.6 秒：鬼抓人 → 叠罗汉 → 哭（妈妈一笔画成）→ 玩具店 → 举着去学校 → 抢光"""
from lib import *
GC = ['#FF2E63', '#7BD100', '#FF7A00', '#B026FF', '#00B8D9', '#FF4FA0', '#00A862', '#FF8FC7']; W_ = '#FFFFFF'; Y_ = '#FFE600'
# ---------------- 鬼抓人 24.6–31.95 ----------------
GH = np.zeros(16); C2 = [c[1] for c in CH(2)]
for q, g in zip(C2, [(0, 8), (3, 11), (6, 14), (1, 9), (4, 12, 7), (2, 10, 15), (5, 13)]): GH[list(g)] = q
def ringA(t):
    a = o1.TH + o1.RHO; g = max(t - 29.4, 0); sp = sum(.30 * out(q, q + .16, t, 3) for q in np.arange(29.37, 31.95, BEAT)); a = a + sp; pr = ss(29.3, 29.6, t); p, d = slot(a, 9.5 - 2.4 * pr, 5.2 - .55 * pr); b = np.arctan2(d[:, 1], d[:, 0]) + np.pi; return p, np.stack([np.cos(b), np.sin(b)], 1)
def initA(): p, d = ringA(24.5); return pose(p, d, np.full(16, .92)), np.full(16, .92)
def fnA(t, P, Q, sc, dt, g):
    p, d = ringA(t); hop = sum(math.exp(-((t - k - .05) / .05) ** 2) for k, v in K if abs(t - k) < .4 and v > .4); g['T'][:] = pose(p + d * .5 * hop, d, sc); g['T'][:, HEAD] += np.stack([np.sin(t * 11 + np.arange(16)), np.cos(t * 13 + np.arange(16))], 1) * .10; g['KP'][:, ST] = 900
def ghosts(R, t):
    P, V, C = grab(sim('A', 16, 24.5, 32.2, fnA, initA), t); k = kick(t, .10); z = .86 * (1 + .04 * k) * (1 + .10 * ss(29.3, 29.5, t)); s = shake(R, t); cam = (s[0], s[1], z, .10 * math.sin(t * 1.7) * ss(29.4, 29.8, t)); bg = page(R, [(24., '#FFD400', .2), (29.33, '#8EE000', .7)], t, cam)
    for i in range(16):
        c = P[i, HEAD]; u = P[i, HEAD] - P[i, ST]; u = u / (np.linalg.norm(u) + 1e-6); lk = -c / (np.linalg.norm(c) + 1e-6)
        if t < GH[i] + .16: kid(R, P[i], V[i], STY[i], 1., 'grin', lk, .55 * snare(t, .15) if i % 2 else 0, 0, 1.08, hs=1.05)
        if t >= GH[i]: e = t - GH[i]; j = 1 + .55 * math.exp(-e / .06) * (e > .12); ghost(R, c - u * .15, u, .92 * j, GC[i % 8] if t < 29.4 or i % 8 != 3 else '#FFE600', t, i, min(e / .13, 1), .4 + .6 * kick(t, .2), lk, 1.05)
    y = -.25 - 1.05 * ss(26.3, 26.6, t); hp = sum(.55 * math.exp(-((t - k - .07) / .06) ** 2) for k, v in K if 26.4 < k < 32 and abs(t - k) < .4 and v > .4); B = MESS + [0, y + .25]
    if t < 26.5:                                                       # 蓝疙瘩：里面有人往外捅
        q = 1 + .05 * math.sin(t * 60) * ss(25.0, 25.3, t) + .16 * sum(math.exp(-((t - h) / .035) ** 2) for h in (25.28, 25.79, 25.98)); R.line((MESS - MESS.mean(0)) * q + MESS.mean(0), .24, BLUE, 1.3, seed=.8, h=1.5, jit=.02)
        for h, x in ((25.28, -.42), (25.79, .42)):
            if t > h: r = .30 * (1 + .8 * math.exp(-(t - h) / .05)); R.fill(ell((x - .1, .15), r * .9, r * 1.15), '#FFFFFF', w=.13, gap=.4, pr=1.3, ov=0); R.line([(x - .1, .15), (x - .09, .15)], .19, INK if False else RED, 1.3)
        for h, sx in ((24.60, 1), (24.60, -1)):
            e = t - h; g = np.array([0, -9.]) * e * e; p = MESS[-1]; w = np.array([math.cos(1.05), math.sin(1.05)])
            if 0 <= e < 1.6: crayon(R, p + (w * 1.9 + np.array([5.5, 6.]) * e if sx > 0 else np.array([-4.5, 4.5]) * e) + g, 1.05 + (-9 if sx > 0 else 11) * e, BLUE, .95, (1.95, 4.2) if sx > 0 else (0, 1.95))
    elif t < 29.4: ghost(R, (0, y + hp), (0, 1), 1.25 * (1 + .25 * math.exp(-(t - 26.5) / .08)), BLUE, t, 3, 1., .15 + .3 * hp, (math.sin(t * 5), 0), 1.1)
    if t > 29.33:                                                      # 鬼：就是他身上那团蓝
        k2 = t - 29.33; han(R, CH(2)[-1][0], 0, .1, 6.2 * (1 + .30 * math.exp(-max(k2 - .1, 0) / .06) + .05 * kick(t, .1)), min(k2 / .16, 1), BLUE, wt=.085, rot=.06 * math.sin(t * 9.2), wild=.8)
    if t < 29.6: say(R, 2, t, [((-3.0, -1.55, -.15, 1.25, 2.65, 0.)[j], (1.0, 1.25, 1.1, 1.2, 1.05, 9)[j], 1.55, INK, INK, .09 * math.sin(j * 2.3)) if j < 5 else (3.3, -.35, 1.75, INK, INK, -.1) for j in range(6)], cam, off=29.30)
    return cam, bg
# ---------------- 叠罗汉 31.95–35.2 ----------------
NT = 15; HT = 2.02
def towerx(y, t): a = .10 + .55 * ss(32, 34, t); q = y / (NT * HT); return a * (1.9 * q * q * math.sin(t * 5.2 - q * 2.2) + .35 * math.sin(q * 11 + t * 9)) * 1.3
def tower(R, t):
    c3 = [c[1] for c in CH(3)]; up = 0
    for q, v in zip(c3[:4], (4.6, 10.4, 17., 25.6)): a = out(q - .04, q + .30, t, 4); up = up * (1 - a) + v * a
    top = NT * HT; f = max(t - c3[4], 0); y = up
    if f > 0: y = up - .5 * 116 * f * f if t < c3[5] else 0.; y = max(y, 0.)
    hit = t > c3[5]; e = t - c3[5]; z = 1.12 - .14 * ss(33.6, 33.9, t) + .06 * hit; s = shake(R, t) + (R.rng.normal(size=2) * .22 * math.exp(-e / .10) if hit else 0); cam = (towerx(y, t) * .6 + s[0], y + 1.2 + s[1], z, .03 * math.sin(t * 5.2) * (1 - hit)); bg = page(R, [(31.92, '#FF4F9A', -.5)], t, cam, '#8EE000')
    if f > 0 and not hit:                                              # 往下掉：两边的线
        for i in range(16): x = R.rng.uniform(-8, 8); yy = y + R.rng.uniform(-6, 7); R.line([(x, yy), (x + .05, yy + 3 + f * 6)], .24, W_, 1.)
    sq = .55 * math.exp(-e / .09) * math.cos(e * 26) if hit else 0.
    for q, (bx, bs) in enumerate(((-7.3, .86), (7.4, .9))):
        gone = 0.; bx = bx + (1 if q else -1) * (1.0 * ss(c3[4] - .05, c3[4] + .2, t) + (4.5 * out(c3[5], c3[5] + .35, t, 2) if hit else 0))
        for i in range(24, -1, -1):
            by = i * HT * bs + .3 - gone * (14 + 3 * q)
            if abs(by - y - 1.2) > 6.4: continue
            S = np.array([bx + towerx(by, t + q * 1.3) * .8, by]); r = STAND.copy(); r[HEAD, 1] = 1.72; r[[HL, HR]] = [(-1.0, .9 + .5 * math.sin(t * 17 + i * 2 + q)), (1.0, .9 + .5 * math.cos(t * 16 + i * 2 + q))]; r[[EL, ER]] = [(-.62, 1.0), (.62, 1.0)]; r[[FL, FR]] = [(-.24, -.62), (.24, -.62)]; kid(R, pose2(S, (0, 1), .92 * bs, r)[0], np.zeros((12, 2)), SAME, bs, 'grin', (.7 * math.sin(i * 2.2 + q), .9), 0, 0, 1.05, stool=False, hs=1.12)
    for i in range(NT - 1, -1, -1):
        by = i * HT * (1 - sq * .30 * (i < 6)) + .95; wv = .06 * math.sin(t * 18.5 - i * 1.1)
        if abs(by - y - 1.2) > 7: continue
        S = np.array([towerx(by, t), by]); d = np.array([towerx(by + 1, t) - towerx(by, t), 1.]); d = d / np.linalg.norm(d); r = STAND.copy(); r[HEAD, 1] = 1.72 + wv; r[[HL, HR]] = [(-1.0 + .2 * math.sin(t * 14 + i), .9 + .5 * math.sin(t * 17 + i * 2)), (1.0 + .2 * math.cos(t * 13 + i), .9 + .5 * math.cos(t * 16 + i * 2))]; r[[EL, ER]] = [(-.62, 1.0), (.62, 1.0)]; r[[FL, FR]] = [(-.24, -.62), (.24, -.62)]; P = pose2(S, d, .92, r)[0]; kid(R, P, np.zeros((12, 2)), SAME, 1., 'grin', (.7 * math.sin(i * 2.2), .9), .75 if (i + int(t / BEAT)) % 3 == 0 else 0, 0, 1.05, stool=False, hs=1.12)
    if y > 18:                                                          # 顶上：一把空凳子
        S = np.array([towerx(top, t), top + .9]); [R.line([S + P2(a) * 1.3, S + P2(a) * (2.5 + .5 * math.sin(t * 20 + i))], .20, Y_, 1.1) for i, a in enumerate(np.linspace(0, 6.28, 15)[:-1] + t * 1.6)]; seat(R, S, (.1 * math.sin(t * 8), 1), 1.5, .11)
    if y < 14:                                                          # 底下：他
        fl = 1 + 1.0 * hit - sq * .5; r = STAND.copy(); S = np.array([0, -1.05 + .30 * hit]); r[:, 1] *= (.62 if hit else 1.); r[[HL, HR]] = [(-1.7, .1), (1.7, .1)] if hit else [(-.7, 1.7), (.7, 1.7)]; r[[EL, ER]] = [(-.95, .55), (.95, .55)] if hit else [(-.7, 1.1), (.7, 1.1)]; r[[FL, FR]] = [(-1.35, -.45), (1.35, -.45)] if hit else [(-.2, -.68), (.2, -.68)]; r[[KL, KR]] = [(-.7, .05), (.7, .05)] if hit else [(-.2, -.1), (.2, -.1)]; P = pose2(S, (0, 1), 1.0, r)[0]; kid(R, P, np.zeros((12, 2)), HSTY, 1.05, 'scream', (0, .8), .55 if hit else .2, 0, 1.35 if hit else 1.1, stool=False, hs=1.25 if hit else 1.1)
        if hit: crumbs(R, np.array([-1.9, -1.]), e, 2.2, W_, 3); crumbs(R, np.array([1.9, -1.]), e, 2.2, W_, 4)
    for j, (x, yy, sz) in enumerate(((-4.3, 4.6, 3.9), (4.3, 10.4, 3.9), (-4.3, 17., 3.9), (4.4, 25., 3.4))):
        ch, a, b = CH(3)[j]
        if t > a - .02 and not (f > 0 and j < 3): k = t - a; han(R, ch, x, yy + 1.2, sz * (1 + .3 * math.exp(-max(k - .1, 0) / .06) * (k > .1)), min((k + .02) / .14, 1), INK, rot=.10 * math.sin(j * 4 + t * 3), seed=j)
    if f > 0: say(R, 3, t, [(-4.9, .3 - 1.2 * hit, 4.2, Y_, INK, 0)], cam, 4)
    if hit: say(R, 3, t, [(4.9, -.9, 4.2, Y_, INK, .12)], cam, 5)
    return cam, bg
# ---------------- 哭 35.2–38.05；妈妈 38.05–39.5 ----------------
def tears(R, t, o, sg, f):
    r_ = np.random.default_rng(5 + (sg > 0));
    for j in range(60):
        q = (t * 2.3 + r_.random()) % 1; vx, vy = sg * r_.uniform(2.2, 9.), r_.uniform(1.0, 6.5); T = q * .95; g = lambda u: o + np.array([vx * u, vy * u - 9.5 * u * u]); u = np.linspace(max(T - .24, 0), T, 8); R.line(np.array([g(x) for x in u]) , .34 * f * (.6 + q), (W_, '#1B49FF', '#9FE3FF')[j % 3], 1.1, taper=.15)
def cry(R, t):
    c4 = [c[1] for c in CH(4)]
    if t > 38.05: return motherpage(R, t)
    g = max([math.exp(-(t - q) / .55) for q in c4[:4] if t > q] or [0.]); op = .25 + .75 * g; dv = ss(37.62, 38.05, t) ** 2; z = (.42 + .62 * out(35.14, 35.34, t, 4)) * math.exp(dv * 3.0); s = shake(R, t, .05, z) + R.rng.normal(size=2) * .03 * op / z; rr = 3.05; c = np.array([0, -.35]); u = np.array([.05 * math.sin(t * 21), 1.]); m = c + [0, -.55 * rr]; cam = (s[0] + m[0] * dv, s[1] + m[1] * dv, z, .05 * math.sin(t * 19) * op); bg = page(R, [(35.14, '#00B4F5', .4)], t, cam, '#FF4F9A')
    v = np.array([math.sin(t * 40) * .06, math.cos(t * 47) * .06]) * op; H = ell(c + v, rr * (1 - .06 * op), rr * (.95 + .16 * op), u, 34); tears(R, t, c + [-1.1, .75], -1, 1.); tears(R, t, c + [1.1, .75], 1, 1.); R.fill(H, HSTY[2], w=.52, gap=.45, pr=1., ov=0); ring(R, H, .30, RED, 3, .03); hair(R, c + v, u, rr * 1.02, 0, RED, .24)
    for x in (-.40, .40): e = c + v + np.array([x * rr, .22 * rr]); R.line(smooth([e + [-.62, -.10], e + [-.25, .30], e + [.25, .30], e + [.62, -.10]], 5), .26, INK, 1.2, jit=.02); [R.line([e + [q, -.05], e + [q * 1.3, -1.6 - .3 * math.sin(t * 30 + q)]], .30, '#1B49FF', 1.1, jit=.03) for q in (-.35, 0, .35)]
    M = ell(c + v + [0, -.45 * rr - .15 * op], rr * (.30 + .24 * op), rr * (.10 + .46 * op), u, 26); R.fill(M, RED, w=.42, gap=.4, pr=1.3, ov=0); ring(R, M, .22, INK, 2, .03)
    if dv < .4: R.fill(ell(c + v + [0, -.62 * rr - .38 * rr * op], rr * .24 * op, rr * .15 * op, u, 14), '#FF7A9A', w=.3, gap=.45, pr=1.1, ov=0); [R.fill(np.array([(q - .2, 0), (q + .2, 0), (q + .16, -.42), (q - .16, -.42)]) + c + v + [0, -.45 * rr - .15 * op + rr * (.08 + .42 * op) - abs(q) * .22], W_, w=.16, gap=.4, pr=1.3, ov=0) for q in (-.88, -.44, 0, .44, .88)]
    for j, (x, y, sz) in enumerate(((-5.3, 1.9, 3.7), (5.4, 2.0, 2.9), (-5.3, -2.2, 3.7), (5.5, -2.1, 2.9))):
        ch, a, b = CH(4)[j]
        if t > a - .02: k = t - a; e = out(a, a + .22, t, 3); p = m + (np.array([x, y]) - m) * e; han(R, ch, p[0], p[1], sz * (.25 + .75 * e) * (1 + .06 * math.sin(t * 50) * g), min((k + .02) / .10, 1), INK, rot=.10 * math.sin(j * 3 + t * 8), seed=j, wild=1.2)
    return cam, bg
MP = np.array([-1.55, -1.35]); MS = .74
def small(R, p, t, reach=None, sc=.74, mood='flat', look=(0, 1), gape=0., eye=1.15, lean=0., legs=0., V=None):
    """他，站着，一只手伸着。p 是脚底，返回那只手"""
    r = STAND.copy(); r[[HL, HR]] = [(-.55, .1), (.55, .1)]; P = pose2(np.array([p[0], p[1] + .68 * sc]), (math.sin(lean), math.cos(lean)), sc, r)[0]
    if reach is not None: h = np.asarray(reach, float); P[HR] = h; P[ER] = (P[CHEST] + h) / 2 + [.06, -.10]
    kid(R, P, np.zeros((12, 2)) if V is None else V, HSTY, sc, mood, look, gape, 0, eye, stool=False, hs=1.08); sleeves(R, P, sc); return P
def motherpage(R, t):
    """白纸。他拿自己那根线，一笔画出妈妈"""
    R.bg = '#FFFDF6'; R.mark = len(R.S); k = kick(t, .1); z = 1.0 + .5 * (1 - out(38.05, 38.5, t, 3)); cam = (0, 0, z, 0); b = ss(38.05, 39.20, t) ** .9; mom(R, MP, MS, 0, b, w=.15); small(R, (-2.35, -4.0), t, MP, .95, 'flat', (.8, .9))
    say(R, 4, t, [(-5.9, 1.9, 2.5, RED, None, -.05), (-3.6, 2.2, 2.5, RED, None, .04), (4.1, 2.0, 3.1, RED, None, .03), (6.4, -.9, 3.1, RED, None, -.05)], cam, 4, wt=.13); return cam, '#FFFDF6'
# ---------------- 玩具店 39.45–43.2 ----------------
TOYS = ['drum', 'bear', 'car', 'duck', 'robot', 'block', 'ball', 'top']; TH_ = [.95, 1.75, 1.0, 1.05, 2.0, 1.3, 1.05, 1.5]; TB = [.45, 1.0, .4, .65, 1.0, .6, .5, .7]; TT = [40.97, 41.27, 41.64, 41.93, 42.16, 42.39, 42.67, 43.01]
C5 = [c[1] for c in CH(5)]
def handB(t): y = sum(math.exp(-((t - q - .05) / .07) ** 2) for q in C5[:3]); x = sum(out(q, q + .22, t, 3) for q in C5[:3]); return np.array([-1.2 + 1.0 * x, .1 + .9 * y])
def initB(): return pose2((-2.2, -1.5), (0, 1), .95, STAND), np.array([.95])
def fnB(t, P, Q, sc, dt, g):
    h = handB(t); g['KP'][:] = 0; g['KP'][0, [HR]] = 9000; g['T'][0, HR] = h; yk = sum(math.exp(-(t - q) / .16) for q in C5[:3] if t > q); g['W'][0] = [-13 - 16 * yk, 3.5 + 4 * math.sin(t * 31)]; g['KW'][0] = 7 * LG; g['KW'][0, ST] = 0; g['T'][0, HEAD] = h + [-1.15, .62]; g['T'][0, CHEST] = h + [-1.0, -.12]; g['T'][0, HIP] = h + [-1.75, -.25]; g['KP'][0, [HEAD, CHEST, HIP]] = 160; g['T'][0, ST] = P[0, HIP]; g['KP'][0, ST] = 6000
def stack(R, x, y, t, lean=0., s=1., land=True, n=8, up=0., wob=.05):
    """他举着的一摞玩具"""
    h = 0.
    for i in range(n):
        k = t - TT[i] if land else 9; b = h + TB[i] * s; f = max(-k, 0); fall = 34 * f + 22 * f * f; q = b / 9; sq = 1 - .25 * math.exp(-max(k, 0) / .07) * math.cos(max(k, 0) * 30) * (k > 0); off = lean * q ** 1.6 * 9 + wob * math.sin(t * 9 - i * .8) * q * 4
        if k > -.3: toy(R, TOYS[i], x + off, y + b + fall + up, -lean * q * 1.1 + .12 * math.sin(i * 2.4) + .03 * math.sin(t * 13 + i) + f * 4, s * (1 + (1 - sq) * .3), t)
        h += TH_[i] * s * .98
def shop(R, t):
    if t < C5[3]:
        z = .98 + .06 * kick(t, .1); s = shake(R, t, .06); cam = (s[0], s[1], z, .05 * math.sin(t * 8)); bg = page(R, [(39.44, '#FF8A00', .15)], t, cam); v = 26 * (1 + .8 * sum(math.exp(-(t - q) / .12) for q in C5[:3] if t > q))
        for i in range(26): r_ = np.random.default_rng(i); y = r_.uniform(-4.4, 4.6); L = r_.uniform(1.5, 5); x = 10 - ((t * v * r_.uniform(.7, 1.2) + r_.uniform(0, 30)) % 26); R.line([(x, y), (x + L, y + .05)], r_.uniform(.2, .55), (W_, Y_, '#FF2E63')[i % 3], .95, taper=.25)
        h = handB(t); P, V, C = grab(sim('B', 1, 39.2, 41., fnB, initB), t); kid(R, P[0], V[0] * 1.3, HSTY, .95, 'scream', (1, .3), .75, 0, 1.2, stool=False, hs=1.08); st = math.sin(t * 18.4); mom(R, h, .98, w=.15, lean=.10 + .05 * st, jit=.016); say(R, 5, t, [(-6.0, -2.7, 3.0, W_, RED, -.08), (-3.2, -2.5, 3.0, W_, RED, .06), (-.4, -2.75, 3.0, W_, RED, -.05)], cam); return cam, bg
    e = t - C5[3]; tl = ss(41.2, 43.0, t); z = 1.0 - .30 * tl; s = shake(R, t, .045, z); hb = sum(.10 * math.exp(-((t - q - .03) / .04) ** 2) for q in TT); cam = (.6 * (1 - tl) + s[0], 2.3 * tl + s[1], z, 0); bg = page(R, [(39.44, '#FF8A00', .15), (C5[3], '#A78BFF', .8)], t, cam); mh = np.array([-3.1, -1.55]); mom(R, mh, .92, flip=-1, w=.15, jit=.012); p = np.array([1.9, -4.1]); q = np.array([1.35, -1.95 - hb]); r = STAND.copy(); r[[HL, HR]] = [(-.75, 1.0), (.75, 1.0)]; r[[EL, ER]] = [(-.8, .6), (.8, .6)]; P = pose2(p + [0, .62 - hb], (0, 1), .95, r)[0]; P[HEAD, 1] -= hb * 1.2; cord(R, mh, P[HL], .45, .14, t=t); kid(R, P, np.zeros((12, 2)), HSTY, .95, 'grin' if t > 41.3 else 'flat', (0, 1), .3 if t > 41.3 and snare(t, .2) > .2 else 0, 0, 1.25, stool=False, hs=1.08); stack(R, 1.9, P[HL][1] + .12, t, 0., 1.)
    for i in range(8): crumbs(R, np.array([1.9, P[HL][1] + sum(TH_[:i])]), t - TT[i], 1.4, W_, i)
    say(R, 5, t, [(-3.8, 2.6, 3.2, W_, RED, -.05), (4.7, 2.9, 3.2, W_, RED, .05), (6.2, .2, 3.2, W_, RED, -.05), (5.4, -2.7, 2.4, W_, RED, .1)], cam, 3); return cam, bg
# ---------------- 过校门 43.2–47.95 ----------------
C6 = [c[1] for c in CH(6)]
def wheel(R, c, r, t, n=3):
    """跑得太快，腿成了一团圈"""
    a = np.linspace(0, 6.283 * n, 60); R.line(np.stack([c[0] + np.cos(a + t * 40) * r * (1 + .12 * np.sin(a * 2.3)), c[1] + np.sin(a + t * 40) * r * .85], 1), .13, RED, 1.1, jit=.03); [R.line([c + P2(t * 40 + q) * r, c + P2(t * 40 + q + .35) * r * 1.02], .26, '#C80F26', 1.2) for q in (0, 3.14)]
def school(R, t):
    stop = ss(45.50, 45.70, t); show = t > C6[6]
    if not show:
        z = .70 + .03 * kick(t, .1); s = shake(R, t, .05, z); cam = (0 + s[0], 1.3 + s[1], z, -.05 * (1 - stop) + .10 * math.exp(-max(t - 45.6, 0) / .12) * (t > 45.6)); bg = page(R, [(43.2, '#16C15C', .1)], t, cam, '#A78BFF'); D = 24 * (min(t, 45.6) - 43.2);
        for i in range(34): r_ = np.random.default_rng(i + 50); y = r_.uniform(-3.0, 7.5); L = r_.uniform(2, 7) * (1 - stop) + .01; x = 13 - ((D * r_.uniform(.7, 1.6) + r_.uniform(0, 40)) % 30); R.line([(x, y), (x + L, y)], r_.uniform(.3, .7) * (1 - stop) + .001, (W_, Y_, '#B6FF6E')[i % 3], .95, taper=.25)
        R.fill([(-14, -6.), (14, -6.), (14, -3.3), (-14, -3.3)], '#FF8A00', w=.6, gap=.5, pr=1., ang=.05, seed=.2); sx = 7.6 + 16 * (1 - out(44.98, 45.55, t, 2.5)); thing(R, 'school', sx, -.6, .02 * math.sin(t * 20) * (1 - stop), 3.0) if t > 44.9 else None
        px = -3.0 + 2.2 * stop; bob = .16 * abs(math.sin(t * 24)) * (1 - stop); p = np.array([px, -2.55 + bob]); r = STAND.copy(); r[[HL, HR]] = [(-.7, 1.5), (.7, 1.5)]; r[[EL, ER]] = [(-.8, .9), (.8, .9)]; P = pose2(p, (.22 * (1 - stop) - .15 * math.exp(-max(t - 45.6, 0) / .15) * (t > 45.6), 1.), .95, r)[0]; ln = -.62 * (1 - stop) + .75 * math.exp(-max(t - 45.55, 0) / .22) * math.cos(max(t - 45.55, 0) * 13) * (t > 45.55);
        x = np.linspace(0, 1, 60); L0 = np.array([P[HL][0], P[HL][1]]); R.line(np.stack([L0[0] - x * 13, L0[1] - x * 1.4 + np.sin(x * 11 + t * 26) * .55 * (1 - stop) * x], 1), .16, RED, 1.15, seed=.31); kid(R, P, np.zeros((12, 2)) + [9 * (1 - stop), 0], HSTY, .95, 'grin', (1, .2), 0, 0, 1.2, stool=False, hs=1.08); wheel(R, p + [0, -.28], .62, t) if stop < .5 else None; stack(R, P[HEAD][0] + .1, P[HL][1] + .25, t, ln, .82, False)
        say(R, 6, t, [(-6.0, 2.9, 3.0, W_, RED, -.10), (-3.0, 3.1, 3.0, W_, RED, .08), (1.9, 3.1, 2.5, W_, RED, -.05), (4.3, 2.95, 2.5, W_, RED, .05)], cam, off=44.86); say(R, 6, t, [(-6.2, 1.9, 3.3, Y_, INK, -.05), (-3.0, 2.1, 3.3, Y_, INK, .06)], cam, 4); return cam, bg
    e = t - C6[6]; k = kick(t, .12); z = .72 * (1 + .05 * k); s = shake(R, t, .06, z); cam = (s[0], 1.2 + s[1], z, 0); ph = t * .9; R.bg = '#FFE100'; cs = ['#FFE100', '#FF2F86', '#FFE100', '#00B4F5']
    for i in range(16):
        a, b = 2 * math.pi * i / 16 + ph, 2 * math.pi * (i + 1.04) / 16 + ph; r0 = 17 * min(e / .16, 1); c = np.array([0, 1.2]); R.fill(np.array([c + P2(a) * .1, c + P2(a) * r0, c + P2(b) * r0, c + P2(b) * .1]), cs[i % 4], w=.62, gap=.5, pr=1.05, ang=a + 1.35, seed=.1 * i, ov=0)
    j = sum(1.1 * max(1 - ((t - q - .16) / .16) ** 2, 0) for q in C6[6:]); p = np.array([0, -2.4 + j]); r = STAND.copy(); r[[HL, HR]] = [(-.7, 2.1), (.7, 2.1)]; r[[EL, ER]] = [(-1.0, 1.4), (1.0, 1.4)]; r[[FL, FR]] = [(-.45, -.6), (.45, -.6)]; P = pose2(p, (0, 1), 1.05, r)[0]; R.line(smooth([P[HL], P[HL] + [-2.2, -2.2], P[HL] + [-6, -2.9], P[HL] + [-13, -2.6]], 8), .16, RED, 1.15, seed=.31); kid(R, P, np.zeros((12, 2)), HSTY, 1.05, 'grin', (0, -.6), 0, 0, 1.25, stool=False, hs=1.1); stack(R, 0, P[HL][1] + .1, t, .10 * math.sin(t * 6), .9, False); say(R, 6, t, [(-4.9, .4, 4.6, W_, RED, -.10), (4.9, .4, 4.6, W_, RED, .10), (6.6, -3.0, 2.4, W_, RED, .1)], cam, 6, front=True); return cam, '#FFE100'
# ---------------- 抢光 47.95–57.3 ----------------
C7 = [c[1] for c in CH(7)]; TP = [(1.42, .0), (1.25, 1.12), (.55, 2.0), (-.60, 2.0), (-1.25, 1.12), (-1.42, .0), (-1.25, -1.1), (1.25, -1.1)]; GR = C7 + [51.88]; GK = [2, 0, 15, 13, 5, 8, 10, 11]; PB = list(np.arange(52.216, 56.9, BEAT * 2))
def ringG(t, i, cl=0.):
    p, d = slot(o1.TH + o1.RHO, 8.9 - 1.5 * cl, 4.95 - .75 * cl); b = math.atan2(d[i, 1], d[i, 0]) + math.pi; h = .22 * abs(math.sin((t - T0_) * math.pi / BEAT + i * .5)); return p[i] + P2(b) * h, P2(b)
T0_ = 2.786
def arm(R, a, b, col, sk, w=.17, point=False, t=0., k=1.):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; n = np.array([-d[1], d[0]]); m = a + d * .5 + n * .10 * math.sin(t * 9 + a[0]); q = smooth([a, m, b], 8); R.line(q, w * 1.35, INK, 1.1, seed=.2); R.line(q, w, col, 1.2, seed=.4); u = d / (np.linalg.norm(d) + 1e-6); v = np.array([-u[1], u[0]])
    if point: R.line(ell(b, w * .62, w * .62, u, 10), w * 1.35, INK, 1.2); R.line([b - u * .1, b + u * .55 * k], w * 1.05, INK, 1.2); R.line([b - u * .1, b + u * .5 * k], w * .6, sk, 1.3); R.line(ell(b, w * .62, w * .62, u, 10), w * .9, sk, 1.2)
    else: [R.line([b, b + (u * .28 + v * q0)], w * .7, sk, 1.3) for q0 in (-.2, 0, .2)]; R.line([b, b + u * .05], w * 1.5, sk, 1.3)
def home(t):
    """他站在圈中间，右手攥着线"""
    return np.array([0, -1.0])
def cordout(R, h, t, w=.14): R.line(smooth([h, h + [.5, -.7], (1.6, -2.7), (4.3, -4.2), (9, -6.4)], 8), w, RED, 1.15, seed=.31, jit=.006)
def rob(R, t):
    k = kick(t, .1); zi = ss(57.2, 57.5, t); z = .86 * (1 + .04 * k) + .12 * zi; s = shake(R, t, .04, z); cam = (s[0], s[1], z, 0); bg = page(R, [(47.95, '#FFD400', -.3)], t, cam, '#FFE100'); PP = []
    pas = t > 52.2; cl = .35 * ss(51.6, 52.4, t); hold = {}
    for i in range(16): S, d = ringG(t, i, cl); PP.append(pose2(S, d, .92, REST)[0])
    # 传来传去：每两拍一换手，从他头顶上飞过去
    n = sum(t >= q for q in PB) - 1; tl = []
    for m in range(8):
        i0 = GK[m]; seq = lambda q: (i0 + q * (5 + m % 3 * 2)) % 16; sz = .82 + .10 * max(n, 0) - .14 * (1 - ss(GR[m] + .1, GR[m] + .34, t)); at_ = lambda i: PP[i][HEAD] + (PP[i][HEAD] - PP[i][ST]) * (-.45 + .87 * ss(51.95, 52.2, t))
        if t < GR[m] + .10: p = np.array(TP[m]) + [0, .06 * math.sin(t * 8 + m)]
        elif t < GR[m] + .34: e = ss(GR[m] + .10, GR[m] + .34, t); p = np.array(TP[m]) * (1 - e) + at_(i0) * e
        elif not pas: p = at_(i0)
        else:
            e = min(max((t - PB[n] - m * .035) / (BEAT * 1.25), 0), 1); a, b = at_(seq(n)), at_(seq(n + 1)); e2 = e * e * (3 - 2 * e); p = a + (b - a) * e2; sz *= 1 + .9 * math.sin(math.pi * e2)
        if t > 56.7: g = (t - 56.7) * 5; p = p + p / (np.linalg.norm(p) + .1) * g * g
        tl.append((p, sz, m))
    for i in range(16): P = PP[i]; u = np.zeros((12, 2)); lk = -P[HEAD] / np.linalg.norm(P[HEAD]); kid(R, P, u, STY[i], 1., 'grin', lk, (.8 * snare(t, .16) if (i + n) % 2 else .5 * kick(t, .16)) if t > 51.6 else 0, 0, 1.08, hs=1.05)
    jp = 0. if not pas else 1.25 * max(math.sin(min((t - PB[n]) / (BEAT * 1.6), 1) * math.pi), 0) * (t < 56.6); tg = tl[n % 8][0] if pas and n >= 0 else np.array([0, 3.]); dr = tg / (np.linalg.norm(tg) + .1); c = home(t) + dr * jp * .55 + [0, jp * .4]; r = STAND.copy(); r[[HL, HR]] = [(-.62, .05), (.62, .05)]; P = pose2(c, (dr[0] * .25 * min(jp, 1), 1), .95, r)[0]
    if jp > .05: P[HL] = P[CHEST] + dr * 1.05 + [-.1, 0]; P[EL] = (P[HL] + P[CHEST]) / 2
    P[HR] = c + [.85, -.05]; cordout(R, P[HR], t); lk = dr if pas else (math.sin(t * 7), .3); lk = lk if t < 57.2 else (.7, -.6); kid(R, P, np.zeros((12, 2)), HSTY, .95, 'grin' if t < 49.2 else 'flat', lk, .5 * jp, 0, 1.2, stool=False, hs=1.08)
    for p, sz, m in sorted(tl, key=lambda q: q[1]): toy(R, TOYS[m], p[0], p[1], .3 * math.sin(m * 2 + t * 3) + (t > 56.7) * (t - 56.7) * 9, sz, t)
    for m in range(8):                                                  # 伸长的胳膊
        e = t - GR[m]
        if -.06 < e < .40: x = min((e + .06) / .12, 1) if e < .1 else 1 - ss(.1, .34, e); a = PP[GK[m]][CHEST]; arm(R, a, a + (np.array(TP[m]) - a) * x, STY[GK[m]][0], STY[GK[m]][2], .22, t=t)
    if t < 52.4: say(R, 7, t, [(-3.75, .60, 1.45, INK, 0, -.05), (-2.25, .70, 1.45, INK, 0, .05), (2.25, .70, 1.45, INK, 0, .05), (3.75, .62, 1.45, INK, 0, -.06), (-3.7, -.78, 1.4, INK, 0, .06), (-2.2, -.85, 1.4, INK, 0, -.05), (2.75, -.85, 1.7, INK, 0, .05)], cam, off=51.75, front=True)
    return cam, bg
SC2 = [(24.6, ghosts), (31.92, tower), (35.14, cry), (39.44, shop), (43.2, school), (47.95, rob)]
