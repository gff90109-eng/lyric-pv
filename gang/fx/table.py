# -*- coding: utf-8 -*-
"""餐桌：从头顶看下去，圆桌上三盘菜写着字，一圈手伸过来夹；最后一下鼓，颜色退干净，这桌菜原来是一个骷髅"""
from .base import *
from body import arm
R0 = 9.; IV = rgb('#d6cfbf', '#efe9da', '#fffbf0', '#e2dac8'); COAL_ = rgb('#050406')
PL = [((-3.35, -1.45), 2.62, 3.7, .08), ((0., -5.75), 2.35, 3.3, -.03), ((3.35, -1.45), 2.62, 3.7, -.08)]      # 左眼、额头、右眼：(在哪, 盘子多大, 字多大, 歪多少)
DISH = [(rgb('#ffd800', '#ffb000', '#ffe94a'), K0), (rgb('#f0287e', '#ff5aa0', '#e0107e'), WH), (rgb('#0c9c55', '#14b86a', '#0a7a44'), WH)]
FOOD = [('strawberry_chocolate_cake', PINK, 2.9, (-6.1, -5.0), .4), ('boar', FIRE, 3.6, (6.0, -4.9), 2.2), ('food_apple_01', rgb('#3a0008', '#b00818', '#ff2a20', '#ff8a5a', '#fff0d0'), 1.8, (-7.4, 1.0), 0.), ('croissant', GOLD, 2.4, (7.3, 1.2), .7), ('food_pomegranate_01', rgb('#3a0014', '#a00830', '#ff2a5a', '#ff9ab0'), 1.9, (-2.9, -7.0), 0.), ('diodon', rgb('#0a2018', '#1f7a5a', '#7fe0b0', '#eafff0'), 3.0, (-5.9, 4.0), .9), ('goblet', GOLD, 2.0, (3.0, -7.2), 0.), ('bottle1', WINE, 4.2, (5.9, 4.3), -.7), ('food_apple_01', rgb('#0a3a10', '#2a9a2a', '#9ae04a', '#f0ffc0'), 1.5, (7.9, -1.7), 0.), ('croissant', GOLD, 2.1, (-7.8, -2.0), 1.4)]
def seats(n, first=0):
    """n 个字怎么坐：中间三个在盘子上，前后的竖着排在桌子两边，一边最多四个。first: 头一行歌词有几个字，能整行排在左边就不拆开。返回每个字是盘子 0..2，还是边上 (左 -1 / 右 1, 第几个, 一共几个)"""
    if n <= 3: return [[1], [0, 2], [0, 1, 2]][max(n, 1) - 1][:n]
    a = first if 0 < first <= 4 and 3 <= n - first <= 7 else min((n - 3 + 1) // 2, 4); b = min(n - 3 - a, 4); return [(-1, i, a) for i in range(a)] + [0, 1, 2] + [(1, i, b) for i in range(b)]
@hold
def cloth(C):
    r = rng(101); n = 520; C = rgb(*C); q = np.sqrt((np.arange(n) + .5) / n) * 8.75; a = np.arange(n) * 2.39996; l = r.uniform(.45, 1.1, n); s = np.linspace(-1, 1, 9)[None]; th = a[:, None] + s * (l / (q + 1.2))[:, None]; X, Z = np.cos(th) * q[:, None], np.sin(th) * q[:, None]; Y = .05 * r.random(n)[:, None] + 0 * X; zz = np.linspace(-8.3, 8.3, 13); hw = np.sqrt(8.8 ** 2 - zz ** 2); b = finer(pull_(np.stack([-hw, 0 * zz - .22, zz], 1), np.stack([hw, 0 * zz - .22, zz], 1), .86, seed=102, m=9, face=(0, 1, 0), col=C[0], col2=C[1], h=.08), 9); return cat(b, ink(np.stack([X, Y, Z], -1), (0, 1, 0), r.uniform(.22, .44, n), h=.28, a=any_of(np.concatenate([C[:1], C[:1] * F(.85), C[2:]]), n, r), b=any_of(C, n, r), seed=103, g=.08))
@hold
def plate(R, C, C2=None, seed=0, sz=1.):
    r = rng([seed, 104]); O = []; nr = max(3, int(R / .24))
    for j in range(nr): rr = (j + .55) / nr * R; k = max(3, int(rr * 2.2)); th = (np.arange(k)[:, None] + r.random() + np.linspace(-.10, 1.12, 9)[None]) / k * 6.2832; Y = .06 + .22 * (rr / R) ** 3; O.append(ink(np.stack([np.cos(th) * rr, 0 * th + Y, np.sin(th) * rr * sz], -1), nz(np.stack([-np.cos(th) * .35 * rr / R, 1 + 0 * th, -np.sin(th) * .35 * rr / R], -1)), R / nr * .66, h=.3, a=any_of(C, k, r), b=any_of(C if C2 is None else C2, k, r), seed=seed * 9 + j, g=.05))
    return cat(*O)
@hold
def dumpling(j): r = rng([j, 105]); up = j < 7; m = 7 if up else 6; i = j if up else j - 7; x = (i - (m - 1) / 2) * (.98 if up else .94); z = (4.55 if up else 5.85) - .11 * x * x * (1 if up else .9); K = ball((0, 0, 0), .52, rgb('#ffb020', '#ffd23a', '#ff8a10', '#fff0a0'), 54, j, g=.07); K['P'] = K['P'] * F([.96, .75, 1.22]); return turn(K, rot(r.normal() * .1)[0], (x, .52, z))
@hold
def platter(): K = plate(1., rgb('#0a0508', '#1a0a10', '#2a0810'), rgb('#5a0a14', '#1a0a10'), 9); return turn(new(K, P=K['P'] * F([4.35, 2., 2.05]), w=K['w'] * F(2.7)), None, (0, .05, 5.0))
@hold
def nose(): kw = dict(m=9, face=(0, 1, 0), col=MG, col2=rgb('#ff8ab8'), h=.4); return cat(pull_((-.16, .34, .55), (-.62, .34, 1.95), .40, seed=1, bow=.10, **kw), pull_((.16, .34, .55), (.62, .34, 1.95), .40, seed=2, bow=-.10, **kw), pull_((0, .36, .35), (0, .36, 1.75), .34, seed=3, **kw))
@hold
def shade_():
    """圆桌怎么变成脸：下巴两边是暗的"""
    O = []; r = rng(106)
    for sg in (-1, 1):
        for j in range(15): q = j / 14.; a0 = .28 + .93 * q; o = np.array([math.cos(a0) * 8.9 * sg, .50 + .02 * j, math.sin(a0) * 8.9]); x1 = (5.15 - 1.15 * q ** 1.5) * sg; O.append(pull_(o, (x1 + r.normal() * .12, .50 + .02 * j, o[2] - .35 + .5 * q), .42, seed=int(j * 2 + (sg > 0)), m=9, face=(0, 1, 0), bow=.06 * sg, col=K0, col2=rgb('#1a181e'), h=.3))
    return cat(*O)
@hold
def cracks():
    O = []
    for j, (a, l) in enumerate(((-2.0, 3.6), (-1.05, 3.1), (-1.62, 2.3))):
        r = rng([j, 107]); p = np.array([math.cos(a) * 8.6, .62, math.sin(a) * 8.6]); d = -p * F([1, 0, 1]); d = d / np.linalg.norm(d)
        for k in range(5): q = p + (d + np.array([-d[2], 0, d[0]]) * r.normal() * .75) * l / 5 * r.uniform(.8, 1.2); O.append(pull_(p, q, .20 - .030 * k, seed=j * 9 + k, m=5, face=(0, 1, 0), col=K0, h=.2)); p = q
    return cat(*O)
def drained(K, u, to=None):
    """每一笔褪了多少颜色；to：褪成哪种颜料（默认骨头白）"""
    if np.max(u) <= 0: return K
    u = many(u, len(K['P']))[:, None]; g = lambda c: (F(.42) + F(.62) * np.sqrt(np.clip(c @ F([.3, .55, .15]), 0, 1)))[:, None] * IV[1] if to is None else np.broadcast_to(np.asarray(to, F), c.shape); return new(K, a=K['a'] * (1 - u) + g(K['a']) * u, b=K['b'] * (1 - u) + g(K['b']) * u)
def sucked(K, g, at):
    """字被眼窝吸进去"""
    if g <= 0: return K
    c = mid(K); x, z = c[:, 0] - at[0], c[:, 2] - at[1]; d = np.hypot(x, z) + .05; a = g ** 2 * 5. / (.4 + d * .6); s = 1 - g ** 1.6; co, si = np.cos(a), np.sin(a); n = c * 1.; n[:, 0], n[:, 2] = at[0] + (x * co - z * si) * s, at[1] + (x * si + z * co) * s; v = np.zeros_like(c); v[:, 1] = -a; return each(K, v=v, t=n - c, s=1 - .8 * g)
def table(t0, t1, words=None, turn_=None, foods=None, dishes=None, linen=('#d00a0c', '#7a000c', '#f03018'), bite=True, dive=None, back=(.006, .005, .007, 1.)):
    """turn_: 什么时候露出骷髅（默认离结束 1.8 秒以前的最后一下重鼓）；foods: 桌上摆什么 [(扫描件, 颜色, 多大, (x, z), 朝向)]，只换名字和颜色就行；linen: 桌布的三种颜色；bite: 变成骷髅以后跟着鼓嚼；dive: 从什么时候开始钻进它的左眼（默认不钻）"""
    W = words_(words, t0, t1, 11); n = len(W); T = [t for _, t in W]; LN = [sum(any(abs(q['t0'] - t) < .002 for t in T) for q in l['chars']) for l in C.ly]; SEAT = seats(n, next((x for x in LN if x), 0)); FD = foods or FOOD; DS = [(np.atleast_2d(a), b) for a, b in (dishes or DISH)]; KK = within('kick', t0, t1) or beats(t0, t1); KK = [h for h, p in zip(KK, [-9.] + KK[:-1]) if h - p > .16]
    if turn_ is None: H_ = [h for h in KK if (T[-1] + .35 if T else t0) < h < t1 - 1.8]; turn_ = H_[-1] if H_ else (T[-1] + .5 if T and T[-1] + .5 < t1 - .8 else 1e9)
    X0 = float(turn_); TURNS = [h for h in KK if t0 + .25 < h < X0 + .02][-9:]; TURNS = TURNS if TURNS and abs(TURNS[-1] - X0) < .05 else TURNS + [X0]; BITE = [h for h in snares(X0 + .3, t1)] if bite and X0 < 1e8 else []
    def susan(t): return -math.radians(30.) * sum(1 - (snap(t - h + .05, .13, 2.) if j < len(TURNS) - 1 else spring(t - h + .03, 26., .42)) for j, h in enumerate(TURNS)) if X0 < 1e8 else -math.radians(30.) * sum(1 - snap(t - h + .05, .13, 2.) for h in TURNS[:-1])
    def ebb(K, t, seed=0): c = mid(K); d = np.hypot(c[:, 0], c[:, 2]); r = rng([seed, len(c)]); return np.clip((t - (X0 - .62) - .50 * (1 - d / 9.) - r.random(len(c)) * .07) / .16, 0, 1)
    @hold
    def food(i): nm, C, s, (x, z), a = FD[i]; K = statue(part(nm) if nm in PIECE else nm, C, light=(-.4, .85, .3), seed=i, streak=.28, s=s, k=1.25, lvl=1); R = rot(a)[0] @ (rot(0, 0, 1.45)[0] if nm.startswith('bottle') else rot(0, .55)[0]); return turn(K, R, (x, .30 * s, z))
    @hold
    def on_dish(j): i = SEAT.index(j); (x, z), R, s, a = PL[j]; col = DS[j][1]; Rf, o = frame((x, .42, z), (0, 1, 0), (0, 0, -1)); return turn(finer(glyph(W[i][0], 360 + i, a=col, b=col * F(.75) + F(.05), h=.30, wild=.5, fat=1.2), 13), Rf @ rot(0, 0, a)[0], o, s)
    @hold
    def side(i): sg, j, m = SEAT[i]; st = 6. if m < 4 else 5.0; x, z = 14.4 * sg, (j - (m - 1) / 2) * st; R, o = frame((x, 0, z), (0, 1, 0), (0, 0, -1)); return turn(finer(glyph(W[i][0], 370 + i, a=rgb('#fffaf0'), b=rgb('#cfc8b8'), h=.24, wild=.6, fat=1.12), 9), R @ rot(0, 0, .05 * (-1) ** j)[0], o, 5.4 if m < 4 else 4.7)
    def eater(i, t):
        """一圈筷子：各人踩各人的鼓点伸手"""
        a = [2.36, .78, 3.94, -.80, 1.90, 1.22, 4.40, 5.03][i]; dr = np.array([math.cos(a), 0, math.sin(a)]); mine = KK[i % 4::4]; q, k = last(mine, t) if mine else (9., -1); p = min([h - t for h in mine if h > t] or [9.]); gone = ss(X0 - .05, X0 + .35, t); go = ((math.exp(-q / .24) if k >= 0 else 0.) - .28 * ss(.22, .03, p)) * (1 - gone); slump = ss(X0, X0 + .55, t); off = snap(t - X0, .55, 3.); r = 10.6 - 2.4 * go + 13. * off; H = dr * r + np.array([0, 2.7 - 1.3 * go + 2.5 * slump, 0]); S_ = dr * (21. + 12. * off) + np.array([0, 4.5, 0]) + np.array([-dr[2], 0, dr[0]]) * 3.
        if off > .97: return []
        C1 = [BLOOD, INKY, PINK, MOSS, GOLD, PINK, FIRE, LEMON][i]; A, (at, _) = arm(S_, H, pole=(0, 1, 0), fdir=-dr + np.array([0, -.35, 0]), palm=(0, -1, 0), hand='pinch' if slump < .5 else 'limp', size=23., C=C1, seed=i, light=(-.4, .8, .3), flip=i % 2 == 0, lvl=1); A = new(A, a=A['a'] * F(.62), b=A['b'] * F(.62)); u_ = ss(X0 - .55, X0, t); K = [drained(A, np.full(len(A['P']), u_))]; tip = H - dr * 4.6 + np.array([0, -1.0 - .6 * go, 0]) * (1 - slump) + np.array([0, -.2, 0]); s = np.array([-dr[2], 0, dr[0]])
        for j in (-1, 1): K.append(drained(pull_(np.asarray(at) + dr * 1.6 + s * .30 * j, tip + s * .20 * j * (1 + 2 * (1 - go)), .15, seed=i * 2 + j + 1, m=5, face=(0, 1, 0), col=[RD, WH, YE, RD, WH, YE, WH, RD][i], h=.9), np.array([u_])))
        return K
    def fn(t):
        u = t - t0; H = sorted([t0] + T + ([X0] if X0 < 1e8 else [])); q, i = last(H, t); f = math.exp(-q / .09); kq, _ = last(KK, t); kf = math.exp(-kq / .10); after = t - X0; dead = ss(X0 - .15, X0 + .20, t); TB = rot(susan(t))[0]; K = [lip(R0, .72, MILK, -.1, seed=3, C2=rgb('#cfc9bc', '#f4efe4'))]; cl = cloth(tuple(linen)); K.append(drained(cl, ebb(cl, t))); shut = .55 * max([math.exp(-((t - h) / .13) ** 2) for h in BITE] + [0]) if after > .2 else 0.; ch = -.55 * ss(X0, X0 + .20, t) + shut
        for j, ((x, z), R, s, a) in enumerate(PL):
            pl = turn(plate(R, DS[j][0], None, j), None, (x, 0, z)); w = ebb(pl, t, j); has = j in SEAT; tw = W[SEAT.index(j)][1] if has else -9.; e = t - tw; pop = 1 + .10 * math.exp(-max(e, 0) / .08) * (e > 0); eye_ = j != 1; pl = drained(pl, w * (dead if eye_ else 1.), COAL_ if eye_ else None); K.append(turn(turn(pl, None, (0, 0, 0), 1 + .10 * dead * eye_, at=(x, 0, z)), TB)); x_, _, z_ = TB @ np.array([x, 0, z])
            if has and e > -.05:
                G = writes(on_dish(j), t, tw, .14, .03); g = ss(X0 - .13, X0 + .25, t); G = turn(G, None, (0, .5 * (1 - snap(e + .05, .12, 2.)), 0), pop, at=(x, 0, z)); G = turn(G, None, (x_ - x, 0, z_ - z))
                if g < 1: K.append(sucked(G, g, (x_, z_)))
        for j in range(len(FD)):
            g = ss(X0, X0 + .40, t)
            if g >= 1: continue
            G = food(j); G = turn(drained(G, ebb(G, t, j)), TB, (0, .30 * kf * abs(math.sin(j * 2.3)) * (1 - dead), 0)); c0 = mid(G); K.append(each(G, t=np.stack([0 * c0[:, 0], -(c0[:, 1] + .3) * g ** 2, 0 * c0[:, 0]], 1), s=1 - .6 * g))
        P_ = platter(); K.append(turn(drained(P_, np.full(len(P_['P']), dead), COAL_), TB))
        for j in range(13): D = dumpling(j); lo = j >= 7; K.append(turn(turn(drained(D, np.full(len(D['P']), ss(X0 - .55 + .02 * j, X0 - .05, t))), None, (0, .14 * kf * (1 - dead), (-ch if lo else ch * .15) if after > 0 else 0)), TB))
        N_ = nose(); K.append(turn(drained(N_, np.full(len(N_['P']), dead), COAL_), TB))
        if after > -.10: sh = shade_(); r = rng(7); K.append(grow(sh, np.clip((after + .10 - r.random(len(sh['P'])) * .10) / .16, .001, 1)))
        if after > 0: K.append(grow(cracks(), np.clip((after - .02 - np.tile(np.arange(5), 3) * .05) / .06, .001, 1)))
        for j in range(8): K += eater(j, t)
        for j in range(n):
            if isinstance(SEAT[j], tuple) and t > T[j] - .03: tw = T[j]; K.append(turn(writes(side(j), t, tw, .13, .04), None, (0, 1.6 * math.exp(-max(t - tw, 0) / .05), 0)))
        z_ = ss(dive, t1 - .02, t) ** 2.4 if dive else 0.; sp = snap(u + .03, .34, 3.); E = np.array([-3.35 * z_, (29. + 46 * (1 - sp) - 1.1 * f - (1.2 * ss(X0, X0 + 1.5, t))) * (1 - z_) + 1.0 * z_, .6 * (1 - z_) - 1.45 * z_]); A = np.array([-3.35 * z_, 0, -1.5 * z_]); dim = 1 - .35 * dead
        return dict(cam=shook(rolled(look(E, A, up=(0, 0, -1), fov=44., ap=.02, fd=float(E[1]) - .5), -70 * (1 - sp) + 7 * math.sin(u * 1.1) * (1 - ss(X0 - .65, X0 - .05, t))), shake(t, H, a=.12) + (shake(t, [X0], a=.45) if X0 < 1e8 else 0) + shake(t, KK, a=.05)), lamps=[key((-13., 22., -11.), (0, 0, 0), 2000 * (1 + .5 * f) * dim, 1.0), lamp((9., 26., 8.), to=(0, 0, 0), w=3., h=3., e=5. * dim, mir=0), bar((8., 20., -8.), (0, 0, 0), 1., 7., 4.), bar((-10., 18., 6.), (0, 0, 0), .5, 7., 4.)], ink=K, bg=back, far=(120., 14.), vig=.22, fade=1 - ss(t1 - .16, t1 - .02, t) if dive else 1.)
    return shot(t0, t1, fn)
