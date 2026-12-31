# -*- coding: utf-8 -*-
"""101.14–111.80 秒：时间。
他站在圈中间，手里那根红线就是指针。一拍走一格，抽到谁，谁跳起来，落地是个婴儿；“指针掉头时”镜头骑在指针上，从六点冲到十二点，停在一张哭着的脸前。
第二圈一模一样，只是跳起来的人没再落下来。镜头这时候才头一回升到正上方，“点”字落下，指针回到十二点：原来是一只钟，一圈空凳子"""
from o4 import *; from o4 import C17, C18, C19, C20, AGE, baby
from p1 import Z3; from world import *; from deep import *
RR, S3 = 5.05, .84; BT = np.arange(HB + 80 * BEAT, 112, BEAT); TK1 = [q for q in BT if 102.7 < q < 104.72]; TK2 = [q for q in BT if 108.1 < q < 110.2]; RD1, RD2 = (104.80, 106.02), (110.33, 111.49); COLS = [(98.2, '#8E2BFF', 0), (101.14, '#2FC4FF', -.5), (106.62, '#8EE000', .7), (110.30, '#FF5FA8', -.3)]
el_ = lambda x: 0. if x <= 0 else 1 - math.exp(-20 * x) * math.cos(34 * x)
def rd(t, r, a=.24): x = np.clip((t - r[0]) / (r[1] - r[0]), 0, 1); return float(x * x / (2 * a * (1 - a / 2)) if x < a else (x - a / 2) / (1 - a / 2))
def TH3(t):
    """指针从十二点起走了多少"""
    a = sum(math.pi / len(TK1) * el_(t - q) for q in TK1) + math.pi * rd(t, RD1); return a if t < 106.5 else 2 * math.pi + sum(math.pi / len(TK2) * el_(t - q) for q in TK2) + math.pi * rd(t, RD2)
_g3 = np.arange(101.1, 111.9, 1 / 240); _a3 = np.maximum.accumulate([TH3(q) for q in _g3])
def pas(i, lap): w = 2 * math.pi * (i / 16 + lap + (i == 0)) - (1e-3 if i == 0 else 0); return float(np.interp(w, _a3, _g3))
P1, P2_ = [pas(i, 0) for i in range(16)], [pas(i, 1) for i in range(16)]
P1[0] -= .22; P2_[0] -= .16
DR = lambda th: P2(math.pi / 2 - th); AR = np.array([DR(2 * math.pi * i / 16) for i in range(16)])
def view(t):
    """镜头在哪、看哪、焦距"""
    ths = np.mean([TH3(max(t - q, 106.51 if t > 106.51 else 0)) for q in np.linspace(0, .22, 9)]) if not (RD1[0] + .2 < t < 106.6 or t > RD2[0] + .2) else TH3(t); w = ss(RD1[0], RD1[0] + .2, t) if t < 106.6 else ss(RD2[0], RD2[0] + .2, t); ths = ths * (1 - w) + TH3(t) * w; d = DR(ths); n = np.array([d[1], -d[0]]); Z = lambda p, z: Z3(p[0], p[1], z)
    top = lambda D: (Z3(0, -.02, D), Z3(0, 0, 0), 12.); hi = (Z3(2.4 * math.sin((t - 101.2) * .9 - .5), -9.4, 6.9), Z3(0, .55, 1.75), 9.6); db = DR(ths - .46); nb = np.array([db[1], -db[0]]); bk = (Z(-db * 4.6 + nb * .80, 2.30), Z(db * 4 + nb * .35, 3.05), 7.3); e_ = ss(RD1[1] - .30, RD1[1], t) if t < 106.6 else 1 - ss(106.62, 107.0, t); a = math.pi / 2 - ths - .30 * (1 - e_); ey = d * (1.0 + 1.75 * e_) + n * (.95 - .60 * e_); ty = d * RR; tg = (ey + P2(a) * 4) * (1 - e_) + ty * e_; low = t < 107.; ri = (Z(ey, 1.45), Z(tg, 2.75 * (1 - e_) + (1.85 if low else 1.75) * e_), 5.6)
    L = [(101.14, .42, top(15.)), (0, 0, hi), (102.40, .32, bk), (RD1[0] - .04, .30, ri), (106.60, .26, bk), (RD2[0] - .04, .28, ri), (111.04, .34, top(16.6))]; e, T, f = L[0][2]; u = ss(101.14, 101.56, t); e, T, f = e * (1 - u) + hi[0] * u, T * (1 - u) + hi[1] * u, f * (1 - u) + hi[2] * u
    for q, l, (e1, T1, f1) in L[2:]: u = ss(q, q + l, t); e, T, f = e * (1 - u) + e1 * u, T * (1 - u) + T1 * u, f * (1 - u) + f1 * u
    return e, T, f
def look3(e, T, f, roll=0.): v = T - e; D = float(np.linalg.norm(v)); return Cam3(T, D, math.acos(np.clip(-v[2] / D, -1, 1)), math.atan2(-v[0], v[1]), roll, f)
def turnd(R, n0, d):
    """把刚画好的（头朝上）转成头朝 d"""
    q = np.array([[d[1], -d[0]], [d[0], d[1]]])
    for A in R.S[n0:]: A[:, 0:2] = A[:, 0:2] @ q; A[:, 2:4] = A[:, 2:4] @ q
def up3(c, d, u):
    """小人那张卡片：u=0 躺在纸上、头朝外，u=1 站直了面对镜头"""
    a = math.atan2(-d[0], d[1]); b = math.atan2(c.X[1], c.X[0]); q = (b - a + math.pi) % (2 * math.pi) - math.pi; a = a + q * u; th = u * math.pi / 2; k = np.array([-math.sin(a), math.cos(a), 0.]); return np.array([math.cos(a), math.sin(a), 0.]), k * math.cos(th) + np.array([0, 0, math.sin(th)])
def finger3(R, D, c, a, b, i, t, w=.17):
    """伸过来的一条胳膊，指着他"""
    if c.d(a) < 1.7: sg = 1 if (a - c.eye) @ c.X > 0 else -1; a = c.eye + c.F * .75 + c.X * sg * 1.9 - c.Y * (.25 + .12 * (i % 3))      # 站在镜头后头的，胳膊从画外伸进来
    m = (a + b) / 2 + Z3(0, 0, .35 + .1 * math.sin(t * 9 + i)); q = smooth(np.array([a, m, b]), 10); D.line3(q, w * 1.35, INK, 4, pr=1.15, seed=.2); D.line3(q, w, INK if i % 2 else '#2A2350', 4, pr=1.1, seed=.4, dz=-.02); s2, d_ = c.p(np.array([q[-3], q[-1]]))
    if d_[1] < .7: return
    k = c.f / d_[1]; u = s2[1] - s2[0]; u = u / (np.linalg.norm(u) + 1e-6); v = np.array([-u[1], u[0]]); p = s2[1]; n0 = len(R.S); sk = wear(i, 30)[2]; r = .17 * k; F = ell(p + u * r * .6, r, r * .85, u, 14); R.line([p - v * r * .95 - u * r * .4, p + v * r * .95 - u * r * .4], r * .55, '#FFFFFF', 1.3); R.line([p + u * r * 1.0, p + u * r * 3.3], r * .82, INK, 1.2); R.fill(F, sk, w=r * .5, gap=.45, pr=1.2, ov=0); ring(R, F, r * .22, INK, 1, .01); R.line([p + u * r * .9, p + u * r * 3.15], r * .52, sk, 1.35); [R.line([p + u * r * (.35 + .32 * j) - v * r * .55, p + u * r * (.35 + .32 * j) + v * r * .05], r * .16, INK, 1.) for j in range(3)]; D.add(float(d_[1]) - .15, D.take(n0))
def words(R, D, t):
    """写在远处的天上，人在字前头"""
    fin = ss(111.04, 111.36, t)
    for li, off, c in ((17, 104.80, RED), (18, 106.62, INK), (19, 110.32, RED), (20, 200, '#FFFFFF')):
        for j, (ch, q, _) in enumerate(CH(li)):
            if not q - .02 < t < off: continue
            n0 = len(R.S); k = t - q; x, y, sz = ((-6.55, 3.15, 1.75), (-4.70, 3.30, 1.75), (-2.85, 3.10, 1.75), (1.75, 2.95, 2.7), (5.45, 2.90, 2.9))[j]; big = li in (18, 20) and j > 2
            sd_ = (17 if li == 19 else li) * 7 + j
            if big: x, y, sz = (((-5.4, -2.35, 3.6), (5.4, -2.4, 3.8)) if li == 18 else ((-5.55, .2, 3.9), (5.55, .1, 4.1)))[j - 3]
            elif li == 20: x, y = (1.7, 3.6, 5.5)[j], y + .15 + 4 * fin
            R.bg, bg_ = ('#1A1030' if big and li == 20 else R.bg), R.bg; han(R, ch, x, y, sz * (1 + .35 * math.exp(-max(k - .09, 0) / .06) * (k > .09)), min((k + .02) / .13, 1), INK if j < 3 else c, rot=.07 * math.sin(j * 2.3 + li) + .02 * math.sin(t * 6 + j), seed=sd_, wt=.105 if j < 3 else .135); R.bg = bg_; D.add(-1. if li in (18, 20) else 1.5e6, D.take(n0))
def clock3(R, t):
    e, T, f = view(t); k = kick(t, .08) + .6 * snare(t, .06); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .035 * k; c = look3(e, T + sh, f, .035 * math.sin(t * 2.1) * ss(101.4, 101.8, t) * (1 - ss(111.05, 111.3, t))); u = ss(101.14, 101.50, t) * (1 - ss(111.06, 111.36, t)); th = TH3(t); sp = (TH3(t + .008) - TH3(t - .008)) / .016 if not 106.45 < t < 106.55 else 0
    cur = [q for q in COLS if t >= q[0] - .02]; col, prev = cur[-1][1], cur[-2][1] if len(cur) > 1 else cur[-1][1]; e_ = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (20, 55)); flood(R, prev, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e_ < .3 else None; flood(R, col, min((e_ + .02) / .2, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col, amt=min(max(e_, .01) / .16, 1) if e_ < .18 else 1, seed=len(cur) + 40, doodle=.5 if .1 < u and e_ > .1 else 0); shd = (dark(col, .72), (.25, .18)); words(R, D, t)
    # 钟面
    pop = out(101.30, 101.62, t, 3); n0 = len(R.S); r0 = 3.95
    if pop > .02:
        E_ = ell((0, 0), r0 * pop, r0 * pop, n=54); R.fill(E_, '#FFFDF6', w=.55, gap=.5, pr=1.1, ang=.5, ov=0, seed=.3); R.fill(E_, '#FFFDF6', w=.5, gap=.6, pr=1., ang=1.9, ov=0, seed=.6); ring(R, E_, .20, INK, 2, .015)
        for h in range(12): q = DR(h * math.pi / 6) * r0 * pop; R.line([q * .94, q * (.78 if h % 3 == 0 else .86)], .26 if h % 3 == 0 else .14, INK, 1.2)
        D.ground(n0, .8, 1.8e6)
    # 一圈人
    BL_ = [(C17, 102.70), (C19, 108.00)]
    for i in range(16):
        d = AR[i]; lap2 = t > 106.62 + .015 * i; q = P2_[i] if lap2 else P1[i]; e1 = t - q; ang = (2 * math.pi * i / 16 - th + math.pi) % (2 * math.pi) - math.pi; up1 = float(np.clip((t - 101.16 - .020 * ((i * 5) % 16)) / .36, 0, 1)); pp = t < 101.95 and up1 < 1; X, Y = up3(c, d, u if t > 101.95 else 1.); at = Z3(d[0] * RR, d[1] * RR, 0); H = lambda x: max(4 * x * (1 - x), 0.) if 0 < x < 1 else 0.; hop = 1.25 * H((e1 + .10) / .46) + .10 * abs(math.sin((t - T0_) * math.pi / BEAT + i * .5)) * (e1 < -.1); st = 'man' if e1 < .02 else ('old' if lap2 else 'baby'); ride2 = lap2 and i in (0, *range(9, 16)); gone = lap2 and e1 > 0 and (ride2 or t > RD2[0]); fy = max(e1, 0) if gone and ride2 else 0.
        if t > 106.62: n0 = len(R.S); w_ = .10 * math.exp(-max(e1, 0) / .25) * math.sin(e1 * 40) * (e1 > 0); seat(R, (0, 0), (w_, 1), 1.0, .085); D.card(n0, (0, -.66), at, X, Y, shade=shd if u > .1 else None, dz=.05)
        if gone and not ride2 or fy > .8: continue
        jit = 1 + .40 * math.exp(-max(e1 - .02, 0) / .07) * math.cos((e1 - .02) * 26) * (0 < e1 - .02 < .6); lx = float(np.dot(Z3(*(DR(th) * RR), 1) - at, c.X)); lk = (np.clip(lx * .5, -1, 1), .1) if t > 102.7 else (np.clip(-float(at @ c.X) * .4, -1, 1), -.3); near = math.exp(-(e1 / .16) ** 2); V = np.zeros((12, 2)); n0 = len(R.S); sit_ = lap2; base = at + Z3(0, 0, hop) + Z3(d[0] * 2 * fy, d[1] * 2 * fy, 15 * fy - 6 * fy * fy) * (fy > 0)
        if st == 'baby':
            r = REST.copy(); wv = np.random.default_rng(int(t * 14) * 16 + i).normal(size=(2, 2)) * .10; r[[HL, HR]] = [(-.85, 1.6), (.85, 1.6)]; r[[EL, ER]] = [(-.7, 1.1), (.7, 1.1)]; P = pose2((0, 0), (0, 1), .86 * jit, r)[0]; P[[HL, HR]] += wv; cry = i == 0 and t > RD1[1] - .1; baby(R, P, V, i, .86 * jit, (0, .2) if cry else lk, max(.85 * near, .75 + .2 * math.sin(t * 23) if cry or (i + int(t / BEAT)) % 3 == 0 else 0)); D.card(n0, (0, -.55 * .86), base, X, Y, shade=shd); continue
        r = sit(1.).copy() if sit_ else tall(1.).copy(); s_ = S3 * jit; age_ = 72 if st == 'old' else AGE[i]
        if not sit_: q_ = math.sin(t * 11 + i) * .25; r[[KL, KR], 1] += [max(q_, 0), max(-q_, 0)]
        if hop > .3: r[[HL, HR]] = [(-1.15, 2.0), (1.15, 2.0)]; r[[EL, ER]] = [(-.8, 1.5), (.8, 1.5)]; r[[FL, FR]] += [(-.35, .25), (.35, .25)]
        if st == 'old' and not fy: r[HEAD] = [.25, 2.35]
        P = pose2((0, 0), (math.sin(fy * 7) if fy else .06 * math.sin(t * 6 + i), math.cos(fy * 7) if fy else 1), s_, r)[0]; hot = [(G, C_) for C_, G in BL_ if C_[0] - .02 < t < G + .12]; x = 0.
        if hot: G, C_ = hot[0]; x = out(C_[i % 3], C_[i % 3] + .13, t, 3) * (1 - ss(G - .02, G + .10, t))
        if x > 0: P[HR] = P[CHEST] + [.05, -.1]; P[ER] = P[CHEST]
        man(R, P, V, i, age_, s_, 'grin' if e1 < -.12 else 'scream', lk, .9 if e1 > -.12 else (.5 * snare(t, .15) if i % 2 else .5 * kick(t, .15)) + .35 * (x > 0), 0, 1.1 + .4 * (e1 > -.12), sw=.3 * math.sin(t * 7 + i) + (.8 if fy else 0)); by = -1.05 * S3 - .04 if not sit_ else -.62 * S3 - .10
        if pp: turnd(R, n0, d); paper(D, n0, np.array([-d[0], -d[1]]) * -by, d, base + Z3(0, 0, .02), peel(up1, .16 * math.sin(math.pi * up1), t, i, min(1.5, c.pit + .4)), 2.9 * S3, s=1., bill=ss(.15, .95, up1), shade=shd if up1 > .2 else None); continue
        D.card(n0, (0, by if not sit_ else -.50), base, X, Y, shade=shd if u > .1 else None)
        if x > .02: a3 = base + X * 0 + Y * (P[CHEST][1] - by); b3 = Z3(d[0], d[1], 0) * (.62 + .12 * math.sin(t * 13 + i)) + Z3(0, 0, 1.75 + .35 * math.sin(i * 2.1)); b3 = a3 + (b3 - a3) * x; finger3(R, D, c, a3 * (1 - u) + (a3 - Z3(d[0], d[1], 0) * .1) * u, b3, i, t)
    # 他：指针
    h3 = Z3(*DR(th), 0); X, Y = up3(c, np.array([0, 1.]), u); r = tall(1.).copy(); s_ = S3; P = pose2((0, 0), (0, 1), s_, r)[0]; on = t > 102.72; hx = np.array([h3 @ X, .35 * (h3 @ np.cross(X, Z3(0, 0, 1))) * -1 if u > .5 else h3 @ Y]); hx = hx / (np.linalg.norm(hx) + 1e-6); n0 = len(R.S); by = -1.05 * s_ - .04; ay = by if u > .02 else -.30
    if on: w2 = 1 - ss(.9, 1., u) * (1 - abs(hx[0])) ** .5; P[HR] = P[CHEST] + hx * [.98, .55] * w2 + np.array([.92, .16]) * (1 - w2) + [0, .05]; P[ER] = (P[CHEST] + P[HR]) / 2 + [0, -.22]; P[HL] = P[CHEST] + [-.42, -.72]; P[EL] = P[CHEST] + [-.66, -.34]
    else: q = .04 * math.sin(t * 40); P[[HL, HR]] = P[HEAD] + np.array([[-.56, .08 + q], [.56, .08 - q]]); P[[EL, ER]] = P[CHEST] + np.array([[-.62, .12], [.62, .12]])
    hand = X * P[HR][0] + Y * (P[HR][1] - ay); hero_ = 'flat' if 102.75 < t < 111.4 else 'scream'; kid(R, P, V, HSTY, s_, hero_, (hx[0], hx[1] * .5) if on else (math.sin(t * 9), .3), .5 if hero_ == 'scream' else 0, 0, 1.35, stool=False, hs=1.12); dress(R, P, 0, 35, s_, 1.12, hero=True); sleeves(R, P, s_); D.card(n0, (0, ay), (0, 0, 0), X, Y, shade=shd if u > .1 else None)
    if on:
        q = np.linspace(0, 1, 40); ex = 1.25 + 1.6 * (ss(RD1[0] - .04, RD1[0] + .2, t) * (1 - ss(106.62, 107., t)) + ss(RD2[0] - .04, RD2[0] + .2, t)); lag = min(sp, 14) * .050; tip = RR + .55
        for m in ((2, 1, 0) if sp > 2 else (0,)):
            a = math.pi / 2 - th + (lag + .10 * m * min(sp / 5, 1)) * q ** 1.5 + .025 * np.sin(q * 14 - t * 30) * q; G = np.stack([hand[0] * (1 - q) + np.cos(a) * tip * q, hand[1] * (1 - q) + np.sin(a) * tip * q, hand[2] * (1 - q) ** ex + (.55 * u + .05) * (1 - (1 - q) ** ex) + .10 * np.sin(q * 11 - t * 26) * q * min(sp, 6) / 6 * u], 1); D.line3(G, .25 if m == 0 else .12, RED if m == 0 else '#FF8E9A', 3, pr=1.3 if m == 0 else .7, seed=.31, jit=.004)
    return D.flush(), col
