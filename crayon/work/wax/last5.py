# -*- coding: utf-8 -*-
"""220.97–236.14 秒。最后一镜，不断。
圈里的人都是纸片：朝里那一面涂满了颜色，咧着嘴；镜头绕到他背后，才看见朝外的这一面谁也没涂过，还是白纸红线，跟头一张画一样，一只手背在身后，攥着一截线头。
黄颜色退掉，底下一直站着妈妈，一个孩子身后一个。
最后只剩开头那张画的位置：左上角还是那只手。他背对着。风把他手里那截线头往她那边吹。"""
from lib import *; from act import *; from deep import *; from p1 import hermite, Z3
from open5 import PAP, YEL5, SKY5, behind, HIDE, ARMP
from photo5 import stub5
RR, RM = 6.0, 15.5                                                          # 圈多大；妈妈站多远
ME5 = Sty(('#0A5BFF', '#12266B', '#FFE3CF', '#E3182D', 0, INK), dict(ME_, x=('band', 'cheek'), pat='bars', shoe='#E3182D'))                # 涂好了的他
NEW = Sty(('#FFFFFF', '#E3182D', '#FFF6EE', '#E3182D', 8, '#C80F26'), dict(hd=(1.06, 1.0, .06, 0), fat=.96, eye='big', brow='up', nose='none', mouth='buck', pat='none', x=(), shoe='#E3182D'))   # 新来的
WHO5 = [-1, None, 2, 7, 13, 4, 9, 12, 10, 0, 14, 5, 11, 1, 3, 6]            # 从他起，往镜头右手边数，一圈坐的是谁。他右手边空着一个口子：线从那儿出去
def blank(i):
    """朝外的那一面：白纸，红线，一点颜色都没有"""
    w = ME_ if i < 0 else WHO[i]; return Sty((PAP, PAP, PAP, RED, 0 if i < 0 else STY[i][4], RED), dict(w, pat='none', shoe=PAP, x=tuple(q for q in w['x'] if q in ('ears', 'paper', 'skirt'))))
BLANK = {i: blank(i) for i in range(-1, 16)}; WB = .112                       # 背面的线粗细（跟头一张画那根线差不多）
def headback(R, P, sty, s, w=WB):
    """后脑勺：一个圈，几笔头发，没有脸"""
    T = who_(sty); W0 = w * s; w = W0 * .80; u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-6); v = np.array([u[1], -u[0]]); r = .62 * s * 1.05; c = P[HEAD]; hd = T['hd']; ink = sty[5]; hk = sty[4]; g0, g1 = P[CHEST], c - u * .5 * s; R.line([g0, g1], w * 3.6, ink, 1.1); R.line([g0, g1], w * 1.9, sty[2], 1.3)
    if hk == 1: hair(R, c, u, r, 1, sty[3], w, (0, 0), *hd[:2])
    if 'ears' in T['x']:
        for g in (-1, 1): E = ell(c + (v * g * 1.05 * hd[0] - u * .02) * r, .24 * r, .28 * r, u, 12); R.fill(E, sty[2], w=w * 1.3, gap=.5, pr=1.1, ov=0); ring(R, E, w * .85, ink, 1, .008 * s)
    H = headline(c, r, u, hd); R.fill(H, sty[2], w=w * 1.7, gap=.46, pr=1.15, ang=.9, ov=0); R.fill(H, '#FFFFFF', w=w * 1.7, gap=.5, pr=1.1, ang=-.6, ov=0); ring(R, H, W0 * .92, ink, 2, .010 * s, 1.1); at = lambda x, y: c + (v * x * hd[0] + u * y * hd[1]) * r
    if hk == 2:                                                             # 锅盖头：后面一圈齐的
        R.line(smooth([at(-.96, .02), at(-.6, -.34), at(0, -.42), at(.6, -.34), at(.96, .02)], 5), w * 1.3, sty[3], 1.1); [R.line(smooth([at(x * .25, .92), at(x * .8, .4), at(x * .92, -.26 + .1 * abs(x))], 4), w * .9, sty[3], 1.) for x in (-.8, -.3, .25, .75)]
    elif hk != 1: hair(R, c, u, r, hk, sty[3], w, (0, 0), *hd[:2])
    else: [R.line(smooth([at(0, .98), at(x, .3), at(x * 1.1, -.5)], 4), w * .9, sty[3], 1.) for x in (-.02,)]
    if hk == 0: [R.line(smooth([at(x * .62, .80), at(x * .98, .30), at(x * .95, -.16 - .22 * (j % 2)), at(x * .80, -.40 - .16 * (j % 2))], 4), w * 1.0, sty[3], 1.05) for j, x in enumerate((-.80, -.48, -.16, .16, .48, .80))]
    if hk == 8: [R.line(smooth([at(x * .95, -.05 - .12 * (1 - abs(x))), at(x * .62, .48), at(x * .16, .94)], 4), w * .8, sty[3], 1.) for x in (-.92, -.5, 0., .5, .92)]
    if hk in (4, 5, 3): [R.line(smooth([at(x * .4, .9), at(x, .35), at(x * .9, -.30)], 4), w * .8, sty[3], 1.) for x in (-.55, 0., .55)]
    if 'paper' in T['x']: g = lambda x, y: c + (v * x * hd[0] + u * y * hd[1]) * r; q = np.array([g(-1.25, .62), g(1.25, .62), g(.95, .98), g(0, 1.95), g(-.95, .98)]); R.fill(q, '#FFFFFF', w=w * 1.4, gap=.5, pr=1.1, ov=0); ring(R, np.vstack([np.linspace(q[i], q[(i + 1) % 5], 4)[:-1] for i in range(5)]), w * .85, ink, 1, .01 * s)
HEAD1 = [(-.12, 1.36), (-.46, 1.53), (-.68, 1.87), (-.65, 2.23), (-.59, 2.91), (-.41, 2.50), (-.26, 3.08), (-.11, 2.56), (.08, 3.14), (.21, 2.56), (.41, 3.03), (.48, 2.47), (.69, 2.77), (.65, 2.19), (.66, 1.87), (.45, 1.53), (.11, 1.36)]      # 头一张画里他脑袋的外形，一个点都没改
def head1(R, d, w):
    """还是头一张画那个脑袋，翻过来：原来是脸的地方，现在是几道头发"""
    q = np.array(HEAD1); A, B, C = smooth(q[:4], 7), np.vstack([np.linspace(a, b, 7)[:-1] for a, b in zip(q[3:13], q[4:14])] + [q[13:14]]), smooth(q[13:], 7); H = np.vstack([A, B[1:], C[1:]]) + d; R.fill(H, PAP, w=.17, gap=.45, pr=1.3, ov=0, ang=.8); R.line(H, w, RED, 1.2, seed=.31, h=1.25, jit=.007)
    for x, y0, y1 in ((-.43, 2.36, 1.74), (-.22, 2.46, 1.60), (.0, 2.44, 1.55), (.22, 2.46, 1.62), (.44, 2.36, 1.76)): R.line(smooth([(x * .80 + d[0], y0 + d[1]), (x * 1.04 + d[0], (y0 + y1) / 2 + d[1]), (x * .92 + d[0], y1 + d[1])], 5), w * .82, RED, 1.15, seed=.4 + x)
def backfig(R, r, i, sty, hide, w, wind, t, k, L, fl=1., big=1.12):
    """背影：跟头一张画一样，几笔就完。一只手背在身后，攥着一截线头。hide 哪只手（镜子里的）"""
    g = 1. if hide == 'L' else -1.; T = ME_ if i < 0 else WHO[i]; fx = float(np.clip(T['fat'], .85, 1.28)); dc, dh = r[CHEST] - REST[CHEST], r[HEAD] - REST[HEAD]; dc, dh = dc * [-1, 1], dh * [-1, 1]; hm = .64 if 'skirt' in T['x'] else .50
    at = lambda L_: np.array([(x * g * (1 + (fx - 1) * (abs(x) > .2)), y) + dc * np.clip(y / 1.1, 0, 1) for x, y in L_]); ln = lambda L_, ww=1., sm=6: R.line(smooth(at(L_), sm) if sm else at(L_), w * ww, RED, 1.2, seed=.31, h=1.25, jit=.006); wh = lambda L_: R.fill(at(L_), PAP, w=.13, gap=.45, pr=1.3, ov=0, ang=.7)
    for x in (-.17, .17): ln([(x, -.04), (x, -.46)], 1.0, 0); e = ell(at([(x * 1.06, -.55)])[0], .155, .105, n=14); R.fill(e, PAP, w=.1, gap=.45, pr=1.3, ov=0); R.line(np.vstack([e, e[:2]]), w * .85, RED, 1.2)      # 两只脚，够不着地
    for x in (-1, 1): ln([(x * .44, -.02), (x * .60, -.74)], 1.0, 0)
    ln([(-.55, .0), (.55, .0)], 1.25, 0)
    A = [(-.32, 1.20), (-.60, .94), (-.72, .58), (-.66, .24), (-.46, .14)]; B = [(-.40, .84), (-.52, .62), (-.50, .42), (-.44, .36)]; wh(A + B[::-1]); ln(A); ln(B)
    Q = [(-.13, 1.32), (-.32, 1.22), (-.40, 1.05), (-.43, .60), (-hm, .10), (hm, .10), (.43, .60), (.40, 1.05), (.32, 1.22), (.13, 1.32)]; wh(Q); ln(Q[:5], 1., 5); ln(Q[4:6], 1., 0); ln(Q[5:], 1., 5)
    A = [(.32, 1.21), (.68, 1.04), (.95, .74), (.84, .50), (.52, .46), (.16, .58)]; B = [(.40, .90), (.58, .78), (.44, .73), (.20, .80)]; wh(A + B[::-1]); ln(A); ln(B); h = at([(.03, .68)])[0]; e_ = tail(R, h + [.0, -.08], 1., k if k else 2.2, t, wind, L, w * 1.16, fl=fl); e = ell(h, .165 * big, .155 * big, n=16); R.fill(e, PAP, w=.09, gap=.42, pr=1.35, ov=0); R.line(np.vstack([e, e[:2]]), w * .78, RED, 1.2); [R.line([h + [-.13 * g * big, z * big], h + [-.01 * g * big, z * big * 1.02]], w * .55, RED, 1.15) for z in (-.062, .0, .062)]; P = put(r * [-1, 1], (0, 0))
    if i < 0: head1(R, dh, w)
    else: headback(R, P, sty, 1., w)
    return e_
def tail(R, p, s, k, t, wind, L=1., w=.115, fl=1.):
    """拳头里漏出来的线头。wind：风往左吹多大（0 垂着 1 飘直了）→ 线头尖在哪"""
    n = 18; x = np.linspace(0, 1, n); a = -math.pi / 2 * (1 - wind) - (math.pi + .48) * wind; th = a + (1 - wind) * (.55 * math.sin(k * 1.9) + .10 * math.sin(t * 1.3 + k)) * x + fl * wind * (.42 * np.sin(x * 5.2 - t * 9.5 + k) + .14 * np.sin(x * 11 - t * 17 + k)) * x; q = np.cumsum(np.stack([np.cos(th), np.sin(th)], 1) * (L * s / (n - 1)), 0) + np.asarray(p); R.line(np.vstack([p, q]), w * s, RED, 1.25, seed=.31, h=1.2, jit=.004 * s); return q[-1]
def pose5(k, t, lau, hide):
    """坐着笑：k 第几个。lau 笑得多厉害"""
    r = behind(REST + idle(t * 1.2, k) * .45, hide); f = 5.6 + .5 * math.sin(k * 1.7); b = lau * (.5 + .5 * math.sin(t * 2 * math.pi * f / 2.2 + k * 1.3)); r[HEAD, 1] += .09 * b + .05 * lau; r[CHEST, 1] += .06 * b; r[HEAD, 0] += .07 * lau * math.sin(t * 5.1 + k * 2.2); r[[EL, ER], 1] += .10 * b; r[[EL, ER], 0] += np.array([-.03, .03]) * b; return r, b
def bent(D, A, base, X, N, s, cur, dz=0., key=None):
    """一张微微弯着的纸片人。X 纸的右边，N 纸的正面朝哪"""
    X, N, base = np.asarray(X, float), np.asarray(N, float), np.asarray(base, float)
    def pl(P): x, y = P[:, 0:1] * s, (P[:, 1:2] + .62) * s; return base + X * x + np.array([0, 0, 1.]) * y - N * cur * x * x
    D.add((D.c.d(base + [0, 0, 1.2 * s]) if key is None else key) + dz, D._map(A, pl, .5))
def fade(A, k):
    """声音小下去，手也轻下去：蜡笔越压越轻，只剩纸上的颗粒，最后没有"""
    if k >= 1 or not len(A): return A
    if k <= 0: return A[:0]
    A = A.copy(); A[:, 11] = A[:, 11] * k - .60 * (1 - k) ** 1.3; A[:, 13] *= k; return A
# ---------- 谁在哪 ----------
def ang(k): return math.pi / 2 - 2 * math.pi * k / 16
def at_(a, r): return np.array([math.cos(a) * r, math.sin(a) * r, 0.])
XF = lambda a: np.array([math.sin(a), -math.cos(a), 0.])                    # 从圈里看出去，纸的右边
def look3(eye, tgt, f=12., roll=0., off=(0, 0)):
    eye, tgt = np.asarray(eye, float), np.asarray(tgt, float); d = tgt - eye; D_ = np.linalg.norm(d); d = d / D_; return Cam3(tgt, D_, math.acos(np.clip(-d[2], -1, 1)), math.atan2(-d[0], d[1]), roll, f, off)
NM = np.array([6.6, 12.0, 0.])                                              # 新来的那个孩子的妈妈站在哪（线还没断）
LAND, TAP1, TAP2, CH1, TAP3, TAP4, LAST, MUTE = 220.97, 221.99, 222.22, 222.35, 223.42, 223.63, 223.82, 233.40
# 眼睛在哪、看哪、焦距。落地是从头顶上看下去（接前一镜），然后退到新来的背后、比他高一点：他在下头，举起来的拳头插在“他”和左边那个人中间，谁也不挡谁
EYE = [(220.90, .10, -1.9, 9.6, .0, .55, .4, 12.6), (221.06, .10, -1.9, 9.4, .0, .55, .4, 12.6), (221.72, 2.66, -4.9, 4.30, -.62, 6, 1.55, 13.5), (222.15, 2.72, -5.0, 4.22, -.65, 6, 1.58, 13.5), (223.0, 2.76, -4.7, 4.05, -.62, 6, 1.62, 13.5), (223.8, 2.84, -4.2, 3.80, -.50, 6, 1.70, 13.3), (225.2, 2.95, -1.2, 2.70, .05, 6, 1.92, 11.8), (226.3, 2.95, 2.1, 2.28, .10, 6, 1.80, 9.2), (227.1, 3.35, 4.9, 2.20, 0., 6, 1.65, 8.0), (228.0, 3.60, 8.1, 2.20, 0., 6, 1.60, 9.0), (229.1, 3.10, 11.0, 2.20, .10, 6, 1.60, 10.6), (230.4, 2.10, 13.0, 2.20, .10, 6, 1.60, 11.8), (231.8, 1.40, 13.7, 2.20, .10, 6, 1.60, 12.), (236.2, 1.34, 13.75, 2.20, .10, 6, 1.60, 12.)]
OFF = [(220.9, .0, .0), (228.0, 0., 0.), (231.8, .0, -.55), (236.2, .0, -.55)]
def camE(t):
    v = hermite(EYE, t); e = t - LAND; sh = np.random.default_rng(int(t * 60)).normal(size=3) * .10 * math.exp(-max(e, 0) / .12) * (e > 0); o = hermite(OFF, t); x_ = ss(229.0, 231.8, t); c = look3(v[:3] + sh, v[3:6], v[6], -(math.pi - 2.09) * (1 - ss(LAND - .05, LAND + .42, t))); q = c.p(np.array([0., 6., 1.2]))[0]; c.off = np.array([(1.95 - q[0]) * x_, o[1]]); return c
SIT5 = STAND.copy(); SIT5[HIP] = [0, -.38]; SIT5[CHEST] = [0, .42]; SIT5[HEAD] = [0, 1.30]; SIT5[[KL, KR]] = [(-.55, -.02), (.55, -.02)]; SIT5[[FL, FR]] = [(-.98, -.56), (.98, -.56)]; SIT5[[HL, HR]] = [(-.92, .30), (.86, -.30)]; SIT5[[EL, ER]] = [(-.72, .15), (.68, .10)]
def newkid(t):
    """新来的：一屁股坐在地上发懵；第一下轻敲手抬到胸口，第二下举过头顶——还是牵着大人的那个姿势，手里一根线"""
    e = t - LAND; up = SIT5.copy(); up[HL] = [-.98, 1.10]; up[EL] = [-1.02, .42]; up[HEAD] = [.03, 1.30]; hi = SIT5.copy(); hi[HL] = [-1.10, 2.94]; hi[EL] = [-1.12, 1.70]; hi[HEAD] = [.12, 1.27]; hi[CHEST] = [.03, .46]; r = keyed(t, [(220., SIT5), (TAP1, up), (TAP2, hi)], 3.0, .5); q = .5 * math.exp(-max(e, 0) / .09) * math.cos(max(e, 0) * 26) * (e > 0); r[HEAD, 1] -= q * .7; r[CHEST, 1] -= q * .4; r[HEAD, 0] += .05 * math.sin(t * 2.1); r[[HL, EL], 0] += .03 * math.sin(t * 3.3) * (t > TAP2); return r
def laugh5(t):
    """他和他们笑得多厉害（没有声音）"""
    return ss(LAST - .05, LAST + .25, t) * (1 - .75 * ss(227.5, 232.5, t)) * (1 - ss(232.6, MUTE, t))
def finale(R, t):
    c = camE(t); D = Deep(R, c); R.bg = PAP; lau = laugh5(t); drain = ss(LAST + .15, 225.9, t); dk = ss(228.6, 231.4, t); gone = ss(230.6, 232.9, t); wind = ss(MUTE + .05, MUTE + .9, t) * (.86 + .14 * math.sin(t * 4.3)); T = t if t < MUTE else MUTE       # 声音停了，人就都停了，只剩线在动
    boil_ = R.rng
    # 黄：里面看出去，全是黄的；声音一退，黄也退了
    if drain < 1:
        n0 = len(R.S)
        for a_, sd in ((.32, 5), (1.45, 8)): flood(R, YEL5, 1, a_, seed=sd, w=1.4, pr=1.05 - .95 * drain, cam=(0, 0, .98, 0))
        D.add(5e6, fade(D.take(n0), 1 - .15 * drain))
    if dk < 1:                                                              # 地上那块黄
        n0 = len(R.S); a = np.linspace(0, 2 * np.pi, 61)[:-1]; E = np.stack([np.cos(a), np.sin(a)], 1) * 7.7 * (1 + .014 * np.sin(a * 7 + 1))[:, None]; col = '#FFC21A' if drain < .02 else YEL5
        for an, sd in ((.42, .2), (-.75, .5)): R.fill(E, '#FFC814', w=1.0, gap=.5, pr=(1.05) * (1 - .9 * dk), ang=an, seed=sd, ov=.2)
        D.ground(n0, sub=1.2, key=4e6)
    # 妈妈：一个孩子身后一个
    if drain > .02 and gone < 1:
        for k in range(17):
            a = ang(k) if k < 16 else math.atan2(NM[1], NM[0]); p = at_(a, RM + .5 * math.sin(k * 2.3)) if k < 16 else NM; d = c.d(p)
            if k == 1: continue
            if d < 1.: continue
            n0 = len(R.S); ms = .70 * (1 + .05 * math.sin(k * 1.7)); q = MOM * ms; q = q + np.outer(np.maximum(q[:, 1], 0) * .010 * math.sin(T * .9 + k), [1, 0]); R.line(q, .125, RED, 1.15, seed=.31 + k * .07, h=1.2, jit=.006); tail(R, (0, 0), 1., k + 3, t, wind * .9, 1.0, .125) if k < 16 else None; A = fade(D.take(n0), min(drain * 1.6, 1) * (1 - gone)); X = XF(a); C2 = np.array([2.0 if k < 16 else 0., -2.62 * ms]); D.card(0, C2, p, X, (0, 0, 1.), A=A)
    # 圈里的人
    for k in range(16):
        i = WHO5[k]
        if i is None: continue
        a = ang(k); p = at_(a, RR); inn = -at_(a, 1.); d = c.d(p);
        if d < .4: continue
        front = float((c.eye - p) @ inn) > 0; hide = 'L' if k == 0 else 'LR'[(k * 7 // 3) % 2]; keep = 1. if k == 0 else 1 - gone
        if keep <= 0: continue
        r, b = pose5(k, T, lau * (1 if k else 1.15), hide); n0 = len(R.S); s = 1. if k == 0 else (1.0, .96, 1.03, .98)[k % 4]
        if front:
            fk = (1 - dk) if k else 1.; hd = p + [0, 0, 2.6]; X = XF(a); tgt = np.array([0, 0, 1.4]); md, gp, lk = 'grin', .0, (0, -.35)
            if k == 0: r, md, gp, lk, eye, tn, bl = him(t, r, b)
            elif t < TAP3: gp = math.exp(-(t - LAND) / .45) if t > LAND else .8; eye, tn, bl = 1.12, None, None; lk = (0, -.45); md = 'ha' if gp > .10 else 'grin' if k % 3 else 'flat'; gp = gp if gp > .10 else 0.
            else:
                see = {2: TAP3, 15: TAP4, 3: TAP3 + .1, 14: TAP4 + .1}.get(k, 9e9); g_ = -1 if k <= 8 else 1; eye, tn, bl = 1.12, None, None
                if see < t < LAST: lk, tn, md = (g_ * .95, .05), .6 * g_, 'flat'
                else: gp = lau * (.25 + .75 * b) if t > LAST - .05 else 0.; md = 'ha' if lau > .12 else 'flat' if t < LAST else 'grin'
            kid(R, put(r, (0, 0)), np.zeros((12, 2)), ME5 if k == 0 else STY[i], 1., md, lk, gp, 0, eye, stool=True, hs=1.05, hide=hide, fist='' if k else 'L', turn=tn, blink=bl); tear(R, put(r, (0, 0)), t) if k == 0 else None; A = D.take(n0)
        else:
            backfig(R, r, i, BLANK[i], hide, WB if k else WB + .013, wind, t, k, (.95, .8, 1.05, .62)[k % 4] if k else .92 + .44 * wind, 1 - .45 * ss(234.2, 235.4, t) if k == 0 else 1., 1.12 + (.10 * ss(234.6, 234.8, t) if k == 0 else 0)); A = D.take(n0)
        A = fade(A, keep); bent(D, A, p, XF(a) if front else -XF(a), inn if front else -inn, s, .045 if front else -.045)
    # 中间那个新来的
    n0 = len(R.S); r = newkid(t); front = c.eye[1] > 0; keep = 1 - gone
    if keep > 0 and c.d((0, 0, 0)) > .4:
        m = r if front else r * [-1, 1]; P = put(m, (0, 0)); hL = P[HL]
        if front: kid(R, P, np.zeros((12, 2)), NEW, 1., 'flat' if t < 226 else 'grin', (.55 * math.sin(T * 1.3), .55), 0, 0, 1.25, stool=False, hs=1.08, fist='L')
        else: kid(R, P, np.zeros((12, 2)), NEW, 1., stool=False, noface=True, fist='L'); headback(R, P, NEW, 1.)
        A = fade(D.take(n0), keep); X = np.array([-1., 0, 0]) if front else np.array([1., 0, 0]); be = math.pi / 2 * ss(221.04, 221.62, t); U = np.array([0, math.cos(be), math.sin(be)]) if not front else np.array([0, 0, 1.]); D.card(0, (0, -.62), (0, 0, 0), X, U, A=A); h3 = X * hL[0] + U * (hL[1] + .62); g_ = [h3, h3 * [1, 1, .42] + [.04, .10, .02], np.array([1.05, .45, .03]), np.array([1.75, 1.35, .03]), np.array([1.55, 2.5, .03]), np.array([2.35, 3.7, .03]), np.array([2.25, 5.4, .03]), np.array([3.1, 7.2, .03]), np.array([3.6, 9.2, .03]), np.array([5.2, 10.6, .03]), np.array([6.2, 11.4, .5]), NM + [0, 0, 1.85]]
        q = smooth(np.array(g_), 10); m_ = len(D.G); D.line3(q, .125, RED, chunk=4, pr=1.25, seed=.31, h=1.2, dz=-.05); D.G[m_:] = [(d_, i_, fade(A_, keep)) for d_, i_, A_ in D.G[m_:]]
    D.flush(); her(R, t)
    if 0 <= t - LAND < .3: q = c.p(np.array([0, .5, 0.]))[0]; crumbs(R, q, t - LAND, 3.2, '#FFFFFF', 5); crumbs(R, q, t - LAND - .02, 2.3, '#FF9A00', 8)
    return (0, 0, 1, 0), PAP
def tear(R, P, t):
    """笑出眼泪来了"""
    q = ss(224.7, 225.5, t)
    if q <= 0: return
    dn = .52 * ss(225.7, 226.9, t); c = P[HEAD] + np.array([.44, .02 - dn * .9]); a = np.linspace(0, 2 * np.pi, 11)[:-1]; z = np.stack([.075 * np.sin(a) * (1 - .55 * np.cos(a)), .12 * np.cos(a)], 1) * (.4 + .8 * q); R.fill(c + z, '#0AA5FF', w=.05, gap=.45, pr=1.3, ov=0); R.line(np.vstack([c + z, c + z[:1]]), .035, INK, 1.1)
def openhand(b=0., w=0., g=0.):
    """她张开的手，跟头一张画里同一条胳膊。b 往前伸多少；w 指头动一动；g 指头往回蜷几成"""
    from open5 import _a
    k = 1 - .30 * g; f = lambda u, v: _a((u if u < 1.0 else 1.0 + (u - 1.0) * k) + b, v); L = [f(-12, .90), f(-5.6, .66), f(-4., .60), f(-2.4, .52), f(-1., .44), f(-.1, .46), f(.55, .62), f(1.15, .74 + w), f(1.72, .84 + w), f(1.92, .70 + w), f(1.72, .54 + w), f(1.16, .40), f(1.70, .40), f(2.24, .40 + w * .6), f(2.42, .24 + w * .6), f(2.24, .10 + w * .6), f(1.22, .08), f(1.75, .02), f(2.26, -.04), f(2.40, -.20), f(2.20, -.32), f(1.16, -.24), f(1.55, -.34), f(1.92, -.44 - w), f(2.02, -.60 - w), f(1.82, -.70 - w), f(1.02, -.60), f(.86, -.92), f(.98, -1.22 - w), f(.82, -1.38 - w), f(.60, -1.24 - w), f(.28, -.78), f(-.15, -.46), f(-1., -.44), f(-2.4, -.52), f(-4., -.60), f(-5.6, -.66), f(-12, -.90)]; return smooth(np.array(L), 6)
def drawhand(R, P): R.fill(P, PAP, w=.42, gap=.5, pr=1.25, ov=0, ang=.8, seed=.3); R.line(P, .20, RED, 1.2, seed=.31, h=1.25, jit=.010)
def her(R, t):
    """她的手：还是头一张画里那个地方，这回是张开的。差一点"""
    q = 1 - (1 - min(max((t - 231.1) / 2.2, 0), 1)) ** 3
    if q > 0: drawhand(R, openhand(-7.5 * (1 - q) + .10 * ss(234.3, 235.0, t), .03 * math.sin(t * 2.0)))
def him(t, r, b):
    """他：赢了，喘着，得意 → 看见那根线，笑掉了 → 两边的人转过来看他 → 咧开嘴，笑得比谁都响"""
    r = r.copy(); e = t - LAND
    if t < TAP2 + .10: p = .5 + .5 * math.sin(t * 13); r[HEAD, 1] += .05 * p * math.exp(-e / 1.2); r[CHEST, 1] += .05 * p * math.exp(-e / 1.2); g = math.exp(-max(e, 0) / .60); return r, 'ha' if g > .16 else 'grin', g * (.5 + .5 * p) if g > .16 else 0., (-.25, -.55), 1.25, None, False
    if t < TAP3 - .02: q = ss(TAP2 + .1, CH1 + .25, t); r[HEAD, 1] -= .10 * q; r[HEAD, 0] -= .05 * q; return r, 'flat', 0., (-.92, -.05), 1.25 + .15 * q, -.18, 222.9 < t < 222.97
    if t < TAP4: return r, 'flat', 0., (.95, 0), 1.35, .15, False
    if t < LAST - .04: return r, 'flat', 0., (-.95, 0), 1.35, -.15, False
    return r, 'ha' if laugh5(t) > .10 else 'grin', laugh5(t) * (.35 + .65 * b), (0, -.30), 1.2, 0., None
