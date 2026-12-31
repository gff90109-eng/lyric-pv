# -*- coding: utf-8 -*-
"""缸沿：一口大缸，唱一个字，缸沿上就站一个人，字立在他头顶。可以让他们最后一起往里跳"""
from .base import *
def rim(t0, t1, words=None, cast=('horsehead', 'lion_head', 'skull2', 'bull_head', 'Television_01', 'horned', 'david', 'goethe'), body=None, paint=('#eee8dc', '#a8a296'), jump=None, inner=None, clip='ready_low_1', size=3.0, back=(.004, .004, .005, 1.)):
    """words: 见 base.words_；cast: 谁站上去（扫描件的名字，轮着来）；body: 人的颜色，从暗到亮，一套或几套；paint: 字的颜料和里面的条纹；jump: 几秒的时候一起往缸里跳；inner: 缸壁的颜色"""
    R0, H0 = 9., 15.5; W = words_(words, t0, t1, 24); T = [t for _, t in W] or [t0]; n = len(W); st = .33 if n <= 6 else .30; phi = [-math.pi / 2 + st * (i - (n - 1) / 2) for i in range(max(n, 1))]
    PLAST = rgb('#050506', '#17161a', '#4a484e', '#a19d98', '#e6e1d6', '#ffffff'); B = [PLAST] if body is None else list(body) if isinstance(body, (list, tuple)) else [body]; IN = rgb('#d8d2c6', '#efe9de', '#c4beb2', '#8f8b84') if inner is None else np.atleast_2d(inner); IN2 = rgb('#8a8680', '#cfcabd', '#f6f2e8', '#2a282c', '#0d0c10') if inner is None else np.concatenate([IN * F(.55), np.minimum(IN * F(1.3), .97), rgb('#2a282c', '#0d0c10')])
    @hold
    def pot(): return coil(R0 * .955, H0, 15, IN, -1, 8, 5, C2=IN2, h=.45), cat(lip(R0, .66, rgb('#e8e2d6', '#f4efe4', '#d6d0c4'), H0, seed=3, C2=rgb('#a9a398', '#cfc9bc', '#f4efe4')), runs(R0, H0, rgb('#e8e2d6', '#cfc9bc'), 64, 4, l=(.03, .30)))
    @hold
    def call(i): return turn(finer(glyph(W[i][0], 11 + i, a=rgb(paint[0]), b=rgb(paint[1]), h=.24, wild=.7), 9), turn_to(phi[i]), tuple(stands(R0 + .5, phi[i], H0 + 5.0)), 2.55)
    def turn_to(p): return rot(math.atan2(-math.cos(p), -math.sin(p)))[0]
    lo, hi = (phi[0] + 2.5 * st, phi[-1] - 2.5 * st) if n > 6 else (1., 0.); far_ = min(max(n - 4, 0), 3) * .95; mid_ = lambda p: float(np.clip(p, lo, hi)) if hi > lo else (phi[0] + phi[-1]) / 2; PS = [(T[0] - .2, np.array([mid_(phi[0])]))] + [(t + .12, np.array([mid_(p)])) for t, p in zip(T, phi)]; PS = [k for j, k in enumerate(PS) if j == 0 or k[0] > PS[j - 1][0] + .02]; x0 = (phi[0] - mid_(phi[0])) * R0 * .85; te = max(T[-1], t0 + .8); J = float(jump) if jump else 1e9
    def fn(t):
        psi = float(path(t, PS)[0]) if len(PS) > 1 else mid_(phi[0]); o, s = np.array([math.cos(psi), 0, math.sin(psi)]), np.array([-math.sin(psi), 0, math.cos(psi)]); K = list(pot()); L = []; q, k = last(T, t); k = max(k, 0); qj = t - J; sq = ss(J - .26, J - .05, t)
        for i in range(n):
            qq = t - T[i]
            if qq < -.02 or abs(phi[i] - psi) > 1.05: continue
            f = (.85 + 1.5 * math.exp(-max(qq, 0) / .06)) / (1 + .34 * min(k, 5)); y = (1 - spring(qq + .02, 30., .55)) * 1.5; r = rng([i, 9]); G = call(i)
            if qj > 0: m = len(G['P']); G = each(G, v=r.normal(size=(m, 3)) * qj * 5, t=np.array([0, 1., 0]) * (6 * qj - 16 * qj * qj) + r.normal(size=(m, 3)) * qj * 3.)
            K.append(each(G, t=(0, y, 0)) if y else G); C_i = B[i % len(B)]
            at = stands(R0, phi[i], H0 + .60); inn = -np.array([math.cos(phi[i]), 0, math.sin(phi[i])])
            if qj <= 0: K.append(fig(clip if sq <= 0 else 'ready_jump_1', 1.55 + min(qq, 1.) * .9 if sq <= 0 else .55 + .5 * sq, at - [0, .35 * sq, 0], size, C_i, cast[i % len(cast)], yaw=faces(phi[i], -1), seed=i, hs=1.65))
            else: v = 7. + 4. * r.random(); K.append(fig(['jump_fwd_1', 'jump_up_1', 'flip_front_1', 'leap_run_1'][i % 4], [1.30, 1.15, .84, .55][i % 4] + qj * .9, at + inn * (v * qj) + np.array([0, (7.5 + 2 * r.random()) * qj - 15. * qj * qj, 0]), size, C_i, cast[i % len(cast)], yaw=faces(phi[i], -1), pitch=.5 * qj, roll=r.normal() * qj, seed=i, hs=1.65))
            c_ = at + s * -1.6 - o * 5.2 + [0, 7.2, 0]; L.append((qq, key(c_, at + [0, 1.6, 0], 520 * f, .3))); L.append((qq + .01, lamp(at + s * .7 + o * 4. + [0, 5.2, 0], to=at + [0, 1., 0], w=.4, h=.4, e=330. * f, mir=0, hard=1)))
        L = [x[1] for x in sorted(L, key=lambda x: x[0])[:6]]; many = ss(3.4, 5.2, k + 1.) if n > 4 else 0.
        if many > 0: L = L[:5] + [key(np.array([0, H0 + 9., 0]) - s * 5 + o * -2., o * R0 + [0, H0 + 1.5, 0], 430 * many, 1.2)]
        L.append(bar(o * 4. + [0, H0 + 8, 0], o * 8 + [0, H0, 0], 7., .2, 4.)); z = lambda x, y, r_: s * x + o * r_ + np.array([0, H0 + y, 0]); tm = T[0] + .55 * (te - T[0])
        if te - T[0] < .3: tm, te_ = T[0] + .25, T[0] + .6
        else: te_ = te
        E = path(t, [(T[0] - .12, z(x0 * .9, 1.6, .3)), (tm, z(x0 * .26, 1.8, -.8 - .5 * far_)), (te_ + .05, z(0, 2.0, -2.4 - far_)), (max(t1, te_ + .3), z(0, 2.2, -2.9 - far_))]); A = path(t, [(T[0] - .12, z(x0, 2.9, 8.)), (tm, z(x0 * .3, 2.7, 8.6)), (te_ + .05, z(0, 2.0, 9.)), (max(t1, te_ + .3), z(0, 1.8, 9.))])
        if qj > -.1: d_ = ss(-.05, .45, qj); E = E - o * 2.2 * d_ + [0, 1.4 * d_, 0]; A = A * (1 - .75 * d_) + (o * 2. + np.array([0, H0 - 5., 0])) * .75 * d_
        return dict(cam=shook(look(E, A, fov=49., ap=.03, fd=float(np.linalg.norm(o * R0 + [0, H0 + 1.5, 0] - E))), shake(t, T + [J], a=.08)), lamps=L, ink=K, bg=back, far=(120., 12.), vig=.3)
    return shot(t0, t1, fn)
