# -*- coding: utf-8 -*-
"""0–24.6 秒，第三遍：没风是平的；他一吹，纸上的人全站起来，镜头绕进风眼；落地时一鼓一个，拍回纸上，又成了平的"""
from o1 import *; import o1; from deep import *; from world import *
from lib import P2, BLUE, RED
Z3 = lambda *a: np.array(a, float)
def lerp(a, b, x): return a + (b - a) * x
def kf(K_, t):
    """关键帧，两头慢"""
    if t <= K_[0][0]: return np.array(K_[0][1:], float)
    for a, b in zip(K_, K_[1:]):
        if t < b[0]: x = (t - a[0]) / (b[0] - a[0]); x = x * x * (3 - 2 * x); return np.array(a[1:], float) * (1 - x) + np.array(b[1:], float) * x
    return np.array(K_[-1][1:], float)
def hermite(K_, t):
    """关键帧，连着走不停（Catmull-Rom，按时间）"""
    T = np.array([k[0] for k in K_]); V = np.array([k[1:] for k in K_], float); t = min(max(t, T[0]), T[-1]); i = min(max(int(np.searchsorted(T, t, 'right')) - 1, 0), len(T) - 2); h = T[i + 1] - T[i]; x = (t - T[i]) / h; m = lambda j: (V[min(j + 1, len(V) - 1)] - V[max(j - 1, 0)]) / (T[min(j + 1, len(T) - 1)] - T[max(j - 1, 0)]); a, b = m(i), m(i + 1); return (2 * x ** 3 - 3 * x ** 2 + 1) * V[i] + (x ** 3 - 2 * x ** 2 + x) * h * a + (-2 * x ** 3 + 3 * x ** 2) * V[i + 1] + (x ** 3 - x ** 2) * h * b
# 镜头：盯点 xyz、距离、俯仰、绕圈、焦距
CAMS = [(2.786, 0, HC[1] + .05, 0, 1.70, .0, .0, 12), (2.95, 0, .1, .3, 5.5, .45, .06, 12), (3.35, 0, .2, .8, 12.5, 1.02, .30, 11.5), (4.4, 0, .2, 1.0, 13.0, 1.16, .75, 11), (5.45, 0, .1, 1.4, 11.8, 1.24, 1.35, 10), (6.05, 0, 0, 4.3, 14.6, 1.42, 2.2, 10.2), (7.1, 0, 0, 4.9, 14.8, 1.52, 3.7, 10.4), (7.95, 0, 0, 4.9, 14.6, 1.46, 5.0, 10.2), (8.55, 0, 0, 3.4, 15.0, .66, 6.5, 9.4), (9.15, 0, 0, 2.2, 15.0, .24, 8.1, 9.4), (10.0, 0, 0, 1.8, 14.4, .15, 10.0, 9.6), (10.55, 0, 0, .9, 12.6, .30, 11.2, 9.6), (11.05, 0, 0, .3, 13.2, .42, 12.1, 12), (12.2, 0, 0, 0, 13.2, .22, 4 * math.pi, 12), (13.71, 0, 0, 0, 13.33, 0, 4 * math.pi, 12)]
def basis(c, tilt=0.):
    X, Y = c.X, c.Y; return (X * math.cos(tilt) + Y * math.sin(tilt), Y * math.cos(tilt) - X * math.sin(tilt)) if tilt else (X, Y)
MZ = 3.30                                                                # 他的嘴离地多高
def axis(h, t): q = np.clip((np.asarray(h, float) - MZ) / 7, 0, 1.3) ** 1.4; return 1.5 * q * np.sin(t * 2.6 - np.asarray(h) * .55), 1.5 * q * np.cos(t * 2.1 - np.asarray(h) * .5)
def fun(h): return .13 + .44 * np.maximum(np.asarray(h, float) - MZ, 0) ** 1.42                # 风柱在这个高度有多粗
def hgt(i, t):
    """第 i 个人被卷到多高"""
    u = ss(5.5, 6.7, t); return u * (MZ + 2.5 + 4.6 * ((FR0[i] * 1.7 + .13) % 1) + .5 * math.sin(t * 2.1 + FA[i] * 2))
def tornado(D, t, up, top, n=84):
    """从他嘴里吹出来的风：一笔一笔绕着往上走，越高越粗"""
    r_ = np.random.default_rng(21); cs = ['#FFFFFF', '#FFFFFF', '#FFFFFF', '#1A1030', '#FFE600', '#00E0D0', '#FF2E63', '#1B49FF']; bk = math.floor(t * 24)
    for j in range(int(n * min(up, 1))):
        q, sp, ln, wd, p0, ci, rr, w2 = r_.random(), r_.uniform(.35, .9), r_.uniform(1.6, 4.6), r_.uniform(.07, .26), r_.uniform(0, 6.28), r_.integers(8), r_.uniform(.86, 1.16), r_.uniform(4, 9); cyc = (t * sp + q) % 1; h1 = MZ - .1 + (top - MZ) * cyc ** .85; x = np.linspace(0, 1, 34); h = np.maximum(h1 - (1 - x) * ln * .42 * (.3 + .7 * cyc), MZ - .1); a = p0 + PHI(t) * 1.5 + t * 3.2 - (1 - x) * ln + cyc * 3; rd = fun(h) * rr + .05 * np.sin(x * ln * w2 + bk * .7) * (.4 + cyc); ax, ay = axis(h, t); b = min(cyc * 9, 1) * min((1 - cyc) * 6, 1)
        D.line3(np.stack([ax + np.cos(a) * rd, ay + np.sin(a) * rd, h], 1), wd * (.42 + .85 * cyc) * b * min(up, 1.2), cs[ci], pr=1., taper=.2, seed=j * .13, chunk=5)
def fly(R, t):
    P, V, C = at(t); fl = [(2.786, '#0AA5FF', .5), (5.51, '#FF2F86', -.6), (8.244, '#00C98D', .9), (10.97, '#FFD400', -.35)]; cv = hermite(CAMS, t); k_ = kick(t, .08) + .6 * snare(t, .06); rs = np.random.default_rng(int(t * 60)); sh = rs.normal(size=3) * .05 * k_; c = Cam3(cv[:3] + sh, cv[3] * (1 - .035 * k_), cv[4], cv[5] - 4 * math.pi if False else cv[5], .10 * math.sin(t * 1.7) * ss(5.6, 6.6, t) * (1 - ss(9.8, 10.6, t)), cv[6]); u = ss(2.80, 3.35, t) * (1 - ss(10.75, 12.2, t)); by = 1 + (AX / BY - 1) * u
    cur = [f for f in fl if t >= f[0] - .02]; col = cur[-1][1]; prev = cur[-2][1] if len(cur) > 1 else '#FFFDF6'; e = t - cur[-1][0]; R.bg = col; D = Deep(R, c, col, (15, 44))
    # 底色：远处一整片，近处的地。新颜色从他脚下往外泼
    bg = prev; flood(R, col, min((e + .02) / .22, 1), cur[-1][2], seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0)); bg = col if e > .6 else prev
    land(R, D, col, amt=min(e / .18, 1) if e < .2 else 1, seed=len(cur))
    # 他
    gp = (ss(2.786, 2.82, t) * (1 - ss(10.9, 11.1, t))) * (.85 + .15 * math.sin(t * 40)); H = P[HERO].copy(); shd = (dark(col, .74), (.42, .30)); stand = ss(2.84, 3.2, t) * (1 - ss(10.9, 11.6, t)); b0 = np.array([0, HY - .55 * HS - .68 * HS]); n0 = len(R.S); kid(R, H, V[HERO] * .5, HSTY, HS, 'flat', (0, 0), gp, 0, .9, stool=False, hs=1.06); X, Y, _ = hinge((0, 1), stand * min(cv[4] + .10, 1.5), c, 1); big_ = 1 + (.55 * ss(3., 4.4, t) + .35 * ss(5.4, 5.9, t)) * (1 - ss(10.3, 11.2, t)); D.card(n0, b0, (0, b0[1] * (1 - stand), .02), X * big_, Y * big_, shade=shd if stand > .2 else None)
    # 一圈人
    for i in range(N):
        n0 = len(R.S); fy = 5.5 < t < LAND[i]; lk = -P[i, HEAD] / (np.linalg.norm(P[i, HEAD]) + 1e-6); md, gpp, ey = 'flat', 0., 1.
        if t < 5.51: gpp = ss(3.1, 4.4, t) * (.45 + .5 * kick(t, .2))
        elif fy: gpp = 1.; ey = 1.25; lk = (math.sin(t * 9 + i), math.cos(t * 7 + i))
        else: md = 'grin'; lk = lk * ss(LAND[i] + .2, LAND[i] + .5, t)
        S2 = P[i, ST]; d = P[i, HEAD] - S2; kid(R, P[i], V[i], STY[i], C[i] / .92, md, lk, gpp, 0, ey, hs=1.05); a_, b_ = (S2[0], S2[1]); v = ss(5.5 + .02 * i, 5.9 + .02 * i, t); d0 = np.array([math.cos(TH[i] + spin(min(t, 6.))) / AX, math.sin(TH[i] + spin(min(t, 6.))) / BY]) + .35 * P2(TH[i] + spin(min(t, 6.))) / BY; d0 = d0 / np.linalg.norm(d0); th = ss(2.80 + .012 * i, 3.22 + .012 * i, t) * 1.12; th = th * (1 + .22 * math.sin(max(t - 3.2, 0) * 17) * math.exp(-max(t - 3.2, 0) * 5)); X, Y, U = hinge(d0, min(th, cv[4] + .25) if t < 5.6 else 1.1, c, ss(2.85, 3.3, t)); base = Z3(a_, b_ * by, .60 * C[i] * math.sin(min(th, 1.2)) * 1.0)
        if v > 0:
            BX, BY_ = basis(c, 0); w = v * (1 - ss(LAND[i] - .24, LAND[i] - .02, t)); s_ = lerp(1, 1.0 / max(C[i] / .92, .5) * (1.0 + .35 * FR0[i]), v); lb = np.array([1., 0, 0]), np.array([0., 1, 0])
            if t < 7: X, Y = X * (1 - v) + BX * s_ * v, Y * (1 - v) + BY_ * s_ * v
            else: X, Y = lb[0] * (1 - w) + BX * s_ * w, lb[1] * (1 - w) + BY_ * s_ * w
            h_ = hgt(i, t); q_ = math.atan2(b_ * by, a_) + PHI(t) * .35; ax, ay = axis(h_, t); rf = float(fun(h_)) * (.95 + .2 * FR0[i]) + .35; base = Z3((ax + math.cos(q_) * rf) * w + a_ * (1 - w), (ay + math.sin(q_) * rf) * w + b_ * by * (1 - w), h_ * w + base[2] * (1 - v))
        D.card(n0, S2, base, X, Y, shade=shd if t > 2.9 and (t < LAND[i] - .05) else None)
        if 0 <= t - LAND[i] < .3: n0 = len(R.S); crumbs(R, LS_[i], t - LAND[i], 1.6, '#FFFFFF', i); D.ground(n0, 0, 50)
    # 卷进来的东西
    if t < 11.7:
        ee = ss(5.5, 6.6, t); ph = PHI(t) * .8 if t > 5.4 else 0.
        for i, (k, x, y, a, s) in enumerate(TH2):
            y3 = y * (1 + .6 * u); r, q = math.hypot(x, y3) * (1 + .35 * u), math.atan2(y3, x); wob = ss(3., 5., t) * .12 * math.sin(t * 11 + i); z3 = ee * (MZ + (4.6 if k in ('school', 'tree', 'sun') else 2.4) + (2.6 if k in ('school', 'tree', 'sun') else 4.4) * ((i * .53) % 1) + .5 * math.sin(t * 2.7 + i)); r2 = r + ee * (float(fun(z3)) * 1.12 + .9 - r); b = ss(10.4, 11.3, t); r2 += 14 * b; ax, ay = axis(z3, t); q2 = q + ph * (.9 + .15 * ((i * .61) % 1)); s2 = s * (1 + .5 * u); n0 = len(R.S); thing(R, k, 0, 0, a * (1 - u) + wob + ee * ph * 1.3, s2); pop = ss(2.84 + .02 * i, 3.3 + .02 * i, t); X, Y, _ = hinge((0, 1), pop * 1.15, c, 1); X, Y = X * (1 - ee) + c.X * ee, Y * (1 - ee) + c.Y * ee; g0 = 1.0 * s2 * pop * (1 - ee); D.card(n0, (0, 0), (r2 * math.cos(q2) + ax * ee, r2 * math.sin(q2) + ay * ee, g0 + z3), X, Y, shade=shd if pop > .3 else None)
    # 风
    k = t - 2.786; ph = PHI(t) * 1.25 + 7 * (1 - math.exp(-k * 1.5)) + 1.6 * k; fl_ = 1 - .75 * ss(5.5, 6.1, t) + .75 * ss(10.3, 10.9, t); up = min(.55 + .10 * k, 1.1) * fl_ * (1 - ss(10.9, 12.6, t)); wind3(D, t, k, ph, up, .25 + .5 * ss(3, 5, t), n=(64, 46), R1=11.)
    tw = ss(5.45, 5.9, t) * (1 - ss(10.5, 11.0, t)); tornado(D, t, tw * 1.1, MZ + .3 + 7.6 * ss(5.5, 6.3, t)) if tw > .02 else None
    # 三个大字：一笔一层，悬在半空，被吹散时从镜头两边飞过去
    for ch, t0 in (('大', 2.786), ('风', 5.51), ('吹', 8.244)):
        if not t0 - .03 < t < t0 + 1.2: continue
        q = t - t0; p = min((q + .03) / .24, 1); z = 1 + .16 * math.exp(-q / .06) if p >= 1 else 1.; n0 = len(R.S); han(R, ch, 0, 0, 7.4 * z, p, INK, warp=twist(t, t0 + .66), wt=.128, wild=1.2, keep=True); A = R.S[n0:]; del R.S[n0:]; ex = max(q - .62, 0); fc = c.D * (.62 if t0 > 3 else .62); sc_ = fc / c.f
        for m in range(0, len(A), 2):
            si = m // 2; dp = fc + (si - len(A) / 4) * .16 * sc_ * 6 / 6 - ex * ex * 30 * (.5 + .5 * ((si * .618) % 1)); C3 = c.eye + c.F * max(dp, .7); R.S += A[m:m + 2]; D.card(len(R.S) - len(A[m:m + 2]), (0, 0), C3, c.X * sc_, c.Y * sc_, key=min(dp, 3.0))
    return D.flush(), bg
def lean(R, t, z, cx, cy, ro, bg):
    """17.6 以后：头朝里，一格一格压过来，从纸面上立起来往镜头前凑"""
    P, V, C = at(t); return P, V, C
def scene(R, t):
    return o1.scene(R, t) if t < 2.786 or t > 13.72 else fly(R, t)
