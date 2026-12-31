# -*- coding: utf-8 -*-
"""18.47–31.92 秒。开场五字。
18.47 木头人：他把砸在头上的“末字”举起来。鼓响一下，背后的人就近一步，他一回头全都定住。最后脸从四边探进来。
22.28 他把“末字”往外一扔，正好落成下一句的头一个字。没用，还是他：蜡笔把他涂掉，笔也断了。
25.8 蓝疙瘩里伸出一只手，够那半截蜡笔，够不着，没人给。（结尾是同一张画，这回有人给）
26.5 人人抢着把自己涂成鬼。29.3 一群鬼围着末字跑，一个个跳上去，摞成下一段那座塔。"""
from open4 import *
from o2 import GH, GC, SAME; import o2
from g2 import stub
YEL, PINK, GRN = '#FFD400', '#FF2F6E', '#8EE000'; C1_ = [q[1] for q in CH(1)]
CAMS_ = cam_run(18.4); FH = np.array([CAMS_.F[0], CAMS_.F[1], 0.]); FH /= np.linalg.norm(FH); XH = CAMS_.X * [1, 1, 0]; P00 = np.append(at3(slotj(14.44), 3.3), 0.); D00 = CAMS_.d(P00); W0 = 1.05 * D00 / CAMS_.f
def pz(**k):
    r = STAND.copy()
    for q, v in k.items(): r[globals()[q]] = v
    return r
WOOD = [pz(HL=(-1.25, 1.35), HR=(1.25, 1.5), EL=(-.72, 1.20), ER=(.72, 1.25), KR=(.48, .22), FR=(.12, .02), HEAD=(.10, 1.98)),                       # 金鸡独立
        pz(HL=(-.62, .30), EL=(-.80, .95), HR=(.72, 1.95), ER=(.78, 1.10), HEAD=(-.14, 1.96)),                                                       # 路灯
        pz(HL=(-.85, .45), EL=(-.62, .95), HR=(1.02, 1.55), ER=(.75, .95), HEAD=(.26, 1.92), CHEST=(.12, 1.10), KL=(-.55, .02), FL=(-.98, -.30), KR=(.40, .02), FR=(.36, -.68)),   # 跑到一半
        pz(HL=(-.22, 2.05), EL=(-.92, 1.62), HR=(.22, 2.05), ER=(.92, 1.62), HEAD=(0, 1.96)),                                                        # 两手抱头，没我的事
        pz(HL=(-.62, 1.95), EL=(-.86, 1.25), HR=(.62, 1.95), ER=(.86, 1.25), HEAD=(0, 1.72), CHEST=(0, .96), HIP=(0, .22), KL=(-.55, -.12), KR=(.55, -.12))]                     # 张牙舞爪
STEP = [18.47, 19.15, 19.83, 20.31]                                         # 走一步
def _way(xs, ds): return [(x * (7.8 + d) / 8.6, d) for x, d in zip(xs, ds)]
CREW = [(5, (-2.75, 12.8), _way((-3.5, -3.1, -2.75, -1.85), (7.6, 4.5, 2.0, .62))),
        (14, (.14, 13.6), _way((1.7, 1.75, 1.75, .95), (9.0, 5.8, 3.0, 1.15))),
        (1, (3.07, 12.6), _way((3.9, 3.6, 3.35, 2.35), (8.0, 4.8, 2.1, .72))),
        (8, (-6.4, 10.5), _way((-5.9, -5.4, -4.7, -3.5), (8.6, 5.4, 2.7, 1.05))),
        (4, (6.86, 10.2), _way((6.4, 5.8, 5.0, 3.75), (7.0, 4.0, 1.7, .55)))]          # 谁、一开始在哪、每一步到哪（画面横向、比他远多少）
def spot(lat, dist): return P00 + FH * dist + XH * lat
def scam(t):
    q = ss(18.44, 18.72, t) * 1.0; k = kick(t, .07) + .6 * snare(t, .05); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * k; cl = ss(20.3, 22.2, t); T = CAMS_.T + np.array([0, 0, .42 * q - .22 * cl]) + sh; return Cam3(T, CAMS_.D * (1 + .34 * q - .16 * cl) * (1 - .03 * k), CAMS_.pit, CAMS_.yaw, .05 * math.sin(t * 9) * cl, CAMS_.f)
def me_s(t):
    """他：姿势、转脸、看背后、看哪、嘴、张多大"""
    e = t - 18.47; hold = pz(HL=(-.62, 2.72), HR=(.62, 2.72), EL=(-.98, 1.85), ER=(.98, 1.85)); fl = STAND * [1.35, .55]; fl[[HL, HR]] = [(-1.3, .25), (1.3, .25)]; fl[[FL, FR]] = [(-.75, -.66), (.75, -.66)]; r = keyed(t, [(18., fl), (18.47, hold)], 4.4, .36); tn, bk, lk, md, gp = 0., False, (0, .8), 'flat', 0.
    for q in STEP[1:]: d = .20 * math.exp(-max(t - q, 0) / .09) * math.cos((t - q) * 24) * (t > q); r[[HEAD, CHEST, HL, HR, EL, ER], 1] -= d * np.array([1, .7, 1, 1, 1, 1])
    dn = sum(.17 * snap(t - q, 4.5, .4) for q in (20.52, 20.86, 21.19, 21.88)) * (1 - ss(22.10, 22.26, t)); r[[HEAD, HL, HR, EL, ER], 1] -= dn * np.array([1.05, 1.1, 1.1, 1.0, 1.0]); r[CHEST, 1] -= dn * .75; r[HIP, 1] -= dn * .5; r[[KL, KR], 0] += [-dn * .5, dn * .5]
    if t < 18.62: lk, md, gp = (0, .5), 'scream', .5 * (1 - ss(18.5, 18.62, t))
    elif t < 18.92: lk = (0, 0)
    elif t < 19.12: q = ss(18.92, 18.99, t); tn, lk = -.75 * q, (-.95 * q, .1)
    elif t < 19.38: lk = (0, .1)
    elif t < 19.70: q = ss(19.38, 19.45, t); tn, lk = .75 * q, (.95 * q, .1)
    elif t < 19.98: lk, md = (0, 0), 'flat'
    elif t < 20.27: bk = 20.03 < t < 20.24; tn, lk = (-.95 if t < 20.12 else .95), (0, 0)
    else: tn, lk = .55 * math.sin(t * 7.2), (math.sin(t * 7.2), .25); md = 'scream'; gp = .30 + .35 * max(math.exp(-(t - q) / .12) if t > q else 0 for q in (20.31, 20.52, 20.86, 21.19, 21.88))
    if t > 22.0: lk = (-.9, .3); tn = -.4; md, gp = 'grin', 0.
    if t > 22.12:                                                           # 抡圆了往左边一扔
        wd = hold.copy(); wd[[HL, HR]] = [(.10, 2.70), (1.15, 2.35)]; wd[[EL, ER]] = [(-.45, 1.95), (1.15, 1.55)]; wd[HEAD] = [.18, 1.94]; wd[CHEST] = [.10, 1.12]; th = STAND.copy(); th[[HL, HR]] = [(-1.35, 1.35), (-.85, 1.60)]; th[[EL, ER]] = [(-.88, 1.05), (-.10, 1.25)]; th[HEAD] = [-.32, 1.88]; th[CHEST] = [-.20, 1.08]; th[KR] = [.45, .05]; th[FR] = [.75, -.38]; a = ss(22.10, 22.24, t); b = snap(t - 22.27, 4.2, .5); r = (r * (1 - a) + wd * a) * (1 - b) + th * b
    return r, tn, bk, lk, md, gp
SC_ = lambda c: W0 * c.f / c.d(P00)                                        # 他在画面里多大
def him_scr(t): c = scam(t); return c.p(P00)[0], SC_(c)
def who_scr(t):
    """“末字”在画面里：中心、大小、歪"""
    if t < 22.27:
        b, s = him_scr(t); r = me_s(t)[0]; m = (r[HL] + r[HR]) / 2; e = t - 18.47; up = ss(0, .10, e); h = b + np.array([m[0], m[1] + .68]) * s; sz = (5.0 - .45 * up) * s / 1.05; c1 = h + np.array([0, sz * (.43 + .12 * up)]); return c1 * up + np.array([.1, 1.73]) * (1 - up), sz, .05 * math.sin(t * 17) * (t > 20.3) + .10 * math.exp(-max(e, 0) / .12) * math.sin(e * 26) - .30 * ss(22.10, 22.24, t)
    p0, s0, r0 = who_scr(22.2699); u = min((t - 22.27) / (C1_[0] - 22.27), 1); p1 = np.array([-4.02, -.10]); p = p0 + (p1 - p0) * u + np.array([0, 1.3 * 4 * u * (1 - u)]); e = t - C1_[0]; bo = .22 * math.exp(-e / .08) * math.cos(e * 30) if e > 0 else 0; return p + [0, abs(bo) * .8], s0 * (1 - u) + 1.85 * u, r0 * (1 - u) + 2 * math.pi * u + (.14 * math.exp(-e / .1) * math.sin(e * 28) if e > 0 else 0)
def bigface(R, t, i, p, d, s, md, lk, gp, sg=1, turn=0.):
    r = REST.copy(); r[HEAD, 1] += .03 * math.sin(t * 9 + i); P = put(r, np.asarray(p) - np.asarray(d) / np.linalg.norm(d) * 2.0 * s, d, s, sg); V = np.zeros((12, 2)); kid(R, P, V, STY[i], s, md, lk, gp, 0, 1.1, stool=False, turn=turn, w=.060)
RIM = [(20.52, 0, (-7.0, .6), (.35, 1), 3.0, 1), (20.86, 13, (7.05, .2), (-.30, 1), 3.0, -1), (21.19, 3, (-3.55, 4.0), (.25, -1), 2.3, 1), (21.19, 10, (3.75, 4.05), (-.28, -1), 2.2, -1), (21.88, 6, (-3.7, -4.1), (.22, 1), 2.3, 1), (21.88, 7, (3.8, -4.15), (-.22, 1), 2.2, -1)]     # 从四边探进来的脸
def ring_out(R, t):
    """吹完了，一圈脸往外一退（接 open5.blow5 最后一格）"""
    import open5; q = ss(18.46, 18.78, t); k = 1.42 * (1 + 1.1 * q ** 1.4); n0 = len(R.S); open5.ringkids(R, t, open5.ST5, (0, .3), only=[i for i in range(16) if abs(open5.RH[i][0]) * k < 9.5 and abs(open5.RH[i][1]) * k < 6.6]); [A.__setitem__((slice(None), slice(0, 8)), A[:, 0:8] * k) for A in R.S[n0:]]
def statue(R, t):
    c = scam(t); fl = [(18.40, YEL, .3), (18.47, '#FF5A1F', .7), (20.31, PINK, -.8)]; cur = [f for f in fl if t >= f[0] - .01] or fl[:1]; col = cur[-1][1]; prev = cur[-2][1] if len(cur) > 1 else YEL; e = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (18, 50)); flood(R, prev, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, col, min((e + .02) / .2, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col, cen=P00[:2], amt=min(max(e, .01) / .16, 1) if e < .18 else 1, seed=len(cur) + 11); shd = (dark(col, .74), (.20, .16)); X, Y = c.X, Z3(0, 0, 1)
    seen = 19.99 < t < 20.27; grin_ = t > 20.31
    for k, (i, a0, S_) in enumerate(CREW):
        n = sum(t >= q for q in STEP); q0 = STEP[n - 1] if n else 18.4; e = t - q0 - .018 * (k % 3); a = a0 if n < 2 else S_[n - 2]; b = S_[max(n - 1, 0)]; u = min(max(e / .17, 0), 1); la, di = np.array(a) + (np.array(b) - a) * (u * u * (3 - 2 * u)); h = .95 * 4 * u * (1 - u); gx = ss(22.26 + .015 * k, 22.42 + .01 * k, t) ** 1.3; la, di = la + np.sign(la) * 9 * gx, di + 2 * gx; h += 1.1 * math.sin(math.pi * min(gx * 1.2, 1)); ps, pn = WOOD[(k + (n - 1) * 2) % 5] if n > 1 else STAND, WOOD[(k + n * 2) % 5]; pn = WOOD[4] if n == 4 and k in (0, 2, 4) else pn
        r = ps * (1 - snap(e - .08, 5.5, .34)) + pn * snap(e - .08, 5.5, .34) if e > .08 else ps
        if 0 < u < 1: r = r.copy(); r[[FL, FR], 1] += .30 * math.sin(math.pi * u); r[[KL, KR], 1] += .22 * math.sin(math.pi * u)
        if n < 4 and k == 1 and n == 2 and e > .25: w = math.sin(t * 38) * .055; r = r + np.outer(r[:, 1] + .7, [1, 0]) * w                          # 有一个站不稳，使劲憋着
        mex = np.clip(-la * .5, -1, 1); lk = (mex, -.1) if not seen and n < 4 else ((-1, .9), (.9, .9), (0, 1), (-.9, .8), (1, .8))[k] if seen else (mex, -.35); md = 'flat' if (n < 4 and (seen or (k + n) % 2)) else 'grin'; gp = (.8 * max(kick(t, .16), snare(t, .16)) if grin_ else 0) if k % 2 else (.5 * kick(t, .16) if grin_ else 0); W_ = W0 * (1.02, 1.0, .98, 1.05, 1.0)[k]; V = np.zeros((12, 2)); V[HEAD] = [0, -18 * math.cos(math.pi * u)] if 0 < u < 1 else [0, 0]
        if grin_: r = r + idle(t * 2.2, k) * .8; r[HEAD, 1] += .07 * abs(math.sin((t - 20.31) * math.pi / BEAT + k))
        n0 = len(R.S); kid(R, put(r, (0, 0)), V, STY[i], 1., md, lk, gp, 0, 1.15, stool=False, hs=1.06, blink=False if n < 4 else None); p = spot(la, di); D.card(n0, (0, -.68), (p[0], p[1], h), X * W_, Y * W_, shade=shd)
    r_ = me_s(t)[0]; hl_ = P00 + X * W0 * r_[HL][0] + Y * W0 * (r_[HL][1] + .68); dr = ss(18.46, 18.70, t); x_ = np.linspace(0, 1, 40); g0 = P00 - X * W0 * (2.5 + .25 * math.sin(t * 3)) - FH * .35; far = P00 - X * 26 + FH * 1.2       # 手里那根线：从手上垂到地上，再一直通到画面外
    Q_ = np.array([hl_ * (1 - a) ** 2 + (hl_ * [1, 1, 0] - X * W0 * .15) * 2 * a * (1 - a) + g0 * a * a if a < 1 else g0 for a in np.linspace(0, 1, 16)] + [g0 + (far - g0) * a + FH * .55 * math.sin(a * 13 + .4) * min(a * 6, 1) for a in np.linspace(.02, 1, 40)]); D.line3(Q_, .13, RED, chunk=4, pr=1.25, seed=.31, h=1.2, dz=-.25)
    p, sz, ro = who_scr(t); n0 = len(R.S); han(R, CH(0)[4][0], p[0], p[1], sz, 1, INK, rot=ro, seed=4, wild=1.2, wt=.122, keep=True); D.add(c.d(P00) + .1, D.take(n0))
    r, tn, bk, lk, md, gp = me_s(t); P = put(r, (0, 0)); n0 = len(R.S); kid(R, P, np.zeros((12, 2)), HSTY, 1., md, lk, gp, 0, 1.35, stool=False, hs=1.1, turn=tn, back=bk, blink=False); sleeves(R, P, 1.); hop = .5 * 4 * (lambda q: q * (1 - q))(min(max((t - 18.47) / .16, 0), 1)); D.card(n0, (0, -.68), P00 + [0, 0, hop], X * W0, Y * W0, shade=shd, dz=-.2); D.flush()
    rim(R, t)
    if t < 18.80: ring_out(R, t)
    if 0 < t - 18.47 < .4: b, s = him_scr(t); crumbs(R, b, t - 18.47, 2.6, '#FFFFFF', 5)
    return (0, 0, 1, 0), col
def rim(R, t):
    for m, (q, i, p, d, s, sg) in enumerate(RIM):
        e = t - q - .03 * (m % 2) * (m > 1)
        if e <= 0 or t > 22.75: continue
        x = snap(e, 3.6, .48); o = ss(22.24, 22.50, t) ** 1.4; p = np.array(p); u = p / np.linalg.norm(p); sq = sum(.16 * math.exp(-(t - z) / .10) for z in (20.86, 21.19, 21.88) if t > z + .02 and z > q); w = p + u * (6.0 * (1 - x) + 8 * o - sq * 1.6 - .35 * ss(21.2, 22.2, t)); gp = .30 + .6 * max(kick(t, .15), snare(t, .15)) if m % 2 else .25 * kick(t, .2); bigface(R, t, i, w, np.array(d) + [.05 * math.sin(t * 6 + m), 0], s, 'grin' if m % 3 else 'scream', (-np.sign(p[0]) * .9, -.5 if p[1] < -1 else -.1 if abs(p[1]) < 2 else .3), gp, sg, turn=-.45 * np.sign(p[0]))
# ================= 一圈人看着他被涂掉 =================
CR0, CS = np.array([4.80, -.98]), .88; CRM = CR0 + P2(2.75) * .98 * CS         # 半截蜡笔最后躺在哪（结尾也在这儿）
def ringk(R, t, lk0=(0, -.3), only=None):
    """跟开头坐下来的是同一圈人：一只手背在身后。涂成了鬼的，把鬼套在头上"""
    import open5
    k = 1 + .55 * (1 - out(22.40, 22.70, t, 3)); j_ = sum(math.exp(-((t - q - .05) / .05) ** 2) for q, v in K if abs(t - q) < .4 and v > .4); lau = lambda i: max(kick(t, .16) * (i % 2), snare(t, .2) * (1 - i % 2)) * .7
    n0 = len(R.S); open5.ringkids(R, t, np.zeros(16), lk0, only=[i for i in range(16) if (only is None or i in only) and t < GH[i] + .14], gape=lau, lean=lambda i: j_ * (1 if i % 2 else .5) * .6)
    for i in range(16):
        if (only is not None and i not in only) or t < GH[i]: continue
        e = t - GH[i]; u = -open5.RD[i]; v = np.array([-u[1], u[0]]); h = open5.RH[i] - u * .30 + u * .12 * j_ * (1 if i % 2 else .5) + v * .10 * math.sin(t * 9 + i * 1.9); lk = np.asarray(lk0) - h; ghost(R, h, u, .92 * (1 + .55 * math.exp(-e / .06) * (e > .12)), GC[i % 8], t, i, min(e / .13, 1), .35 + .6 * kick(t, .2), lk / np.linalg.norm(lk), 1.05)
    if k > 1.001: [A.__setitem__((slice(None), slice(0, 8)), A[:, 0:8] * k) for A in R.S[n0:]]
def tip_at(t):
    """蜡笔尖"""
    X1, X2 = np.array([[-1.45, 1.15], [1.35, -1.55]]), np.array([[1.45, 1.1], [-1.45, -1.5]]); far = np.array([3.4, 4.6])
    if t < 22.82: e = ss(22.46, 22.80, t); hv = np.array([.5, 1.5]) + [.25 * math.sin(t * 16), .18 * math.cos(t * 13)]; w = ss(22.70, 22.82, t); return (far * (1 - e) + hv * e) * (1 - w) + X1[0] * w
    if t < 22.95: return X1[0] + (X1[1] - X1[0]) * ss(22.82, 22.94, t)
    if t < 23.17: q = ss(22.95, 23.04, t); a = X1[1] * (1 - q) + X2[0] * q; return a if t < 23.04 else X2[0] + (X2[1] - X2[0]) * ss(23.04, 23.16, t)
    pg = float(np.interp(t, [23.25, 23.40, 23.74, 24.60], [0, .06, .22, 1.])); m = MESS[min(int(pg * (len(MESS) - 1)), len(MESS) - 1)]; q = ss(23.17, 23.30, t); return X2[1] * (1 - q) + m * q
def me_b(t, z=.86):
    """被涂的时候：先是一脸没我的事；看见笔，往左躲、往右躲；然后想跑"""
    b, s = him_scr(22.42); q = ss(22.42, 22.60, t); base = b / z * (1 - q) + np.array([0, -.52]) * q + np.array([0, .9 * 4 * q * (1 - q)]); sz = s / z * (1 - q) + .86 * q; th = me_s(22.4199)[0]; ok = pz(HL=(-.34, .92), HR=(.34, .92), EL=(-.80, .62), ER=(.80, .62), HEAD=(0, 2.02)); up = pz(HL=(-.95, 1.9), HR=(.95, 1.9), EL=(-.85, 1.2), ER=(.85, 1.2), HEAD=(0, 1.94)); lf = pz(HEAD=(-.62, 1.78), CHEST=(-.34, 1.08), HL=(-1.35, 1.25), EL=(-.95, .95), HR=(.35, 1.75), ER=(.30, 1.25), HIP=(-.05, .34)); rt = lf * [-1, 1]; rt = rt[[HEAD, CHEST, HIP, ER, HR, EL, HL, KR, FR, KL, FL, ST]]; w = t * 26; rn = STAND.copy(); rn[[FL, FR]] = [(-.45 + .4 * math.sin(w), -.60 + .15 * math.cos(w)), (.45 + .4 * math.cos(w), -.60 + .15 * math.sin(w))]; rn[[HL, HR]] = [(-1.0, 1.6 + .4 * math.sin(w)), (1.0, 1.6 + .4 * math.cos(w))]; rn[[EL, ER]] = [(-.85, 1.1), (.85, 1.1)]
    r = keyed(t, [(22.42, th), (22.52, ok), (22.74, up), (22.86, lf), (23.08, rt), (23.26, rn)], 4.6, .45); x = 1.75 * ss(23.30, 23.52, t) - 1.75 * ss(23.60, 23.80, t) - 1.55 * ss(23.82, 24.0, t) + 1.45 * ss(24.10, 24.28, t); base = base + [x, .25 * abs(math.sin(w * .5)) * (t > 23.25)]
    if t < 22.70: return r, base, sz, (-.6, 0), 'grin', 0.
    return r, base, sz, (.2, .95) if t < 22.84 else (np.sign(tip_at(t)[0] - x) * .8, .3), 'scream', .35 + .5 * max(kick(t, .12), snare(t, .1)) * (t > 22.8)
def cap(R, t, li, W, off=None):
    for j, (ch, a, b) in enumerate(CH(li)):
        if t < a - .02 or W[j] is None or (li == 1 and j == 0): continue
        k = t - a; x, y, s, ro = W[j]; g = max((t - off) * 3 - j * .12, 0) ** 2 if off and t > off else 0.
        if g > 14: continue
        han(R, ch, (x + g * np.sign(x)) / .86, (y + g * .4) / .86, s / .86 * (1 + .28 * math.exp(-max(k - .1, 0) / .06) * (k > .1)), min((k + .02) / .15, 1), INK, rot=ro + g * .3, w=None, wt=.115, seed=li * 31 + j)
def hand_o(t):
    """伸出来的手在哪"""
    o = np.array([1.25, -.45]); x = snap(t - 25.80, 3.4, .55) * (1 - ss(26.40, 26.50, t)); p = o + np.array([.70, -.06]) * x
    for q, d in ((25.98, (.34, -.18)), (26.20, (.42, .12)), (26.33, (.38, -.10))): p = p + np.array(d) * math.exp(-((t - q - .02) / .055) ** 2)
    return p, x
def blob(R, t):
    from end4 import hand4, SK, nrm2
    k = kick(t, .08) + .5 * snare(t, .06); s_ = shake(R, t); z = .86 * (1 + .03 * k * (t > 24.6)) * (1 + .9 * (1 - out(22.40, 22.68, t, 3))); cam = (s_[0], s_[1], z, 0.); bg = page(R, [(22.42, '#FFFFFF', .2)], t, (0, 0, .86, 0), PINK); from open5 import disc, slackline; disc(R, k=.25 + .75 * out(22.40, 22.74, t, 3) + 1.1 * ss(28.95, 29.31, t) ** 1.5)
    LN = lambda a, k=.75: slackline(R, a, t, k)
    look = np.array([0, -.3]) if t < 24.7 or t > 25.75 else np.array([0, -.2])
    # 字写在纸上
    if t < 24.75:
        p, sz, ro = who_scr(t); g = max((t - 24.5) * 3, 0) ** 2 * 4; han(R, CH(0)[4][0], (p[0] - g) / z, p[1] / z, sz / z, 1, INK, rot=ro + g * .2, seed=4, wild=1.2, wt=.122, keep=True)
        cap(R, t, 1, [None, (-2.28, -.20, 1.85, .05), (2.28, -.12 - .30 * ss(23.3, 23.45, t), 1.85, -.36 * ss(23.26, 23.36, t) * (1 + .5 * math.exp(-max(t - 23.36, 0) / .07) * math.cos(max(t - 23.36, 0) * 40))), (4.02, -.08, 1.85, .05)], off=24.5)
    ringk(R, t, look); rim(R, t) if t < 22.75 else None
    C_ = MESS.mean(0)
    if t < 24.60:
        r, b, sz, lk, md, gp = me_b(t, z); P = put(r, b, s=sz); LN(P[HL])
        kid(R, P, np.zeros((12, 2)), HSTY, sz, md, lk, gp, 0, 1.3, stool=False, hs=1.1, blink=22.56 < t < 22.62); sleeves(R, P, sz)
        for t0, X, sd in ((22.82, [[-1.45, 1.15], [1.35, -1.55]], .4), (23.04, [[1.45, 1.1], [-1.45, -1.5]], .5)):
            p = ss(t0, t0 + .12, t); X = np.array(X)
            if p > 0: q = np.linspace(0, 1, 14)[:, None]; L = X[0] + (X[1] - X[0]) * q; [R.line(L + R.rng.normal(size=2) * .03, .22, BLUE, 1.25, b=p, jit=.018, seed=sd + e) for e in (0, .07)]
        pg = float(np.interp(t, [23.25, 23.40, 23.74, 24.60], [0, .06, .22, 1.]))
        if t > 23.25: R.line(MESS, .24, BLUE, 1.3, b=pg, seed=.8, h=1.5); a = np.linspace(0, 2 * math.pi, 40); f_ = ss(24.15, 24.60, t); R.fill(np.stack([C_[0] + 1.22 * f_ * np.cos(a), C_[1] + .98 * f_ * np.sin(a)], 1), BLUE, w=.30, gap=.5, pr=1.3, ov=0, ang=.4) if f_ > .1 else None
        tp = tip_at(t); vx = tip_at(t + .01) - tip_at(t - .01); crayon(R, tp, 1.0 + .14 * math.sin(t * 29) * (t > 23.2) + .10 * (tp[0] if t > 23.3 else 0) - np.clip(vx[0] * .8, -.35, .35), BLUE, .95) if t > 22.44 else None
        return cam, bg
    # 笔断了。蓝疙瘩里面有人
    y = -.25 - 1.15 * ss(26.5, 26.72, t); hp = sum(.30 * math.exp(-((t - q - .07) / .06) ** 2) for q, v in K if 26.6 < q < 32 and abs(t - q) < .4 and v > .4)
    e = t - 24.60; f = min(e / .46, 1); p0 = MESS[-1] + P2(1.05) * .98 * CS; mp = p0 + (CRM - p0) * f + np.array([0, 2.3 * 4 * f * (1 - f)]); e2 = e - .46; mp = mp + np.array([0, .32 * abs(math.sin(e2 * 13)) * math.exp(-e2 * 7)]) if e2 > 0 else mp; ca = 1.05 + (2.75 - 1.05 - 4 * math.pi) * f + (.18 * math.exp(-e2 * 9) * math.sin(e2 * 34) if e2 > 0 else 0)
    if t < 29.4: stub(R, mp - P2(ca) * .98 * CS, ca, CS)
    if e < 1.3: u = P2(1.05); crayon(R, MESS[-1] + u * 1.9 + np.array([-4.6, 6.2]) * e + np.array([0, -9.]) * e * e, 1.05 + 9 * e, BLUE, .95, (1.95, 4.2)); crumbs(R, MESS[-1] + u * 1.8, e, 1.5, BLUE, 5)
    LN(C_ + np.array([-.95, -.15]) if t < 26.5 else np.array([-.75, y - .35 + hp]))
    if t < 26.5:
        ht, ho = hand_o(t); q = 1 + .05 * math.sin(t * 60) * ss(25.0, 25.3, t) * (1 - ss(25.4, 25.5, t)) + .16 * sum(math.exp(-((t - h) / .035) ** 2) for h in (25.28, 25.46, 25.79)); a = np.linspace(0, 2 * math.pi, 40); R.fill(np.stack([C_[0] + 1.22 * np.cos(a), C_[1] + .98 * np.sin(a)], 1), BLUE, w=.30, gap=.5, pr=1.35, ov=0, ang=.4); R.line((MESS - C_) * q + C_, .24, BLUE, 1.35, seed=.8, h=1.5, jit=.016)
        ey = np.array([0., 0.]) if t < 25.58 else nrm2(CRM - np.array([0, .15])) if t < 26.42 else np.array([-.2, -.9])
        for h, x, rr in ((25.28, -.46, .30), (25.46, .30, .37)):
            if t > h: r = rr * (1 + .8 * math.exp(-(t - h) / .05)); c = np.array([x, .15]); R.fill(ell(c, r * .95, r * 1.12, n=18), '#FFFFFF', w=r * .42, gap=.4, pr=1.35, ov=0); w = c + ey * r * .42; R.line([w, w + [.004, 0]], r * .66, RED, 1.35)
        if ho > .03: o = np.array([1.05, -.42]); A = smooth([o, (o + ht) / 2 + [.05, -.22], ht], 8); R.line(A, .34, RED, 1.25, seed=.2); R.line(A, .23, SK, 1.35, seed=.4); hand4(R, ht, -.05 + .2 * math.sin(t * 22), 1.05, curl=.75 * max(math.exp(-((t - h - .06) / .05) ** 2) for h in (25.98, 26.20, 26.33)))
    else: ghost(R, (0, y + hp), (0, 1), 1.25 * (1 + .25 * math.exp(-(t - 26.5) / .08)), BLUE, t, 3, 1., .15 + .3 * hp, (math.sin(t * 5), 0), 1.1)
    if t > 26.5: cap(R, t, 2, [(x_, .92 + .10 * (-1) ** j_, 1.42, (.06, -.05, .04, -.06, .05, -.08)[j_]) for j_, x_ in enumerate((-3.55, -2.13, -.71, .71, 2.13, 3.55))] + [None])
    return cam, bg
# ================= 一群鬼围着“鬼”跑 =================
NG = 11; GSEL = [0, 1, 2, 4, 5, 6, 3, 1, 7, 0, 5]; STK = [(31.26, 3), (31.59, 8), (31.76, 5)]
def gcam(t):
    k = kick(t, .08) + .5 * snare(t, .06); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * k; q = ss(29.33, 29.75, t); e = ss(31.05, 31.5, t); return Cam3(Z3(0, 0, 3.0) + sh, (17 - 2.2 * q) * (1 - .03 * k), 1.30 + .10 * e, -.35 + .55 * ss(29.3, 31.6, t), .05 * math.sin(t * 2.6) * (1 - e), 11.2)
def gpos(m, t):
    w = 1.15 * (t - 29.33) + .55 * max(t - 30.41, 0) ** 1.5 + .4 * math.sin((t - 29.33) * 3); a = 2 * math.pi * m / NG + w + .10 * math.sin(t * 3 + m * 2); r = 6.6 + .5 * math.sin(m * 2.3); hp = abs(math.sin((t - 29.38) * math.pi / BEAT + m * .55)); return np.array([math.cos(a) * r, math.sin(a) * r, 1.45 + 1.15 * hp]), a
STY0 = [np.array([0, .74]), np.array([0, 3.0]), np.array([0, 5.26])]
def carousel(R, t):
    c = gcam(t); e = t - 29.33; R.bg = GRN; D = Deep(R, c, GRN, (24, 60)); flood(R, YEL, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, GRN, min((e + .02) / .2, 1), .7, seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, GRN, amt=min(e / .16, 1) if e < .18 else 1, seed=21); shd = (dark(GRN, .74), (.30, .22)); X, Y = c.X, Z3(0, 0, 1)
    sq = 1 - .10 * kick(t, .09) + .22 * math.exp(-max(e - .1, 0) / .07) * (e > .1) - .22 * snap(t - 31.28, 4, .4) * (t > 31.28); sq *= 1 - .93 * ss(31.57, 31.66, t); n0 = len(R.S); H = 6.9
    if sq > .10: han(R, CH(2)[-1][0], 0, 0, 1, min((e + .02) / .16, 1), BLUE, wt=.10, wild=.8, keep=True); D.card(n0, (0, -.47), (0, 0, 1.15 * (1 - ss(31.28, 31.6, t))), X * H * (1 + .25 * (1 - sq)), Y * H * max(sq, .06), shade=shd, key=c.d((0, 0, 1.)))
    jp = {m: (q, n) for n, (q, m) in enumerate(STK)}; late = []
    for m in range(NG):
        p, a = gpos(m, t); tv = np.array([-math.sin(a), math.cos(a), 0.]); sx = float(tv @ c.X); G = GC[GSEL[m]] if GSEL[m] != 1 else '#FFE600'; lkx = np.array([np.sign(sx) * min(abs(sx) * 1.6, 1), 0]); bk = float(np.array([math.cos(a), math.sin(a), 0]) @ c.F)
        if m in jp and t > jp[m][0] - .30: late.append((jp[m][1], m, G)); continue
        away = ss(31.40, 31.90, t); p = p * np.array([1 + .9 * away, 1 + .9 * away, 1]); n0 = len(R.S); ghost(R, (0, 0), (.22 * sx, 1), 1., G, t, m, 1., .35 + .6 * kick(t, .2) * (m % 2) + .5 * snare(t, .2) * (1 - m % 2), lkx, 1.12); D.card(n0, (0, 0), p, X * 1.12, Y * 1.12, shade=shd)
    D.flush()
    if t > 31.58:                                                           # “鬼”塌了，底下是他
        q = ss(31.58, 31.68, t); r = pz(HL=(-.7, 1.7), HR=(.7, 1.7), EL=(-.7, 1.1), ER=(.7, 1.1)); r[:, 1] *= .75 + .25 * q; b = np.array([0, (-1.05 - 1.2) * 1.12]); P = put(r, b, s=1.12); kid(R, P, np.zeros((12, 2)), HSTY, 1.12 * 1.05, 'scream', (0, .8), .5, 0, 1.2, stool=False, hs=1.1, blink=False); crumbs(R, b + [0, .2], t - 31.58, 3.0, BLUE, 7)
    for n, m, G in sorted(late):
        q = jp[m][0]; pa, _ = gpos(m, q - .30); s0, d0 = c.p(pa); sc0 = 1.12 * c.f / d0; u = min((t - q + .30) / .30, 1); top = np.array([0, .74 + 2.26 * n]) if n or t > 31.58 else np.array([0, c.p((0, 0, H * .97 * sq))[0][1] + 1.2]); p = np.asarray(s0) * (1 - u) + top * u + np.array([0, 2.6 * 4 * u * (1 - u)]); s = sc0 * (1 - u) + 1.22 * u; e_ = t - q; wob = .16 * math.exp(-e_ / .09) * math.cos(e_ * 28) if e_ > 0 else 0.
        ghost(R, p - [0, wob], (.10 * math.sin(t * 13 + n) * (u >= 1), 1), s * (1 + wob * .5), G, t, m, 1., .3 + .6 * kick(t, .2), (0, -.4), 1.1)
    return (0, 0, 1, 0), GRN
def totower(R, t):
    """叠罗汉的头半秒：皮一张张飞掉，底下全是同一张脸"""
    cam, bg = o2.tower(R, t)
    if t < 32.55:
        x, y, z, r = cam
        for n, (q, m) in enumerate(STK): e = t - 31.92 - .05 * n; a = (2.2, .9, 1.7)[n]; p = STY0[n] + (P2(a) * 17 * e + np.array([0, -9.]) * e * e if e > 0 else 0); ghost(R, p / z + [x, y], P2(math.pi / 2 + max(e, 0) * (7, -8, 6)[n]), 1.22 / z, GC[GSEL[m]] if GSEL[m] != 1 else '#FFE600', t, m, 1., .8, (0, 0), 1.1)
    return cam, bg
def who4(R, t): return statue(R, t) if t < 22.42 else blob(R, t) if t < 29.33 else carousel(R, t)
