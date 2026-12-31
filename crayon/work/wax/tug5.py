# -*- coding: utf-8 -*-
"""65.8–73.62 秒。红线，众人起哄，三次重音。
右边白纸上，妈妈安安静静站着；左边他们的黄色唱一个字压过来一截。中间一根绷直的红线，他一个人往回拽。
唱一个字来一个人，七个人七种拽法。唱到末尾，一个个把脸扭开、眼一闭、鼻子抬得老高，手上却拽得最狠。
每一声重音，妈妈散掉一截；第三声，她站过的地方只剩一个大字。"""
from lib import *; from act import *; from lib import _ml as _ml5; from photo5 import Z_T, C_T, MOMS5, PAP, WAY, MOMP5; from p1 import hermite
C10, C11, C12 = ([c[1] for c in CH(i)] for i in (10, 11, 12))
MH5 = -C_T; MS5 = MOMS5; GY5 = MH5[1] - 2.62 * MS5; YR = -1.80; UU5 = _ml5 / _ml5[-1]
_i = lambda k: float(UU5[min(k * 8, len(UU5) - 1)]); A1, A2 = _i(50), _i(69)                       # 第一声散到肩膀，第二声散到裙摆
CREW5 = [(0, 1.14, 'anchor'), (1, 1.00, 'one'), (6, 1.10, 'two'), (15, .86, 'hang'), (10, 1.10, 'boat'), (3, 1.04, 'one'), (13, 1.12, 'two')]      # 谁、多大、怎么拽
HX5 = [-8.85, -7.42, -6.05, -4.78, -3.42, -2.05, -.62]                       # 唱那个字的时候，脑袋在哪；字就挂在上头
LN5 = {'anchor': .56, 'one': .34, 'two': .46, 'hang': 0., 'boat': .46}
WAY5 = smooth(WAY[-5:] - MOMP5 + MH5, 14)
HK5 = [69.94, 70.28, 70.62, 70.97, 71.31]                                     # 最后那口气：一拍拽一把
SG5 = 1.
def heave(t):
    """这一把使了多大劲；绷着发抖；脸扭开了多少；笑"""
    hv = max([math.exp(-(t - q) / .15) for q in C10[2:] + C11 if t > q] + [(.62 + .09 * n) * math.exp(-(t - q) / .13) for n, q in enumerate(HK5) if t > q] + [0.]); st = ss(69.62, 70.6, t) * (1 - ss(C12[0] - .02, C12[0] + .08, t)); aw = snap(t - C11[4], 3.0, .6) * (t > C11[4]) * (1 - ss(C12[0] - .06, C12[0] + .04, t)); lh = max([math.exp(-(t - q) / .30) for q in C12 if t > q] + [0.]); return hv, st, min(aw, 1.05), lh
def pull5(t):
    """她被扯掉了多少"""
    a = 0.
    for q, v, d in zip(C12, (A1, A2, 1.0), (.40, .40, .22)): a = a + (v - a) * out(q, q + d, t, 1.8)
    return min(max(a, 0), 1)
def body5(kind, ln, dn, t, j):
    """拽的姿势：脸朝右、往左倒。原点在后脚跟"""
    P = np.zeros((12, 2))
    if kind == 'boat':                                                      # 拉纤：背过身，线搭在肩膀上
        l = .30 + ln * .55; P[FL], P[FR] = [-.62, .0], [.42, .0]; hip = np.array([-.30, .94 - dn * .6]); P[HIP] = hip; P[CHEST] = hip + .80 * np.array([-math.sin(l), math.cos(l)]); P[HEAD] = P[CHEST] + .90 * np.array([-math.sin(l * 1.1), math.cos(l * 1.1)]); P[KL], P[KR] = ik(hip, P[FL], .58, .58, -1), ik(hip, P[FR], .62, .62, -1); P[ST] = hip; return P
    if kind == 'hang':                                                      # 小个子：整个人吊在线上
        w = .20 * math.sin(t * 6 + j); P[HEAD] = [-.10 + w * .2, 1.52]; P[CHEST] = [-.18 + w * .5, .76]; P[HIP] = [-.30 + w, .14]; P[KL], P[KR] = [-.02 + w * 1.4, .36], [.14 + w * 1.4, .22]; P[FL], P[FR] = [-.20 + w * 1.8, -.06], [.34 + w * 1.7, -.14]; P[ST] = P[HIP]; return P
    x = 0.; P[FR] = [x + .58, 0.]; P[FL] = [x - .12, 0.]; hip = np.array([x + .30 - math.sin(ln) * 1.02, .06 + math.cos(ln) * 1.02 - dn]); P[HIP] = hip; P[CHEST] = hip + .80 * np.array([-math.sin(ln * 1.1), math.cos(ln * 1.1)]); P[HEAD] = P[CHEST] + .90 * np.array([-math.sin(ln * .55), math.cos(ln * .55)]); P[KR], P[KL] = ik(hip, P[FR], .60, .60, 1), ik(hip, P[FL], .60, .60, 1); P[ST] = hip; return P
def hand5x(t):
    """他的手在哪：先是一路跑过来；唱一个字往左滑一截；最后那一口气被一直拖着走"""
    run = float(hermite(RUN5, t)[0]) if t < RUN5[-1][0] else 2.55
    return run - .30 * snap(t - C10[2], 3.0, .5) * (t > C10[2]) - sum(.12 * snap(t - q, 3.0, .5) for q in C11 if t > q) - sum((.15 + .02 * n) * snap(t - q, 3.0, .5) for n, q in enumerate(HK5) if t > q) - sum(d * snap(t - q, 2.6, .55) for q, d in zip(C12, (.7, .8, 0.)) if t > q)
RUN5 = [(65.70, -12.), (65.86, -8.2), (66.02, -4.4), (66.18, -1.0), (66.33, 1.6), (66.44, 2.55)]
def tilt5(t):
    """每来一个人，整张纸就往他们那头斜一点；最后那几把越斜越陡；线一松，全弹回来"""
    a = 0.
    for n, q in enumerate(C11): a += (.013 + .0022 * n) * snap(t - q + .02, 3.0, .42) * (t > q - .02)
    for n, q in enumerate(HK5): a += (.012 + .002 * n) * snap(t - q + .02, 3.0, .42) * (t > q - .02)
    for q, d in zip(C12, (.075, .065)): a -= d * snap(t - q, 2.8, .40) * (t > q)
    return a * (1 - out(C12[2], C12[2] + .20, t, 3))
def cam5t(t):
    hv, st, aw, lh = heave(t); p = ss(69.75, 71.5, t) * (1 - out(C12[0], C12[0] + .22, t, 3)); e = ss(C12[2] + .02, 73.58, t); tl = tilt5(t); z = (Z_T + .11 * p) * (1 - e) + 1. * e; c = np.array([.55, -.42]) * p + np.array([0, 1.2]) * tl; s = shake(None, t, .022 + .07 * lh + .012 * st, z); return (c[0] + s[0], c[1] + s[1], z, .02 * math.sin(t * 40) * lh + SG5 * tl)
def edge5(t):
    x = -13.5
    for q, v in zip(C10, (-6.2, -3.2, -.35)): x = x + (v - x) * out(q - .02, q + .20, t, 3)
    return x + sum(.24 * out(q, q + .16, t, 3) for q in C11) + sum(d * out(q, q + .20, t, 3) for q, d in zip(C12, (1.1, 1.6, 12.)))
def land5(R, t):
    """他们的黄色，边是撕出来的；黄色里头有一条地"""
    xb = edge5(t); r = np.random.default_rng(9); y = np.linspace(-6.8, 6.8, 17); B = np.stack([xb + .10 * y + r.uniform(-.42, .42, 17), y], 1); L = -13.2
    if xb < L + .3: return
    R.fill(np.vstack([[(L, -6.8)], B, [(L, 6.8)]]), '#FFD400', w=1.05, gap=.5, pr=1.1, ang=.10, seed=.2); R.fill(np.vstack([[(L, -6.8)], B - [.35, 0], [(L, 6.8)]]), '#FFD400', w=1.1, gap=.55, pr=1.05, ang=1.3, seed=.4); hy = -2.0; h = B[B[:, 1] < hy]; h = np.vstack([h, [np.interp(hy, B[:, 1], B[:, 0]) - .05, hy]]); R.fill(np.vstack([[(L, -6.8)], h, [(L, hy)]]), '#FF9A00', w=.7, gap=.45, pr=1.15, ang=.06, seed=.5); R.fill(np.vstack([[(L, -6.8)], h - [.2, 0], [(L, hy)]]), '#FF8A00', w=.6, gap=.6, pr=1., ang=.6, seed=.8)
def crew5(R, t, G, front):
    hv, st, aw, lh = heave(t); fall = snap(t - C12[2] - .05, 2.6, .6) if t > C12[2] + .05 else 0.; yk = sum(d * snap(t - q, 2.6, .55) for q, d in zip(C12, (.55, .6, .5)) if t > q)
    for j, (i, sc, kind) in enumerate(CREW5):
        q = C11[j]; e = t - q
        if e < -.36: continue
        x0 = HX5[j] - body5(kind, LN5[kind], .05, 0, 0)[HEAD][0] * sc; xi = -12.6; u = out(q - .36, q + .01, t, 1.7); x = xi + (x0 - xi) * u + .8 * (hand5x(t) - hand5x(q + .5) if t > q else 0) - yk * .3; run_ = u < .95; ln = LN5[kind] + .26 * hv + .22 * st + .05 * math.sin(t * 31 + j) * st + .20 * lh * (1 - fall); dn = .05 + .14 * hv + .13 * st; T = who_(STY[i])
        if run_: P = gait((x - xi) / (stride(.8, .36) * sc) + j * .3, g=0., **RUN); P[:, 1] += .68; P = P * sc + [x, GY5]; kid(R, P, np.zeros((12, 2)) + [8, 0], STY[i], sc, 'grin', (.9, .1), .4, 0, 1.12, stool=False, hs=1.08, turn=.7, toe=1); continue
        P = body5(kind, ln, dn, t, j) * sc + [x, GY5]
        if kind == 'hang': P += [0, YR - (2.42 * sc + GY5)]
        gx = lambda dx: np.array([P[CHEST][0] + dx * sc, G(P[CHEST][0] + dx * sc)]); hide = ''
        if kind == 'boat': a = P[CHEST] + np.array([-.42, -.10]) * sc; P[HL], P[HR] = a, a + np.array([.16, .16]) * sc; P[EL], P[ER] = P[CHEST] + np.array([-.62, -.46]) * sc, P[CHEST] + np.array([-.10, -.60]) * sc
        elif kind == 'hang': P[HL], P[HR] = gx(-.42), gx(.62); P[EL], P[ER] = P[CHEST] + np.array([-.80, .80]) * sc, P[CHEST] + np.array([.96, .80]) * sc
        elif kind == 'one': P[HR] = gx(.98); P[ER] = ik(P[CHEST], P[HR], .60 * sc, .60 * sc, -1); P[HL] = P[HIP] + np.array([.10, .30]) * sc; P[EL] = P[CHEST] + np.array([-.62, -.42]) * sc; hide = 'L'
        else: P[HL], P[HR] = gx(.72), gx(1.12); P[EL], P[ER] = ik(P[CHEST], P[HL], .60 * sc, .60 * sc, -1), ik(P[CHEST], P[HR], .62 * sc, .62 * sc, -1)
        if kind == 'one' and j == 5 and False: hide = ''
        md, gp, lk, tn, bl = 'grin' if (j % 2 == 0) else 'flat', .30 * hv * (j % 2), (.95, -.05), .55, False
        if kind == 'boat': tn, lk = -.65, (-.9, -.1)
        if aw > .05 and t < C12[0]: P[HEAD] += np.array([-.20 * aw, .10 * aw]) * sc; tn = .55 * (1 - aw) - .62 * aw if kind != 'boat' else -.5; md = 'flat'; gp = 0.; bl = aw > .4; lk = (-.8, .6)
        V = np.zeros((12, 2)); V[HEAD] = [-7 * hv, 0]
        if t > C12[0]: ha = max([math.exp(-(t - q2) / .32) for q2 in C12 if t > q2] or [0]); md, gp, lk, tn, bl = 'grin', .25 + .70 * ha * (1 if (j + sum(t > q2 for q2 in C12)) % 3 else .6), (.8, .25), .35, False; P[HEAD] += np.array([-.12, .16]) * sc * ha
        if fall > 0:                                                        # 线一脱，全仰面翻过去，脚朝天
            f = min(fall, 1.1); d_ = np.zeros((12, 2)); d_[HIP] = [-.75, .22]; d_[CHEST] = [-1.30, .72]; d_[HEAD] = [-1.72, 1.40]; d_[KL], d_[KR] = [-.20, .85], [-.02, .62]; d_[FL], d_[FR] = [.30, 1.35 + .12 * math.sin(t * 15 + j)], [.52, .80 + .12 * math.cos(t * 13 + j)]; d_[EL], d_[ER] = [-1.55, .10], [-.75, .95]; d_[HL], d_[HR] = [-1.30, .30], [-.35, .55]; d_[ST] = d_[HIP]; P = P * (1 - f) + (d_ * sc + [x - .25, GY5]) * f; P[:, 1] = np.maximum(P[:, 1], GY5); hide = ''
        kid(R, P, V, STY[i], sc, md, lk, gp, 0, 1.12, stool=False, hs=1.08, turn=tn, toe=1 if kind != 'boat' else -1, blink=bl or None, hide=hide, fist='' if fall > .3 else 'LR')
        if 0 < e < .35: crumbs(R, np.array([x + .4, GY5 + .15]), e, 1.6, '#FFFFFF', j)
def me5t(R, t, G, a):
    """他：两只手攥着线，脚跟蹬着地，整个人往妈妈那边倒。一个字被拖过去一截"""
    hv, st, aw, lh = heave(t); sc = 1.26; hx = hand5x(t); tr = .03 * math.sin(t * 43) * (st + .5 * hv); ln = .52 - .16 * hv + .14 * st - .22 * lh * (t > C12[0]); dn = .10 + .10 * st; P = body5('two', ln, dn, t, 7) * [-1, 1] * sc; P = P[[HEAD, CHEST, HIP, ER, HR, EL, HL, KR, FR, KL, FL, ST]] if False else P; o = np.array([hx + 1.62 - .20 * hv, GY5]); P = P + o + [tr, 0]; P[HL], P[HR] = np.array([hx, G(hx)]), np.array([hx + .40, G(hx + .40)]); P[EL], P[ER] = ik(P[CHEST], P[HL], .62 * sc, .62 * sc, 1), ik(P[CHEST], P[HR], .60 * sc, .60 * sc, 1)
    if t < 66.50:                                                           # 黄色追在脚后跟上，他沿着线往妈妈那儿跑
        k = ss(66.40, 66.50, t); g = gait(hx / (stride(.8, .36) * sc) * 1. + .2, g=0., **RUN); g[:, 1] += .68; g = g * sc + [hx + .1, GY5]; g[HR] = [hx + .95, G(hx + .95)]; g[ER] = ik(g[CHEST], g[HR], .6 * sc, .6 * sc, -1); P = g * (1 - k) + P * k
        if k < .6: V = np.zeros((12, 2)) + [10, 0]; kid(R, P, V, HSTY, sc, 'scream', (.95, .3) if (t * 3.2) % 1 < .6 else (-.9, .1), .55, 0, 1.4, stool=False, hs=1.10, turn=.6 if (t * 3.2) % 1 < .6 else -.3, toe=1, blink=False, fist='R'); return P
    V = np.zeros((12, 2)); V[HEAD] = [-13 * hv, 0]; md, gp, lk, tn, ey = 'scream', .22 + .40 * hv + .35 * st, (-.9, .05), -.55, 1.30 + .15 * st
    if st > .3: lk = (.9, .75) if (t * 1.7) % 2 < 1.1 else (-.9, .1); tn = .45 if lk[0] > 0 else -.5                         # 回头看妈妈
    if t > C12[0]: lk, tn, gp, ey = (.9, .8), .5, .55 + .4 * lh, 1.5
    if t > C12[2] + .02:                                                    # 线脱了，他被甩起来（接 one.him 73.6）
        q = ss(C12[2] + .02, 73.56, t); r = STAND.copy(); r[[HL, HR]] = [(-.60, 2.5), (.62, 2.6)]; r[[EL, ER]] = [(-.75, 1.7), (.75, 1.7)]; w = 73.55 * 21; r[[FL, FR]] = [(-.45 * math.sin(w), -.68 + .3 * max(math.cos(w), 0)), (.45 * math.sin(w), -.68 + .3 * max(-math.cos(w), 0))]; an = -.52 * (1 - q) + (.9) * q; s2 = sc * (1 - q) + .95 * q; b = np.array([hx + 2.1, GY5 + 1.35]) * (1 - q) + np.array([2.0, -1.4]) * q + np.array([0, 1.5]) * math.sin(math.pi * q); P2_ = put(r, b, (math.sin(an), math.cos(an)), s2); k = ss(0, .10, t - C12[2] - .02); P = P * (1 - k) + P2_ * k; sc = s2; md, gp, lk, tn = 'scream', .8 * (1 - q), (.6, -.4), .2; V[HEAD] = [0, -9 * (1 - q)]; md = 'grin' if q > .9 else md; gp = 0 if q > .9 else gp
    kid(R, P, V, HSTY, sc, md, lk, gp, 0, ey, stool=False, hs=1.10, turn=tn, toe=-1, blink=False, fist='LR'); return P
def mum5(R, t, a):
    """妈妈。她不拽，也不喊，就站着，手没松"""
    hv, st, aw, lh = heave(t); tr = .03 * math.sin(t * 43) * (st + .5 * hv); mh = MH5 + np.array([-.16 * hv - .20 * st + tr, tr * .6]); q = MOM.copy(); k = ss(70.4, 71.5, t); m = 40; L = np.linspace(0, 1, m)[:, None]; q[:m] = q[:m] * (1 - k) + (np.array([-.62, -.10]) * (1 - L) + q[m] * L) * k; q = q * MS5 + mh; hg = np.maximum(q[:, 1] - mh[1], 0); q[:, 0] += -hg * (.16 * st + .11 * hv + .05 * lh + .5 * tilt5(t)); u = UU5; q[:, 0] += .02 * np.sin(np.arange(len(q)) * .11 + t * 26) * (st + lh); w_ = np.exp(-np.maximum(u - a, 0) / .035) * (.10 * min(a * 20, 1) + .22 * lh); q = q + np.stack([np.sin(u * 260 + t * 60), np.cos(u * 230 + t * 52)], 1) * w_[:, None]; return q, mh
def tug5(R, t):
    cam = cam5t(t); R.bg = PAP; page(R, [], t, cam, PAP); land5(R, t); R.bg = '#FFD400'; a = pull5(t); hv, st, aw, lh = heave(t); hx = hand5x(t); q, mh = mum5(R, t, a); k = UU5 >= a; q_ = q[k]; pt = q_[0] if len(q_) else q[-1]
    # 绷直的线：他们那头 → 他手里 → 妈妈手里
    yl = YR - .16; wob = (.012 + .05 * st + .05 * hv + .12 * lh); G = lambda x: YR + (yl - YR) * (hx - x) / (hx + 11.) + wob * math.sin(x * 2.3 + t * 47) * min(max(hx - x, 0) * .4, 1) - .10 * (1 - max(hv, st)) * math.sin(math.pi * min(max((hx - x) / (hx + 11.), 0), 1))
    on = ss(C10[2] - .10, C10[2] + .04, t); fall = t > C12[2] + .05
    # 字：红线；众人起哄，一个字挂在一个人头上
    for j, (ch, q0, b) in enumerate(CH(10) + CH(11)):
        if t < q0 - .02 or t > C12[0] + .04: continue
        e = t - q0; x, y, sz = (-8.45 + 2.45 * j, 3.55, 2.75) if j < 3 else (HX5[j - 3] + .10, .62 + .10 * math.sin(j * 2.2), 1.62); g = ss(C12[0] - .02, C12[0] + .04, t); pz_ = ss(69.75, 71.5, t) * (1 - out(C12[0], C12[0] + .22, t, 3)); kz = Z_T / (Z_T + .11 * pz_); x = .55 * pz_ + x * kz; y = (-.42 * pz_ + y * kz) if j < 3 else y + .04 * pz_; sz = sz * (kz if j < 3 else 1 - .10 * pz_); tl5 = tilt5(t); x += (4.2 if j < 3 else 1.2) * tl5; han(R, ch, x, y + .03 * math.sin(t * 8 + j), sz * (1 + .35 * math.exp(-max(e - .1, 0) / .055) * (e > .1)) * (1 - g * .5), min((e + .02) / .13, 1), INK, rot=.07 * math.sin(j * 2.2), seed=3, wt=.112)
    for j, (x, y, sz) in enumerate(((-7.0, 2.9, 4.2), (-2.3, 2.9, 4.8), (4.2, 1.25, 6.6))):
        if t > C12[j] - .02: e = t - C12[j]; z_ = 1 - .16 * ss(C12[2] + .02, 73.58, t); han(R, CH(12)[j][0], x * z_, y * z_, sz * z_ * (1 + .35 * math.exp(-max(e - .08, 0) / .06) * (e > .08)), min((e + .02) / .10, 1), INK, rot=(-.10, .08, -.05)[j] + .03 * math.sin(t * 30) * lh, seed=3 + j, wild=1., wt=.125)
    if len(q_) > 2 and a < .995: R.line(q_, .165, RED, 1.2, jit=.010, seed=.31, h=1.25)
    X = np.linspace(-11.5, hx, 60); left = np.stack([X, [G(x) for x in X]], 1)
    if on < 1:
        W5 = WAY5[(WAY5[:, 0] > -14)]; full = W5 + (np.stack([W5[:, 0], [G(x) for x in W5[:, 0]]], 1) - W5) * on; R.line(full, .165, RED, 1.25, seed=.31, h=1.25)
    elif not fall: R.line(left, .165, RED, 1.25, seed=.31, h=1.25); P0 = np.array([hx, G(hx)]); u = np.linspace(0, 1, 26)[:, None]; tgt = pt if a > 0 else q[0]; d = tgt - P0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6); R.line(P0 + d * u + n * np.sin(u * 9 + t * 30) * (.015 + .14 * lh + .02 * st) * np.sin(u * np.pi) + np.array([0, -.55 * (1 - on)]) * np.sin(u * np.pi), .165, RED, 1.25, seed=.33, h=1.25)
    crew5(R, t, G, False); n0 = len(R.S); P = me5t(R, t, G, a)
    if fall:                                                                # 线在他身后甩过去，落成下一段的跳绳（one.line1）
        import one; e = t - C12[2] - .05; A = R.S[n0:]; del R.S[n0:]; h = (P[HL] + P[HR]) / 2; x = np.linspace(-11, 11, 90); f = ss(73.40, 73.60, t); w = np.stack([x, h[1] + (np.sin((x - h[0]) * .9 + t * 34) * max(1.2 - e * 2.5, .1) * np.minimum(np.abs(x - h[0]) * .25, 1)) - .035 * (x - h[0]) ** 2 * min(e * 5, 1)], 1); L1 = one.line1(73.60)[np.linspace(0, one.N1 - 1, 90).astype(int)]; w = w * (1 - f) + L1 * f; R.line(w, .165 + .03 * f, RED, 1.25, seed=.31); R.S += A
    for j, q0 in enumerate(C11 + C10[2:] + HK5): e = t - q0; crumbs(R, np.array([hand5x(q0) + 1.0, GY5 + .1]), e, 1.5, '#FF8A00' if edge5(t) < hand5x(t) + .8 else '#FFFFFF', j + 20) if 0 < e < .35 else None
    return cam, PAP if t < C12[2] + .1 else '#FFD400'
def after5(R, t):
    """接到跳绳那一下：笑倒的人往左下滑走，三个“哈”往上飞"""
    e = t - 73.62
    if e < 0 or e > .40: return
    n0 = len(R.S); crew5(R, 73.62, lambda x: YR, False); A = R.S[n0:]; del R.S[n0:]; d = np.array([-34 * e * e - 6 * e, -8 * e * e], np.float32); [a.__setitem__((slice(None), slice(0, 4)), a[:, 0:4] + np.tile(d, 2)) for a in A]; R.S += A
    for j, (x, y, sz) in enumerate(((-7.0, 2.9, 4.2), (-2.3, 2.9, 4.8), (4.2, 1.25, 6.6))): u = max(e - .03 * (2 - j), 0); han(R, CH(12)[j][0], x * .84 + (j - 1) * 14 * u * u, y * .84 + 70 * u * u, sz * .84, 1, INK, rot=(-.10, .08, -.05)[j] + (j - 1) * 3 * u, seed=3 + j, wild=1., wt=.125)
