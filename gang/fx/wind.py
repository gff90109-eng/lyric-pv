# -*- coding: utf-8 -*-
"""风：一张闭着眼的脸，被一阵一阵的风吹走；吹下来的笔触落到旁边，排成正在唱的字"""
from .base import *
def wind(t0, t1, words=None, head='goethe', paints_=None, back=(.80, .79, .755, .55), ink_=(('#0b0a0c', '#c01432'), ('#3a0a14', '#d2483a'), ('#7a3a34', '#d8947c')), leave=True, most=3):
    """head: 谁的脸；paints_: 脸的颜色，从暗到亮；back: 底色（要亮，飞的笔触才看得清）；ink_: 字的颜料，越往后越淡；leave: 结束前风把字也带走"""
    FACE_ = rgb('#120612', '#4a0f45', '#c01432', '#ff4a24', '#ff9d5c', '#ffd9b0', '#fff6e8') if paints_ is None else np.atleast_2d(paints_); SP_ = rgb('#00a878', '#e6d800', '#ff2e88'); SZ, YH, ZW = 3.6, 1.6, .75; W = words_(words, t0, t1, 14); n_ = len(W); T = [t for _, t in W] or beats(t0, t1) or [t0]; m_ = len(T); END = t1
    x = np.linspace(0, 1, m_ + 1); EDGE = np.append(1.9 - 2.9 * x ** .62, -2.4); q = rows(max(n_, 1), most); WD = [(3.72 + a, 1.32 + b, s, c) for a, b, s, c in layout(max(n_, 1), (3.45, 3.9), most, .80, seed=6)]; tl = lambda i: ink_[min(int(i / max(n_, 1) * len(ink_)), len(ink_) - 1)]; GO = [END - .46 + .16 * i / max(n_, 1) for i in range(n_)] if leave else [1e9] * n_
    @hold
    def head_(): s = 1.0 if head in LOOKS or True else 1.; return turn(statue(head, FACE_, light=(-.75, .6, .45), spice=SP_, much=.07, jit=.12, streak=.3, R=rot(LOOKS[head][1] if head in LOOKS else 0.)[0]), None, (0, YH, 0), SZ * s)
    def blow_(K, x0, a, seed=1, dirn=(1., .46, .16), t=0., gone=None, L=2.9, p=1.7):
        """x0 右边的都被带走，越远越散。吹出画面的又从边上重新起飞，所以风不停；挨着边的已经在掀"""
        r = rng(seed); c = mid(K); n = len(c); x = c[:, 0] + r.normal(size=n) * .22; s0 = x - x0; d = nz(np.asarray(dirn, F) + r.normal(size=(n, 3)) * [.10, .20, .26]); f = r.uniform(.6, 2.6, n); V = r.normal(size=(n, 3)); s = np.clip(s0, 0, None); on = s0 > 0; z = None; dx = 0.
        if gone is not None: u = (np.clip(s / L, 0, .97) ** (1 / p) + gone(x) * r.uniform(.75, 1.30, n)) % 1.; u = np.where(on, u, 0.); s = L * u ** p; dx = np.where(on, s - s0, 0.); z = np.where(on, np.clip(.12 + u / .12, 0, 1), 1.)
        Q = d * (a * s ** 1.6 * f)[:, None] + np.stack([dx + 0 * s, .22 * np.sin(s * 2.4 + c[:, 1] * 2. - 5.5 * t) * s, 0 * s], 1); v = V * (np.minimum(s * 1.6, 2.6 + .4 * s))[:, None]
        if gone is not None: e = np.clip(1 + s0 / .75, 0, 1) ** 1.4 * ~on; th = 1.15 * e * (.5 + .5 * np.sin(r.uniform(8., 17., n) * t + r.uniform(0, 6.28, n))); h = np.sqrt(dot(K['P'][:, -1] - c, K['P'][:, -1] - c)); v = v + np.stack([0 * th, -th, .25 * th], 1); Q = Q + np.stack([h * (np.cos(th) - 1), 0 * th, h * np.sin(th) + .02 * e], 1)
        k = (c[:, 0] + Q[:, 0] < 9.) & (np.abs(Q[:, 1]) < 7); return pick(each(K, v, Q, z), k)
    def front(t):
        q, i = last(T, t); f = lambda j, y: EDGE[j] + .30 * y * (EDGE[min(j + 1, m_)] - EDGE[j])
        if i < 0: return EDGE[0]
        d = (T[i + 1] if i < m_ - 1 else END) - T[i]; return f(i, i > 0) + (f(i + 1, ss(.1, max(d, .2), q)) - f(i, i > 0)) * snap(q + .05, .26, 3.) - 1.2 * ss(END - .45, END - .05, t) * leave
    def go(t): return .27 * (t - t0) + sum(.13 * snap(t - k + .04, .32, 3.) for k in T if t > k - .04)
    TT = np.arange(t0 - .05, END + .1, 1 / 120); X_ = np.minimum.accumulate([front(q) for q in TT]) - np.arange(len(TT)) * 1e-7; GG = np.array([go(q) for q in TT])
    def held(t): return lambda x: go(t) - np.interp(-x, -X_, GG)
    @hold
    def let_(i): x, y, s, a = WD[i]; return turn(finer(glyph(W[i][0], 500 + i, a=rgb(tl(i)[0]), b=rgb(tl(i)[1]), h=.30, wild=.7, fat=1.2), 9), rot(0, 0, a)[0], (x, y, ZW), s)
    @hold
    def crumb(i): x, y, s, a = WD[i]; return turn(finer(mosaic(W[i][0], 90, 520 + i, col=rgb(*tl(i), tl(i)[1]), ln=.15, w=.020), 9), rot(0, 0, a)[0], (x, y, ZW + .04), s)
    def flown(i, t):
        """从脸上下来的笔触，脱了风，落成一个字"""
        G = let_(i); n = len(G['P']); r = rng([i, 5]); c = mid(G); u = np.clip((t - T[i] + .20 - .06 * r.random(n)) / .19, 0, 1); x = u ** 1.6
        if x.max() <= 0: return None
        e = max(t - T[i], 0); o = np.stack([EDGE[min(i + 1, m_)] + .6 + .9 * r.random(n), YH + r.uniform(.2, 1.7, n), .8 + .6 * r.random(n)], 1); ph = r.uniform(0, 6.28, n); fl = .05 * np.sin(t * 13 + ph)[:, None] * r.normal(size=(n, 3)) * min(e * 3, 1); G = each(G, v=r.normal(size=(n, 3)) * (2.4 * (1 - x))[:, None] + fl, t=(o - c) * (1 - x)[:, None] + np.stack([0 * x, .5 * x * (1 - x) * 4 * (r.random(n) - .2), 1.0 * x * (1 - x)], 1), s=.45 + .55 * x); G = pick(G, u > 0)
        x_, y_, s_, _ = WD[i]; k = ss(.0, .3, e); lost = max(t - GO[i], 0); G = flag(G, t, x_ - .5 * s_, y_, s_, k=(.045 + .020 * math.exp(-e / .25)) * k * (1 + 3 * min(lost, .4)), f=10.5, ph=i * 1.9); G = blow_(G, x_ + s_ * .62 - 7.0 * lost ** .8, 1.7 + 5. * lost, seed=i + 70, dirn=(1., .55, .05)) if lost else G; return G if len(G['P']) else None
    def shed(i, t):
        """字一直在往下掉一点渣，跟着风走"""
        e = t - T[i] - .10
        if e <= 0: return None
        G = crumb(i); n = len(G['P']); r = rng([i, 6]); v = r.uniform(.45, .85, n); q = r.random(n) + e * v; u = q % 1.; k = (q >= 1) & (t - u / v < GO[i]); f = r.uniform(.6, 1.9, n); Q = nz(np.array([1., .42, .10]) + r.normal(size=(n, 3)) * [.05, .22, .30]) * (4.2 * u ** 2.1 * f)[:, None]; Q[:, 1] += .16 * np.sin(6 * u - 6 * t + r.uniform(0, 6.28, n)) * u; return pick(each(G, r.normal(size=(n, 3)) * (5 * u)[:, None], Q, np.clip(1.25 - u, .1, 1) * np.clip((1 - u) * 7, .02, 1)), k) if k.any() else None
    def fn(t):
        q, i = last(T, t); f = math.exp(-max(q, 0) / .08) if i >= 0 else 0.; b = sum(math.exp(-(t - k) / .30) * math.sin(min((t - k) / .07, 1.57)) for k in T if 0 < t - k < 2.5); H = turn(head_(), rot(.05 * b + .02 * math.sin(t * 2.1), 0, -.085 * b + .02 * math.sin(t * 1.7))[0], (.05 * b, 0, 0), at=(0, YH - 1.7, -.2)); K = [blow_(H, front(t), 1.05 + .35 * math.exp(-max(q, 0) / .2), t=t, gone=held(t))] + [flown(j, t) for j in range(n_) if t > T[j] - .2] + [shed(j, t) for j in range(n_)]
        u = t - t0; pb = 1 - (1 - clamp(u / .85)) ** 3; v = ss(.55, 1., u / (t1 - t0)); E = np.array([.0, 1.55, 3.9]) * (1 - pb) + np.array([1.62 + .05 * u, 1.70 + .03 * math.sin(t), 7.65 - .05 * u]) * pb; A = np.array([-.10, 1.62, 0]) * (1 - pb) + np.array([1.62, 1.44, 0]) * pb; E, A = E + np.array([-.25, .05, -.15]) * v, A; y = (-.16 + .31 * ss(0, 1, u / (t1 - t0))) * pb; d = E - A; E = A + np.array([d[0] * math.cos(y) + d[2] * math.sin(y), d[1], d[2] * math.cos(y) - d[0] * math.sin(y)])
        return dict(cam=shook(rolled(look(E, A, fov=40., ap=.012, fd=float(np.linalg.norm(E - A)) - .9), -9 * (1 - pb) + 1.2 * math.sin(t * 1.3)), shake(t, T, a=.035)), lamps=[lamp((-6., 6.5, 5.), to=(0, 1.5, 0), w=.4, h=.4, e=900. * (1 + .22 * f), mir=0, hard=1), lamp((0., 8., 3.), to=(0, 1, 0), w=5., h=.6, e=5., lit=0), lamp((-7., 2., 2.), to=(0, 1, 0), w=.3, h=4., e=6., lit=0)], ink=K, bg=back, far=(100., 20.), vig=.15)
    return shot(t0, t1, fn)
