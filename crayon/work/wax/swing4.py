# -*- coding: utf-8 -*-
"""127.8–142.1 秒。
127.8 地上的一圈人被风从头掀起来，坐上飞椅：全片他最高兴的六秒。
133 飞椅自己慢下来，没有切。大人们跳下去，走了；只剩他还攥着两根绳子在荡。
133.7 三颗头探进来看他。
137.0 沿线追问：绳子断了，掉下来——是她的头发；他坐的不是椅子，是她的背"""
from ring3 import *; from act import *; import ring3
from mums import crawl_mum
_g4 = np.arange(127, 142, 1 / 240); _w4 = np.array([4.6 * ss(127.8, 131., q) * (1 - ss(132.75, 134.75, q)) for q in _g4]); _p4 = np.cumsum(_w4) / 240; PH4 = lambda t: float(np.interp(t, _g4, _p4))
CF4 = [q for q in CF if q[0] < 133] + [(133.2, 0, 0, 0, 6.6, 1.62, 0, 8.8), (134.4, 0, 0, 0, 7.2, 1.56, 0, 9), (136.0, 0, 0, 0, 6.6, 1.56, 0, 9), (137.4, 0, 0, 0, 6.2, 1.56, 0, 9)]
LV = [0, 14, 1, 15, 2, 13, 3, 12, 4, 11, 5, 10, 6, 9, 7, 8]; AT = {}; W_ = '#FFFFFF' if 'W_' not in globals() else W_
def hands(c):
    """他两只手在画面上的位置，和绳子上头那一端"""
    P = AT['P']; o = []
    for sg, h in ((-1, HL), (1, HR)): q = AT['b'] + P[h][0] * AT['X'] + P[h][1] * AT['U']; tp = AT['at'] + AT['X'] * sg * .15; o.append((c.p(q)[0], c.p(tp)[0]))
    return o
def fist(R, p, k): R.line([p, p + [.01, 0]], .36 * k, W_, 1.5); R.line(p + ell((0, 0), .19 * k, .17 * k), .055 * k, RED, 1.2); [R.line([p + np.array([x, -.05]) * k, p + np.array([x + .01, .10]) * k], .04 * k, RED, 1.2) for x in (-.07, .04)]
def him(R, P, V, t, u, k, sc):
    a = ss(133.6, 134.1, t); lk = np.array([.6 * math.sin(t * 3), .5]) * (1 - a) + np.array([0, -.1]) * a
    if a > 0:
        for sg, h, e in ((-1, HL, EL), (1, HR, ER)): P[h] = P[h] * (1 - a) + np.array([sg * .74, 1.62]) * sc * a; P[e] = P[e] * (1 - a) + np.array([sg * .92, .86]) * sc * a
        for q, x in ((C25[0], -.95), (C25[1], .95), (C25[2], -.6), (C25[4], .5), (C26[0], .9)): lk = np.array([x, -.35]) if t > q else lk
        sw = math.sin((t - 133.6) * 2 * math.pi / (BEAT * 8)); P[[FL, FR], 0] += .22 * sw * a; P[[FL, FR], 1] += .10 * abs(sw) * a
    hero(R, P, 'grin' if t < 134.6 else 'flat', tuple(lk), (.55 + .45 * k if u > .4 else .3) * (1 - a), 1.3, sc, V, 1.12)
J24 = ((-2.85, .72, 1.42, -.05), (-1.45, .84, 1.42, .05), (1.45, .84, 1.42, .05), (2.85, .72, 1.42, -.06), (-1.75, -.78, 1.42, .06), (-.35, -.88, 1.42, -.05), (1.15, -.82, 1.5, .05))
def peek(R, t):
    """探进来的三颗头，和字"""
    if t < C25[0] - .1: return
    out_ = ss(136.95, 137.2, t); up = 60 * max(t - 136.98, 0) ** 2
    import open5                                                            # 两朵云飘到顶棚前头来，字写在云上
    for q, x, y, w_, sd, sg in ((C25[0] - .10, -4.85, 1.90, 6.9, 3, -1), (C25[3] - .22, 4.75, 1.90, 7.0, 7, 1)):
        e = t - q
        if e <= 0 or t > 137.4: continue
        n0 = len(R.S); open5.cloud(R, w_, sd); o = np.array([x + sg * 10 * (1 - snap(e, 2.4, .7)) + .10 * math.sin(t * 1.7 + sd), y + up]); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.array([*o, *o], np.float32)) for A in R.S[n0:]]
    for m, (q, x, y, x0, y0, i, s_, a) in enumerate(((C25[0], -6.0, -1.9, -12, -3.5, 0, 2.15, -.16), (C25[1], 6.1, -1.7, 12, -3.0, 15, 2.15, .16), (C25[2], -2.9, -3.75, -3.2, -9, 5, 1.75, -.05))):
        e = t - q + .06
        if e <= 0: continue
        p_ = snap(e, 2.6, .55); nr = ss(C25[3] - .05, C25[5] + .1, t); g = math.exp(-max(e - .06, 0) / .30); c0 = np.array([x0, y0]) * (1 - p_) + np.array([x, y]) * p_; c0 = c0 * (1 - .10 * nr) + [0, .15 * nr]; c0 = c0 + (np.array([x0, y0]) - [x, y]) * out_ * 1.3; r = STAND + idle(t, m); L = P2(math.pi / 2 + a * (1 + nr)); P = pose2(c0 - L * 2.02 * s_, L, s_, r)[0]; V = np.zeros((12, 2)); lk = (np.clip(-c0[0] * .3, -1, 1), .55 if m == 2 else .15); n0 = len(R.S); man(R, P, V, i, AGE[i], s_, 'grin' if e > .4 else 'scream', lk, max(g, .25 * kick(t, .12) * nr), 0, 1.15, hs=1.06)
    n0 = len(R.S)
    if t < 137.4: say(R, 25, t, [(-6.65, 3.2, 1.95, INK, 0, -.1), (-4.85, 3.35, 1.95, INK, 0, .05), (-3.05, 3.15, 1.95, INK, 0, -.04), (2.95, 3.2, 2.0, INK, 0, -.05), (4.75, 3.35, 2.0, INK, 0, .05), (6.55, 3.2, 2.0, INK, 0, -.05)], (0, up, 1, 0), front=True)
# ---------------- 绳子掉下来，是她的头发 137.0–142.1 ----------------
def ride4(R, t):
    if t < 127.80: return join(R, t)
    cv = hermite(CF4, t); cv[4] = max(cv[4], 0.); sp = PH4(t); w = float(np.interp(t, _g4, _w4)); slow = ss(132.8, 134.9, t); k = kick(t, .09); u = ss(127.95, 128.75, t); fw = ss(128.7, 130.1, t); psi = math.pi / 2 - sp; yt = psi - 1.5 * math.pi + .30; y0 = -.9 * ss(127.9, 128.8, t) - (t - 128.2) * .9 * ss(128.2, 129, t); yaw = y0 * (1 - fw) + yt * fw
    lift = ss(128.24, 130.6, t); ph_ = .92 * ss(128.6, 131., t) * (1 - slow) + .05 * math.sin(t * 9) * u * (1 - slow) + .20 * math.sin((t - 133.6) * 2 * math.pi / (BEAT * 8)) * ss(133.8, 134.8, t); Hc = .06 + (5.4 + 2.6 * ss(129.2, 131.4, t)) * lift - 1.15 * ss(133.0, 134.9, t); tilt = np.array([.055 * math.sin(t * 1.9), .055 * math.cos(t * 1.6)]) * u * (1 - .8 * slow)
    rs_ = RT + RL * math.sin(ph_); cz = lambda x, y: Hc + 0.
    me = np.array([math.cos(psi) * rs_, math.sin(psi) * rs_, 0]); drop = RL * math.cos(ph_) * lift; zseat = max(Hc - drop, .6 * u); T = Z3(0, 0, cv[2]) * (1 - fw) + (me * .93 + Z3(0, 0, zseat + 1.35)) * fw; sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * (k + .6 * snare(t, .06)); c = Cam3(T + sh, cv[3] * (1 - .035 * k), cv[4], yaw, .10 * math.sin(t * 1.7) * fw * (1 - slow), cv[6])
    sky = [(125.08, '#FFD400', -.35), (128.243, '#FF4FA0', .5), (129.947, '#00B4F5', -.6), (131.312, '#7BD100', .6), (132.164, '#8E2BFF', -.5), (132.844, '#FF7A00', .4), (133.70, '#FFD400', -.3)]; cur = [f for f in sky if t >= f[0] - .02]; col = cur[-1][1]; prev = cur[-2][1] if len(cur) > 1 else col; e = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (18, 55)); flood(R, prev, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, col, min((e + .02) / .2, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col if col == '#FFD400' else dark_hex(col, .90), amt=1 if e > .18 else min(max(e, .01) / .16, 1), seed=len(cur) + 20, doodle=.5 if u > .1 else 0)
    shd = (dark(col, .70), (.10, .08))
    if u > .25:
        for m in range(9): a = m * .698 + .2; cloud3(R, D, (math.cos(a) * 21, math.sin(a) * 21, 7.5 + 5 * ((m * .618) % 1)), 2.2 + 1.2 * ((m * .37) % 1), c, m)
        for m, (kk, a, s_) in enumerate((('school', .5, 3.4), ('tree', 1.3, 3.0), ('tree', 2.2, 2.4), ('school', 3.2, 2.8), ('tree', 4.0, 3.2), ('robot', 4.9, 2.6), ('tree', 5.6, 2.6))): n0 = len(R.S); thing(R, kk, 0, 0, 0, s_); D.card(n0, (0, -1.0 * s_), (math.cos(a) * 15.5, math.sin(a) * 15.5, 0), c.X, Z3(0, 0, 1))
    if t < 129.4: n0 = len(R.S); say(R, 24, t, [(x / .72, y / .72, z_ / .72, INK, 0, a_) for x, y, z_, a_ in J24], (0, 0, 1, 0), front=True); D.card(n0, (0, 0), (0, 0, .01), Z3(1, 0, 0), Z3(0, 1, 0), key=1.9e6)
    # 地上画的彩圈，飞起来成了顶棚
    n0 = len(R.S); f0 = 1.0; ry = (RB / RA) * (1 - u) + u; rx = RA * (1 - u) + (RT + .5) * u; cvs = ss(128.2, 128.55, t)
    if cvs > 0: R.fill(ell((0, 0), 1, 1, n=48) * [rx, rx * ry], '#FFFFFF', w=.75, gap=.5, pr=1.1, ang=.3, ov=0, b=cvs, h=.3)
    for m, q in enumerate(KS):
        b = min((t - q) / .30, 1)
        if b > 0: f = .955 - .092 * m; a = math.pi / 2 - PH2(q) - np.linspace(0, 6.4, 80); R.line(np.stack([np.cos(a) * rx * f, np.sin(a) * rx * ry * f], 1) * (1 + .010 * np.sin(a * 9 + m))[:, None], .56, RC[m % 12], 1.1, b=b, seed=.1 * m, jit=.012)
    zt = Hc if u > 0 else 0; X_, Y_ = Z3(1, 0, tilt[0]), Z3(0, 1, tilt[1]); D.card(n0, (0, 0), (0, 0, zt), X_, Y_, key=1.8e6 if lift < .02 else None, shade=(dark(col, .74), (0, 0)) if lift > .05 else None)
    if lift > .05:
        a = np.linspace(0, 6.35, 70); rr = rx * 1.0; E = np.stack([np.cos(a) * rr, np.sin(a) * rr], 1); zz = zt + E @ tilt; saw = .55 * np.abs(np.sin(a * 8 + sp * 8)); D.line3(np.column_stack([E, zz - saw * .8]), .20, '#FFFFFF', 3, pr=1.2); D.line3(np.column_stack([E, zz]), .22, RED, 3, pr=1.2); n1 = 14; [D.line3(np.stack([np.full(n1, .16 * math.cos(q)), np.full(n1, .16 * math.sin(q)), np.linspace(0, zt, n1)], 1), .34, cc, 3, pr=1.1) for q, cc in ((0, '#FFFFFF'),)]; hz = np.linspace(0, zt, 60); D.line3(np.stack([.2 * np.cos(hz * 3 - t * 5), .2 * np.sin(hz * 3 - t * 5), hz], 1), .16, RED, 3, pr=1.2)
    gp = 2 * math.pi / 17; sc = .80
    for i in range(17):
        him_ = i == 16; ang = (math.pi / 2 if him_ else math.pi / 2 - gp * (i + 1)) - sp; p, d = ell2(ang); er = Z3(math.cos(ang), math.sin(ang), 0); dl = P2(math.atan2(d[1], d[0]) - .30 * min(w / 4, 1) * (1 - u)); wob = .07 * math.sin(t * 7 + i * 1.9) * u * (1 - .6 * slow); lv = t - (133.12 + .078 * LV.index(i)) if i in LV else -1; tw = t - (127.82 + .026 * ((i + 5) % 17)); up1 = float(np.clip(tw / .44, 0, 1)); pap_ = up1 < 1 and t < 129; dd = dl if pap_ else np.array([0., 1.]); da = math.atan2(dd[1], dd[0]) - math.pi / 2; fi = ph_ + wob; at = er * (RT * u + RA * (1 - u)); at[2] = zt + at[:2] @ tilt; seat = er * (RT + RL * math.sin(fi)); seat[2] = max(at[2] - RL * math.cos(fi) * 1., 0); base2 = Z3(p[0], p[1], 0); hop = .20 * abs(math.sin((t - T0_) * math.pi / BEAT + i)) * (1 - lift) * (1 - u); base = base2 * (1 - u) + np.array([seat[0], seat[1], max(seat[2] if lift > .02 else 0, .62 * u)]) * u + np.append(d * hop, 0)
        # 人画正着，再贴到甩出去的椅子上
        ar = .5 + .5 * math.sin(t * 11 + i * 1.7); r = sit(1.).copy(); q_ = t * 12 + i
        ua = ss(127.95, 128.4, t); r[[HL, HR]] = [(-1.25 + .30 * ua, 1.15 + (.55 + .9 * ar * u) * ua), (1.25 - .30 * ua, 1.15 + (.55 + .9 * (1 - ar) * u) * ua)]; r[[EL, ER]] = [(-.78, 1.2 + .1 * ua), (.78, 1.2 + .1 * ua)]
        if u > .05: r[[FL, FR]] = r[[FL, FR]] + np.array([[-.25 * math.sin(q_), .1], [.25 * math.cos(q_), .1]]) * u
        P = pose2((0, 0), dd, sc, r)[0]; V = np.zeros((12, 2)); V[HEAD] = [w * 2.2, 0]; n0 = len(R.S); gg = (.8 * snare(t, .16) if i % 2 else .6 * kick(t, .16)) * .8 + .2 * u
        if him_: stool1(R, P[ST], da, 1., t); him(R, P, V, t, u, k, sc)
        elif lv <= 0: man(R, P, V, i, AGE[i], sc, 'grin', (math.sin(t * 4 + i) * .7, .3) if slow < .5 else (np.clip(-(er @ c.X) * 3, -1, 1), 0), gg * (1 - .6 * slow), .5 * min(w / 4, 1), 1.1, stool=True)
        else: stool1(R, P[ST], da, 1., t)
        if 127.8 < t < 129.2: base[2] = max(base[2], .74 * (1 + .22 * u))
        Uf, Xf = Z3(dl[0], dl[1], 0), Z3(dl[1], -dl[0], 0); Ur = nrm(at - seat) if lift > .1 else Z3(0, 0, 1); Ur = nrm(Ur - .72 * (Ur @ c.F) * c.F) if u > .9 else Ur; Xr = np.cross(c.F, Ur); Xr = nrm(Xr) * (1 if Xr @ c.X > 0 else -1); Uu = nrm(Uf * (1 - u) + Ur * u); Xu = Xf * (1 - u) + Xr * u; Xu = nrm(Xu - Uu * (Xu @ Uu)) if np.linalg.norm(Xu - Uu * (Xu @ Uu)) > .15 else Xr; s3 = 1 + .22 * u;
        if pap_:                                                         # 转快了，风钻到纸底下，一个挨一个从头掀起来
            q9 = ss(0, 1, up1); ft = Z3(base[0], base[1], .02) - .72 * s3 * np.append(dl, 0) * (1 - q9); paper(D, n0, dl * -.72, dl, ft, peel(up1, .16 * math.sin(math.pi * up1), t, i, min(1.5, c.pit + .45)), 2.9 * sc, s=s3, bill=ss(.15, .95, up1), shade=shd if up1 > .2 else None); continue
        if t < 129.2: Uu, Xu = nrm(Ur), Xr
        D.card(n0, (0, 0), base, Xu * s3, Uu * s3, shade=shd if .1 < u else None)
        if lv > 0:                                                      # 玩够了，跳下来，走了
            zf = max(base[2] + .55 * lv - 9 * lv * lv, 0); la = max(lv - math.sqrt((base[2] + .1) / 9) - .12, 0); sg_ = 1 if er @ c.X > 0 else -1; go = 5.2 * la; q = base + c.X * sg_ * (go + .8 * min(lv, .3)); q = q + er * min(lv, .4) * 1.2; q[2] = zf + .68 * 1.02
            if la < 2.6: Pw = lambda z_: gait(max(z_ - (t - la), 0) * 5.2 / (stride(.62, .45) * 1.02) + i, **TRUDGE) if la > 0 else STAND + np.array([[0, .0]] * 7 + [[0, .25]] + [[0, .3]] * 3 + [[0, 0]]); P5, V5 = moving(Pw, t, k=.6); P5 = put(P5, (0, 0), s=1., sg=sg_); n0 = len(R.S); man(R, P5, V5 * [sg_ * .3, .3], i, AGE[i], 1., 'flat', (sg_ * .8, 0), 0, 0, 1.1); D.card(n0, (0, 0), q, c.X * 1.02, Z3(0, 0, 1.02), shade=shd)
        if him_: AT.update(b=base.copy(), X=Xu * s3, U=Uu * s3, at=at.copy(), c=c, P=P)
        if lift > .04:
            for sg in ((-1, 1) if not (him_ and t > 134.0) else ()): a0 = base + Xu * sg * .40 * sc * s3 + Uu * .1; n2 = 9; x = np.linspace(0, 1, n2)[:, None]; D.line3(a0 * (1 - x) + (at + Xu * sg * .15) * x, .055, '#FFFFFF' if col not in ('#FFD400',) else '#FFFFFF', 3, pr=1.1)
    D.flush()
    if t > 133.9:                                                       # 他攥着的那两根，红的
        for h in hands(c): R.line(smooth(np.array([h[0], h[0] + (h[1] - h[0]) * .5 + [.02, 0], h[1]]), 6), .13, RED, 1.2, seed=.31, b=ss(133.9, 134.3, t), jit=.006)
        [fist(R, h[0], 1.) for h in hands(c)]
    peek(R, t)
    return (0, 0, 1, 0), col
def swing4(R, t):
    return ride4(R, t) if t < SW else reins(R, t)
FR_ = .34
SW = 137.0; _c = {}
MS = 1.12; _M = crawl_mum(); _i = int(np.argmin(np.linalg.norm(_M - [-.55, 3.10], axis=1))); MUM = resam(np.vstack([_M[_i:], _M[:_i]]), 900)
def seated(t):
    """停下来以后他在画面上哪儿、多大（从飞椅最后一帧量出来的，两边才接得上）"""
    if not _c:
        from wax import Wax
        R = Wax(320, 180, 1.); R.boil(1); R.S = []; ride4(R, SW - 1e-3); c = AT['c']; o = c.p(AT['b'])[0]; x = c.p(AT['b'] + AT['X'])[0] - o; h = hands(c); _c.update(o=o, k=float(np.linalg.norm(x)), P=AT['P'].copy(), h=h)
    return _c
def reins(R, t):
    s = seated(t); k = s['k']; sc = .80 * k; o = s['o']
    # 纸上的位置：他一直不动，她在他底下
    seat = o + np.array([0, 0.]); mo = seat - np.array([2.35, 2.62]) * MS * 1.35 + [0, .12]; M = MUM * MS * 1.35 + mo; top = M[0]; hd = M[int(np.argmin(np.linalg.norm(MUM - [-.70, 2.18], axis=1)))]
    f1 = ss(137.35, 138.55, t); f2 = ss(139.62, 140.55, t); c0 = np.array([0., 0.]); c1 = top + [-.35, -1.25]; c2 = mo + np.array([2.05, 2.55]) * MS * 1.35 + [-2.6, .55]; ctr = c0 * (1 - f1) + c1 * f1; ctr = ctr * (1 - f2) + c2 * f2; z = math.exp(math.log(1.) * (1 - f1) + math.log(1.62) * f1); z = math.exp(math.log(z) * (1 - f2) + math.log(.86) * f2); sh = shake(R, t, .02 * (1 - f2), z); cam = (ctr[0] + sh[0], ctr[1] + sh[1], z, .05 * math.sin(math.pi * f1) * (1 - f2))
    if t < SW + FR_: _, bg = ride4(R, SW - 1e-3); flood(R, PAPER, max((t - SW) / .28, .02), .5, seed=17, cam=cam); flood(R, PAPER, max((t - SW - .06) / .28, .01), -.7, seed=18, cam=cam) if t > SW + .06 else None
    else: R.bg = bg = PAPER
    # 她：绳子落地，线没停，一笔画下去
    b = ss(138.15, 140.05, t); jog = 0.
    if t > 140.55: jog = .07 * abs(math.sin((t - 140.55) * math.pi / BEAT / 2)) * (1 - ss(141.5, 141.8, t))
    if b > 0: R.line(M + [0, jog] * (np.clip((M[:, 1:] - mo[1]) / 2, 0, 1)), .17, RED, 1.25, b=b, seed=.31, h=1.3, jit=.004)
    # 他
    a = ss(137.0, 137.9, t); P = s['P'].copy(); r = sit(1.) * .80; r2 = r.copy(); dn = ss(139.7, 140.2, t); hl, hr = np.array([-.74, 1.62]) * .80, np.array([.74, 1.62]) * .80; g1, g2_ = np.array([-1.02, 1.06]) * .80, np.array([-.12, .98]) * .80; tug_ = .06 * math.sin((t - 137) * 2 * math.pi / BEAT / 2) * a * (1 - ss(141.3, 141.7, t)); P[HL] = hl * (1 - a) + g1 * a + [0, tug_]; P[HR] = hr * (1 - a) + g2_ * a + [0, tug_]; P[EL] = np.array([-.92, .86]) * .8 * (1 - a) + np.array([-.78, .72]) * .8 * a; P[ER] = np.array([.92, .86]) * .8 * (1 - a) + np.array([.62, .62]) * .8 * a; P[FL] = P[FL] * (1 - dn) + np.array([-.62, -.66]) * .8 * dn; P[FR] = P[FR] * (1 - dn) + np.array([.10, -.70]) * .8 * dn; P[KL] = P[KL] * (1 - dn) + np.array([-.62, .10]) * .8 * dn; P[KR] = P[KR] * (1 - dn) + np.array([-.02, .06]) * .8 * dn; Pw = P * k + o + [0, jog]
    if t < 139.5: stool1(R, Pw[ST], 0., k, t)
    lk = (0, -.1) if t < 137.3 else (-.8, -.55) if t < 141.0 else (-.75, -.85); hero(R, Pw, 'grin' if 137.5 < t < 141.2 else 'flat', lk, 0, 1.3, sc, None, 1.12)
    # 两根绳子：上头松了，像鞭子一样甩下来，落到她头上
    for m, (h, (hh, tp), q0) in enumerate(((HL, s['h'][0], 137.06), (HR, s['h'][1], 137.16))):
        H_ = Pw[h]; tgt = M[(14, 0)[m]] + [0, jog]; L = max(np.linalg.norm(tgt - H_) * 1.12, 2.); n = 40; v = np.linspace(0, 1, n); e = t - q0; th = np.pi / 2 + (np.pi * .5 + math.atan2(-(tgt - H_)[1], -(tgt - H_)[0])) * np.array([snap(max(e * 1.0 - .30 * x, 0), 1.5, .62) if e - .30 * x > 0 else 0. for x in v]); st = np.stack([np.cos(th), np.sin(th)], 1) * (L * (1 + 1.2 * (1 - ss(0, .5, e)))) / (n - 1); W = H_ + np.vstack([[0, 0], np.cumsum(st[:-1], 0)]); x = v[:, None]; C = H_ * (1 - x) + tgt * x - np.array([0, 1.]) * (4 * x * (1 - x)) * (.42 + .10 * m) + np.array([0, 1.]) * (.10 * np.sin(x * 7 - t * 5) * x * (1 - x) * 3); ln = ss(.55, 1.15, e); W = W * (1 - ln) + C * ln; R.line(W, .15, RED, 1.2, seed=.31 + .1 * m, h=1.3, jit=.004); fist(R, H_, k)
    say(R, 26, t, [(-6.85 + 1.62 * (j % 4) + .3 * (j > 3), 3.25 - 1.85 * (j > 3) + .10 * math.sin(t * 5 - j * .9), 1.65, INK, 0, .05 * math.sin(j * 2.6)) for j in range(8)], cam, front=True)
    return cam, bg
