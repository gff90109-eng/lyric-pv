# -*- coding: utf-8 -*-
"""前面画过的一切，拼起来是他的脸。钟是眼睛，围着钟的人是睫毛；圆桌是嘴，趴着的人是牙；凳子山是头发；整页的蓝是一滴眼泪。
单位 F：整张脸正好一屏（16×9）。一律换算到屏幕坐标再画，镜头固定 (0,0,1,0)。
脸由两样东西组成：贴在纸上的底（ground）和一个个站在上面的人、凳子（inst，每个都能被吹走）"""
from o6 import *; from deep import *; import deep
FC, RF = np.array([0., -1.12]), 3.12; MO = np.array([0., -2.72]); TS = 1 / 23.; TQ = np.array([.15, -.60]); TC = np.array([-1.80, -2.02]); TRX, TRY = .54, .93; EYE = [(np.array([-1.26, -.50]), .90), (np.array([1.30, -.46]), .72)]
_T = {}; ANG = lambda t: math.floor(t * 12) % 3
def cap(R, key, fn):
    """画一遍存起来，以后整块搬"""
    if key not in _T: S, rg = R.S, R.rng; R.S = []; R.rng = np.random.default_rng(zlib.crc32(str(key).encode())); fn(); _T[key] = np.concatenate(R.S).astype(np.float32); R.S, R.rng = S, rg
    return _T[key]
def person(R, i, age=10, mood='grin', gape=0., arms=0, bk=0):
    """第 i 个人（16 是他），脚在原点、头朝上，高约 3"""
    def f():
        r = (tall(1.) if age > 20 else STAND).copy(); b = age > 20
        if arms == 1: r[[HL, HR]] = [(-1.0, 2.2), (1.0, 2.2)] if b else [(-.95, 1.75), (.95, 1.75)]; r[[EL, ER]] = [(-.75, 1.7), (.75, 1.7)] if b else [(-.7, 1.2), (.7, 1.2)]
        if arms == 2: r[[HL, HR]] = [(-1.1, 1.1), (1.1, 1.1)] if b else [(-1.0, .8), (1.0, .8)]
        if arms == 3: r[[HL, HR]] = [(-1.2, 1.6), (.9, 2.3)]; r[[FL, FR]] = [(-.75, -.6), (.8, -.2)]; r[[KL, KR]] = [(-.5, .0), (.55, .25)]
        P = pose2((0, 1.05 if b else .68), (0, 1), 1., r)[0]; z = np.zeros((12, 2)); hs = 1.08
        if i < 16: man(R, P, z, i, age, 1., mood, (0, -.2), gape)
        else: kid(R, P, z, HSTY, 1., mood, (0, .1), gape, 0, 1.25, stool=False, hs=1.1); dress(R, P, 0, age, 1., 1.1, hero=True) if b else None
    return cap(R, ('p', i, age, mood, round(gape, 1), arms, bk % 3), f)
def mini(R, i, age=10, bk=0):
    """远处的小人：十几笔"""
    def f():
        a, b, sk, hc, hk, ink = wear(i, age); L = lambda P, w, c: R.line(np.array(P, float), w, c, 1.25, jit=.02); L([(-.18, .1), (-.14, .9)], .2, b); L([(.18, .1), (.14, .9)], .2, b); L([(0, .85), (0, 1.45)], .72, a); L([(-.2, 1.45), (-.85, 1.0)], .2, a); L([(.2, 1.45), (.85, 1.0)], .2, a); L([(0, 2.22), (.01, 2.24)], 1.36, ink); L([(0, 2.22), (.01, 2.24)], 1.16, sk); L([(-.38, 2.72), (.38, 2.72)], .34, hc); [L([(x, 2.3), (x, 2.32)], .20, ink) for x in (-.24, .24)]; L([(-.2, 1.96), (.2, 1.96)], .16, '#5A0018')
    return cap(R, ('m', i, age, bk % 3), f)
def item(R, k, bk=0): return cap(R, ('it', k, bk % 3), lambda: toy(R, k, 0, 0, 0, 1.))
def stoolT(R, bk=0): return cap(R, ('stool', bk % 3), lambda: [R.line([(-.42, .10), (.42, .10)], .26, '#FF3B3B', 1.2), R.line([(-.30, .05), (-.44, -.62)], .19, '#E3122D', 1.2), R.line([(.30, .05), (.44, -.62)], .19, '#E3122D', 1.2), R.line([(-.34, .18), (.34, .18)], .07, '#FFB3A8', 1.)])
def drop(R, bk=0): return cap(R, ('drop', bk % 3), lambda: [R.fill(tear((0, 0), .55, .95, 30), BLUE, w=.24, gap=.45, pr=1.25, ov=0), R.line([(-.2, -.35), (-.22, -.1)], .12, '#FFFFFF', 1.)])
def put(A, pos, u, s):
    """一块画摆到 pos，头朝 u，放大 s。pos u s 可以是一批"""
    pos, u = np.atleast_2d(np.asarray(pos, float)), np.atleast_2d(np.asarray(u, float)); n = max(len(pos), len(u)); s = np.broadcast_to(np.asarray(s, float), n); pos, u = np.broadcast_to(pos, (n, 2)), np.broadcast_to(u, (n, 2)); u = u / (np.linalg.norm(u, axis=1, keepdims=True) + 1e-9); m = len(A); O = np.tile(A, (n, 1)); S_ = np.repeat(s, m)[:, None]; U = np.repeat(u, m, 0); V = np.stack([U[:, 1], -U[:, 0]], 1); Q = np.repeat(pos, m, 0)
    for k in (0, 2): p = O[:, k:k + 2].copy(); O[:, k:k + 2] = Q + (V * p[:, :1] + U * p[:, 1:2]) * S_
    O[:, 4:8] *= S_; return O.astype(np.float32)
def tear(c, rx, ry, n=60):
    a = np.linspace(0, 2 * np.pi, n + 1)[:-1]; y = -np.cos(a); x = np.sign(np.sin(a)) * np.where(y > 0, (1 - y) ** .9 * (1 + .55 * y), np.sqrt(np.maximum(1 - y * y, 0))); return np.asarray(c) + np.stack([x * rx, y * ry], 1)
# ---------- 纸上的底 ----------
HP = [(-.88, .98, .62), (-.52, 1.36, .66), (-.08, 1.55, .70), (.38, 1.46, .66), (.78, 1.10, .60)]                # 五座山：山顶在哪（按脸的半径），底多宽
_hr = np.random.default_rng(12); PILE = []; HILL = []
for k, (hx, hy, hw) in enumerate(HP):
    tip = FC + np.array([hx, hy]) * RF; b0 = FC + np.array([hx * .80, math.sqrt(max(1 - (hx * .80) ** 2, 0)) * .82]) * RF; ax = tip - b0; L_ = np.linalg.norm(ax); ax /= L_; nx = np.array([ax[1], -ax[0]]); s_ = .165; m_ = int(L_ / (s_ * .84)) + 1; HILL.append((tip, b0 + nx * hw * RF * .52, b0 - nx * hw * RF * .52))
    for q in range(m_):
        n_ = 1 + int((q / m_) * hw * RF / (s_ * 1.02) + .3)
        for j in range(n_): PILE.append((*(tip - ax * q * s_ * .84 + nx * ((j - (n_ - 1) / 2) * s_ * 1.02 + _hr.normal() * .012)), math.atan2(ax[1], ax[0]) - math.pi / 2 + _hr.choice([0, 0, math.pi, 1.57, -1.57, .5, -.6]) + _hr.normal() * .2, s_ * _hr.uniform(1.0, 1.25), k, q))
PILE = np.array(PILE)[::-1]; TIPS = [FC + np.array([a, b]) * RF for a, b, _ in HP]
def warpP(P, op, q=None):
    """整张脸是软的：张嘴时下巴掉下去；一吼，一圈浪从嘴往外推。q=[(半径, 宽, 多大)…]"""
    P = np.array(P, float); y = MO[1] - P[:, 1]; w = 1 / (1 + np.exp(-y * 5.5)); rr = np.abs(P[:, 0]); f = np.exp(-(rr / 3.0) ** 4); P[:, 1] += -op * .66 * w * f + op * .24 * (1 - w) * f * np.exp(-(y / 1.8) ** 2)
    for r0, wd, am in (q or []): d = P - MO; r = np.linalg.norm(d, axis=1) + 1e-6; x = (r - r0) / wd; P += d / r[:, None] * (am * np.exp(-x * x))[:, None]
    return P
def warp(A, op, q=None): A[:, 0:2], A[:, 2:4] = warpP(A[:, 0:2], op, q), warpP(A[:, 2:4], op, q); return A
def frown(P, op): P = np.array(P, float); P[:, 1] -= (P[:, 0] - MO[0]) ** 2 * .30 * (1 - ss(0, .5, op)); return P
def lips(op): return 1.10 + .52 * op, .40 + 1.08 * op
def base(R, t, op, st, gone):
    """脸皮、腮红、眼白、嘴。gone(时刻)=这样东西几时没了"""
    H = ell(FC, RF, RF * .97, n=70); R.fill(H, '#FFF1E4', w=.30, gap=.45, pr=1.15, ov=0, ang=.9, seed=.4); R.fill(H, '#FFF1E4', w=.26, gap=.6, pr=1., ov=0, ang=2.2, seed=.6)
    for T_ in HILL: [R.fill(np.array(T_), '#D90F2B', w=.20, gap=.5, pr=1.05, ov=.02, ang=1.2 + j, seed=.3) for j in range(1)]
    pf = ss(176.35, 176.95, st) * (1 - ss(177.24, 177.32, st))
    for sg, x, y in ((-1, -.70, -.34), (1, .72, -.30)): c = FC + np.array([x, y]) * RF; k = 1 + 1.0 * pf; R.line(smooth(np.array([c + [.44 * k * (z % 2 - .5) * 2 * math.sqrt(max(1 - ((z - 7) / 7.5) ** 2, 0)), .36 * k * (1 - z / 7)] for z in range(15)]), 2), .11 * k, '#FF6F9C', .95)
    if gone('line') < 1: ring(R, H, .13, RED, 3, .012, pr=1.25)
    a, b = FC + np.array([.34, .60]) * RF, FC + np.array([.84, .40]) * RF
    if gone('band') < 1: R.line([a, b], .52, '#FF7A00', 1.25); R.line([a, b], .42, '#FF8A1F', 1.2)
    for sg, y0, y1 in ((-1, .56, .40), (1, .60, .42)): R.line(smooth([FC + np.array([sg * .16, y0 + .06 * op]) * RF, FC + np.array([sg * .40, (y0 + y1) / 2 + .055 + .06 * op]) * RF, FC + np.array([sg * .68, y1 - .03]) * RF], 5), .30, INK, 1.2) if gone('brow%d' % sg) < 1 else None
    for k in (0, 1):
        c, r = EYE[k]
        if gone('eye%d' % k) >= 1: continue
        e = ell(c, r, r * (.92 + .10 * op), n=44); R.fill(e, '#FFFDF6', w=.13, gap=.45, pr=1.2, ov=0); ring(R, e, .10, INK, 2, .008); a0 = np.linspace(0, 6.2832, 13)[:-1]; [R.line([c + P2(a) * r * .97, c + P2(a) * r * (.78 if j % 3 == 0 else .87)], .05, INK, 1.1) for j, a in enumerate(a0)]; q = c + [.06 * (1 - 2 * k), -.12 + .10 * op]; R.fill(ell(q, r * (.52 - .12 * op), r * (.54 - .12 * op), n=26), INK, w=.10, gap=.45, pr=1.3, ov=0)
    c = EYE[1][0]; P = smooth([c + [.28, -.62], c + [.46, -1.1], c + [.38, -1.7], c + [.52, -2.3]], 5); R.line(P, [.18, .30, .26, .40], BLUE, 1.3, h=1.2); c = EYE[0][0]; R.line(smooth([c + [-.25, -.78], c + [-.46, -.95], TC + [0, TRY * .82]], 4), [.10, .10, .18], BLUE, 1.3)
    rx, ry = lips(op); c = MO; L = frown(ell(c, rx * 1.15, ry * 1.20 + .05, n=44), op); R.fill(L, RED, w=.12, gap=.45, pr=1.2, ov=0); ring(R, L, .08, '#A80C22', 2, .01); M = frown(ell(c, rx * .90, ry * .88, n=40), op); dc = op < .16
    if dc: R.fill(frown(ell(c, rx * .80, ry * .74, n=36), op), '#FF8FA8', w=.11, gap=.5, pr=1.1, ov=0); [R.S.append(put(cap(R, ('dish', m % 6), lambda: dish(R, m % 6, (0, 0), 1., 0)), frown([c + [math.cos(q) * rx * .58, math.sin(q) * ry * .52]], op), (0, 1), .165)) for m in range(8) for q in [m * math.pi / 4 + t * .5]]
    else: R.fill(M, BLUE, w=.15, gap=.42, pr=1.3, ov=0, ang=1.2); R.fill(M, BLUE, w=.17, gap=.5, pr=1.2, ov=0, ang=.2)
    # 右眼泪、左眼那滴：左边这滴由外面画（里头坐着他）
# ---------- 站在上面的人 ----------
class Inst: pass
def insts(R, t, op, st):
    """一批批小东西：(图, 位置, 头朝哪, 大小, 被吹走的时刻, 组)"""
    G = []; bk = ANG(t); yell = op > .3; hop = lambda i: abs(math.sin((t - T0_) * math.pi / BEAT + i)); md, gp = ('scream', .9) if yell else ('grin', 0)
    n = len(PILE); jig = .010 * np.sin(np.arange(n) * 1.7 + t * 30) * kick(t, .1); G.append((stoolT(R, bk), PILE[:, :2] + np.stack([jig, jig], 1), np.stack([-np.sin(PILE[:, 2]), np.cos(PILE[:, 2])], 1), PILE[:, 3], 181.6 + 4.2 * (PILE[:, 5] / 14 + .35 * np.random.default_rng(3).random(n)) ** .9, 'hair'))
    for m, q in enumerate(TIPS): G.append((person(R, 16, 10, 'scream', .8, 1, bk), [q + [0, .03]], [(0, 1)], [.125], [178.42 + .33 * m], 'tip'))
    n = 46
    for i in range(n): a = math.radians(158 + 224 * i / (n - 1)); d = P2(a); G.append((person(R, (i * 5 + 2) % 16, 10, md, gp, 2, bk), [FC + d * [RF, RF * .97] + d * .05 * hop(i)], [d], [.165], [185.1 + 4.4 * ((i * .618) % 1)], 'rim'))
    a, b = FC + np.array([.34, .60]) * RF, FC + np.array([.84, .40]) * RF; u = (b - a) / np.linalg.norm(b - a); v = np.array([-u[1], u[0]])
    for m, j in enumerate((7, 0, 3, 5, 4, 10)): G.append((person(R, j, 10, md, gp, 1, bk), [a + (b - a) * (.06 + .165 * m) - v * .20 + v * .06 * hop(m * .5)], [v], [.128], [183.1 + .1 * m], 'band'))
    for sg, y0, y1 in ((-1, .56, .40), (1, .60, .42)):
        for m in range(7): x = m / 6; G.append((person(R, (m * 3 + 1) % 16, 35, md, gp, 0, bk), [FC + np.array([sg * (.17 + .50 * x), y0 + (y1 - y0) * x ** 1.3 + .055 * math.sin(math.pi * x) - .02 + .06 * op]) * RF], [(sg * -.25, 1)], [.125], [184.2 + .12 * m], 'brow'))
    for k in (0, 1):
        c, r = EYE[k]; n = 17 if k == 0 else 15
        for i in range(n):
            a = np.pi / 2 + 2 * np.pi * i / n + .1; d = P2(a); w_ = (a - np.pi / 2) % (2 * np.pi)
            if (3.42 < 2 * np.pi - w_ < 4.35 and False) or (k == 0 and 2.55 < w_ < 3.62) or (k == 1 and 3.0 < w_ < 3.75): continue
            G.append((person(R, (i * 5 + k * 3) % 16, 35, md, gp, 1 if yell else 0, bk), [c + d * (r + .03 + .03 * hop(i))], [d + .12 * np.array([-d[1], d[0]]) * math.sin(t * 6 + i)], [.165 * (1 - .10 * k)], [181.36 + 1.6 * k + .13 * i], 'lash%d' % k))
        q = c + [.06 * (1 - 2 * k), -.12 + .10 * op]; s = .20 * r / .8; G.append((person(R, 16, 35 if k == 0 else 10, 'flat' if not yell else 'scream', 0 if not yell else .9, 0, bk), [q + [0, -.30 * r / .8]], [(0, 1)], [s * (1 if k == 0 else 1.15)], [190.56 + 1.36 * k], 'pupil'))
    rx, ry = lips(op); n = 22
    for i in range(n):
        a = np.pi / 2 + 2 * np.pi * (i + .5) / n; p = MO + [math.cos(a) * rx * 1.42, math.sin(a) * (ry * 1.24 + .44)]; d = MO + [math.cos(a) * rx * .5, math.sin(a) * ry * .4] - p; G.append((person(R, (i * 7 + 2) % 16, 35, md, gp, 1 if yell else 0, bk), frown([p], op), [d], [.158], [189.6 + 3.4 * ((i * .618) % 1)], 'tooth'))
    M = cap(R, ('mom', bk), lambda: mom(R, (0, 0), 1., w=.34)); G.append((M, [FC + np.array([-.16, -.20]) * RF], [(0, 1)], [.150], [180.71], 'mom'))
    return G
def goneat(st):
    T_ = dict(line=189.6, band=183.2, brow1=184.6, eye0=190.56, eye1=191.92); T_['brow-1'] = 184.2; return lambda k: 1. if st > T_.get(k, 1e9) else 0.
def giant(R, t, st, c3, op, shock=None, stand=0., tearfn=None, extra=None):
    """st：这张脸“活到”哪一刻（倒带时 st≠t）；c3 镜头；stand 人从纸上站起来几成"""
    n0 = len(R.S); base(R, t, op, st, goneat(st))
    if tearfn: tearfn(R)
    A = np.concatenate(R.S[n0:]); del R.S[n0:]; A = warp(A, op, shock); D = Deep(R, c3)
    if c3.pit < .02 and abs(c3.yaw) + abs(c3.roll) < 1e-6: z = c3.f / c3.D; A[:, 0:4] = (A[:, 0:4] - np.tile(c3.T[:2], 2)) * z + np.tile(c3.off, 2); A[:, 4:8] *= z; R.S.append(A.astype(np.float32))
    else: R.S.append(D._map(A, lambda P: np.column_stack([P, np.zeros(len(P))]), .6).astype(np.float32))
    L = []
    for T_, pos, u, s, tr, grp in insts(R, t, op, st):
        pos, u, s, tr = warpP(np.asarray(pos, float), op, shock), np.asarray(u, float), np.asarray(s, float), np.asarray(tr, float); e = st - tr; fl = e > 0; u = u / (np.linalg.norm(u, axis=1, keepdims=True) + 1e-9)
        if (~fl).any(): place3(L, c3, T_, np.column_stack([pos, np.zeros(len(pos))])[~fl], u[~fl], s[~fl], stand)
        if fl.any():                                                    # 吹走：离开纸面，绕着嘴转，从镜头旁边飞过去
            q = e[fl]; d = pos[fl] - MO; r = np.linalg.norm(d, axis=1); a = np.arctan2(d[:, 1], d[:, 0]); h = (np.arange(len(q)) * .618 + a * .37) % 1; z = 1.2 * q + (4 + 5 * h) * q ** 2; r2 = r + 1.0 * q + 3.2 * q ** 2; a2 = a + 1.7 * q + .6 * q ** 2; k = z < c3.eye[2] + 2
            if k.any(): p3 = np.column_stack([MO[0] + np.cos(a2) * r2, MO[1] + np.sin(a2) * r2, z])[k]; b = np.arctan2(u[fl][:, 1], u[fl][:, 0])[k] + (6 + 7 * h[k]) * q[k] * np.where(h[k] > .5, 1, -1); place3(L, c3, T_, p3, np.stack([np.cos(b), np.sin(b)], 1), s[fl][k] * (1 + 1.6 * np.minimum(q[k], 1)), 0, True)
    if extra: extra(L)
    draw3(R, L); return (0, 0, 1, 0)
def place3(L, c3, T_, p3, u, s, stand=0., air=False):
    """空间里一批画片：总是正对镜头"""
    q, d = c3.p(p3); k = (d > .6) & (np.abs(q[:, 0]) < 11 + 3 * s * c3.f / np.maximum(d, .6)) & (np.abs(q[:, 1]) < 7 + 3 * s * c3.f / np.maximum(d, .6))
    if not k.any(): return
    q, d, u, s, p3 = q[k], d[k], u[k], s[k], p3[k]; sc = s * c3.f / d; U = np.column_stack([u, np.zeros(len(u))]); v = np.stack([U @ c3.X, U @ c3.Y], 1)
    if stand > 0: v = v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-6); z = np.array([c3.X[2], c3.Y[2]]); v = v * (1 - stand) + z / (np.linalg.norm(z) + 1e-6) * stand
    m = len(T_); A = put(T_, q, v, sc).reshape(len(q), m, 16); [L.append((d[i] - (.02 if air else 0), A[i])) for i in range(len(q))]
def draw3(R, L):
    L.sort(key=lambda g: -g[0]); [R.S.append(a) for _, a in L]
# ---------- 脸外面 ----------
def back(R, col='#FFD400', seed=4):
    flood(R, col, 1, .3, seed=seed, cam=(0, 0, .93, 0), pr=1.1); flood(R, col, 1, 1.8, seed=seed + 2, cam=(0, 0, .93, 0), pr=1.05, w=1.4)
SW = ('#FF2F86', '#0AA5FF', '#FFFFFF', '#00C98D', '#FF6A00', '#FFFFFF', '#8E5BFF', '#00C2F0')
def swirl(R, t, c3, n=54, sp=.5, r0=4.1, w=1., cs=SW, seed=5, z=0.):
    """从头那儿一圈圈涂出去的风"""
    r_ = np.random.default_rng(seed)
    for j in range(n): r = r0 + (12 - r0) * r_.random(); a0 = r_.uniform(0, 6.28) + t * sp * 4 / r; L_ = r_.uniform(.5, 1.8); x = np.linspace(0, L_, 26); rr = r * (1 + .03 * np.sin(x * 14 + j)); wd = r_.uniform(.10, .42) * w; P = np.stack([FC[0] + np.cos(a0 + x) * rr * 1.10, FC[1] + .3 + np.sin(a0 + x) * rr, np.full(26, z)], 1); q, d = c3.p(P); R.line(q, wd * c3.f / d.mean(), cs[j % len(cs)], 1., taper=.2, seed=j * .13)
def test(R, t):
    c3 = Cam3((0, 0, 0), 12., 0 if t < 178.5 else .7, 0, 0, 12.); op = 0 if t < 177.2 else 1.; back(R); swirl(R, t, c3); giant(R, t, min(t, 177.3) if t < 180 else t, c3, op, stand=0 if t < 178.5 else 1, tearfn=lambda R: [R.fill(tear(TC, TRX, TRY), BLUE, w=.085, gap=.45, pr=1.25, ang=an, ov=0) for an in (.25, 1.7)]); return (0, 0, 1, 0), '#FFD400'
