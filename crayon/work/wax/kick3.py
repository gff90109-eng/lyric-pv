# -*- coding: utf-8 -*-
"""142.10–149.93 秒：红线众人起哄。
小孩的高度：只看得见一片黑裤腿和红凳子。一人一脚，凳子翻着跟头朝脸上飞，凳面上是字，十把凳子十个字，一把把钉在眼前。
踢完就走，腿一条条少掉，天亮出来了；凳子掉下来砸在他身边。三个字：三车"""
from o5 import *
SKY, GRD = '#C79BFF', '#8B3DFF'; CK = CT2; LANDT = .27; TILE = [(-2.75 + 2.75 * j, 3.05 + (.12, -.05, .08)[j], 2.42) for j in range(3)] + [(-6.45 + 2.15 * j, .62 + .13 * math.sin(j * 2.2), 1.86) for j in range(7)]; WHOK = [4, 6, 2, 8, 0, 5, 9, 3, 1, 7]; KX_ = lambda p: (p - 4.5) * 1.62 + .10 * math.sin(p * 3.1); PERS = [(j * 5 + 2) % 16 for j in range(10)]; FALL = 146.50; FEET = -2.35
def rot3(a, b=0., c=0.):
    """a 往前翻（0 站着，90 度凳面朝我们）、b 左右拧、c 歪头 → 三个轴"""
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c); A = np.array([[1, 0, 0], [0, sa, -ca], [0, ca, sa]]); B = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]); C = np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]]); return A @ B.T @ C.T
def stool3(R, pos, k, M, ch=None, seed=0, col='#F0142F', pc=INK):
    """一把真有厚薄的红塑料凳。M 行是凳子自己的右、上、朝外"""
    pos = np.asarray(pos, float); pj = lambda L: (lambda q: pos + q[:, :2] * k / (1 - q[:, 2:3] * .20))(np.atleast_2d(np.asarray(L, float)) @ M); w = .085 * k; z = lambda L: float((np.asarray(L, float) @ M)[2]); face_ = M[2][2] > -.05
    co = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; legs = sorted(co, key=lambda q: z((q[0], q[1], -.6)))
    def leg(q): a, b = pj([(q[0] * .36, q[1] * .36, -.10), (q[0] * .56, q[1] * .56, -1.02)]); R.line([a, b], [w * 2.9, w * 2.3], '#8E0A1E', 1.1, seed=.1); R.line([a, b], [w * 2.1, w * 1.6], col, 1.25, seed=.3)
    def bar(p, q): a, b = pj([(p[0] * .47, p[1] * .47, -.62), (q[0] * .47, q[1] * .47, -.62)]); R.line([a, b], w * 1.0, '#C80F26', 1.1, seed=.5)
    def seat_():
        rr = .13; t_ = np.linspace(0, math.pi / 2, 4); O = np.array([(cx * (.5 - rr) + rr * math.cos(a0 + x), cy * (.5 - rr) + rr * math.sin(a0 + x), 0) for (cx, cy, a0) in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 3 * math.pi / 2)) for x in t_]); T_ = pj(O); U_ = pj(O - [0, 0, .13])
        for i in range(len(O)): j = (i + 1) % len(O); R.line([(T_[i] + U_[i]) / 2, (T_[j] + U_[j]) / 2], np.linalg.norm(T_[i] - U_[i]) + w * .5, '#B00C22', 1.1)
        if face_: R.fill(T_, col, w=w * 1.9, gap=.45, pr=1.2, ang=.5, ov=0, seed=.3); R.fill(T_, col, w=w * 1.6, gap=.6, pr=1.1, ang=1.9, ov=0, seed=.6); ring(R, T_, w * .75, '#8E0A1E', 1, .008 * k); q = pj([(-.38, .42, 0), (.30, .42, 0)]); R.line(q, w * .8, '#FF9A92', 1.1)
        else: R.fill(U_, '#C80F26', w=w * 1.9, gap=.5, pr=1.15, ang=.5, ov=0); ring(R, U_, w * .75, '#8E0A1E', 1, .008 * k)
        if face_ and ch: ink, R.bg = R.bg, '#FFFFFF'; han(R, ch, 0, 0, .80, 1, pc, seed=seed, wt=.125, warp=lambda q, si: pj(np.column_stack([q, np.zeros(len(q))])), keep=True) if False else char3(R, ch, pj, k, pc, seed); R.bg = ink
    B = [(co[i], co[(i + 1) % 4]) for i in range(4)]
    if face_: [leg(q) for q in legs]; [bar(*b) for b in B]; seat_()
    else: seat_(); [bar(*b) for b in B]; [leg(q) for q in legs]
def char3(R, ch, pj, k, c, seed):
    for m in strokes(MED[ch], ch, seed, .9): q = pj(np.column_stack([smooth(m * .80, 4), np.zeros(len(smooth(m * .80, 4)))])); R.line(q, .105 * k, c, 1.25, jit=.006 * k, h=1.); R.line(q + R.rng.normal(size=2) * .012 * k, .075 * k, c, 1.3, jit=.008 * k)
def strip(R, P, W, col, line, an=1.2):
    """一条裤腿"""
    P = smooth(np.asarray(P, float), 6); W = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(W)), W) / 2; d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-6); a, b = P + n * W[:, None], P - n * W[:, None]; R.fill(np.vstack([a, b[::-1]]), col, w=.20, gap=.45, pr=1.2, ang=an, ov=.03, seed=.3); R.fill(np.vstack([a, b[::-1]]), col, w=.18, gap=.7, pr=1.0, ang=an + 1.2, ov=.02, seed=.7); R.line(P + n * W[:, None] * .15, .05, line, .95, seed=.4); R.line(a, .06, line, .7, seed=.2)
def sole(R, c, s, an, col):
    """鞋底，正朝着脸"""
    u = np.array([math.sin(an), math.cos(an)]); v = np.array([u[1], -u[0]]); at = lambda x, y: np.asarray(c) + (v * x + u * y) * s; Q = smooth(np.array([at(*q) for q in ((-.36, -.62), (0, -.80), (.36, -.62), (.34, -.12), (.46, .42), (.22, .92), (-.16, .94), (-.44, .46), (-.32, -.12), (-.36, -.62))]), 4)[:-1]; R.fill(Q, col, w=.16 * s, gap=.45, pr=1.2, ang=.4 + an, ov=0); ring(R, Q, .13 * s, INK, 2, .012 * s); [R.line(smooth(np.array([at(-.30, y), at(-.1, y + .09), at(.1, y - .05), at(.30, y + .05)]), 3), .075 * s, INK, 1.05) for y in (-.55, -.36, .18, .38, .58, .76)]
def shoe(R, p, s, fl=1):
    p = np.asarray(p, float); Q = p + np.array([(-.34, -.02), (-.32, .20), (-.10, .34), (.12, .34), (.33, .20), (.36, -.02), (.30, -.14), (-.28, -.14)]) * s; R.fill(Q, INK, w=.13 * s, gap=.45, pr=1.25, ov=0); R.line(smooth(p + np.array([(-.20, .12), (-.08, .22), (.08, .23)]) * s, 3), .055 * s, '#8E86C9', 1.1); R.line(p + np.array([(-.34, -.13), (.35, -.13)]) * s, .08 * s, '#5A4FA0', 1.1)
def person(R, t, p, j):
    """第 p 个人：只有腿。j 他踢第几个字"""
    i = PERS[p]; q = CK[j] + .06 - LANDT; e = t - q; x = KX_(p); lv = max(e - .42 - .02 * p, 0); sd = 1 if p > 4.5 or (p in (4,) and j % 2) else -1; dx = sd * (1.4 * lv + 9.5 * lv * lv); wk = lv > 0; x += dx
    if abs(x) > 11: return
    sock = TIE[i]; ph = t * 15 + p; tap = .16 * max(math.sin((t - T0_) * math.pi / BEAT + p * 1.7), 0) * (not wk); hp = 3.35 + .10 * abs(math.sin(ph)) * wk; fx = lambda s_: (s_ * .33 + (.95 * math.sin(ph + (0 if s_ < 0 else math.pi)) * sd if wk else 0), FEET + (.45 * max(math.cos(ph + (0 if s_ < 0 else math.pi)), 0) if wk else (tap if s_ > 0 else 0)))
    kk = 0. if e < -.17 or e > .40 else 1.; al = 1 + .05 * math.sin(p * 4.)
    for s_ in (-1, 1):
        f = np.array(fx(s_)) + [x, 0]; h = np.array([x + s_ * .27, hp + .3]); kn = (h + f) / 2 + [s_ * .05 + (.22 * sd if wk else 0), .12]
        if s_ > 0 and kk:                                                # 踢：先往后收，再一脚蹬到脸上
            b = ss(-.17, -.05, e) * (1 - ss(-.05, .03, e)); g = ss(-.05, .035, e) * (1 - ss(.10, .38, e)); f = f + np.array([.15, .85]) * b + np.array([(-x) * .22, 1.75]) * g; kn = kn + np.array([.25, .35]) * b + np.array([.35 - x * .08, .9]) * g; sz = 1 - .15 * b + 1.35 * g; strip(R, [h, kn, f + [0, .15]], [.70, .66 + .25 * g, .50 * sz], INK, '#6A5BD0', 1.1)
            if g > .25: sole(R, f, .95 * sz, -.25 + .3 * g, '#FFB36B')
            else: R.line([f + [-.2 * sz, .26], f + [.2 * sz, .26]], .20 * sz, sock, 1.3); shoe(R, f, sz)
            continue
        strip(R, [h, kn, f + [0, .38]], [.70, .60 * al, .52], INK, '#6A5BD0', 1.2 if s_ < 0 else .9); R.line([f + [-.19, .32], f + [.19, .32]], .17, sock, 1.3); shoe(R, f, 1.)
    n_ = [(x - .72, 4.9), (x + .72, 4.9), (x + .80, 2.75), (x + .10, 2.62), (x, 2.95), (x - .10, 2.62), (x - .80, 2.75)]; R.fill(n_, INK, w=.22, gap=.45, pr=1.2, ang=.5, ov=0); R.line([(x - .80, 2.75), (x - .10, 2.62), (x, 2.95), (x + .10, 2.62), (x + .80, 2.75)], .06, '#6A5BD0', 1.); R.line([(x, 2.95), (x, 4.7)], .06, '#6A5BD0', .9)
    for s_ in (-1, 1): hd = np.array([x + s_ * .84, 2.35 + .12 * math.sin(t * 8 + p + s_)]); R.line([hd + [0, 2.3], hd + [0, .3]], .34, INK, 1.2); R.line([hd + [0, .36], hd + [0, .26]], .40, '#FFFFFF', 1.3); R.line(ell(hd, .13, .15, n=9), .2, wear(i, 30)[2], 1.2)
def toworld(R, n0, cam):
    """按屏幕坐标画的，搬回镜头里"""
    for A in R.S[n0:]: A[:, 0:4] = A[:, 0:4] / cam[2] + np.array([cam[0], cam[1]] * 2); A[:, 4:8] /= cam[2]
def rest10(j): dx = (-1.7, 1.8, -2.9, 2.9, -1.1, 1.2, -4.0, 0.2, 4.1, -2.2)[j]; dy = G9 + .50 + (0, 0, 0, 0, .95, .95, 0, 3.55, 0, .95)[j]; return dx, dy, (0., 2.8, -.5, 1.57, 3.3, .4, -1.5, .12, 3.0, .7)[j]
def scorn3(R, t):
    u = ss(146.62, 147.50, t); lh = max([math.exp(-(t - q) / .25) for q in C29 if t > q] or [0.]); hits = [math.exp(-(t - q - .06) / .07) for q in CK if t > q + .06]; ht = max(hits or [0]) * (t < 147); z = math.exp(math.log(2.1) * (1 - u) + math.log(.74 + .04 * lh) * u); sh = np.random.default_rng(int(t * 60)).normal(size=2) * (.10 * ht + .07 * lh + .02 * kick(t, .07)) / z; cam = (sh[0], .62 * (1 - u) + 1.15 * u + sh[1], z, .03 * math.sin(t * 40) * lh); bg = page(R, [(142.10, SKY, .1)], t, cam, PAPER); R.bg = SKY
    # 地
    n0 = len(R.S); yh = -1.05 * (1 - u) + ((G9 + .1) - 1.15) * .74 * u; Q = np.array([(-9.6, yh), (-4, yh + .06), (3, yh - .05), (9.6, yh + .03), (9.6, -5.6), (-9.6, -5.6)]); gp = min((t - 142.16) / .16, 1); R.fill(Q, GRD, w=.6, gap=.45, pr=1.2, ang=.05, ov=0, seed=.3, b=gp) if gp > 0 else None; R.fill(Q, GRD, w=.55, gap=.6, pr=1.0, ang=.6, ov=0, seed=.7, b=gp) if gp > 0 else None
    # 腿
    if t < 147.6 and t > 142.12:
        rise = 1 - out(142.12, 142.40, t, 3)
        for p in range(10): n1 = len(R.S); person(R, t, p, WHOK.index(p)); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.array([0, 9.5 * rise * (1 + .05 * p)] * 2)) for A in R.S[n1:]]
        for j in range(10):
            if t < CK[j] + .06 - LANDT: x = KX_(WHOK[j]); stool3(R, (x, FEET + .62 - 6 * rise), 1.0, rot3(.10, .25 * math.sin(j * 2.), 0), None, j)
    toworld(R, n0, cam)
    # 他：先是后脑勺，回过头来
    hx = 0.; bur = t > C29[2] + .16; trn = ss(146.30, 146.52, t)
    if not bur:
        r = sit(1.); dk = .34 * ht * (t < 146.4); P = pose2((hx, G9 + .70 - dk * .8), (.10 * ht * math.sin(t * 50), 1 - .1 * ht), .95, r)[0]; stool1(R, (hx, G9 + .65), 0, 1.0, t); n1 = len(R.S); hit = max([math.exp(-(t - FALL - .03 * j - .42) / .12) for j in range(10) if t > FALL + .03 * j + .42] or [0]); hero(R, P, 'scream' if hit > .3 or t > 147.7 else 'flat', (0, 1), .5 * hit + .8 * ss(147.7, 147.9, t), 1.35)
        if trn < .5:                                                     # 后脑勺
            c = P[HEAD]; rr = .62 * .95 * 1.1; [(R.fill(ell(c + [g * rr * 1.06, -.06], rr * .26, rr * .32, n=12), '#FFF6EE', w=.07, gap=.45, pr=1.3, ov=0), ring(R, ell(c + [g * rr * 1.06, -.06], rr * .26, rr * .32, n=12), .055, '#C80F26', 1, .01)) for g in (-1, 1)]; R.fill(ell(c, rr * 1.0, rr * .97, n=26), '#FFFFFF', w=.12, gap=.4, pr=1.4, ov=0); R.fill(ell(c + [0, .10], rr * .97, rr * .86, n=24), RED, w=.085, gap=.62, pr=1.15, ang=1.45, ov=.02); ring(R, ell(c, rr, rr * .97, n=26), .07, '#C80F26', 2, .012)
        if .02 < trn < .98:
            m = max(abs(math.cos(math.pi * trn)), .12)
            for A in R.S[n1:]: A[:, [0, 2]] = (A[:, [0, 2]] - hx) * m + hx
    # 十把凳子，十个字
    LT = CH(27) + CH(28)
    for j in range(10):
        q = CK[j] + .06 - LANDT; e = t - q
        if e < 0: continue
        n0 = len(R.S); f = min(e / LANDT, 1); a = np.array([KX_(WHOK[j]), FEET + .62]); b = np.array(TILE[j][:2]); kb = TILE[j][2]; fe = f ** 1.5; p = a * (1 - fe) + b * fe + np.array([0, 1.1]) * math.sin(math.pi * f) * (1 - f); k = 1 / ((1 - fe) / 1.0 + fe / kb); g = max(e - LANDT, 0); al = .10 + (math.pi / 2 - .10 + 2 * math.pi) * (1 - (1 - f) ** 2.2); wob = math.exp(-g / .14) * math.cos(g * 38) * (f >= 1); k *= 1 + .26 * wob * (g > 0); tl = .05 * math.sin(j * 2.7) + .02 * math.sin(t * 5 + j); M = rot3(al + .16 * wob - .10 + .05 * math.sin(t * 3 + j), .22 * math.sin(j * 1.9) * (.6 + .4 * math.cos(t * 2.3 + j)) + .5 * (1 - f), tl + 1.3 * (1 - f) * (1 if j % 2 else -1)); fl_ = t - FALL - .03 * j
        if fl_ > 0:                                                      # 字掉下来
            dx, dy, ro = rest10(j); s0 = np.array([p[0], p[1]]) / cam[2] + np.array(cam[:2]); g_ = min(fl_ / .42, 1); w0 = s0 * (1 - g_) + np.array([dx, dy]) * g_; w0[1] = s0[1] + (dy - s0[1]) * g_ ** 2 + .35 * math.sin(min(max(fl_ - .42, 0) / .22, 1) * math.pi); kw = (kb / cam[2]) * (1 - g_) + 1.05 * g_; M = rot3(math.pi / 2 * (1 - g_) + .12 * g_, .5 * math.sin(j) * g_, ro * g_ + tl * (1 - g_)); stool3(R, w0, kw, M, LT[j][0] if g_ < .75 else None, j); continue
        stool3(R, p, k, M, LT[j][0], j)
        if 0 < g < .22: [R.line([b + P2(a_) * kb * (.75 + g * 5), b + P2(a_) * kb * (.75 + g * 5 + .5 * (1 - g / .22))], .11, '#FFFFFF', 1.2) for a_ in np.arange(9) * .698 + j]
        toworld(R, n0, cam)
    # 三个字：三车
    for m, (q, a, b) in enumerate(zip(C29, (0, 2, 5), (2, 5, 12))):
        k_ = (RW >= a) & (RW < b); X = REST9[k_]; e = t - q + .30 - (RW[k_] - a) * .035 - (np.arange(k_.sum()) * .618 % 1) * .10; ok = e > 0
        if ok.any(): X, e = X[ok], e[ok]; T_ = .30; f = np.minimum(e / T_, 1); y = X[:, 1] + 13 * (1 - f ** 2); bo = np.maximum(e - T_, 0); y = y + .35 * np.abs(np.sin(np.minimum(bo / .2, 1) * math.pi)); stools(R, X[:, 0], y, X[:, 2] + (1 - f) * 5, np.full(len(X), 1.25), t)
    for j, (x, y, sz) in enumerate(((-7.0, 4.3, 4.6), (-1.6, 4.4, 5.4), (5.0, 3.8, 7.2))):
        if t > C29[j] - .02: k_ = t - C29[j]; n0 = len(R.S); han(R, CH(29)[j][0], x, y, sz * (1 + .35 * math.exp(-max(k_ - .08, 0) / .06) * (k_ > .08)), min((k_ + .02) / .10, 1), INK, rot=(-.12, .10, -.06)[j] + .03 * math.sin(t * 30) * lh, seed=j, wild=1.3)
    return cam, bg
