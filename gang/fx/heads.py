# -*- coding: utf-8 -*-
"""换头：一颗头，每挨一下鼓就碎掉，落回来已经是另一颗。长头发甩得比头慢"""
from .base import *
def heads(t0, t1, hits=None, names=None, cards=None, words=None, small=None, hair_=True, size=2.0, looks=None):
    """hits: 哪几下换头（默认这一段的军鼓）；names: 依次是哪些头；cards: 每一下的底色；words: 要写的字，写在头后面；small: 点头的小拍子（默认底鼓）；looks: {名字: 从暗到亮的颜色}"""
    H = [float(h) for h in (snares(t0, t1) if hits is None else hits)]; KK = within('kick', t0 - 1, t1) if small is None else list(small); N = list(names or HEADS[:7]); B = [np.asarray(b, F) for b in (cards if cards is not None else CARDS)]; W = words_(words, t0, t1, 12) if words is not None else []; LK = looks or {}; pre = not H or H[0] > t0 + .12
    HR = [np.stack([RD, OR, K0]), np.stack([K0, K0, WH]), np.stack([K0, RD, K0]), np.stack([K0, GR, K0, WH]), np.stack([K0, K0, VI]), np.stack([K0, MG, K0]), np.stack([K0, YE, K0])]; RIM = [(1., .1, .06), (1., .95, .9), (1., .2, .1), (.2, 1., .5), (1., .8, .1)]
    nm = lambda i: N[max(i, 0) % len(N)]; face_ = lambda i: who(nm(i), NH, None if nm(i) not in LK else LK[nm(i)]) if nm(i) in LOOKS else other(nm(i), LK.get(nm(i)))
    @hold
    def other(n, C_i): return sort(fit(statue(n, FIRE if C_i is None else C_i, light=(-.5, .58, .75), seed=3, ao=.85, cav=.48, much=.035, spice=np.stack([RD, YE, WH, K0]), lvl=1), NH))
    P = layout(len(W), (6.4, 4.2), 4, seed=4)
    @hold
    def say_(i): x, y, s, a = P[i]; b = B[sum(h <= W[i][1] + .03 for h in H) % len(B)]; lt = float(b @ F([.3, .55, .15])) > .25; return turn(finer(glyph(W[i][0], 70 + i, a=rgb('#0b0a0c') if lt else rgb('#fffaf0'), b=rgb('#c01432') if lt else rgb('#cfc8b8'), h=.3, wild=.7, fat=1.15), 9), rot(0, 0, a)[0], (x, y + .1, -1.75), s)
    def lit_(f, rim_): at = np.zeros(3); return [key((-3.6, 4.2, 5.2), at, 430 * f, .35), lamp((4.2, 1.6, -3.4), to=at, w=.3, h=1.5, e=np.array(rim_) * 110 * f, mir=0, hard=1), lamp((-4.4, .6, -3.), to=at, w=.3, h=1.5, e=np.array(rim_) * 70 * f, mir=0, hard=1), bar((0, 4.6, 2.), at, 3., .25, 6.), bar((-5., .4, 2.5), at, .2, 2.6, 6.)]
    def fn(t):
        q, i = last(H, t) if H else (9., -1); th, f = bang(t, H, small=KK)
        def pose(x): a, g = bang(x, H, small=KK); return head_at(a, (0, .15 - .20 * a, .55 * max(a, 0)), yaw=.16 * math.sin(x * 2.98 + 1), roll=.10 * math.sin(x * 2.98))
        R, o = pose(t); g0 = ss(t0, t0 + .5, t)
        if i < 0 and pre: G0 = face_(0); n = len(G0['P']); r = rng(5); u = np.clip((t - t0 + .1) / .55 * 1.7 - r.random(n) * .7, 0, 1); u = 1 - (1 - u) ** 3; G = each(G0, v=r.normal(size=(n, 3)) * (1 - u)[:, None] * 2.4, t=np.stack([r.normal(size=n) * 2.4, -2.6 - 2. * r.random(n), r.normal(size=n) * 1.5 + 1.], 1) * (1 - u)[:, None], s=.4 + .6 * u)
        else: j = i + 1 if pre else max(i, 0); G = face_(j) if j == 0 else shatter(face_(j - 1), face_(j), q, seed=j, out=1.0)
        j = i + 1 if pre else max(i, 0); E = np.array([.35 * math.sin(t * .9), -.28, 3.65 - .55 * f + .12 * math.sin(t)]); K = [turn(G, R, o, size)]
        if hair_: K.append(hair(pose, t, size, E, HR[j % len(HR)], 380, 1.35, seed=7) if i >= 0 or t > t0 + .45 else None)
        if i >= 0: C_i = LK.get(nm(j), look_of(nm(j))); K.append(pow_((0, .3, .4), q, np.vstack([C_i[2:5], [WH]]), 330, seed=i + 3, s=1., eye=E))
        for m, (_, tw) in enumerate(W):
            e = t - tw
            if e > -.05: G = writes(say_(m), t, tw, .13, .04); K.append(turn(flag(G, t, P[m][0] - .5 * P[m][2], P[m][1], P[m][2], k=.02 + .03 * f, f=8., ph=m), None, (0, 0, .5 * math.exp(-max(e, 0) / .05))))
        b = B[j % len(B)]; cam = look(E, (0, .02, 0), fov=44., ap=.018, fd=3.0); k = -1. if j % 2 else 1.; return dict(cam=shook(rolled(cam, k * 4. * math.exp(-q / .3) if i >= 0 else 0), shake(t, H, a=.07)), lamps=lit_((1. + f) * (g0 if pre and i < 0 else 1.), RIM[j % 5]), ink=K, bg=(*b, .55), far=(60., 12.), vig=.25)
    return shot(t0, t1, fn)
