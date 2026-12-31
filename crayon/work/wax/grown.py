# -*- coding: utf-8 -*-
"""长大：同一群小孩。7–12 自己的衣服，13–18 校服，19–22 染头发，23 起黑西装，领带是小时候衣服的颜色；再往后胡子、肚子、秃"""
from o2 import *
def tall(g):
    """站着的骨架，g 0 小孩 1 大人"""
    a = STAND.copy(); b = np.array([[0, 2.62], [0, 1.72], [0, .60], [-.62, 1.22], [-.62, .62], [.62, 1.22], [.62, .62], [-.22, -.20], [-.26, -1.05], [.22, -.20], [.26, -1.05], [0, 0.]]); return a * (1 - g) + b * g
def sit(g): b = np.array([[0, 2.5], [0, 1.62], [0, .40], [-.66, 1.12], [-.5, .52], [.66, 1.12], [.5, .52], [-.44, .20], [-.46, -.62], [.44, .20], [.46, -.62], [0, 0.]]); return REST * (1 - g) + b * g
GIRL = [STY[i][4] in (1, 4) for i in range(16)]; DYE = ('#FF2E63', '#FFE100', '#00B8D9', '#FF7A00', '#7BD100', '#B026FF'); TIE = [STY[i][0] for i in range(16)]
def wear(i, age):
    a, b, sk, hc, hk, ink = STY[i]
    if age < 13: return STY[i]
    if age < 19: return ('#FFFFFF', '#1B6BFF', sk, INK, hk, ink)
    if age < 23: return (DYE[(i * 5 + 3) % 6], INK, sk, DYE[i % 6], (hk + 0) if hk else 0, ink)
    if age < 60: return (INK, INK, sk, INK if age < 50 else '#FFFFFF', (7 if age >= 29 and i in (3, 8, 12) else 6 if age >= 31 and i % 3 == 0 and not GIRL[i] else hk), ink)
    return ('#B9A6FF' if i % 2 else '#FFB3A8', '#7A6BC8', sk, '#FFFFFF', 7 if GIRL[i] else 6, ink)
def dress(R, P, i, age, s=1., hs=1.08, sw=0., gape=0., hero=False, stub='#C80F26'):
    """画完小人再往上添的东西。sw 领带甩多少"""
    u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-6); v = np.array([u[1], -u[0]]); r = .62 * s * hs; at = lambda x, y: P[HEAD] + (v * x + u * y) * r; b = P[CHEST] - P[HIP]; bl = np.linalg.norm(b) + 1e-6; b = b / bl; n = np.array([b[1], -b[0]]); w = .085 * s; tn = lambda x, y: P[HIP] + b * bl * y + n * x * s
    if age >= 29 and not hero and not GIRL[i]:                          # 肚子
        q = min((age - 28) / 5, 1) * (.75 + .35 * ((i * 7) % 5) / 4); c = tn(0, .36); E_ = ell(c, .50 * q * s, .44 * q * s, b, 20); R.fill(E_, INK if age < 60 else wear(i, age)[0], w=w * 1.4, gap=.5, pr=1.05, ov=0)
    if 23 <= age < 60 and not hero:
        R.fill(np.array([tn(-.17, 1.02), tn(.17, 1.02), tn(0, .50)]), '#FFFFFF', w=w * 1.2, gap=.45, pr=1.2, ov=0)
        if GIRL[i]: [R.line([tn(x, y), tn(x + .01, y)], w * 1.9, '#FFF6D0', 1.3) for x, y in ((-.18, .98), (-.09, .88), (0, .84), (.09, .88), (.18, .98))]
        else: a = np.array([tn(0, 1.0), tn(0, .92), tn(sw * .5, .55), tn(sw, .10)]); R.line(smooth(a, 5), [w * 1.2, w * 1.9, w * 2.7, w * 3.0], TIE[i], 1.25, h=1.2); R.line([a[0], a[1]], w * 2.7, TIE[i], 1.3)
    if hero:
        if age >= 23: q = R.rng; [R.line([p0, p0 + u * .05 * s], w * .55, stub, 1.) for p0 in [at(x, y) for x, y in ((-.5, -.55), (-.36, -.68), (-.2, -.78), (0, -.82), (.2, -.78), (.36, -.68), (.5, -.55), (-.28, -.24), (0, -.22), (.28, -.24))]]
        return
    if age >= 12 and i % 5 in (1, 3) or age >= 60:                      # 眼镜
        for x in (-.38, .38): ring(R, ell(at(x, .16), .34 * r, .32 * r, u, 16), w * 1.05, INK, 1, .01 * s)
        R.line([at(-.05, .2), at(.05, .2)], w, INK, 1.1)
    if age >= 26 and not GIRL[i] and i % 3 != 1:
        c = INK if age < 60 else '#FFFFFF'; q = [at(-.52, -.30), at(-.28, -.13), at(0, -.19), at(.28, -.13), at(.52, -.30)]; R.line(smooth(np.array(q), 4), w * 2.3, c, 1.2, taper=.25, h=1.2)
    if age >= 60 and not GIRL[i]:                                       # 白胡子拖到肚子
        for x in (-.4, -.2, 0, .2, .4): R.line(smooth([at(x, -.62), at(x * 1.1 + sw * .3, -1.3), at(x * .6 + sw, -2.1)], 4), w * 2.1, '#FFFFFF', 1.2, jit=.02 * s)
    if age >= 23 and GIRL[i]: R.line(smooth([at(-.20, -.30), at(-.08, -.24), at(0, -.28), at(.08, -.24), at(.20, -.30)], 3), w * 1.4, '#FF1F4B', 1.2); [R.line([at(x, -.15), at(x, -.2)], w * 2.1, '#FFE100', 1.3) for x in (-1.02, 1.02)]
def man(R, P, V, i, age, s=1., mood='grin', look=(0, 0), gape=0., puff=0., eye=1., stool=False, hs=1.08, sw=None):
    """第 i 个人在 age 岁"""
    kid(R, P, V, wear(i, age), s, mood, look, gape, puff, eye, stool=stool, hs=hs, who=i); dress(R, P, i, age, s, hs, V[HEAD, 0] * -.03 if sw is None else sw, gape)
def bawl(R, c, u, r, sk, op, t, ink=INK, mouth='#E3182D', w=.12, tears=True):
    """嚎：两道弯眼，一张大嘴（脸已经画好）"""
    u = np.asarray(u, float); v = np.array([u[1], -u[0]]); at = lambda x, y: np.asarray(c) + (v * x + u * y) * r
    for x in (-.40, .40): R.line(smooth([at(x - .22, .16), at(x - .09, .32), at(x + .09, .32), at(x + .22, .16)], 5), w * 1.15, ink, 1.25, jit=.012 * r)
    M = ell(at(0, -.36 - .06 * op), r * (.24 + .22 * op), r * (.08 + .40 * op), u, 24); R.fill(M, mouth, w=w * 1.5, gap=.42, pr=1.3, ov=0); R.fill(ell(at(0, -.46 - .30 * op), r * .20 * op, r * .13 * op, u, 12), '#FF7A9A', w=w, gap=.45, pr=1.1, ov=0) if op > .3 else None; ring(R, M, w, ink, 2, .015 * r)
    if op > .3: [R.line([at(x, -.32 + .30 * op - abs(x) * .3), at(x, -.32 + .19 * op - abs(x) * .3)], w * 1.5, '#FFFFFF', 1.3) for x in (-.18, -.06, .06, .18)]
# ---------- 数字和“岁”，手写 ----------
_a = np.linspace(0, 2 * np.pi, 17); _o = lambda cx, cy, a, b, p=0., q=1.: [(cx + a * math.sin(x), cy + b * math.cos(x)) for x in 2 * np.pi * np.linspace(p, q, 15)]
DIG = {'0': [_o(0, 0, -.27, .42)], '1': [[(-.16, .28), (.03, .44), (.03, -.44)]], '2': [[(-.24, .24), (-.12, .42), (.12, .42), (.23, .24), (.12, 0), (-.26, -.42), (.28, -.42)]], '3': [[(-.22, .36), (.02, .44), (.22, .26), (.02, .04), (.26, -.18), (.04, -.44), (-.25, -.32)]], '4': [[(.06, .44), (-.28, -.12), (.30, -.12)], [(.10, .14), (.10, -.46)]], '5': [[(.24, .42), (-.18, .42), (-.22, .04), (.06, .10), (.26, -.14), (.06, -.44), (-.25, -.34)]], '6': [[(.18, .42), (-.14, .18), (-.26, -.16), (-.02, -.44), (.25, -.20), (.04, .02), (-.24, -.12)]], '7': [[(-.26, .42), (.27, .42), (-.04, -.45)]], '8': [[(.16, .30), (-.02, .44), (-.20, .26), (0, .04), (.23, -.20), (0, -.44), (-.24, -.20), (0, .04), (.19, .24), (.16, .32)]], '9': [[(.22, .20), (.02, .43), (-.22, .20), (-.02, -.02), (.22, .18), (.18, -.14), (-.02, -.45)]]}
SUI = [[(0, .46), (0, .16)], [(-.30, .36), (-.30, .13), (.30, .13)], [(.31, .37), (.30, .12)], [(-.06, .06), (-.16, -.12), (-.34, -.26)], [(-.10, -.07), (.24, -.05), (.08, -.32), (-.26, -.48)], [(-.10, -.18), (.04, -.27)]]
def num(R, q, x, y, size, p=1., c='#FFFFFF', under=INK, w=.13, uw=.215, sui=.0, rot=0.):
    """写一个岁数。sui>0 时后面跟个“岁”"""
    S = []; n = len(q); W_n = .66
    for i, d in enumerate(q): S += [(np.array(m) + [(i - (n - 1) / 2) * W_n, 0]) * size + [x, y] for m in DIG[d]]
    if sui: S += [np.array(m) * size * sui + [x + ((n / 2) * W_n + .42 * sui + .02) * size, y - .14 * size] for m in SUI]
    cr, sr = math.cos(rot), math.sin(rot); S = [((m if len(m) == 2 else smooth(m, 4)) - [x, y]) @ np.array([[cr, sr], [-sr, cr]]) + [x, y] for m in S]; L = np.array([np.linalg.norm(np.diff(m, axis=0), axis=1).sum() for m in S]); e = np.concatenate([[0], np.cumsum(L)]) / L.sum()
    c = ink_on(R, c)
    for m, a, b in zip(S, e[:-1], e[1:]):
        if p > a: k = min((p - a) / (b - a), 1); R.line(m, .115 * size, c, 1.15, jit=.006 * size, b=k, h=.9); R.line(m + R.rng.normal(size=2) * .018 * size, .08 * size, c, 1.2, jit=.009 * size, b=k)
