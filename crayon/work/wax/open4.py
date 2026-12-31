# -*- coding: utf-8 -*-
"""2.786–18.47 秒，第四遍。风就是他。
大：画他的那根红线从他嘴里吹出来，在纸上绕圈；风从纸底下钻进去，一圈人从头开始被掀起来。
风：线绕成龙卷风，人都抓着这根线，越卷越高；他是风的脚，自己也在转。
吹：从风口往下看，一圈圈红线的尽头是他的嘴，字从他嘴里吹出来。
落座：线掉在地上。鼓响一下掉下来一个，他每次都慢半拍。
开场五字：换他们吹他，字推着他从左边滚到右边"""
from lib import *; from p1 import *; from act import *; import o1
T1, T2, T3, T4, T5 = 2.786, 5.51, 8.244, 10.97, 13.71; BIG = 1.55; H0 = np.array([0., HY - .55 * HS - .68 * HS])       # 他的脚
SKY = [(T1, '#0AA5FF', .5), (T2, '#FF2F86', -.6), (T3, '#00C98D', .9), (T4, '#FFD400', -.35)]
RR = 4.75                                                                # 圈的半径
# ---------- 镜头：盯哪、多远、俯仰、绕、焦距、画面里往哪挪 ----------
CA4 = [(2.786, 0, HC[1] + .05, 0, 1.70, .0, .0, 12, 0, 0), (2.95, 0, .3, .2, 6.2, .10, .02, 12, 0, 0), (3.30, 0, .15, .3, 11.6, .28, .04, 12, 0, 0), (3.75, 0, .1, 1.0, 10.8, .85, .08, 11, 0, 0), (4.25, 0, 0, 2.2, 5.6, 1.36, .02, 8.4, 0, -.2), (4.9, 0, 0, 2.5, 4.5, 1.52, -.35, 7.4, 0, -.1), (5.34, 0, 0, 2.6, 4.4, 1.56, -.62, 7.2, 0, -.1), (5.85, 0, 0, 5.9, 18.5, 1.50, -.75, 10.2, 2.9, -.2), (6.7, 0, 0, 6.3, 20.0, 1.52, -.5, 10.2, 3.1, 0), (7.4, 0, 0, 6.2, 17.5, 1.40, .5, 10, 1.4, 0), (7.95, 0, 0, 5.2, 14.2, .95, 2.0, 9.6, 0, 0), (8.35, 0, 0, 4.2, 12.6, .22, 3.6, 8.6, 0, 0), (9.2, 0, 0, 4.0, 12.0, .05, 6.2, 8.2, 0, 0), (10.1, 0, 0, 3.8, 12.2, .08, 9.6, 8.2, 0, 0), (10.75, 0, 0, 2.6, 12.4, .50, 11.8, 9, 0, 0), (11.05, 0, 0, 1.9, 9.6, 1.2, 12.566, 10, 0, 0)]
def reel(t):
    """风转了多少"""
    return PHI(t) * 1.15 + 2.2 * (t - T1)
def radius(h): return .12 + .50 * np.maximum(np.asarray(h, float) - MZ, 0) ** 1.22
def sway4(h, t): q = np.clip((np.asarray(h, float) - MZ) / 7, 0, 1.2) ** 1.3; return 1.2 * q * np.sin(t * 2.6 - np.asarray(h) * .55), 1.2 * q * np.cos(t * 2.1 - np.asarray(h) * .5)
TOP = lambda t: MZ + .2 + 8.0 * ss(5.42, 6.2, t) * (1 - ss(10.86, 11.1, t))
NT = 12.5
def coil(u, t, j=0):
    """龙卷风就是一根线：u 0 在他嘴里，1 在最上头"""
    u = np.asarray(u, float); h = MZ + (TOP(t) - MZ) * u ** .92; a = u ** .8 * NT * 2 * np.pi - reel(t) * 2.1 + j * 2.1; wob = 1 + .06 * np.sin(u * 40 + math.floor(t * 12) * 1.7 + j) + .05 * np.sin(u * 17 - t * 9); r = radius(h) * wob; ax, ay = sway4(h, t); return np.stack([ax + np.cos(a) * r, ay + np.sin(a) * r, h + .10 * np.sin(a * 1.0 + t * 3) * u], -1)
def flat_spiral(u, t):
    """刚吹出来的时候，线在纸上绕圈往外跑"""
    u = np.asarray(u, float); k = t - T1; R1 = 10.5 * (1 - math.exp(-k * 1.35)); r = .12 + R1 * u ** .85; a = u ** .7 * 5.2 * 2 * np.pi - k * 5.0; lift = ss(4.2, 5.4, t); return np.stack([np.cos(a) * r * (1 + .05 * np.sin(u * 50 + math.floor(t * 12))), np.sin(a) * r * (1 + .05 * np.cos(u * 43 + math.floor(t * 12))), .05 + MZ * (1 - u) ** 10 * ss(3.3, 4.3, t) + lift * u * 1.6 + .12 * np.sin(u * 30 - t * 14) * ss(3.2, 4., t)], -1)
def line_of_wind(D, t):
    n = 560; u = np.linspace(0, 1, n); v = ss(5.36, 6.0, t); P = flat_spiral(u, t) * (1 - v) + coil(u, t) * v if v < 1 else coil(u, t)
    mouth = him_mouth(t); q = np.exp(-u * 60)[:, None]; P = P * (1 - q) + mouth * q; gone = ss(T4 - .02, T4 + .55, t)
    if gone >= 1: return
    if gone > 0: g = np.clip((t - T4) * 1.0 - (1 - u) * .10, 0, None); P[:, 2] = np.maximum(P[:, 2] - 24 * g ** 2, .06); P[:, :2] *= (1 + .5 * g[:, None])
    w = (.11 + (.20 + .08 * v) * u ** .7) * min((t - T1) * 9, 1) * (1 - gone * .3); [D.line3(P[a:a + 41], w[a:a + 41], RED, 5, pr=1.25, seed=.31, h=1.25, jit=.006) for a in range(0, n - 1, 40)]
    if v > .2:                                                           # 风里头的碎线，顺着同一个圈
        rs = np.random.default_rng(5); cs = ['#FFFFFF', RED, '#FFFFFF', '#FFE600', '#C00F26', '#1B49FF']
        for j in range(84):
            u0, ln, ww, rr = rs.random(), rs.uniform(.02, .08), rs.uniform(.06, .19), rs.uniform(.62, 1.10); c0 = (u0 + t * rs.uniform(.12, .3)) % 1; x = np.linspace(max(c0 - ln * (1 - .5 * c0), 0), c0, 26); Q = coil(x, t, .9 + j); ax, ay = sway4(Q[:, 2], t); A = np.stack([ax, ay], 1); Q[:, :2] = A + (Q[:, :2] - A) * rr; b = min(c0 * 6, 1) * min((1 - c0) * 6, 1) * v * (1 - gone); D.line3(Q, ww * (.5 + 1.3 * c0) * b, cs[j % 6], 6, pr=1., taper=.25, seed=j * .13)
# ---------- 他 ----------
def him_yaw(t): return reel(t) * 1.6 * ss(5.45, 6.2, t) * (1 - ss(10.9, 11.0, t)) if t < T4 else 0.
def him_mouth(t):
    v = ss(3.05, 3.9, t); return np.array([0, HC[1] - .27 * HS, .05]) * (1 - v) + np.array([.0, 0, MZ]) * v
def him4(R, D, c, t, shd):
    """吹：吸足一口，整个身子往后弓；吹出来，身子被顶成一张弓；风起来以后他自己成了陀螺"""
    k = kick(t, .10); up = ss(3.0, 3.7, t); sp = ss(5.45, 6.2, t); ya = him_yaw(t); g = .85 + .15 * math.sin(t * 44); r = STAND.copy(); V = np.zeros((12, 2)); sg = 1.
    if t < 5.45: a = 1 - math.exp(-max(t - T1, 0) * 9); f = .10 * math.sin(t * 31); r[[HL, HR]] = [(-.55 - .55 * a, .05 + 1.0 * a + f), (.55 + .55 * a, .05 + 1.0 * a - f)]; r[[EL, ER]] = [(-.62 - .1 * a, .72 + .25 * a), (.62 + .1 * a, .72 + .25 * a)]; r[[FL, FR], 0] = [-.2 - .22 * a, .2 + .22 * a]; r[[KL, KR], 0] = [-.34 - .1 * a, .34 + .1 * a]; r[HIP, 1] -= .12 * a + .10 * k; r[HEAD, 1] -= .10 * k; tn, bk = .25 * math.sin(t * 5), False
    else:
        cs, sn = math.cos(ya), math.sin(ya); q = t * 26; r[[HL, HR]] = [(-1.18 * abs(cs) - .15, 1.10 + .20 * sn + .1 * k), (1.18 * abs(cs) + .15, 1.10 - .20 * sn + .1 * k)]; r[[EL, ER]] = [(-.62 * abs(cs) - .1, 1.12 + .10 * sn), (.62 * abs(cs) + .1, 1.12 - .10 * sn)]; r[FL], r[FR], r[KL], r[KR] = (-.10, -.70), (.06, -.62), (-.16, -.10), (.18, -.10); r[HIP, 0] = .10 * math.sin(ya * .5); r[HEAD] += [.08 * math.sin(ya + 1), .16 + .06 * k]; tn, bk = 1.1 * sn, cs < -.15
    P = pose2((0, HY - .55 * HS), (0, 1), HS, r)[0]; n0 = len(R.S); kid(R, P, V, HSTY, HS, 'scream', (0, .0), .92 * g, 0, 1.15 + .2 * k, stool=False, hs=1.12, turn=tn, back=bk, blink=False); sleeves(R, P, HS); b = 1 + (BIG - 1) * up + .25 * sp; b *= 1 + .05 * k
    paper(D, n0, H0, (0, 1), (0, H0[1] * (1 - up), .02), peel(up, .10 * (1 - up), t, 0, min(1.5, c.pit + .35) if t < 9 else 1.5), 2.4 * HS, s=b * (MZ / 3.30), bill=1., sway=(lambda q: .16 * np.sin(q * 3.2 - ya) * np.clip(q, 0, 1) * sp), shade=shd if up > .3 else None)
# ---------- 一圈人 ----------
US = np.array([.50 + .50 * ((i * .618 + .07) % 1) for i in range(N)])          # 各抓着线的哪一段
def grip(t, i, sg):
    """坐在凳子上被吹：先歪，再被掀得只剩两只手扒着凳子，身子横着飘。→ 姿势（x 朝风吹去的那边）"""
    w = t * 21 + i * 2; k = kick(t, .16); r = REST.copy(); r[[HL, HR]] = [(-.42, .08), (.42, .08)]; r[[EL, ER]] = [(-.62, .60), (.66, .60)]; a = .18 + .55 * ss(3.7, 4.5, t) * (.7 + .5 * k)
    for q in (CHEST, HEAD): r[q] = [math.sin(a * (1.0 if q == CHEST else 1.25)) * r[q][1], math.cos(a) * r[q][1]]
    r[[EL, ER], 0] += .35 * math.sin(a); r[[FL, FR]] += np.array([(.30, .25), (.40, .35)]) * ss(3.8, 4.4, t) + .10 * np.array([(math.sin(w), math.cos(w)), (math.cos(w), math.sin(w))]); r[[KL, KR], 0] += .15 * ss(3.8, 4.4, t)
    f = r.copy(); u0 = .10 + .75 * ((i * .618 + .3) % 1); u = lambda l: u0 + .26 * math.sin(w * .5 - l * 1.25) * min(l * .5, 1) + .25 * (1 - k) - .10 * l; pts = {CHEST: 1.02, HIP: 1.90, KL: 2.42, FL: 3.0, KR: 2.40, FR: 2.95}; X = np.array([0., .10])
    f[[HL, HR]] = [(-.10, .16), (.22, .14)]; f[CHEST] = [math.cos(u(1.)) * 1.02, .14 + math.sin(u(1.)) * 1.02]; f[HEAD] = f[CHEST] + [-.12 - .1 * k, .84]; f[HIP] = [1.88, .12 + math.sin(u(1.9)) * 1.88]
    for kq, fq, l, o in ((KL, FL, 2.4, .16), (KR, FR, 2.4, -.14)): f[kq] = [2.42, .10 + math.sin(u(2.4)) * 2.42 + o]; f[fq] = [2.95, .08 + math.sin(u(3.)) * 2.95 + o * 1.6 + .15 * math.sin(w + o * 9)]
    f[EL] = (f[HL] + f[CHEST]) / 2 + [0, -.10]; f[ER] = (f[HR] + f[CHEST]) / 2 + [.04, .14]; f[ST] = [0, 0]; o = 4.30 + .55 * ((i * .618) % 1); q = max(snap(t - o, 2.4, .5), 0); return r * (1 - q) + f * q, q
def crowd4(R, D, c, t, shd):
    """掀起来 → 扒着凳子飘 → 手换到线上，被卷走"""
    for i in range(N):
        a = TH[i]; tr = 2.93 + .20 * ((i * .37) % 1) + .25 * (1 - math.sin(a)) * .4; p = float(np.clip((t - tr) / .62, 0, 1)); fl = .07 + .10 * ss(3.7, 5.2, t); go = 5.44 + .030 * ((i * 7) % 16); v = ss(go, go + .50, t); pf = P2(a) * [AX, BY]; pr = P2(a) * RR; u0 = ss(2.95, 3.9, t); q = pf * (1 - u0) + pr * u0
        lk = (.5 * math.sin(t * 7 + i), .5); w = t * 19 + i * 2; V = np.zeros((12, 2)); op = .25 + .7 * ss(3.2, 4.2, t) * (.6 + .4 * kick(t, .2)) if t > tr else 0.
        sx = float(P2(a) @ c.X[:2]); sg = 1 if sx + .01 * (i % 2 * 2 - 1) > 0 else -1
        if v <= 0:
            r, fq = grip(t, i, sg); r2, _ = grip(t - .06, i, sg); r[HEAD] = r2[HEAD]; d = np.array([math.cos(a) / AX, math.sin(a) / BY]) + .35 * P2(a) / BY; d /= np.linalg.norm(d); P = put(r, pf, d, .92, sg); V[HEAD] = np.array([sg * 10 * ss(3.6, 4.6, t), 0]); n0 = len(R.S); seat(R, pf, d, .95); kid(R, P, V, STY[i], .95, 'scream' if op > .3 else 'flat', lk, op, 0, 1.0 + .25 * op, stool=False, hs=1.05, turn=-.35 * sg * ss(3.8, 4.5, t))
            paper(D, n0, pf, d, (q[0], q[1], .56 * ss(0, 1, p)), peel(p, fl, t, i, min(1.45, max(c.pit + .30, .2))), 2.35, s=1 + .15 * u0, bill=ss(.1, .9, p), shade=shd if p > .25 else None); continue
        # 在线上：手抓着，身子拖在后头甩
        T_ = float(np.clip(US[i] - .05 * math.sin(t * 1.3 + i), .3, 1)); g = coil(T_, t); g2 = coil(T_ + .004, t); tan = g - g2; tan /= np.linalg.norm(tan) + 1e-9; ax, ay = sway4(g[2], t); ot = np.array([g[0] - ax, g[1] - ay, 0]); ot /= np.linalg.norm(ot) + 1e-9; B3 = -tan * .85 + ot * .75 + np.array([0, 0, -.35]); bx, by = -(B3 @ c.X), -(B3 @ c.Y); L_ = math.hypot(bx, by) + 1e-6; dd = np.array([bx, by]) / L_
        r = STAND.copy(); sw = lambda y: .22 * math.sin(w * .55 - y * 1.6) * (3. - y) * .4; r[[HL, HR]] = [(-.10, 2.96), (.10, 3.0)]; r[[EL, ER]] = [(-.50, 2.10), (.50, 2.10)]; r[FL], r[FR] = (-.30 + .22 * math.sin(w), -.85), (.26 + .22 * math.sin(w + 1.1), -.95); r[KL], r[KR] = (-.24 + .12 * math.sin(w), -.18), (.22 + .12 * math.sin(w + 1.1), -.22); r[:, 0] += [sw(y) for y in r[:, 1]]; r[[HL, HR], 0] -= sw(3.)
        P = pose2((0, 0), dd, 1., r)[0]; H_ = (P[HL] + P[HR]) / 2; V[HEAD] = dd * 9; s_ = (.62 + .26 * FR0[i]) * (1 + .62 * ss(7.2, 8.1, t)); b0 = Z3(q[0], q[1], .6) * (1 - v) + g * v; b0[2] += 1.5 * math.sin(math.pi * v)
        if t < T4 + .02: n0 = len(R.S); kid(R, P, V, STY[i], 1., 'scream', (math.sin(t * 9 + i), math.cos(t * 7 + i)), .95, 0, 1.3, stool=False, hs=1.08); D.card(n0, H_, b0, c.X * s_, c.Y * s_, shade=shd, dz=-.15)
        f_ = go + .05; e = t - f_                                         # 凳子自己飞
        if e > 0: n0 = len(R.S); hh = min(e * 9, 3.6 + 5 * FR0[i]) + .5 * math.sin(t * 2 + i); aa = a + reel(t) * (.55 + .2 * FR0[i]) - reel(f_) * .55; rr = RR + (float(radius(hh)) + 2.1 - RR) * min(e * 1.4, 1); seat(R, (0, 0), P2(t * 7 + i), .75); D.card(n0, (0, 0), (math.cos(aa) * rr, math.sin(aa) * rr, hh), c.X, c.Y, shade=shd)
TH4 = [('school', -7.2, 3.4, .1, 1.25), ('sun', 7.2, 4.0, 0, 1.2), ('tree', 8.2, -.6, 0, 1.25), ('tree', -8.6, -1.2, 0, 1.25), ('clock', 3.4, 6.6, 0, .85), ('car', -3.6, 6.8, .1, .95), ('robot', 7.0, -4.6, .2, 1.)]
def things4(R, D, c, t, shd):
    for i, (k, x, y, a, s) in enumerate(TH4):
        p = float(np.clip((t - 3.05 - .05 * i) / .6, 0, 1)); go = 5.75 + .12 * i; e = ss(go, go + .7, t); h = e * (MZ + 2.2 + 5.5 * ((i * .41) % 1) + .5 * math.sin(t * 2 + i)); q = math.atan2(y, x) + (reel(t) * .5 - reel(go) * .5) * (t > go); r = math.hypot(x, y) * 1.12 * (1 - e) + (float(radius(h)) + 2.6) * e; r += 16 * ss(10.5, 11.2, t); n0 = len(R.S); thing(R, k, 0, 0, a + e * (t * 2.2 + i), s)
        if e <= 0: paper(D, n0, (0, -1. * s), (0, 1), (x, y - 1. * s, .02), peel(p, .10 * ss(3.6, 5.2, t), t, i, min(c.pit + .3, 1.45)), 2. * s, s=1.15, bill=1, shade=shd if p > .3 else None)
        else: D.card(n0, (0, 0), (math.cos(q) * r, math.sin(q) * r, 1.0 + h), c.X * 1.15, c.Y * 1.15, shade=shd)
def letters(R, D, c, t):
    # 大：写在纸上，人踩着；风从底下一掀，一笔一笔揭下来卷走
    if T1 - .03 < t < 4.9:
        q = t - T1; n0 = len(R.S); z = 1 + .16 * math.exp(-max(q - .22, 0) / .06) * (q > .21); han(R, '大', 0, .1, 8.4 * z, min((q + .03) / .24, 1), INK, wt=.125, wild=1.2, keep=True); A = R.S[n0:]; del R.S[n0:]
        for m in range(0, len(A), 2):
            o = 3.62 + .26 * (m // 2); e = max(t - o, 0); B = A[m:m + 2]; R.S += B; n1 = len(R.S) - len(B); X_ = np.concatenate(B)[:, :2]; ct = X_.mean(0)
            if e <= 0: D.ground(n1, 1.2, 1.7e6 - m)
            else: an = e * 5.5; rr = 1 + e * 1.6; cp = np.array([ct[0] * math.cos(an) - ct[1] * math.sin(an), ct[0] * math.sin(an) + ct[1] * math.cos(an)]) * rr + P2(an + m) * e * 4; y_ = an * 1.2; tl = min(e * 2.4, 1.2); D.card(n1, ct, (cp[0], cp[1], .1 + 5.5 * e ** 1.6), Z3(math.cos(y_), math.sin(y_), .3 * math.sin(tl)), Z3(-math.sin(y_) * math.cos(tl), math.cos(y_) * math.cos(tl), math.sin(tl)))
    # 风：写在左边的天上，被卷进去
    if T2 - .03 < t < 7.6:
        q = t - T2; n0 = len(R.S); z = 1 + .16 * math.exp(-max(q - .22, 0) / .06) * (q > .21); han(R, '风', 0, 0, 6.6 * z, min((q + .03) / .24, 1), INK, wt=.125, wild=1.2, keep=True); A = R.S[n0:]; del R.S[n0:]; dp = 13.; sc = dp / c.f
        for m in range(0, len(A), 2):
            o = T2 + 1.02 + .12 * (m // 2); e = max(t - o, 0); x = min(e / .62, 1);
            if x >= 1: continue
            B = A[m:m + 2]; ct = np.concatenate(B)[:, :2].mean(0); R.S += B; w0 = c.eye + c.F * dp + (c.X * (-3.9 + ct[0] - c.off[0]) + c.Y * (.35 + ct[1] - c.off[1])) * sc; g = coil(.55 + .06 * (m // 2), t); x2 = x * x; sp_ = x * 7; k_ = sc * (1 - .72 * x2); C3 = w0 * (1 - x2) + g * x2; D.card(len(R.S) - len(B), ct, C3, (c.X * math.cos(sp_) + c.Y * math.sin(sp_)) * k_, (c.Y * math.cos(sp_) - c.X * math.sin(sp_)) * k_)
    # 吹：从他嘴里，顺着风筒冲到镜头前
    if T3 - .03 < t < T3 + 1.5:
        q = t - T3; x = 1 - math.exp(-q * 7.5); ex = max(q - .72, 0); d0 = c.d((0, 0, MZ)); dp = d0 * (1 - x) + 5.0 * x - ex * ex * 16
        if dp > .8: n0 = len(R.S); han(R, '吹', 0, 0, 1, min((q + .05) / .16, 1), INK, wt=.125, wild=1.2, keep=True); s3 = (.6 * (1 - x) + 3.1 * x); C3 = c.eye + c.F * dp + c.X * .0; ro = .5 * (1 - x) - ex * 1.2; D.card(n0, (0, 0), C3, (c.X * math.cos(ro) + c.Y * math.sin(ro)) * s3, (c.Y * math.cos(ro) - c.X * math.sin(ro)) * s3, key=dp)
def fly4(R, t):
    cv = hermite(CA4, t); k_ = kick(t, .08) + .6 * snare(t, .06); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * k_; c = Cam3(cv[:3] + sh, cv[3] * (1 - .035 * k_), max(cv[4], 0), cv[5], .08 * math.sin(t * 1.7) * ss(5.6, 6.6, t) * (1 - ss(9.8, 10.6, t)), cv[6], (cv[7], cv[8])); cur = [f for f in SKY if t >= f[0] - .02]; col = cur[-1][1]; prev = cur[-2][1] if len(cur) > 1 else '#FFFDF6'; e = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (18, 46)); flood(R, prev, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, col, min((e + .02) / .22, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col, amt=min(e / .18, 1) if e < .2 else 1, seed=len(cur)); shd = (dark(col, .74), (.42, .30))
    things4(R, D, c, t, shd); crowd4(R, D, c, t, shd); him4(R, D, c, t, shd); line_of_wind(D, t); letters(R, D, c, t); return D.flush(), col
# ================= 落座：鼓响一下掉下来一个，他每次都慢半拍 =================
SA = lambda j: math.pi * .62 - j * math.pi / 8                             # 第 j 把凳子在圈上的哪儿（往右数）
LT = {0: 10.97, 14: 11.65, 2: 11.65, 15: 11.99, 3: 11.99, 1: 12.20, 4: 12.20, 13: 12.33, 5: 12.33, 12: 12.51, 6: 12.51, 7: 12.84, 8: 13.01, 9: 13.19, 10: 13.37, 11: 13.47}
WHOS = [3, 9, 0, 13, 6, 10, 15, 7, 12, 2, 8, 5, 14, 1, 4, 11]                 # 坐第 j 把的是谁
AP = [(11.18, 1.2), (11.58, 2.0), (11.74, 2.0), (11.95, 3.0), (12.03, 3.05), (12.18, 4.0), (12.32, 5.0), (12.50, 6.0), (12.80, 7.0), (12.90, 7.05), (12.99, 8.0), (13.17, 9.0), (13.34, 10.0), (13.47, 11.0), (13.66, 11.75), (14.4, 11.95)]
def slotj(t): return float(np.interp(t, [q[0] for q in AP], [q[1] for q in AP]))
def slotc(t):
    """镜头跟着他，但慢一点、稳一点"""
    x = np.linspace(-.16, .10, 14); return float(np.mean([slotj(t + q) for q in x]))
def cam_run(t):
    a = SA(slotc(t)); q = ss(11.0, 11.5, t); st = ss(13.5, 14.2, t); k = kick(t, .08) + .7 * snare(t, .06); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .06 * k * (1 - .7 * st); r = 3.5 * q; T = Z3(math.cos(a) * r, math.sin(a) * r, 1.9 - .25 * st) + sh; e0 = np.array([0, 0, 1.9, 9.6, 1.2, 12.566, 10.]); yaw = a - math.pi / 2; yaw += 4 * math.pi if q < 1 else 0; m = np.array([0, 0, 0, 6.3 - .5 * st, 1.36 + .06 * st, yaw, 8.0 + .6 * st]); v = e0 * (1 - q) + m * q; return Cam3((T[0] * 1., T[1], e0[2] * (1 - q) + T[2] * q), v[3] * (1 - .03 * k), v[4], v[5], .05 * math.sin(t * 9) * q * (1 - st), v[6])
def me_run(t):
    """→ 姿势（x 朝右）、在圈上的位置 j、离圆心多远、离地多高、朝哪、嘴"""
    j = slotj(t); v = (slotj(t + .02) - slotj(t - .02)) / .04; ph = j * .95 * 1.32 / stride(.80, .36) * 1.6; r = 3.3; z = 0.; face_ = 1.; gp = .3; md = 'scream'
    if t < 11.2: q = t * 13; a = .42 * math.sin(q) * (1 - ss(10.97, 11.25, t)); P = STAND.copy(); P[:, 0] += [y * .30 * math.sin(q - y * .8) for y in P[:, 1]]; P[[HL, HR]] = [(-.85, .7 + .3 * math.sin(q)), (.85, .7 - .3 * math.sin(q))]; return P, j, 0., 0., 1., .25, 'flat'
    run = gait(ph, g=0., **RUN); hit = [q for q in (11.65, 11.99, 12.20, 12.33, 12.51, 12.84, 13.01, 13.19, 13.37) if q <= t]; nx = [q for q in (11.65, 11.99, 12.84) if q > t - .001]; P = run
    if nx and nx[0] - t < .16:                                         # 屁股都撅过去了
        e = 1 - (nx[0] - t) / .16; e = e * e * (3 - 2 * e); s_ = REST.copy(); s_[[HL, HR]] = [(-.85, .75), (.80, .95)]; s_[[EL, ER]] = [(-.7, .9), (.72, .95)]; s_[HEAD] = [.12, 1.95]; P = run * (1 - e) + s_ * e; r = 3.3 + .75 * e; gp = .1; md = 'grin'
    if hit and t - hit[-1] < .30:                                       # 被人先坐了，弹起来
        e = (t - hit[-1]) / .30; big = hit[-1] in (11.65, 11.99, 12.84); h = 4 * e * (1 - e) * (1.0 if big else .35); z = h; w = 1 - e; s_ = STAND.copy(); s_[[HL, HR]] = [(-.95, 2.1), (.95, 2.2)]; s_[[EL, ER]] = [(-.85, 1.35), (.85, 1.4)]; s_[[FL, FR]] = [(-.62, -.30), (.62, -.25)]; s_[[KL, KR]] = [(-.55, .05), (.55, .05)]; m = min(e * 6, 1) * min(w * 2.2, 1) * (1 if big else .55); P = P * (1 - m) + s_ * m; r = 3.3 + .75 * w * w * big; gp = .9 * m + .3 * (1 - m)
    if t > 13.44:                                                       # 最后一下整个人扑过去，趴地上
        e = min((t - 13.44) / .24, 1); dv = STAND.copy(); dv[[HL, HR]] = [(-.10, 3.0), (.22, 2.95)]; dv[[EL, ER]] = [(-.40, 2.1), (.45, 2.1)]; dv[[FL, FR]] = [(-.25, -.85), (.2, -.75)]; an = ss(0, .18, t - 13.44) * 1.50; Q = dv @ np.array([[math.cos(an), -math.sin(an)], [math.sin(an), math.cos(an)]]); Q[:, 1] += .10; P = P * (1 - ss(0, .10, t - 13.44)) + Q * ss(0, .10, t - 13.44); z = .75 * 4 * e * (1 - e) - .34 * ss(.12, .24, t - 13.44); gp = .8 * (1 - ss(13.7, 13.9, t)); r = 3.3
        up = ss(14.28, 14.50, t); wk = ss(13.95, 14.1, t) * (1 - up); P[HEAD] += np.array([-.10, .34]) * wk; P[CHEST] += np.array([0, .10]) * wk
        if up > 0: P = P * (1 - up) + (STAND + idle(t)) * up; z = z * (1 - up)
    return P, j, r, z, face_, gp, md
def at3(j, r): a = SA(j); return np.array([math.cos(a) * r, math.sin(a) * r])
def seats3(R, D, c, t, shd, t0=T4):
    for j in range(16):
        i = WHOS[j]; L_ = LT[j]; q = at3(j, RR + 6.5 * out(14.36 + .02 * (j % 4), 14.75 + .02 * (j % 4), t, 2)); n0 = len(R.S); lt = T4 + .03 + .012 * ((j * 7) % 16)          # 凳子先掉下来
        fz = max((lt - t) * 34, 0); bo = .5 * abs(math.sin((t - lt) * 16)) * math.exp(-(t - lt) * 9) if t > lt else 0
        if fz > 13: continue
        e = t - L_; e0 = Z3(q[0], q[1], .60 + fz + bo)
        if e < -.24: seat(R, (0, 0), (0.12 * math.sin(j * 3 + t * 8 * (t < lt)), 1), .95); D.card(n0, (0, 0), e0, c.X, Z3(0, 0, 1), shade=shd); continue
        me = at3(slotj(t), 3.3); dx = float((np.append(me - q, 0)) @ c.X); lk = (np.clip(dx * .5, -1, 1), -.1); w = t * 23 + i; V = np.zeros((12, 2)); sq = 0.; h = 0.
        if e < 0: r = STAND.copy(); r[[HL, HR]] = [(-.8, 2.3 + .2 * math.sin(w)), (.8, 2.3 + .2 * math.cos(w))]; r[[EL, ER]] = [(-.8, 1.5), (.8, 1.5)]; r[[FL, FR]] = [(-.5 + .1 * math.sin(w), -.3), (.5, -.35 + .1 * math.cos(w))]; r[[KL, KR]] = [(-.5, .1), (.5, .1)]; h = 13 * (-e / .24) ** 1.0; V[HEAD, 1] = -28; md, gp = 'scream', .9; seat(R, (0, 0), (0, 1), .95); D.card(n0, (0, 0), e0, c.X, Z3(0, 0, 1), shade=shd); n0 = len(R.S)
        else: sp = snap(e, 5.5, .28); r = REST + idle(t, i) * .8 * min(e, 1); sq = .75 * (1 - sp) if e < .5 else 0.; r[CHEST, 1] -= .42 * (1 - sp); r[HEAD, 1] -= .62 * (1 - sp); r[[HL, HR]] += np.array([(-.35, .5), (.35, .5)]) * (1 - sp); r[[FL, FR]] += np.array([(-.25, .3), (.25, .3)]) * (1 - sp); md, gp = 'grin', .9 * math.exp(-e / .10); ha = ss(13.6, 13.75, t); r[HEAD, 1] += .06 * ha * abs(math.sin(t * 9 + i)); seat(R, r[ST], (0, 1), .95)
        P = put(r, (0, 0)); kid(R, P, V, STY[i], .95, md, lk, gp, 0, 1.05 + .3 * (e < 0), stool=False, hs=1.06, sq=sq); D.card(n0, (0, 0), (q[0], q[1], .60 + bo + h), c.X, Z3(0, 0, 1), shade=shd)
        if 0 <= e < .3: n0 = len(R.S); crumbs(R, (0, 0), e, 1.5, '#FFFFFF', j); D.card(n0, (0, 0), (q[0], q[1], .55), c.X, Z3(0, 0, 1))
def race(R, t):
    c = cam_run(t); col = '#FFD400'; R.bg = col; D = Deep(R, c, col, (18, 46)); e = t - T4; flood(R, '#00C98D', 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, col, min((e + .02) / .22, 1), -.35, seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col, amt=min(e / .18, 1) if e < .2 else 1, seed=4); shd = (dark(col, .74), (.20, .16)); seats3(R, D, c, t, shd)
    if t < T4 + .7: line_of_wind(D, t) if t < T4 + .55 else None
    if t < 14.44:
        fn = lambda q: me_run(q)[0]; P, V = moving(fn, t, k=.8); _, j, r, z, sg, gp, md = me_run(t); p = at3(j, r) if r > 0 else np.zeros(2); en = ss(11.02, 11.25, t); p = p * en if t < 11.3 else p; V = V * .35; V[HEAD, 0] -= 6 * (11.3 < t < 13.4); n0 = len(R.S); b = 1.22; fast = 11.25 < t < 13.44; kid(R, put(P, (0, 0), s=.95), V, HSTY, .95, md, (.9, .1) if t < 13.7 else (math.sin(t * 5) * .8, .5), gp, 0, 1.3, stool=False, hs=1.1, turn=.7 if fast else 0, toe=1 if fast else 0, blink=13.9 < t < 13.98 or 14.12 < t < 14.19); sleeves(R, put(P, (0, 0), s=.95), .95); D.card(n0, (0, -.68 * .95), (p[0], p[1], z * 1.1), c.X * b, Z3(0, 0, 1) * b, shade=shd, dz=-2.2 if t > 13.4 else 0)
    return D, c
# ================= 开场五字：换他们吹他 =================
C0_ = [q[1] for q in CH(0)]; SIDE = (-1, 1, -1, 1, 0); XB = 4.3
def tossed(t):
    """他在画面里的 x、离地、转了多少、压扁多少"""
    K_ = [(C0_[0], XB), (C0_[1], -XB), (C0_[2], XB), (C0_[3], .1)]; x, z, a, sq = -.35, 0., 0., 0.
    for (q, x1), dur in zip(K_, (.42, .46, .50, .30)):
        if t < q: break
        x0 = x; e = min((t - q) / dur, 1); u = 1 - (1 - e) ** 2.4; x = x0 + (x1 - x0) * u; z = 1.7 * abs(math.sin(math.pi * min(e * 1.05, 1) * 1.5)) * (1 - e) ** .5; a += (1 if x1 > x0 else -1) * 2 * math.pi * (1 - (1 - e) ** 2); f = t - q - dur * .8; sq = .7 * math.exp(-f / .07) * math.cos(f * 30) if f > 0 else 0.
    return x, z, a, sq
def blower(R, t, sd, k):
    """画面边上的大脸：先吸一口，腮帮子鼓起来，再吹"""
    i = {(-1, 0): 0, (-1, 1): 5, (1, 0): 13, (1, 1): 12}[(sd, k)]; en = ss(14.36 + .10 * k + .06 * (sd > 0), 14.62 + .10 * k + .06 * (sd > 0), t) * (1 - ss(18.2, 18.45, t) * 0); mine = [q for q, d in zip(C0_, SIDE) if d == sd]; pf = max([ss(q - .50, q - .06, t) * (1 - ss(q, q + .10, t)) for q in mine] + [0]); bl = max([ss(q - .02, q + .04, t) * (1 - ss(q + .34, q + .50, t)) for q in mine] + [0]); s_ = (3.0, 1.9)[k]; x = sd * ((7.0, 5.9)[k] + 4.5 * (1 - en) + .55 * pf - .75 * bl); y = (-.35, -3.05)[k] + .12 * math.sin(t * 5 + i) + .25 * pf - .1 * bl; r = REST.copy(); r[HEAD] = [0, 2.0]; r[CHEST] = [.35 * pf - .55 * bl, 1.1]; d = (sd * (.10 * pf - .16 * bl), 1); P = put(r, (x, y - 2.0 * s_), d, s_, -sd); V = np.zeros((12, 2)); V[HEAD] = [-sd * 16 * bl, 0]
    kid(R, P, V, STY[i], s_, 'scream' if bl > .1 else 'flat' if pf > .12 or .12 < t - max([q for q in mine if q < t] + [0]) < .55 else 'grin', (-sd * .95, -.1), .30 * bl if bl > .1 else 0, .95 * pf + .35 * bl, 1.05 + .3 * bl, stool=False, hs=1.0 + .13 * pf - .05 * bl, turn=-.55 * sd, w=.060, sq=.12 * pf); u = P[HEAD] - P[CHEST]; u /= np.linalg.norm(u); vv = np.array([u[1], -u[0]]); r_ = .62 * s_ * (1.0 + .13 * pf - .05 * bl); return P[HEAD] + (vv * -.30 * sd - u * .50) * r_, bl
def gust(R, t, m, sd, bl, n=26):
    """从嘴里吹出来的风，一路吹到对面"""
    rs = np.random.default_rng(31 + (sd > 0)); cs = ['#FFFFFF', '#FFFFFF', '#1B49FF', RED, '#FFFFFF', '#00B8D9']
    for q0 in [q for q, d in zip(C0_, SIDE) if d == sd and -.02 < t - q < .62]:
        e = t - q0
        for j in range(n): dl, sp, y1, ln, ww = rs.uniform(0, .16), rs.uniform(28, 44), rs.uniform(-3.4, 2.6), rs.uniform(2.5, 6.5), rs.uniform(.07, .22); h = (e - dl) * sp; x = np.linspace(max(h - ln, 0), max(h, 0), 26); y = m[1] + (y1 - m[1]) * np.clip(x / 7., 0, 1) ** .8 + .16 * np.sin(x * 1.5 + j - t * 20); R.line(np.stack([m[0] - sd * x, y], 1), ww * (1 - ss(.35, .6, e)), cs[j % 6], 1., taper=.3, seed=j * .13) if h > .2 and h - ln < 17 else None
def puffed(R, t):
    D, c = race(R, 14.44 if t < 0 else t); x, z, a, sq = tossed(t); col = '#FFD400'; n0 = len(R.S)
    p0 = np.append(at3(slotj(14.44), 3.3), 0.); dh = c.d(p0); sc = dh / c.f; g0 = c.p(p0)[0][1]                             # 他脚底在画面里的高度
    G_ = D; bg = D.flush(); mk = len(R.S); T_ = [char for char, _, _ in CH(0)]; idx = [k for k, q in enumerate(C0_) if t > q - .02]; k = idx[-1] if idx else -1
    dr = 0 if k < 0 else -SIDE[k]; y0 = -2.55
    if 0 <= k < 4 or (k == 4 and t < C0_[4]):                             # 字推着他跑
        e = t - C0_[k]; hx = x - dr * (2.75 + .5 * math.exp(-e / .12)); s_ = 4.9 * (1 + .25 * math.exp(-max(e - .1, 0) / .06) * (e > .08)); han(R, T_[k], hx + .0, .05 + .10 * math.sin(t * 7), s_, min((e + .03) / .13, 1), INK, rot=dr * (-.30 * math.exp(-e / .25)), seed=k, wild=1.2, wt=.122, keep=True)
    for sd in (-1, 1):
        for q in (0,): m, bl = blower(R, t, sd, q); gust(R, t, m, sd, bl)
        blower(R, t, sd, 1)
    air = min(z / .6, 1) if k >= 0 else 0.; w = t * 24; r = STAND + idle(t) * (1 - air); mv = 1 if any(0 < t - q < .46 for q in C0_[:4]) else 0
    if mv: r[[HL, HR]] = [(-.95, 1.9 + .3 * math.sin(w)), (.95, 1.9 + .3 * math.cos(w))]; r[[EL, ER]] = [(-.8, 1.3), (.8, 1.3)]; r[[FL, FR]] = [(-.55, -.45 + .15 * math.sin(w)), (.55, -.45 + .15 * math.cos(w))]; r[[KL, KR]] = [(-.45, .0), (.45, .0)]
    crush_ = 0.; s0 = 1.05
    if t > C0_[4] - .06: e = t - C0_[4]; crush_ = ss(-.02, .06, e) * (.62 + .10 * math.sin(e * 22) * math.exp(-e * 5)); r = r * [1 + .55 * crush_, 1 - .62 * crush_]; r[[HL, HR]] = [(-1.35, .25), (1.35, .25)]; r[[EL, ER]] = [(-.9, .35), (.9, .35)]; r[[FL, FR]] = [(-.8, -.66), (.8, -.66)]; r[[KL, KR]] = [(-.6, -.35), (.6, -.35)]
    c0 = np.array([x, y0 + z + .68 * s0]); cr = .9 * s0; ca, sa = math.cos(-a), math.sin(-a); P = put(r, (0, 0), s=s0); mid = np.array([0, cr]); P = (P - mid) @ np.array([[ca, sa], [-sa, ca]]) + mid + c0; V = np.zeros((12, 2)); V[HEAD, 0] = 14 * mv * dr; R.fill(ell((x, y0 - .04), 1.0 - .25 * min(z, 2), .16, n=14), dark(col, .74), w=.2, gap=.5, pr=1.1, ov=0, h=.2, seed=.3) if t > 14.44 else None
    if t > 14.44: kid(R, P, V, HSTY, s0, 'scream' if mv or crush_ > .1 else 'flat', (math.sin(t * 4) * .9, .1) if t < 15 else (0, 0), (.85 if mv else .55 * crush_), 0, 1.3 + .25 * mv, stool=False, hs=1.1, sq=sq + .9 * crush_); sleeves(R, P, s0)
    if t > C0_[4] - .16:                                                # 末字：从天上砸下来，砸在他头上
        e = t - C0_[4]; y = .98 + 12 * max(-e / .14, 0) ** 1.0 + (.10 * math.sin(e * 24) * math.exp(-e * 6) if e > 0 else 0); han(R, CH(0)[4][0], .1, y + .75, 5.0, 1, INK, rot=.07 * math.exp(-max(e, 0) * 4) * math.sin(e * 24), seed=4, wild=1.2, wt=.122, keep=True); crumbs(R, (0, y0 + .2), e, 3.2, '#FFFFFF', 3) if e > 0 else None
    return bg, col
def scene4(R, t):
    if t < T1 or t >= 18.47: return o1.scene(R, t)
    if t < T4: return fly4(R, t)
    if t < 14.44: D, c = race(R, t); return D.flush(), '#FFD400'
    return puffed(R, t)
