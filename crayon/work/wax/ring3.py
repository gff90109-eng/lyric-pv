# -*- coding: utf-8 -*-
"""两个圈站起来。
52.2–57.3 秒：抢玩具。镜头掉进圈里，玩具从他头顶上飞来飞去，他够不着。
127.8–133.7 秒：他坐进圈里了。地上画的彩圈飞起来，成了游乐场的飞椅——全片他最高兴的六秒"""
from o5 import *; import o2; from p1 import hermite, Z3; from world import *; from deep import *
def nrm(v): return v / (np.linalg.norm(v) + 1e-9)
def cardat(D, n0, C2, C3, X, Y, shade=None, **k): D.card(n0, C2, C3, X, Y, shade=shade, **k)
def cloud3(R, D, p, s, c, seed=0): n0 = len(R.S); r_ = np.random.default_rng(seed); [R.fill(ell((x * s, y * s), r * s, r * s * .72, n=14), '#FFFFFF', w=.4 * s, gap=.5, pr=1.1, ang=r_.uniform(0, 3), ov=0) for x, y, r in ((-1.3, 0, .8), (0, .35, 1.1), (1.2, 0, .9), (.2, -.3, .9))]; D.card(n0, (0, 0), p, c.X, c.Y)
# ---------------- 抢玩具 52.2–57.3 ----------------
CA = [(52.10, 0, 0, 0, 12 / .86, 0, 0, 12), (52.32, 0, .1, .5, 11.5, .55, .10, 11), (52.75, 0, 0, 1.9, 7.6, 1.24, .55, 9), (53.9, 0, 0, 2.2, 6.6, 1.36, 1.75, 8.6), (55.2, 0, 0, 2.3, 6.8, 1.42, 3.30, 8.6), (56.3, 0, 0, 2.2, 7.2, 1.30, 4.95, 8.8), (56.85, 0, 0, 1.4, 9.5, .85, 5.9, 10), (57.28, 0, 0, 0, 12 / .98, 0, 2 * math.pi, 12), (57.4, 0, 0, 0, 12 / .98, 0, 2 * math.pi, 12)]
PB3 = [q for q in o2.PB if q < 57]
def keepaway(R, t):
    cv = hermite(CA, t); cv[4] = max(cv[4], 0); k = kick(t, .08) + .6 * snare(t, .06); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .045 * k; c = Cam3(cv[:3] + sh, cv[3] * (1 - .03 * k), cv[4], cv[5], .05 * math.sin(t * 2.3) * ss(52.4, 53, t) * (1 - ss(56.3, 56.9, t)), cv[6]); u = ss(52.18, 52.55, t) * (1 - ss(56.72, 57.10, t))
    fl = [(47.95, '#FFD400', -.3), (52.216, '#00C2B8', .5), (53.58, '#FF4FA0', -.6), (54.94, '#FF7A00', .7), (56.31, '#FFD400', -.4)]; cur = [f for f in fl if t >= f[0] - .02]; col = cur[-1][1]; prev = cur[-2][1] if len(cur) > 1 else col; e = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (18, 50)); flood(R, prev, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, col, min((e + .02) / .2, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col, amt=min(e / .16, 1) if e < .18 else 1, seed=len(cur) + 3, doodle=.5 if u > .1 else 0)
    shd = (dark(col, .74), (.42, .30)); by = 1 + .62 * u; stand_ = u * 1.42; B = []
    for i in range(16):
        S, d = o2.ringG(t, i, .35); P = pose2(S, d, .92, REST)[0]; a_, b_ = S; lk = -np.asarray(P[HEAD]) / np.linalg.norm(P[HEAD]); n = sum(t >= q for q in PB3); jmp = .55 * abs(math.sin((t - T0_) * math.pi / BEAT + (i % 2) * 1.57)) * u; r = REST.copy()
        if u > .3: up = .5 + .5 * math.sin(t * 13 + i * 2.1); r[[HL, HR]] = [(-.75, 1.7 + .9 * up), (.75, 2.6 - .9 * up)]; r[[EL, ER]] = [(-.8, 1.2), (.8, 1.2)]; P = pose2(S, d, .92, r)[0]
        n0 = len(R.S); kid(R, P, np.zeros((12, 2)), STY[i], 1., 'grin', lk if u < .3 else (math.sin(t * 5 + i) * .6, .5), (.9 * snare(t, .18) if (i + n) % 2 else .7 * kick(t, .18)), 0, 1.1, hs=1.05); X, Y, U = hinge(d, min(stand_, max(cv[4] + .12, 0)) if u < 1 else stand_, c, u); base = Z3(a_ * (1 - .06 * u), b_ * by, .60 * math.sin(stand_) + jmp); sc = 1 + .25 * u; D.card(n0, S, base, X * sc, Y * sc, shade=shd if u > .15 else None); B.append(base + U * 2.75 * sc * u + np.append(d, 0) * 2.2 * (1 - u))
    # 玩具：每两拍换一次手，全从他头顶上过
    n = sum(t >= q for q in PB3) - 1; tl = []; go = ss(56.62, 57.1, t)
    for m in range(8):
        i0 = o2.GK[m]; seq = lambda q: (i0 + q * (7 + m % 3 * 2)) % 16; x = min(max((t - PB3[max(n, 0)] - m * .030) / (BEAT * 1.55), 0), 1); x2 = x * x * (3 - 2 * x); a, b = B[seq(max(n, 0))], B[seq(max(n, 0) + 1)]; p = a + (b - a) * x2; p = p + Z3(0, 0, 1) * (4 * x * (1 - x)) * (.35 + .75 * ((m * .37) % 1)) * u; sz = (.95 + .55 * u) * (1 + .15 * math.sin(math.pi * x)); q = c.D * -1; near = math.exp(-(np.linalg.norm(p[:2]) / 2.0) ** 2); p = p + Z3(0, 0, .55) * near * u
        if go > 0: v = p[:2] / (np.linalg.norm(p[:2]) + .1); p = p + np.append(v * go ** 1.5 * 16, go * 4) if t > 56.62 else p
        dh, dt_ = c.d((0, 0, 2.4)), c.d(p); cl_ = np.clip((dh - dt_) / 2.5, 0, 1) * u; p = p + c.Y * 1.5 * cl_ + c.X * (1 if (p @ c.X) > 0 else -1) * 1.3 * cl_; sz *= max(min(dt_ / dh, 1), .35) ** (.75 * u)
        n0 = len(R.S); toy(R, o2.TOYS[m], 0, 0, .3 * math.sin(m * 2 + t * 3) + 5.5 * x2 * (1 if m % 2 else -1) * u, sz, t); D.card(n0, (0, 0), p, c.X, c.Y, shade=(dark(col, .74), (0., 0.)) if u > .3 else None); tl.append((p, x, m))
    # 他：跳起来够，每次都差一点
    jn = [q for q in PB3 if q > 52.5]; jp = max([math.sin(min(max((t - q - .02) / (BEAT * 1.45), 0), 1) * math.pi) for q in jn] + [0]) * (t < 56.7); best = min(tl, key=lambda q: np.linalg.norm(q[0][:2])); dv = best[0] - Z3(0, 0, 3.); dr = np.array([dv @ c.X, dv @ c.Y]); dr = dr / (np.linalg.norm(dr) + .4); r = STAND.copy(); r[[HL, HR]] = [(-.62, .05), (.62, .05)]; r[[KL, KR], 1] += .22 * jp; r[[FL, FR], 1] += .30 * jp; r[[FL, FR], 0] = [-.28 - .15 * jp, .28 + .15 * jp]; H = np.array([0, -1.0]); P = pose2(H, (dr[0] * .28 * jp, 1), .95, r)[0]
    if u > .2: tg = P[CHEST] + dr * 1.25; q = max(jp, .25); P[HL] = P[HL] * (1 - q) + (tg + [-.12, 0]) * q; P[EL] = (P[HL] + P[CHEST]) / 2 + [-.12, 0]
    P[HR] = H + [.85, -.05]; n0 = len(R.S); f0 = H + [0, -1.0]; kid(R, P, np.zeros((12, 2)), HSTY, .95, 'flat', dr if u > .2 else (0, .5), .75 * jp, 0, 1.3, stool=False, hs=1.08); sleeves(R, P, .95) if False else None; X, Y, _ = hinge((0, 1), min(u * 1.42, max(cv[4] + .1, 0)), c, 1 if u > .01 else 0); sc = 1 + .15 * u; D.card(n0, f0, (0, f0[1] * (1 - u), .02 + 1.05 * jp * u), X * sc, Y * sc, shade=shd if u > .15 else None)
    h2 = Z3(0, f0[1] * (1 - u), .02 + 1.05 * jp * u) + (P[HR] - f0)[0] * X * sc + (P[HR] - f0)[1] * Y * sc; q = np.linspace(0, 1, 26); w3 = np.array([[1.6, -2.7], [4.3, -4.2], [9, -6.4], [16, -10]]); G = np.vstack([smooth(np.vstack([[h2[:2]], w3]), 8)]); z_ = h2[2] * np.clip(1 - np.linspace(0, 1, len(G)) * 5, 0, 1) ** 1.6 + .04; D.line3(np.column_stack([G[:, 0], G[:, 1], z_]), .14, RED, 1, pr=1.15, seed=.31, jit=.006)
    return D.flush(), col
# ---------------- 飞椅 127.8–133.7 ----------------
CF = [(127.70, 0, 0, 0, 12 / .72, 0, 0, 12), (128.05, 0, 0, .3, 16.2, .10, -.05, 12), (128.7, 0, 0, 2.2, 14.5, .95, -.9, 11), (129.5, 0, 0, 3.4, 11.5, 1.32, 0, 9.6), (130.4, 0, 0, 0, 6.4, 1.46, 0, 9.2), (131.4, 0, 0, 0, 5.6, 1.62, 0, 8.8), (132.3, 0, 0, 0, 6.0, 1.80, 0, 8.8), (133.05, 0, 0, 0, 7.4, 1.42, 0, 9), (133.42, 0, 0, 0, 10., 1.05, 0, 10), (133.66, 0, 0, 0, 12 / .80, .0, 0, 12), (133.9, 0, 0, 0, 12 / .80, 0, 0, 12)]
RT, RL = 4.7, 4.9
def ride(R, t):
    if t < 127.86: return join(R, t)
    cv = hermite(CF, t); cv[4] = max(cv[4], 0.); sp = PH2(t); w = float(np.interp(t, _g2, _w2)); k = kick(t, .09); u = ss(127.95, 128.75, t) * (1 - ss(133.40, 133.60, t)); fw = ss(128.7, 130.1, t) * (1 - ss(133.36, 133.62, t)); psi = math.pi / 2 - sp; yt = psi - 1.5 * math.pi + .30; y0 = -.9 * ss(127.9, 128.8, t) - (t - 128.2) * .9 * ss(128.2, 129, t); end = -2 * math.pi * (1 + round(PH2(134) / (2 * math.pi))); eb = ss(133.34, 133.66, t); yaw = (y0 * (1 - fw) + yt * fw) if t < 133.3 else yt * (1 - eb) + end * eb
    lift = ss(128.24, 130.6, t) * (1 - ss(133.40, 133.60, t)); ph_ = .92 * ss(128.6, 131., t) * (1 - ss(133.36, 133.56, t)) + .05 * math.sin(t * 9) * u; Hc = .06 + (5.4 + 2.6 * ss(129.2, 131.4, t)) * lift; tilt = np.array([.055 * math.sin(t * 1.9), .055 * math.cos(t * 1.6)]) * u
    rs_ = RT + RL * math.sin(ph_); cz = lambda x, y: Hc + 0.
    me = np.array([math.cos(psi) * rs_, math.sin(psi) * rs_, 0]); drop = RL * math.cos(ph_) * lift; zseat = max(Hc - drop, .6 * u); T = Z3(0, 0, cv[2]) * (1 - fw) + (me * .93 + Z3(0, 0, zseat + 1.35)) * fw; sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * (k + .6 * snare(t, .06)); c = Cam3(T + sh, cv[3] * (1 - .035 * k), cv[4], yaw, .10 * math.sin(t * 1.7) * fw, cv[6])
    sky = [(125.08, '#FFD400', -.35), (128.243, '#FF4FA0', .5), (129.947, '#00B4F5', -.6), (131.312, '#7BD100', .6), (132.164, '#8E2BFF', -.5), (132.844, '#FF7A00', .4), (133.42, '#FFD400', -.3)]; cur = [f for f in sky if t >= f[0] - .02]; col = cur[-1][1]; prev = cur[-2][1] if len(cur) > 1 else col; e = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (18, 55)); flood(R, prev, 1, .3, seed=9, cam=(0, 0, .98, 0)) if e < .3 else None; flood(R, col, min((e + .02) / .2, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); land(R, D, col if col == '#FFD400' else dark_hex(col, .90), amt=1 if e > .18 else min(e / .16, 1), seed=len(cur) + 20, doodle=.5 if u > .1 else 0)
    shd = (dark(col, .70), (.10, .08))
    if u > .25:
        for m in range(9): a = m * .698 + .2; cloud3(R, D, (math.cos(a) * 21, math.sin(a) * 21, 7.5 + 5 * ((m * .618) % 1)), 2.2 + 1.2 * ((m * .37) % 1), c, m)
        for m, (kk, a, s_) in enumerate((('school', .5, 3.4), ('tree', 1.3, 3.0), ('tree', 2.2, 2.4), ('school', 3.2, 2.8), ('tree', 4.0, 3.2), ('robot', 4.9, 2.6), ('tree', 5.6, 2.6))): n0 = len(R.S); thing(R, kk, 0, 0, 0, s_); D.card(n0, (0, -1.0 * s_), (math.cos(a) * 15.5, math.sin(a) * 15.5, 0), c.X, Z3(0, 0, 1))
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
        him_ = i == 16; ang = (math.pi / 2 if him_ else math.pi / 2 - gp * (i + 1)) - sp; p, d = ell2(ang); er = Z3(math.cos(ang), math.sin(ang), 0); dl = P2(math.atan2(d[1], d[0]) - .30 * min(w / 4, 1) * (1 - u)); wob = .07 * math.sin(t * 7 + i * 1.9) * u; fi = ph_ + wob; at = er * (RT * u + RA * (1 - u)); at[2] = zt + at[:2] @ tilt; seat = er * (RT + RL * math.sin(fi)); seat[2] = max(at[2] - RL * math.cos(fi) * 1., 0); base2 = Z3(p[0], p[1], 0); hop = .20 * abs(math.sin((t - T0_) * math.pi / BEAT + i)) * (1 - lift) * (1 - u); base = base2 * (1 - u) + np.array([seat[0], seat[1], max(seat[2] if lift > .02 else 0, .62 * u)]) * u + np.append(d * hop, 0)
        # 人画正着，再贴到甩出去的椅子上
        ar = .5 + .5 * math.sin(t * 11 + i * 1.7); r = sit(1.).copy(); q_ = t * 12 + i
        if u > .05: r[[HL, HR]] = [(-.95, 1.7 + .9 * ar * u), (.95, 1.7 + .9 * (1 - ar) * u)]; r[[EL, ER]] = [(-.75, 1.3), (.75, 1.3)]; r[[FL, FR]] = r[[FL, FR]] + np.array([[-.25 * math.sin(q_), .1], [.25 * math.cos(q_), .1]]) * u
        P = pose2((0, 0), (0, 1), sc, r)[0]; V = np.zeros((12, 2)); V[HEAD] = [w * 2.2, 0]; n0 = len(R.S); gg = (.8 * snare(t, .16) if i % 2 else .6 * kick(t, .16)) * .8 + .2 * u
        if him_: stool1(R, P[ST], 0., 1., t); hero(R, P, 'grin', (.6 * math.sin(t * 3), .5), .55 + .45 * k if u > .4 else .3, 1.3, sc, V, 1.12)
        else: man(R, P, V, i, AGE[i], sc, 'grin', (math.sin(t * 4 + i) * .7, .3), gg, .5 * min(w / 4, 1), 1.1, stool=True)
        Uf, Xf = Z3(dl[0], dl[1], 0), Z3(dl[1], -dl[0], 0); Ur = nrm(at - seat) if lift > .1 else Z3(0, 0, 1); Ur = nrm(Ur - .72 * (Ur @ c.F) * c.F) if u > .9 else Ur; Xr = np.cross(c.F, Ur); Xr = nrm(Xr) * (1 if Xr @ c.X > 0 else -1); Uu = nrm(Uf * (1 - u) + Ur * u); Xu = Xf * (1 - u) + Xr * u; Xu = nrm(Xu - Uu * (Xu @ Uu)) if np.linalg.norm(Xu - Uu * (Xu @ Uu)) > .15 else Xr; s3 = 1 + .22 * u; D.card(n0, (0, 0), base, Xu * s3, Uu * s3, shade=shd if .1 < u else None)
        if lift > .04:
            for sg in (-1, 1): a0 = base + Xu * sg * .40 * sc * s3 + Uu * .1; n2 = 9; x = np.linspace(0, 1, n2)[:, None]; D.line3(a0 * (1 - x) + (at + Xu * sg * .15) * x, .055, '#FFFFFF' if col not in ('#FFD400',) else '#FFFFFF', 3, pr=1.1)
    return D.flush(), col
def dark_hex(c, k): q = np.clip(dark(c, k) * 255, 0, 255).astype(int); return '#%02X%02X%02X' % tuple(q)
from o5 import _g2, _w2
