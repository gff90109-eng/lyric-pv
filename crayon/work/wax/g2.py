# -*- coding: utf-8 -*-
"""199.12–236 秒：那张大脸是他手里的一张画。被抢、被传、被揉成团、砸回他脸上。
又一轮抢凳子，纸团在脚边，他选了凳子。剩下的那个女孩捡起纸团，扯开，举在脸前。
真纸只有这一张：R.after 里先叠纸，再叠盖在纸上面的手"""
from g1 import *; import sheet3 as Z; from sheet3 import flat, rot, over
C38, C39, C40, C41, C42, C43 = ([c[1] for c in CH(i)] for i in range(38, 44)); I3 = np.eye(3); SK = '#FFF6EE'; SKY = '#0AA5FF'; _S = None
def creases(w=2048, h=1152, n=11, seed=8):
    """一折再折：每折一次，纸上就多一条贯穿全部折层的印子"""
    r = np.random.default_rng(seed); x, y = np.meshgrid(np.linspace(-1, 1, w, dtype=np.float32), np.linspace(.5625, -.5625, h, dtype=np.float32)); O = np.zeros((h, w), np.float32); nz = cv2.GaussianBlur(r.standard_normal((h, w)).astype(np.float32), (0, 0), 9) * 9
    x = x + nz * .004; y = y + np.roll(nz, 77, 1) * .004
    for k in range(n): a = r.uniform(0, math.pi); c, s = math.cos(a), math.sin(a); q = x * c + y * s; m = float(np.quantile(q[::16, ::16], r.uniform(.35, .65))); d = q - m; O += np.exp(-(d / .0017) ** 2) * r.uniform(.4, 1.) + .10 * np.exp(-(d / .006) ** 2); f = d < 0; x = np.where(f, x - 2 * d * c, x); y = np.where(f, y - 2 * d * s, y)
    return np.clip(O * (.55 + .5 * nz), 0, 1)
def sheet():
    """把倒带停住的那一帧，画到一张白纸上"""
    global _S
    if _S is None:
        R = Wax(2048, 1152, 1.5); R.boil(7); roar(R, 177.30, 177.30, RWEND); A = np.concatenate(R.S); R.S = [A]; r = np.random.default_rng(2)
        for (a, b), k in (((-9.2, 4.86), 0), ((-9.2, -4.86), 0), ((-8.62, -5.4), 1), ((8.62, -5.4), 1)): x = np.linspace(-1, 1, 60); j = r.normal(size=60) * .05; P = np.stack([x * 9.4, b + j], 1) if k == 0 else np.stack([a + j, x * 5.4], 1); [R.line(P + r.normal(size=2) * .02, .78, '#FFFFFF', 1.4) for _ in range(3)]
        t = R.shot((0, 0, 8 / 8.65, 0), '#FFD400'); Image.fromarray(t).save(os.path.join(HERE, '..', '..', '.cache', 'facetex.png')); _S = Z.Sheet(t); c = creases()[..., None]; q = t.astype(np.float32); g = np.gradient(cv2.GaussianBlur(c[..., 0], (0, 0), 3))[0][..., None]; t2 = np.clip(q * (1 - c * .62) + 250 * c * .62 + g * 420, 0, 255).astype(np.uint8); _S.p.tex('f2', np.dstack([t2, np.full(t2.shape[:2], 255, np.uint8)]), 2048); _S.m2 = _S.p.mat(front='f2', col=(1.05, 1.05, 1.05), bcol=(.97, .965, .94), size=(9., 5.), trans=.10, cut=False, gloss=.08, bgloss=.08, fib=.22, spec=.05); _S.m1 = _S.m
    return _S
from PIL import Image; from wax import Wax
RWEND = np.array([0, -.2, 12.5, 0, 0, 0, 0.])
def paper(R, t, state, fg=None, cam=(0, 0, 1, 0), used=False, sh=.42, off=(.16, -.20), blur=.10, more=()):
    """state(t) → (点, 放大, 旋转, 中心)，页坐标；fg(R) 画盖在纸上面的手"""
    x, y, z, r = cam; W = lambda q: (np.array([(q[3][0] - x) * z, (q[3][1] - y) * z, 1.]))
    its = []
    for st in (state, *more): a, b = st(t - .5 / 60), st(t); its.append((a[0], b[0], b[1] * z, a[2], b[2], W(a), W(b)))
    sd = int(t * 60) % 97
    def after(img):
        S = sheet(); S.m = S.m2 if used else S.m1; o = over(img, S.draw(its, seed=sd), sh, (off[0] * z, off[1] * z), blur * z)
        if fg is None: return o
        R.S = []; R.boil(int(t * 12 + 1e-6) * 131 + 77); bg0 = R.bg; R.bg = None; fg(R); R.bg = bg0
        if not R.S: return o
        im = R.shot(cam, INK, seed=sd, rgba=True); a = im[:, :, 3:].astype(np.float32) / 255; return np.clip(o * (1 - a) + im[:, :, :3] * a, 0, 255).astype(np.uint8)
    R.after = after
def grip(R, p, sg, s=1., c=RED, blue=True):
    """捏着纸边的手：大拇指在前"""
    p = np.asarray(p, float); Q = [p + np.array([-sg * -.02, .02]) * s, p + np.array([-sg * .42, .10]) * s]; [R.line(Q, w * s, k, 1.3) for w, k in ((.36, c), (.25, SK))]
    for j in range(3): q = [p + np.array([sg * .02, -.18 - .19 * j]) * s, p + np.array([-sg * (.22 - .03 * j), -.17 - .19 * j]) * s]; [R.line(q, w * s, k, 1.3) for w, k in ((.26, c), (.17, SK))]
    if blue: [R.line([p + np.array(q) * s * [-sg, 1], p + np.array(q) * s * [-sg, 1] + [.05, .03]], .08 * s, BLUE, 1.2) for q in ((.34, .13), (.22, .05), (.12, -.2), (.16, -.38))]
def pulse(t, q, tau=.12, f=0.): return sum(math.exp(-(t - k) / tau) * (math.cos((t - k) * f) if f else 1) for k in q if t > k)
def around(R, t, c, i, u, s, mood='grin', gape=0., look=(0, 0), who=None, eye=1.1, r=None):
    r = STAND.copy() if r is None else r; P = pose2(c, u, s, r)[0]; kid(R, P, np.zeros((12, 2)), STY[i], s, mood, look, gape, 0, eye, stool=False, hs=1.08, who=i if who is None else who); return P
def stub(R, p, a, s): crayon(R, p, a, BLUE, s, (0, 1.95))
def ear(R, P, s):
    """耳朵后头别着那半截蓝蜡笔"""
    u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-9); v = np.array([u[1], -u[0]]); p = P[HEAD] + (v * .60 + u * .02) * s; stub(R, p, math.atan2(u[1], u[0]) - .42, .34 * s)
# ---------------- 手的特写 199.12–207.6 ----------------
PC = np.array([0, -1.05]); PK = 2.35
TUG = [(203.06, 1, 4), (203.25, -1, 11), (203.75, 1, 6), (204.58, -1, 9), (204.95, 1, 3), (205.13, -1, 12), (205.78, 1, 5), (205.98, -1, 10), (206.49, 1, 2), (206.82, -1, 13), (207.34, 1, 7)]
def tugx(t):
    """被拽到哪边去了：位移、歪多少"""
    x = a = y = 0.
    for j, (q, d, _) in enumerate(TUG):
        e = t - q
        if e > 0: k = math.exp(-e / .30); g = .70 + .035 * j; x += d * g * k * math.sin(min(e / .07, 1) * 1.571) * math.cos(e * 7); a += -d * (.13 + .012 * j) * k * math.cos(e * 9); y += .16 * k * math.sin(e * 16 + j)
    j = ss(204.4, 207.3, t); return x + .10 * j * math.sin(t * 47), y + .06 * j * math.sin(t * 53), a + .035 * j * math.sin(t * 41)
def held(R, t):
    p = out(199.12, 199.46, t, 3); zi = ss(202.95, 204.7, t); z = math.exp(math.log(8.65 / PK) * (1 - p)) * (1 - .05 * math.sin(math.pi * min(max((t - 199.36) / .25, 0), 1))) * (1 + .36 * zi) * (1 + .10 * ss(204.5, 207.6, t)) * (1 + .03 * kick(t, .07) * zi); s_ = shk(t, .05 + .03 * zi) / z; tx, ty, ta = tugx(t); cam = (PC[0] * (1 - p) + s_[0] + .35 * tx, (PC[1] + .0) * (1 - p) + .10 * zi + s_[1], z, -.35 * ta); R.bg = SKY; flood(R, SKY, 1, .3, seed=4, cam=(*cam[:2], cam[2] * .95, 0), pr=1.1); flood(R, SKY, 1, 1.8, seed=6, cam=(*cam[:2], cam[2] * .95, 0), pr=1.05, w=1.4); press = ss(203., 206.8, t); hang = PC + [tx, ty]
    g = max([math.exp(-(t - q) / .22) for q in C38 if t > q] or [0]); PP = []
    for i in range(16):                                                 # 三拍：一圈脑袋凑过来（上头留给字）
        a = math.radians(163 + 214 * i / 15); d = np.array([math.cos(a) * (6.9 - .95 * press), math.sin(a) * (4.15 - .35 * press) - .35 + (.5 if i in (0, 15) else 0)]); q = [199.20, 200.10, 200.43][(0, 1, 2, 1, 0, 2, 1, 0, 0, 1, 2, 0, 1, 2, 0, 1)[i]]; x = out(q, q + .20, t, 3)
        if x <= 0: PP.append(d); continue
        u = (PC + [0, .4]) - d; u = u / np.linalg.norm(u); c = d * (1 + 1.1 * (1 - x)) - u * (.55 - .10 * abs(math.sin((t - T0_) * math.pi / BEAT + i))); P = around(R, t, c, (i * 7 + 3) % 16, u + .12 * math.sin(t * 3 + i) * np.array([-u[1], u[0]]), 1.02, 'grin' if g < .25 or t > C39[0] else 'scream', .75 * g if t < C39[0] else (.8 * snare(t, .16) if i % 2 else .6 * kick(t, .14)) * press, u); PP.append(P[CHEST])
    r = STAND.copy(); bob = .05 * math.sin(t * 5.2) * (1 - zi); pk = pulse(t, C39, .10); fight = ss(203.0, 203.3, t); w = t * 22; ca, sa = math.cos(ta), math.sin(ta); edge = lambda sg: PC + [tx, ty] + np.array([sg * PK * ca, sg * PK * sa]) + [0, .05 + bob]; r[[FL, FR]] += np.array([(-.35 - .15 * math.sin(w), .1), (.35 + .15 * math.cos(w), .1)]) * fight; P = pose2((.55 * tx, -.86 + bob - .05 * pk + .4 * ty), (.03 * math.sin(t * 4) - .55 * ta, 1), 1.32, r)[0]; P[HL], P[HR] = edge(-1), edge(1); P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [-.1, .25], (P[CHEST] + P[HR]) / 2 + [.1, .25]; V = np.zeros((12, 2)); V[HEAD, 0] = -26 * tx * fight
    kid(R, P, V, HSTY, 1.32, 'grin' if t < 203.04 else 'flat' if t < 203.7 else 'scream', (.55 * math.sin(t * 2.2) * (1 - zi), .25 - .1 * zi) if t < 203.04 else (np.sign(tx) * .9, -.3), 0 if t < 203.7 else .35 + .4 * snare(t, .2) + .25 * press, 0, 1.25 + .3 * fight, stool=False, hs=1.08); sleeves(R, P, 1.32); ear(R, P, 1.32)
    def st(t_):
        b = .05 * math.sin(t_ * 5.2) * (1 - zi); pk_ = pulse(t_, C39[:3], .14, 30); x_, y_, a_ = tugx(t_); F_ = flat(t_, .16, .012 + .010 * press, .05 * fight * min(abs(x_) + .3, 1)); k = F_[:, 0]; F_[:, 2] += -x_ * .30 * k * np.abs(k) + .10 * press * np.sin(k * 5 + t_ * 31) * np.abs(F_[:, 1]); return F_, PK, rot((0, 0, 1), a_ + .02 * math.sin(t_ * 2.3) * (1 - fight) + .03 * pk_) @ rot((1, .3, 0), -.16 * pk_ + .05 * math.sin(t_ * 3)) @ rot((0, 1, 0), .28 * x_), PC + [x_, y_ + b]
    def fg(R):
        grip(R, edge(-1) + [.02, .07], -1, 1.05); grip(R, edge(1) + [-.02, .07], 1, 1.05)
        for m, (q, d, i) in enumerate(TUG):                              # 一只只手揪住纸边往自己那边拽
            x = out(q - .10, q, t, 3)
            if x <= 0: continue
            src = np.array([d * (7.4 + .5 * (m % 3)), (-2.6, .9, -4.2, -.6)[m % 4]]); u_ = (.93, .80, .62, .97)[m % 4]; v_ = (-.42, .46, -.52, .20)[m % 4]; to = hang + np.array([d * PK * u_ * ca - PK * v_ * sa, d * PK * u_ * sa + PK * v_ * ca]); arm(R, src, src + (to - src) * x, STY[i][0], STY[i][2], .25, False, t)
        for m, q in enumerate(C39[:3]):
            x = out(q - .02, q + .09, t, 3) * (1 - ss(q + .35, q + .55, t))
            if x > .02: i = (13, 3, 10, 5, 0)[m]; src = PP[i]; to = PC + np.array([(1.1, .5), (-1.2, .3), (.6, -.7), (-.7, -.6), (.1, .3)][m]); arm(R, src * 1.15, src * 1.15 + (to - src * 1.15) * x, STY[(i * 7 + 3) % 16][0], STY[(i * 7 + 3) % 16][2], .22, True, t)
        n0 = len(R.S); R.bg = SKY; C2 = CH(38) + CH(39)[:3]
        for j, (ch, q, b) in enumerate(C2):
            if q - .02 < t < 202.9 + .02 * j: k = t - q; han(R, ch, ((-6.5, -4.6, -2.75, 2.75, 4.7, 6.6)[j]) / z + cam[0], (3.35 + .12 * math.sin(j * 2.2)) / z + cam[1], 2.25 / z * (1 + .35 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), INK, rot=.09 * math.sin(j * 2.9), seed=j)
        for j, (ch, q, b) in enumerate(CH(39)[3:] + CH(40)):
            if t > max(q, 202.9) - .02 and j < 7: k = t - max(q, 202.9); han(R, ch, ((-7.2, -5.85, -4.5, -3.15, 3.1, 4.75, 6.5)[j]) / z + cam[0], (3.3 + .15 * math.sin(j * 1.7)) / z + cam[1], 1.85 / z * (1 + .3 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), INK, rot=.07 * math.sin(j * 2.6), seed=j)
        R.bg = None
    paper(R, t, st, fg if t > 199.2 else None, cam, sh=.42 * p); return cam, SKY
# ---------------- 挤兑 207.6–212；踢来踢去 212–215.6 ----------------
# 一排人，一人一屏。纸往哪儿扔，镜头就往哪儿甩；换一张脸换一片颜色。他每回都差一步
ROW = {-18: 7, -12: 10, -6: 3, 0: 13, 6: 5, 12: 2, 18: 15, 24: 0, -24: 9}; KS = 1.95; KY = -3.75; GYF = KY - .68 * KS
HP = [(207.60, 0), (207.94, 12), (208.31, -12), (208.70, 18), (208.98, -6), (209.32, 6), (209.68, -18), (210.02, 0), (210.40, 24)]
COL = [SKY, '#FF5FA2', '#FFD400', '#00D49A', '#FF8A1F', SKY, '#FF5FA2', '#FFD400', '#00D49A']
BK = [211.95, 212.27, 212.79, 213.13, 213.46, 214.08, 214.60, 215.44]; BX = [24, 12, -6, 6, -12, 0, 6, 0]; BLK = 2.7
def seg(t, L, d):
    i = max([j for j, h in enumerate(L) if t >= h[0]] or [0]); a = L[max(i - 1, 0)][1]; b = L[i][1]; return i, a, b, ss(L[i][0], L[i][0] + d, t)
TRK = HP + [(q, x) for q, x in zip(BK[0:4], BX[1:5])]
def camx(t):
    i, a, b, x = seg(t, TRK, .17); return (a + (b - a) * x) * (1 - ss(213.80, 214.06, t))
def meX(t):
    """他：总是晚到一步"""
    i, a, b, x = seg(t - .13, TRK, .17); sd = np.sign(a - b) or 1; i0, a0, b0, _ = seg(t - .13, TRK, .17); x_ = (a + (b - a) * x) + 2.5 * sd * x + (0 if x >= 1 else 0); return x_ * (1 - ss(213.80, 214.10, t)) + (.6 + .5 * math.sin(t * 9)) * ss(213.80, 214.10, t) * (1 - ss(215.1, 215.4, t))
def pst(t):
    """纸在哪"""
    D_ = Z.data()
    if t < 210.72:
        i, a, b, x = seg(t, HP, .25); s = 1 if b > a else -1; pk = min((t - HP[i][0]) / .25, 1); big = 2.35 * 1.2 * (1 - out(207.6, 207.85, t, 2)) + 2.0 * out(207.6, 207.85, t, 2); c = np.array([a + (b - a) * x, -1.55 + 2.1 * 4 * pk * (1 - pk) * (i > 0) + .10 * math.sin(t * 31) * (pk >= 1)]); c[1] = c[1] if i else -1.2 - .35 * ss(207.6, 207.8, t)
        return flat(t, .2, .03, .20 * math.sin(math.pi * pk) + .05), big, rot((.3, 1, .15), s * 6.283 * ss(0, 1, pk) * (i > 0)) @ rot((0, 0, 1), s * .5 * math.sin(math.pi * pk) + .06 * math.sin(t * 13)), c
    c = np.array([24., -1.55 + .05 * math.sin(t * 7)])
    if t < BK[0]: f = np.clip((t - 210.98) * 60 * 1.45, 0, 46); i = int(f); P = D_['A'][i] * (1 - f + i) + D_['A'][min(i + 1, 46)] * (f - i) if f > 0 else flat(t, .12, .02); up = ss(211.45, 211.62, t); dn = ss(211.72, 211.95, t); return P, 2.0 + (BLK - 2.0) * ss(211.2, 211.45, t), rot((0, 0, 1), .10 * math.sin(t * 60) * (0 < f < 46)) @ rot((1, .3, 0), -.2 * (1 - min(f, 1))), c + [1.2 * up, 1.4 * up * (1 - dn) - 2.6 * dn]
    j = max(i for i, q in enumerate(BK) if t >= q); foot = lambda k: np.array([BX[k] + 1.2, GYF + .7]) if k < 5 else np.array([(0, -5.2, 5.4)[k - 5], .8])
    if j == 7: e = t - BK[-1]; y = max(-1.9 + 3.4 * e - 13 * e * e, GYF + .4); return D_['A'][-1], BLK, rot((.3, .2, 1), 14 * min(e, .7)), np.array([meX(215.44) - .55 * min(e, .8) - .1, y])
    a, b = foot(j), foot(j + 1) if j < 6 else np.array([meX(215.44), -1.9]); T_ = BK[j + 1] - BK[j]; x = (t - BK[j]) / T_; xc = ss(0, .28 / T_, x) if j < 4 else x; return D_['A'][-1], BLK, rot((.4, .3, 1), 17 * (t - 212) * (1 if j % 2 else -1)), np.array([a[0] + (b[0] - a[0]) * xc, a[1] + (b[1] - a[1]) * x + (3.2 if T_ < .4 else 4.2) * 4 * x * (1 - x)])
def pass_(R, t):
    p0 = pst(t)[3]; lh = max([math.exp(-(t - q) / .25) for q in C43 if t > q] or [0.]); wd = ss(213.75, 214.1, t); lo = ss(211.7, 211.95, t); crush_ = ss(210.4, 211.2, t) * (1 - ss(211.6, 211.9, t)); z = (1.06 + .16 * crush_ - .10 * lo) * (1 - wd) + .60 * wd + .035 * lh + .03 * kick(t, .07); s = shk(t, .06 + .08 * lh) / z; vx = (camx(t + .01) - camx(t - .01)) / .02; cy = (-.02 + .06 * crush_ - 1.35 * lo) * (1 - wd) + 1.15 * wd; cam = (camx(t) + s[0] + .5 * crush_, cy + s[1], z, .03 * math.sin(t * 40) * lh + .02 * math.sin(t * 5) - np.clip(vx, -90, 90) * .0011)
    i, a, b, x = seg(t, HP, .17); k = i if t < BK[0] else 8 + sum(t >= q for q in BK[0:4]) if t < 213.8 else 0; col = COL[k % 9] if t < 213.8 else SKY; prv = COL[(k - 1) % 9] if k else SKY; t0 = HP[i][0] if t < BK[0] else [q for q in BK[0:4] if t >= q][-1] if t < 213.8 else 213.8; prv = COL[12 % 9] if t >= 213.8 else prv; e0 = t - t0; fc = (cam[0], cam[1], min(z, 1) * .85, 0); R.bg = prv
    flood(R, prv, 1, .3, seed=4 + k, cam=fc, pr=1.1) if e0 < .2 else None; flood(R, col, min(e0 / .13, 1) if k or t >= 213.8 else 1, .12 if x < 1 else .3, seed=5 + k, cam=fc, pr=1.1, w=1.5); flood(R, col, min(max(e0 - .08, 0) / .15, 1) if k or t >= 213.8 else 1, 1.7, seed=6 + k, cam=fc, pr=1.05, w=1.5); R.bg = col; g_ = np.array([(cam[0] - 20, -12), (cam[0] - 20, GYF - .10), (cam[0] + 20, GYF - .0), (cam[0] + 20, -12)]); R.fill(g_, '#FFFFFF', w=.6, gap=.5, pr=1.1, ang=.05, ov=0, seed=.3); R.mark = len(R.S)
    for X, i_ in ROW.items():
        if abs(X - cam[0]) > 8 / z + 3: continue
        near = math.exp(-((p0[0] - X) / 1.6) ** 2); hop = .22 * abs(math.sin((t - T0_) * math.pi / BEAT + X * .5)); r = STAND.copy(); q_ = t * 9 + X * 1.3; r[[HL, HR]] = [(-1.0, 1.1 + .5 * math.sin(q_)), (1.0, 1.1 + .5 * math.cos(q_))]; r[[EL, ER]] = [(-.75, .9), (.75, .9)]; laugh = lh if t > C43[0] else (.7 * snare(t, .15) + .5 * kick(t, .12)); hd_ = np.array([X, KY + 2 * KS]); lk = p0 - hd_; lk = lk / (np.linalg.norm(lk) + .3); S = np.array([X, KY + hop * (1 - near)])
        kk = max([math.exp(-((t - q) / .08) ** 2) for q, b_ in zip(BK[:5], BX) if b_ == X] or [0]) if t > BK[0] - .2 else 0; r[FR] = r[FR] * (1 - kk) + np.array([1.15, .15]) * kk; r[KR] = r[KR] * (1 - kk) + np.array([.6, .25]) * kk
        P = pose2(S, (.06 * math.sin(t * 5 + X) - .14 * kk, 1), KS, r)[0]; V = np.zeros((12, 2)); hold = X == 24 and 210.55 < t < BK[0]
        if t < 210.55 and near > .3: w = 1.88 * near; P[HL], P[HR] = P[HL] * (1 - near) + (p0 + [-w, 0]) * near, P[HR] * (1 - near) + (p0 + [w, 0]) * near; P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [-.3, -.2], (P[CHEST] + P[HR]) / 2 + [.3, -.2]
        if hold: w = 1.96 if t < 210.98 else 1.96 - 1.45 * ss(210.98, 211.4, t); up = ss(211.45, 211.62, t); dn = ss(211.72, 211.9, t); P[HL] = (p0 + [-w, -.05]) * (1 - up) + (P[CHEST] + [-1.3, -1.]) * up; P[HR] = (p0 + [w, -.05]) * (1 - up) + (p0 + [0, -.5]) * up * (1 - dn) + (P[CHEST] + [1.4, -.8]) * dn; P[EL] = (P[CHEST] + P[HL]) / 2 + [-.35, -.3]; P[ER] = (P[CHEST] + P[HR]) / 2 + [.35, -.3]
        sq = 211.0 < t < 211.45 and X == 24; kid(R, P, V, STY[i_], KS, 'grin' if not sq else 'scream', lk, .55 if sq else min(laugh, 1) if (t < 210.4 and near < .9) or t > 211.7 else laugh * .8, 0, 1.12, stool=False, hs=1.08, who=i_)
    # 他
    hit = t > C43[2]; e = t - C43[2]; x = meX(t); vm = (meX(t + .02) - meX(t - .02)) / .04; jq = [h[0] + .20 for h in HP[1:]] + [q + .20 for q in BK[1:7]]; jm = max([1 - ((t - q) / .16) ** 2 for q in jq] + [0]) * (1 if t < 210.6 or t > 212 else 0); r = STAND.copy(); up = (1 if t < 210.9 else 1 - ss(210.98, 211.3, t)) if t < 212 else (.9 if not hit else 0); r[[HL, HR]] = r[[HL, HR]] * (1 - up) + np.array([(-.65, 2.75), (.65, 2.75)]) * up; r[[EL, ER]] = r[[EL, ER]] * (1 - up) + np.array([(-.75, 1.8), (.75, 1.8)]) * up; run = min(abs(vm) / 8, 1) * (1 - jm); ph = t * 26; r[FL] += [-.4 * math.sin(ph) * run, .25 * max(math.cos(ph), 0) * run]; r[FR] += [.4 * math.sin(ph) * run, .25 * max(-math.cos(ph), 0) * run]; r[[KL, KR], 1] += .25 * jm; r[[FL, FR], 1] += .3 * jm; HSZ = 1.5
    if hit: r[[HL, HR]] = [(-1.0, .9), (1.0, 1.1)]
    P = pose2((x, KY - .55 + 1.7 * jm), (np.clip(.012 * vm, -.5, .5) if not hit else -.35 * math.exp(-e / .25), 1), HSZ, r)[0]; V = np.zeros((12, 2)); V[HEAD, 0] = np.clip(vm, -30, 30) * .8 if not hit else -26 * math.exp(-e / .05); lk = p0 - P[HEAD]; lk = lk / (np.linalg.norm(lk) + .3); kid(R, P, V, HSTY, HSZ, 'scream' if t < 210.7 or t > 211.0 else 'flat', lk, (.45 + .3 * jm + .5 * math.exp(-max(t - 211.0, 0) / .4) * (t > 211.0)) if not hit else .9 * math.exp(-e / .4), 0, 1.3 + .3 * (hit and e < .3), stool=False, hs=1.08, sq=.8 * math.exp(-e / .07) if hit else 0.); sleeves(R, P, HSZ); ear(R, P, HSZ); crumbs(R, P[HEAD] + [.2, 0], e, 3.2, '#FFFFFF', 4) if hit else None
    if abs(vx) > 12:                                                    # 甩镜头：整屏的横线
        r_ = np.random.default_rng(int(t * 60)); [R.line([(cam[0] + x_, y_), (cam[0] + x_ + l_, y_ + .05)], w_, ('#FFFFFF', INK, '#FFFFFF', prv)[j % 4], 1.1, taper=.3) for j in range(int(min(abs(vx) / 4, 26))) for x_, y_, l_, w_ in [(r_.uniform(-9, 6), cy + r_.uniform(-4, 2.0), r_.uniform(3, 9), r_.uniform(.05, .24))]]
    n0 = len(R.S)
    for j, (ch, q, b_) in enumerate(CH(41)):
        if q - .02 < t < 208.62 + .02 * j: k_ = t - q; han(R, ch, cam[0] + (-4.6 + 4.6 * j) / z, cam[1] + 3.15 / z, 2.55 / z * (1 + .35 * math.exp(-max(k_ - .1, 0) / .055) * (k_ > .1)), min((k_ + .02) / .13, 1), INK, rot=.09 * math.sin(j * 2.2), seed=j)
    for j, (ch, q, b_) in enumerate(CH(42)):
        if q - .02 < t < 211.95 + .03 * j: k_ = t - q; han(R, ch, cam[0] + (-6.3 + 2.1 * j) / z, cam[1] + (3.2 + .10 * math.sin(t * 8 + j)) / z, 2.12 / z * (1 + .35 * math.exp(-max(k_ - .1, 0) / .055) * (k_ > .1)), min((k_ + .02) / .13, 1), INK, rot=.08 * math.sin(j * 2.2), seed=j)
    for j, (x_, y_, sz) in enumerate(((-5.4, 2.35, 3.9), (-.5, 2.35, 4.5), (4.75, 2.0, 5.2))):
        if t > C43[j] - .02: k_ = t - C43[j]; han(R, CH(43)[j][0], cam[0] + x_ / z, cam[1] + y_ / z, sz / z * (1 + .35 * math.exp(-max(k_ - .08, 0) / .06) * (k_ > .08)), min((k_ + .02) / .10, 1), INK, rot=(-.12, .10, -.06)[j] + .03 * math.sin(t * 30) * lh, seed=j, wild=1.3)
    onpaper(R, n0)
    def fg(R):
        i, a, b, x = seg(t, HP, .25)
        if t < 210.55 and x >= .95 and i: [grip(R, p0 + [sg * 1.95, .05], sg, 1.05, INK, False) for sg in (-1, 1)]
        if 210.55 <= t < 211.43: w = 1.96 if t < 210.98 else 1.96 - 1.45 * ss(210.98, 211.4, t); [grip(R, p0 + [sg * w, .05], sg, 1.15, INK, False) for sg in (-1, 1)]
        if hit and e < .5: crumbs(R, P[HEAD] + [.3, 0], e, 2.2, '#FFE100', 9)
    paper(R, t, pst, fg, cam, used=t > 211.4, off=(.14, -.16), sh=.38, blur=.10); return cam, col

# ---------------- 又一圈 215.6–236.2 ----------------
DROP2 = [215.85, 216.19, 216.37, 216.71, 216.88, 217.22, 217.55, 217.72, 218.07, 218.25, 218.58, 218.92, 219.26, 219.42, 219.77]; SIT = 220.97; GIRL12 = 12
ST2 = o1.TH + o1.RHO; _R16 = [ring16(0, i, 5.6, 2.45) for i in range(16)]; TOP2 = int(np.argmax([p[1] - .001 * abs(p[0]) for p, d in _R16])); _od = np.random.default_rng(5).permutation([i for i in range(16) if i != TOP2]); L8 = np.full(16, 1e9)
for q, i in zip(DROP2, _od): L8[i] = q
WHO2 = np.zeros(16, int); _pl = [7, 0, 3, 5, 4, 10, 13, 2, 9, 14, 1, 6, 8, 11, 15]
for q, i in enumerate([(TOP2 + k) % 16 for k in range(1, 16)]): WHO2[i] = _pl[q]
MEN = Sty(('#0A5BFF', '#12266B', '#FFE3CF', INK, 0, INK), -1); BALL = np.array([.95, -.62]); OP0 = 222.0
import crush as _cr2
UP0 = OP0 + _cr2.NC / 60; HB0 = np.array([-.75, -.05])
def pst2(t):
    """地上的纸团：没人管它，它自己一点点松开；后来被人捡起来扯平"""
    D_ = Z.data(); lie = rot((0, 0, 1), .5)
    if t < OP0: return D_['A'][-1], 1.62, rot((.3, .2, 1), 9.8 + 3 * (1 - out(215.6, 216.3, t, 2)) * -1), BALL * ss(215.0, 216.2, t) + np.array([.55, -2.6]) * (1 - ss(215.0, 216.2, t))
    rz = lambda q: rot((.3, .2, 1), 9.8 * (1 - q)) if q < 1 else I3; q = ss(OP0, OP0 + 5, t); base = rot((.3, .2, 1), 9.8 * 1.0)
    if t < UP0: f = np.clip((t - OP0) * 60, 0, len(D_['B']) - 2); i = int(f); P = D_['B'][i] * (1 - f + i) + D_['B'][i + 1] * (f - i); return P, 1.62, rot((0, 0, 1), -.35 * (1 - q) ), BALL
    f = np.clip((t - UP0 - .25) * 60, 0, len(D_['C']) - 2); i = int(f); P = D_['C'][i] * (1 - f + i) + D_['C'][i + 1] * (f - i); u = ss(UP0 + .1, UP0 + 1.5, t); x = P[:, 0]; fl_ = .05 * ss(UP0 + 2, UP0 + 3, t); P = P + np.column_stack([np.zeros(len(x)), np.zeros(len(x)), fl_ * np.sin(x * 4 - t * 5.2) * (.3 + np.abs(P[:, 1])) + fl_ * .6 * np.sin(P[:, 1] * 7 + t * 7.7) * np.abs(x)]); return P, 1.62 + 1.0 * u, rot((1, 0, 0), .10 * math.sin(t * 1.3) * u), BALL * (1 - u) + (GP(t)[HEAD] + [0, -.10]) * u + [0, .25 * math.sin(math.pi * u)]
GX = np.array([.30, -1.02])
def GP(t):
    """剩下的那个女孩"""
    w0, w1 = 222.6, 224.6; run = ss(220.34, 220.98, t); p0, p1, p2 = np.array([3.1, -.75]), np.array([2.75, .15]), GX; wk = ss(w0, w1, t); S = p0 + (p1 - p0) * run; S = S + (p2 - S) * wk; r = STAND.copy(); ph = t * (24 if t < 221 else 9); m = (1 if 220.34 < t < 220.98 else 0) + (.55 if w0 < t < w1 else 0); r[FL] += [-.35 * math.sin(ph) * m, .22 * max(math.cos(ph), 0) * m]; r[FR] += [.35 * math.sin(ph) * m, .22 * max(-math.cos(ph), 0) * m]; ra = run * (1 - ss(221.0, 221.6, t)); r[HL] = r[HL] * (1 - ra) + np.array([-1.0, 1.7]) * ra; r[HR] = r[HR] * (1 - ra) + np.array([-.3, 2.0]) * ra
    cr = ss(UP0 - .75, UP0 - .05, t) * (1 - ss(UP0 + .15, UP0 + 1.1, t)); r[:, 1] -= .50 * cr * (r[:, 1] > .1) + .22 * cr * (r[:, 1] > 1); r[HEAD, 0] += .35 * cr; r[[KL, KR], 0] *= 1 + .8 * cr; P = pose2(S, (.03 * math.sin(t * 2), 1), .95, r)[0]
    if t > UP0 - .75: h = ss(UP0 - .75, UP0 - .1, t); c = pst2_c(t); k = 1.62 + 1.0 * ss(UP0 + .1, UP0 + 1.5, t); w = (.32 + (.965 * k - .32) * ss(UP0 + .25, UP0 + 1.65, t)); P[HL] = P[HL] * (1 - h) + (c + [-w, -.02]) * h; P[HR] = P[HR] * (1 - h) + (c + [w, -.02]) * h; P[EL] = (P[CHEST] + P[HL]) / 2 + [-.05, -.25 * h]; P[ER] = (P[CHEST] + P[HR]) / 2 + [.05, -.25 * h]
    return P
def pst2_c(t):
    u = ss(UP0 + .1, UP0 + 1.5, t); hd = GX + [.03 * math.sin(t * 2) * 1.9, 2.0 * .95 + 0.]; return BALL * (1 - u) + (hd + [0, -.10]) * u + [0, .25 * math.sin(math.pi * u)]
def again2(R, t):
    if t > 235.3: R.boil(int(235.3 * 12) * 131 + 5)                       # 最后，画里的一切都停了，只有那张纸还在动
    k = max([math.exp(-(t - q) / .09) for q in DROP2 + [SIT] if t > q] or [0]); zi = ss(223.5, 231.0, t); z = .86 * (1 + .05 * k) * (1 - zi) + 1.43 * zi; s = shk(t, .04) * (t < 221.2) / z + np.random.default_rng(int(t * 60)).normal(size=2) * .06 * k / z; cam = (s[0] + .42 * zi, .55 * (1 - zi) + 2.28 * zi + s[1], z, 0); BG2 = [(215.55, '#FFD400', -.35)]; e0 = t - 215.55; R.bg = SKY; flood(R, SKY, 1, .3, seed=4, cam=(*cam[:2], .8, 0), pr=1.1) if e0 < .5 else None; flood(R, '#FF5FA2', min(e0 / .18, 1), -.35, seed=7, cam=(0, .8, .74, 0), pr=1.15, w=1.5); flood(R, '#FF5FA2', min(max(e0 - .1, 0) / .25, 1), 1.3, seed=9, cam=(0, .8, .74, 0), pr=1.05, w=1.5); R.bg = bg = '#FF5FA2'
    E = ell((0, .35), 3.9, 1.75, n=50); R.fill(E, '#FF8FC0', w=.5, gap=.5, pr=1., ov=.1, seed=.4, ang=.2)
    look_to = lambda p, q: (lambda d: d / (np.linalg.norm(d) + .4))(np.asarray(q, float) - p); bp = pst2(t)[3]; GIRL_ = GP(t); laugh = (t < 221.9)
    od = sorted(range(16), key=lambda i: -_R16[i][0][1]); drawn = False
    def her():
        lk = look_to(GIRL_[HEAD], _R16[TOP2][0] + [0, .6]) if t < 221.6 else (.9 * math.sin((t - 221.6) * 2.4), .1) if t < 224.6 else look_to(GIRL_[HEAD], bp); around_ = 'flat' if t > 220.9 else 'grin'; kid(R, GIRL_, np.zeros((12, 2)), STY[12], .95, around_ if t < 220.3 or t > 220.98 else 'scream', lk, .4 if 220.3 < t < 220.98 else 0, 0, 1.15, stool=False, hs=1.08)
    def him():
        if t >= SIT: return
        run = ss(220.30, 220.95, t); top = _R16[TOP2][0]; S = HB0 + (top + [0, .1] - HB0) * run + [0, .9 * math.sin(math.pi * run)]; r = STAND.copy(); ph = t * 26; m = 1. if 0 < run < 1 else 0; r[FL] += [-.4 * math.sin(ph) * m, .25 * max(math.cos(ph), 0) * m]; r[FR] += [.4 * math.sin(ph) * m, .25 * max(-math.cos(ph), 0) * m]; r[[HL, HR]] = r[[HL, HR]] * (1 - m) + np.array([(-.5, 1.9), (.6, 1.9)]) * m; P = pose2(S, (.10 * m, 1), .95, r)[0]; tk = (0 if t < 216.4 else 1); L = bp if t < 217.2 or 219.80 < t < 220.06 else _R16[[i for i in _od if L8[i] <= t][-1]][0] if t < 219.80 else top + [0, .5]; kid(R, P, np.zeros((12, 2)), HSTY, .95, 'flat', look_to(P[HEAD], L), 0, 0, 1.3 + .25 * (t > 219.8), stool=False, hs=1.08)
    for i in od:
        p, d = _R16[i]; e = t - L8[i]; pop = out(215.62 + .02 * i, 215.85 + .02 * i, t, 3); me = i == TOP2
        if not drawn and p[1] < .4: him(); her(); drawn = True
        if pop > 0 and (e < 0 or (me and t < SIT)): seat(R, p * (1 + .5 * (1 - pop)), d, .92 * pop, .078)
        if me:
            if t < SIT: continue
            e = t - SIT; sq = .5 * math.exp(-e / .06) * math.cos(e * 30); P = pose2(p, d, .92, REST)[0]; P[HEAD] -= d * .12 * math.exp(-e / .08); g3 = 'grin' if t < 230.9 or t > 234.35 else 'flat'; tp = GIRL_[HEAD]; lk = (0, -.2) if t < 222.6 else look_to(P[HEAD], tp) if t < 226 else (.8 * (1 - ss(226, 226.4, t)), -.5) if t < 229.4 else look_to(P[HEAD], tp) if t < 233.0 else (.95, 0) if t < 233.5 else (-.95, 0) if t < 234.0 else (0, -.1); kid(R, P, np.zeros((12, 2)), MEN if e > .07 else HSTY, 1., g3, lk, .6 * math.exp(-e / .25) if e < 1 else 0, 0, 1.1 if g3 == 'grin' else 1.3, hs=1.05, sq=sq); crumbs(R, p, e, 1.7, W_, i); continue
        if e < -.24: continue
        f = min((e + .24) / .24, 1) ** 2.2; sc = .92 + 2.2 * (1 - f); hop = .14 * abs(math.sin((t - T0_) * math.pi / BEAT + i)) * (1 - ss(220.9, 221.1, t)) * (e > .2); S = p * (1 + .35 * (1 - f)); P = pose2(S + d * hop, d, sc, REST)[0]; P[HEAD] -= d * .14 * math.exp(-max(e, 0) / .08) * (e > 0); hd = P[HEAD]; tgt = HB0 + [0, 1.2] if t < 220.3 else _R16[TOP2][0] + [0, 1.5] if t < 221.4 else GIRL_[HEAD] if not (233.1 < t < 234.5 and abs(i - TOP2) % 16 in (1, 15)) else _R16[TOP2][0] + [0, 1.5]; gp = 0. if t > 222.0 else ((.8 * snare(t, .15) if i % 2 else .55 * kick(t, .15)) if e > .3 else .6 * math.exp(-max(e, 0) / .2) * (e > 0)); gp = max(gp, .7 * math.exp(-(t - SIT) / .35)) if t > SIT else gp; kid(R, P, np.zeros((12, 2)), STY[WHO2[i]], sc / .92, 'grin', look_to(hd, tgt), gp, 0, 1.08, hs=1.05); crumbs(R, p, e, 1.4, W_, i)
    def fg(R):
        if t > UP0 - .2: k = 1.62 + 1.0 * ss(UP0 + .1, UP0 + 1.5, t); [grip(R, GIRL_[h], sg, .62, INK, False) for h, sg in ((HL, -1), (HR, 1))]
    paper(R, t, pst2, fg, cam, used=True, off=(.10, -.12) if t < UP0 else (.10 + .10 * ss(UP0, UP0 + 1.4, t), -.12 - .14 * ss(UP0, UP0 + 1.4, t)), sh=.40, blur=.07); return cam, bg
SC8 = [(155.9, reveal), (T2, roar), (VT0, vortex), (RW0, rewind), (199.12, held), (207.6, pass_), (215.55, again2)]
