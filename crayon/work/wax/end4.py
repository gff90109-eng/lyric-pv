# -*- coding: utf-8 -*-
"""215.86–236.14 秒。沿线追问：半截蓝蜡笔。
215.9 纸团砸在脸上。他从耳朵后头抽出那半截蓝蜡笔。
216.7 沿着一排人跑过去，蜡笔杵在他们身上一路划：人、三次重音、大风吹，全划掉。最后几下抡满整张纸。
221.0 一整页蓝，就剩他。给自己刮一把凳子，坐下。没有人跟他抢了。
225.4 镜头退出来：那一页蓝，就是开头把他涂掉的那一团。一圈人还坐着笑。
229.7 蓝团里伸出一只手，够不着。有个人偷偷把那半截蜡笔拨给他。攥住了。所有人不笑了"""
from g2 import *; import g2; from act import *; from o2 import ringA, MESS, crayon; from o6 import wstool, scr, CREAM
YEL = '#FFD400'; T0E, GO, FIN = 215.86, 216.71, 220.97; SP6, VR = 6.0, 6.0 / BEAT
def fist4(R, p, k, c=RED): R.line([p, np.asarray(p) + [.01, 0]], .30 * k, SK, 1.5); R.line(np.asarray(p) + ell((0, 0), .17 * k, .16 * k), .05 * k, c, 1.2); [R.line([p + np.array([x, -.07]) * k, p + np.array([x + .01, .10]) * k], .04 * k, c, 1.2) for x in (-.06, .05)]
# ---------------- 沿着人墙划过去 ----------------
WHO4 = {0: 13, 1: 5, 2: 2, 3: 15, 4: 0, 5: 8, 6: 12, 7: 1, 8: 4, 9: 11, 10: 6, 11: 14, -1: 3, -2: 10, -3: 7}; WORD = {2.5: '大', 4.5: '风', 6.5: '吹'}
def rx(t): return 1.5 + VR * max(t - GO, 0) * ss(GO - .25, GO + .1, t) if t < 219.3 else 1.5 + VR * (219.3 - GO) + VR * (1 - math.exp(-(t - 219.3) / .25)) * .25
def jump4(t): return max([3.1 * (1 - ((rx(t) - (q * SP6 + .6)) / 3.4) ** 2) for q in (.9, 2.5, 4.5, 6.5) if t > GO] + [0.])
def nib(t):
    """笔尖在哪：胳膊上下抡，人跳起来就划到字上"""
    a = (t - GO) * 2 * math.pi / (BEAT / 3.6); return np.array([rx(t) - .7 + .55 * math.sin(a * .5 + .6), -1.75 + 1.95 * math.sin(a) + jump4(t) + .35 * math.sin(a * .37)])
_tr = {}
def trail(t):
    if not _tr: T = np.arange(GO, 219.62, 1 / 220); _tr['T'], _tr['P'] = T, np.array([nib(q) for q in T])
    return _tr['P'][:max(int(np.searchsorted(_tr['T'], t)), 2)]
BIG = [(219.42, 5.9, 2.3), (219.61, -6.0, -2.3), (219.77, 2.0, 2.4), (220.12, -2.0, -2.3), (220.28, 6.0, -2.3), (220.50, -5.9, 2.4), (220.62, 2.0, -2.3), (220.79, -2.0, 2.4)]
def bigstroke(k):
    """八下，一下涂掉一块（屏幕坐标）"""
    _, X, Y = BIG[k]; r = np.random.default_rng(40 + k); n = 9; a = (.35, -.4, .2, -.25, .45, -.3, .3, -.2)[k]; ca, sa = math.cos(a), math.sin(a); w = np.linspace(-2.5, 2.5, n) * (1 if Y < 0 else -1); q = np.array([(2.25 if i % 2 else -2.25, w[i] + r.normal() * .1) for i in range(n)]); return smooth(np.stack([X + q[:, 0] * ca - q[:, 1] * sa, Y + q[:, 0] * sa + q[:, 1] * ca], 1), 7)
BGS = [bigstroke(k) for k in range(len(BIG))]
def wallrun(R, t):
    e0 = t - T0E; run = t > GO; k = kick(t, .07); lag = ss(219.0, 219.9, t); zin = ss(215.95, 216.25, t) * (1 - ss(216.55, 216.95, t)); z = (.60 + .62 * zin + .10 * ss(216.8, 217.3, t)) * (1 - lag) + .46 * lag + .02 * k; cx = (0.) * (1 - ss(GO - .1, GO + .5, t)) + (rx(t) + 2.2) * ss(GO - .1, GO + .5, t); cx = cx * (1 - lag) + (rx(219.3) - 3.) * lag + (.55 * zin); cy = 1.15 * (1 - zin) - .75 * zin; s = shk(t, .10 + .05 * run) / z; cam = (cx + s[0], cy + s[1], z, .03 * math.sin(t * 17) * run + .02 * k)
    bg = page(R, [(215.0, SKY, .1), (216.19, YEL, .3)], t, cam, SKY); g_ = np.array([(cam[0] - 24, -14), (cam[0] - 24, GYF - .10), (cam[0] + 24, GYF), (cam[0] + 24, -14)]); R.fill(g_, '#FFFFFF', w=.6, gap=.5, pr=1.1, ang=.05, ov=0, seed=.3)
    if t < 216.9:
        for j, (x_, y_, sz) in enumerate(((-5.4, 2.35, 3.9), (-.5, 2.35, 4.5), (4.75, 2.0, 5.2))): han(R, CH(43)[j][0], x_ / .6, 1.15 + y_ / .6, sz / .6, 1, INK, rot=(-.12, .10, -.06)[j], seed=j, wild=1.3)
    else: j = 2; han(R, CH(43)[j][0], 4.75 / .6, 1.15 + 2.0 / .6, 5.2 / .6, 1, INK, rot=-.06, seed=2, wild=1.3)
    for q, ch in WORD.items(): X = q * SP6; han(R, ch, X, 3.5, 6.0, 1, INK, rot=.05 * math.sin(X), seed=3, wild=1.2) if abs(X - cam[0]) < 8 / z + 4 else None
    x0 = rx(t)
    for q, X in ((q, q * SP6) for q in WHO4):
        if abs(X - cam[0]) > 8 / z + 3: continue
        hit = GO + (X - 1.2) / VR + .06 if q >= 0 else 9e9; e = t - hit; r = STAND.copy(); q_ = t * 9 + X * 1.3; fear = ss(hit - .5, hit - .2, t) if q >= 0 else 0.; r[[HL, HR]] = [(-1.0, 1.1 + .5 * math.sin(q_)), (1.0, 1.1 + .5 * math.cos(q_))]; r[[EL, ER]] = [(-.75, .9), (.75, .9)]; r[[HL, HR]] = r[[HL, HR]] * (1 - fear) + np.array([(-.62, 2.3), (.62, 2.3)]) * fear; hop = .22 * abs(math.sin((t - T0_) * math.pi / BEAT + X * .5)); wob = .25 * math.exp(-max(e, 0) / .12) * math.sin(e * 45) if e > 0 else 0.
        P = pose2((X, KY + hop * (1 - fear)), (.06 * math.sin(t * 5 + X) + .22 * fear + wob, 1), KS, r)[0]; V = np.zeros((12, 2)); V[HEAD, 0] = 25 * math.exp(-max(e, 0) / .06) * (e > 0); laugh = .9 * math.exp(-max(t - 215.44, 0) / .5) + .45 * snare(t, .15); lk = (np.clip(x0 - X, -1, 1), -.1); kid(R, P, V, STY[WHO4[q]], KS, 'grin' if not fear > .2 else 'scream', lk, laugh * (1 - fear) + .9 * fear, 0, 1.12 + .25 * fear, stool=False, hs=1.08, who=WHO4[q])
    Q = None
    if run: Q = trail(min(t, 219.60)); R.line(Q, .95, BLUE, 1.3, seed=.8, h=1.3, jit=.01)
    # 他
    S1 = 1.5; hx, V = x0, np.zeros((12, 2))
    if t < GO:
        r = keyed(t, [(215.5, STAND + np.array([[-.10, -.12], [0, -.05]] + [[0, 0]] * 10)), (216.02, _reach()), (216.24, _hold()), (216.55, _aim())], 4.2, .45) + idle(t) * .5; P = put(r, (.6 + .9 * ss(216.4, 216.7, t), KY - .55 - .68 * S1 + .68 * S1), s=S1); lk = (.6, .3) if t < 216.05 else (.75, .55) if t < 216.5 else (1, .1); md = 'flat' if t < 216.42 else 'grin'
        kid(R, P, V, HSTY, S1, md, lk, .5 * math.exp(-max(t - 215.5, 0) / .15), 0, 1.35, stool=False, hs=1.08, turn=.2); sleeves(R, P, S1)
        if t < 216.06: ear(R, P, S1)
        else: h = P[HR]; a = -1.25 - 1.95 * ss(216.42, 216.62, t); stub(R, h - P2(a) * .62 * S1, a, .56 * S1); fist4(R, h, S1)
    elif t < 219.45:
        f = lambda u: gait((rx(u) - 1.5) / (stride(.80, .36) * S1 * .9), g=0., **RUN); P5, V = moving(f, t, k=.7); j = jump4(t); P = put(P5, (x0 + .6, KY - .55 + j), s=S1); n = nib(t); P[HL] = P[CHEST] + (n + [.75, .25] - P[CHEST]) * min(1.35 * S1 / np.linalg.norm(n + [.75, .25] - P[CHEST]), 1); P[EL] = (P[CHEST] + P[HL]) / 2 + [-.12, -.18]; kid(R, P, V * .25, HSTY, S1, 'scream' if snare(t, .2) > .3 or j > 1 else 'grin', (.9, 0), .8, 0, 1.4, stool=False, hs=1.08, turn=.5, toe=1); sleeves(R, P, S1); d = P[HL] - n; a = math.atan2(d[1], d[0]); stub(R, n, a, .52 * S1); fist4(R, P[HL], S1)
    # 一屏一屏地抡：人挂在笔头上飞
    tip = None
    for m, (q, _, _) in enumerate(BIG):
        e = t - q
        if e <= -.01: continue
        nx = (BIG[m + 1][0] if m + 1 < len(BIG) else 220.98) - q; b = min((e + .01) / min(nx * .92, .26), 1); W = BGS[m] / z + [cam[0], cam[1]]; R.line(W, 1.0 / z, BLUE, 1.35, b=b, h=1.0, seed=.2 + .1 * m); i = min(int(b * (len(W) - 1)), len(W) - 1); tip = (W[i], W[i] - W[max(i - 3, 0)] if i else np.array([1., 0]))
    fl4 = ss(220.80, 220.97, t); flood(R, BLUE, fl4, .5, seed=5, w=1.3, pr=1.1, cam=cam) if fl4 > 0 else None
    if tip is not None:
        p, v = tip; v = v / (np.linalg.norm(v) + 1e-6); sz = .92 / z; L = -v; L = P2(math.atan2(L[1], L[0])); r = STAND.copy(); w = t * 26; r[[FL, FR]] = [(-.45 + .3 * math.sin(w), -1.0), (.45 + .3 * math.cos(w), -1.0)]; r[[HL, HR]] = [(-.7, 2.0), (.15, 2.9)]; r[[EL, ER]] = [(-.7, 1.2), (.4, 2.0)]; u = P2(math.atan2(v[1], v[0])); u = nrm2(u * .7 + np.array([0, .75])); P = pose2(p - u * 2.9 * sz + [0, 0], u, sz, r)[0]; kid(R, P, np.zeros((12, 2)), HSTY, sz, 'scream', (v[0], v[1]), .9, 0, 1.4, stool=False, hs=1.08); sleeves(R, P, sz); stub(R, P[HR] - v * .1, math.atan2(-v[1], -v[0]) + .5, .55 * sz); fist4(R, P[HR], sz)
    if t < 217.1: paper(R, t, pst, None, cam, used=True, off=(.14, -.16), sh=.38, blur=.10)                # 纸团掉在脚边
    return cam, bg
def nrm2(v): return v / (np.linalg.norm(v) + 1e-9)
def _reach(): r = STAND.copy(); r[HR] = [.62, 2.55]; r[ER] = [1.02, 1.75]; r[HEAD] = [-.08, 1.98]; return r
def _hold(): r = STAND.copy(); r[HR] = [.98, 1.42]; r[ER] = [.92, .70]; r[HEAD] = [.04, 1.96]; return r
def _aim(): r = STAND.copy(); r[HR] = [1.28, 1.05]; r[ER] = [.80, .70]; r[HEAD] = [.20, 1.90]; r[CHEST] = [.12, 1.08]; r[HIP] = [-.02, .30]; return r
# ---------------- 一整页蓝 220.98–236.14 ----------------
S0 = .165; HM = np.array([-.10, -.42]); Z1 = 8.0; EY = [(-.52, .15), (.32, .15)]; CR0, CR1, CS = np.array([4.80, -.98]), np.array([3.62, -.62]), .88
TAP = [230.15, 230.62, 231.10]; PUSH = 232.05; GRAB = 232.72; UP = 233.42
def hand4(R, p, a, s=1., curl=0., c=RED):
    """从蓝里伸出来的手：手心、四根指头、大拇指。a 指头朝哪"""
    u, v = P2(a), P2(a + math.pi / 2); at = lambda x, y: np.asarray(p) + (u * x + v * y) * s; F = [[at(.05, y * .8), at(.30, y), at(.30 + (.34 - abs(y) * .3) * (1 - curl), y * 1.12 - .12 * curl * np.sign(y + .001)), at(.30 + (.42 - abs(y) * .4) * (1 - curl) - .16 * curl, y * 1.15 - .10 * curl)] for y in (-.24, -.08, .08, .24)] + [[at(-.05, .22), at(.10, .42), at(.26 + .06 * curl, .44 - .24 * curl)]]
    for w, k in ((.19, c), (.11, SK)): [R.line(smooth(q, 4), w * s, k, 1.3, jit=.003) for q in F]; R.line(ell(at(.10, 0), .17 * s, .19 * s, n=12), (.26 if k == SK else .33) * s, k, 1.3)
def alone(R, t):
    zo = ss(225.35, 228.75, t); zo = zo * zo * (3 - 2 * zo) * .5 + zo * .5; pu = ss(229.6, 233.2, t); lz = math.log(Z1) * (1 - zo) + math.log(.86) * zo; z = math.exp(lz) * (1 + .62 * pu); c0 = HM + [.03, .15]; cc = c0 * (1 - zo) + np.array([0, 0.]) * zo + np.array([1.75, -.30]) * pu; cam = (cc[0], cc[1], z, .010 * math.sin(t * .9)); big = z > 4.6
    R.bg = BLUE if big else YEL
    if big: [flood(R, BLUE, 1, an, seed=sd, w=1.3, pr=1.05, cam=cam) for an, sd in ((.25, 5), (1.7, 8))]
    else: flood(R, YEL, 1, .3, seed=4, cam=(cam[0], cam[1], z * .95, 0), pr=1.1); flood(R, YEL, 1, 1.8, seed=6, cam=(cam[0], cam[1], z * .95, 0), pr=1.05, w=1.4)
    stop = ss(UP + .02, UP + .10, t); H = hpos(t)
    # 一圈人：还在笑
    if not big:
        p, d = ringE(); PP = pose(p, d, np.full(16, .92)); lv = .75 * (1 - ss(226, 233, t)) + .12
        for i in range(16):
            P = PP[i].copy(); sh = (1 - stop) * lv; u = nrm2(P[HEAD] - P[ST]); P[HEAD] += u * .10 * math.sin(t * 13 + i * 2.1) * sh + np.array([math.sin(t * 5 + i), 0]) * .05 * (1 - stop); tgt = H if stop > .5 else np.array([0, -.3]); lk = nrm2(tgt - P[HEAD]); md, gp = ('flat', 0.) if stop > .5 else ('grin', max(0, .55 * math.sin(t * 9 + i * 1.7)) * lv)
            if i == 7:                                                  # 她：左右看看，伸手一拨
                a = ss(231.35, 231.95, t); b = ss(PUSH - .10, PUSH + .12, t); c = ss(PUSH + .35, PUSH + .75, t); md, gp = ('flat', 0.) if t > 230.7 else (md, gp); lk = (-.95, .1) if 230.95 < t < 231.25 else (.95, .1) if 231.25 < t < 231.55 else nrm2(CR0 - P[HEAD]) if t < PUSH + .45 else (.6, .9) if t < UP else lk; to = CR0 + [-.55, -.42] + np.array([-1.15, .38]) * b; sh7 = P[CHEST] + [.40, .10]; x7 = a * (1 - c); el7 = sh7 * (1 - x7) + (P[HEAD] + [1.02, .05]) * x7; arm7 = (sh7, el7, sh7 * (1 - x7) + to * x7) if x7 > .05 else None; P[HR] = P[CHEST] + [.3, -.1] if arm7 else P[HR]; P[ER] = P[CHEST] + [.35, 0] if arm7 else P[ER]
            kid(R, P, np.zeros((12, 2)), STY[i], 1., md, lk, gp, 0, 1.10 + .15 * stop, hs=1.05)
            if i == 7 and arm7: q7 = smooth(np.array(arm7), 9); R.line(q7, .23, INK, 1.1, seed=.2); R.line(q7, .17, STY[7][0], 1.25, seed=.4); u7 = nrm2(q7[-1] - q7[-3]); R.line([q7[-1], q7[-1] + u7 * .46], .16, INK, 1.2); R.line([q7[-1], q7[-1] + u7 * .42], .10, STY[7][2], 1.3); R.line(ell(q7[-1], .10, .10, u7, 10), .15, STY[7][2], 1.2)
    # 蓝团
    if not big or z < 5.2: a = np.linspace(0, 2 * math.pi, 40); C_ = MESS.mean(0); R.fill(np.stack([C_[0] + 1.22 * np.cos(a), C_[1] + .98 * np.sin(a)], 1), BLUE, w=.30, gap=.5, pr=1.35, ov=0, ang=.4); wg = 1 + .012 * math.sin(t * 3) + .035 * sum(math.exp(-((t - q) / .05) ** 2) for q in (229.72,)); R.line((MESS - C_) * wg + C_, .24, BLUE, 1.35, seed=.8, h=1.5)
    # 蓝里头的他
    bz = Z1; ev = ss(225.35, 227.6, t)
    if t < 226.9:
        breath = .05 * math.sin(t * 7) * (1 - ss(221, 222.4, t)) + .02 * math.sin(t * 2.2); sat = ss(223.78, 223.90, t); st_p = HM + np.array([.62 * (1 - 0), -.62]) * S0 * 1.0; feet = HM + np.array([-.55, -.68]) * S0
        lk = (0, .1) if t < 221.95 else (-.95, 0) if t < 222.20 else (.95, 0) if t < 222.36 else (.85, -.8) if t < 223.3 else (0, -.5) if t < 224.6 else (0, .05)
        sc = ss(222.35, 222.86, t) * .55 + ss(222.90, 223.06, t) * .45
        if sc > 0: scr4(R, SPd[:85] * S0 * 1.35 + st_p + [0, .05 * S0], CREAM, .075 * S0, sc)
        if t < 223.42:
            w = ss(222.30, 222.36, t) * (1 - ss(223.08, 223.2, t)); r = STAND + idle(t) * .6; r[[HEAD, CHEST], 1] += breath; tipx = (SPd[:85] * 1.35 + [1.17, .73])[min(int(sc * 84), 84)]; r[HR] = r[HR] * (1 - w) + tipx * w; r[ER] = r[ER] * (1 - w) + (r[CHEST] + tipx) / 2 * w + np.array([0, .1]) * w; r[CHEST] += [.14 * w, -.10 * w]; r[HEAD] += [.24 * w, -.16 * w];
            em = ss(221.42, 221.66, t) * (1 - ss(222.2, 222.32, t)); r[[HL, HR]] = r[[HL, HR]] * (1 - em) + np.array([(-.34, .92), (.40, .95)]) * em; r[[EL, ER]] = r[[EL, ER]] * (1 - em) + np.array([(-.68, .45), (.72, .45)]) * em; r[HEAD, 1] -= .10 * em; lk = (0, -.9) if em > .4 and t > 221.6 else lk
            fd = ss(220.97, 221.16, t); ld = .30 * math.exp(-max(t - 221.16, 0) / .09) * math.cos((t - 221.16) * 22) * (t > 221.16); r[[HEAD, CHEST], 1] -= [ld, ld * .7]; P = put(r, HM + np.array([-.55, 0]) * S0, s=S0)
            if fd < 1: an = -1.0 * (1 - fd); c9 = P[HIP].copy(); ro = np.array([[math.cos(an), math.sin(an)], [-math.sin(an), math.cos(an)]]); zz9 = .70 + .30 * fd; P = (P - c9) @ ro.T * zz9 + c9 + np.array([-2.7 * (1 - fd), -.9 * (1 - fd) + 1.3 * math.sin(math.pi * fd)]) / Z1
        else:
            q = ss(223.42, 223.82, t); r = STAND * (1 - q) + sit(1.) * q + idle(t) * .5; r[[HL, HR]] = r[[HL, HR]] * (1 - q) + np.array([(-.30, .42), (.30, .42)]) * q; sq = .22 * math.exp(-max(t - 223.82, 0) / .10) * math.cos((t - 223.82) * 24) * (t > 223.82); r[[HEAD, CHEST], 1] -= sq; base = (HM + np.array([-.55, 0]) * S0) * (1 - q) + (st_p + np.array([0, .30]) * S0) * q + np.array([0, .9 * math.sin(math.pi * q)]) * S0; P = put(r, base, s=S0)
        R.line(ell(P[HEAD], .30 * S0, .30 * S0, n=12), .62 * S0, SK, 1.5); R.line([P[CHEST], P[HIP]], .5 * S0, SK, 1.5)
        kid(R, P, np.zeros((12, 2)), HSTY, S0, 'flat' if t < 224.1 else 'grin' if t < 225.0 else 'flat', lk, 0, 0, 1.3 if ev <= 0 else .2, stool=False, hs=1.08, blink=False if ev > 0 else None); sleeves(R, P, S0)
        globals()['_HE'] = P[HEAD].copy()
        cv_ = ss(225.75, 226.75, t); m_ = (MESS - MESS.mean(0)) * [.20, .30] + HM + [.05, .06]; R.line(m_, .085, BLUE, 1.4, b=cv_, seed=.5, h=1.2) if cv_ > 0 else None
    if ev > 0:                                                          # 只有眼睛没跟着变小
        zq = (math.log(Z1) - lz) / (math.log(Z1) - math.log(.86)); mid = (_HE + np.array([0, .16]) * .67 * S0) * (1 - zq) + np.array([-.08, .15]) * zq
        for k_, x in enumerate((-.38, .38)):
            g_ = Z1 / math.exp(lz); p = mid + np.array([x, 0]) * .67 * S0 * g_ * 1.06; rr = (.24, .30)[k_] * .62 * 1.32 * S0 * g_; bl = any(0 < t - q < .13 for q in (229.2, 231.9)); lk = nrm2(H - p) if t > 229.7 else np.array([0., 0.]); lk = lk if t < 234.9 else np.array([0., 0.])
            if bl: R.line([p + [-rr, 0], p + [rr, 0]], .08, '#FFFFFF', 1.3); continue
            R.fill(ell(p, rr * .95, rr * 1.12, n=18), '#FFFFFF', w=rr * .42, gap=.4, pr=1.35, ov=0); R.line(ell(p, rr * 1.05, rr * 1.2, n=22), .06 * S0, RED, 1.2 * (1 - ss(226., 226.5, t)) + .01) if t < 226.5 else None; q = p + lk * rr * .42; R.line([q, q + [.004, 0]], rr * .66, RED, 1.35)
    # 半截蜡笔，和那只手
    if not big:
        g = ss(GRAB - .02, GRAB + .10, t); pu_ = ss(PUSH - .02, PUSH + .42, t); pu_ = 1 - (1 - pu_) ** 2; cp = CR0 * (1 - pu_) + CR1 * pu_; ca = 2.75 + 6.283 * pu_ * 1. + .06 * math.sin(t * 40) * (0 < pu_ < 1)
        if t <= GRAB: md_ = cp + P2(2.75) * .98 * CS + np.array([0, .55]) * math.sin(math.pi * pu_); stub(R, md_ - P2(ca) * .98 * CS, ca, CS)
        o = np.array([1.05, -.42]); out4 = ss(229.66, 229.95, t)
        if out4 > 0:
            aim = nrm2(H - o); aa = math.atan2(aim[1], aim[0]); up4 = ss(UP - .30, UP + .05, t); ha = aa * (1 - up4) + (math.pi / 2 - .15) * up4; el = (o + H) / 2 + np.array([.10, -.28 - .25 * up4]); A = smooth([o, el, H - P2(ha) * .10], 8)
            if t > GRAB: ang = 2.75 + (ha - aa) * 1.12; cc_ = H + P2(ha) * .22; stub(R, cc_ - P2(ang) * .98 * CS, ang, CS)
            R.line(A, .34, RED, 1.25, seed=.2); R.line(A, .23, SK, 1.35, seed=.4); hand4(R, H, ha, 1.05, curl=ss(GRAB - .10, GRAB + .06, t))
    return cam, BLUE if big else YEL
_HE = HM.copy()
def scr4(R, P, c, w, b): R.line(P, w * 2.1, '#0527B0', .9, b=b, h=.2, jit=.001); R.line(P, w, c, 1.4, b=b, h=.2, jit=.001)
def hpos(t):
    """手在哪：伸出来，摸三下，够不着；蜡笔滚过来，攥住，举起来"""
    o = np.array([1.25, -.45]); a = np.array([1.98, -.52]); x = snap(t - 229.68, 2.2, .7) if t > 229.68 else 0.; p = o + (a - o) * x
    for q, d in zip(TAP, ((.10, -.28), (.32, .10), (.42, -.22))): e = t - q + .18; w = math.sin(math.pi * min(max(e / .36, 0), 1)); p = p + np.array(d) * w + np.array([0, .22]) * math.sin(math.pi * min(max((e + .16) / .2, 0), 1))
    g = ss(PUSH + .30, GRAB, t); p = p * (1 - g) + (CR1 + P2(2.75) * .98 * CS + [-.20, .02]) * g; u = snap(t - UP + .26, 1.9, .62) if t > UP - .26 else 0.; return p + (np.array([2.55, .55]) - p) * u
def end4(R, t): return wallrun(R, t) if t < 220.98 else alone(R, t)
