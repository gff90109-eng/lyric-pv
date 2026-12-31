# -*- coding: utf-8 -*-
"""砸墙：站在一圈颜料糊成的墙里，每唱一个字，就有一样东西从身后飞过来，把那个字从墙上砸出去，光从字里进来；最后一下整面墙往外飞，外面是海"""
import os, hashlib
from .base import *
from .sea import OC, CALM, BLUE, FOAM
import crack as CR
LV_ = -3.; UPV = np.array([0, 1., 0]); GLARE = rgb('#aeb2ba', '#cfd2d7', '#e6e8eb', '#f4f5f6', '#ffffff', '#ffffff')
THROW = ['Television_01', 'rubber_duck_toy', 'skull2', 'boombox', 'horned', 'alarm_clock_01', 'goat', 'Megaphone_01', 'lion_head', 'bottle1']
SIZE = dict(rubber_duck_toy=2.7, alarm_clock_01=2.6, bottle1=4.2, skull2=3.0, david=3.4)
BEAM_ = [(1., .52, .06), (1., .085, .03), (1., .60, .03), (1., .05, .36), (.10, 1., .30), (.55, .16, 1.)]      # 每个字放进来的光各是各的颜色
CRUMB = np.concatenate([VIVID[[0, 2, 3, 4, 5, 9]] * F(.8), rgb('#1c1a20', '#0c0b0e', '#3a383f', '#1c1a20', '#0c0b0e', '#141217')])
def tempo(K, dt=.004):
    """慢镜头。K = [(什么时候, 走多快)]，返回 t -> 从第一个时刻起，画面里过了多久"""
    T = np.arange(K[0][0], K[-1][0] + .6, dt); v = np.interp(T, [k[0] for k in K], [k[1] for k in K]); v = np.convolve(np.pad(v, 4, 'edge'), np.ones(9) / 9, 'valid'); c = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * dt)]); return lambda t: float(np.interp(t, T, c))
def slabs(W, az):
    """碎块先合成大块一起飞，飞着飞着小的才掉下来。返回每块碎片属于哪一大块、每一大块怎么飞"""
    r = rng(421); u, y, A = W.cen.T; g = np.stack(np.meshgrid(np.arange(-47.1, 47.1, 8.1) + 4., (1.2, 7.4, 14.2, 20.4)), -1).reshape(-1, 2); g = g + r.normal(size=g.shape) * [1.9, 1.5]; q = np.stack([u + 1.1 * np.sin(y * .7 + 1.), y + .8 * np.sin(u * .6)], 1); k = np.linalg.norm(q[:, None] - g[None], axis=2).argmin(1); ids, k = np.unique(k, return_inverse=True); m = len(ids); wt = np.bincount(k, A, m); C_ = np.stack([np.bincount(k, A * W.c3[:, i], m) / wt for i in range(3)], 1); a = np.arctan2(C_[:, 0], -C_[:, 2]); n = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); e = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); z = np.sqrt(wt)
    V = n * (10. + 19. * r.random(m))[:, None] + UPV * (6. + 11. * r.random(m) + .55 * (C_[:, 1] - 8.))[:, None] + e * (r.normal(size=m) * 4.)[:, None]; J = n * (2.0 + 3.4 * r.random(m))[:, None] + UPV * (.16 * (C_[:, 1] - 7.))[:, None]; da = (np.degrees(a - az) + 180.) % 360. - 180.; mid_ = np.clip(1 - np.abs(da) / 62., 0, 1) ** .6; V += e * (np.where(da >= 0, 1., -1.) * mid_ * (15. + 9. * r.random(m)))[:, None] - UPV * (mid_ * 5.)[:, None]; O = e * (r.choice([-1, 1], m) * r.uniform(.5, 1.9, m))[:, None] + r.normal(size=(m, 3)) * .55
    N = len(k); sz = W.size; s0 = np.where(r.random(N) < np.clip(1.25 - .42 * sz, .08, 1.), .02 + .95 * r.random(N) ** 1.2, 1e9); o = nz(W.c3 - C_[k] + r.normal(size=(N, 3)) * .4); X = (o * (2. + 5. * r.random(N))[:, None] + r.normal(size=(N, 3)) * 2.2) / (.55 + .35 * sz)[:, None]; S = r.normal(size=(N, 3)) * (3.4 / (.55 + .45 * sz))[:, None]; stays = (y < .9) & (r.random(N) < .72); return k, C_, V, J, O, s0, X, S, stays
def flight(W, SL, q, S):
    """q: 真的过了几秒；S: 画面里过了几秒。返回每块碎片飞了多远、转了多少"""
    k, C_, V, J, O, s0, X, Z, stays = SL; b = 1 - math.exp(-max(q, 0) / .050); ang = O * (.10 * b + S); R = axis(ang); rel = W.c3 - C_[k]; T = np.einsum('nij,nj->ni', R[k], rel) * (1 + .035 * b + .06 * S) + C_[k] - W.c3 + (J * b + V * S)[k] - UPV * (13. * S * S); d = np.maximum(S - s0, 0)[:, None]; T = T + X * d; Q = ang[k] + Z * d; return np.where(stays[:, None], 0., T), np.where(stays[:, None], 0., Q)
@hold
def skirt():
    """墙外面一圈白，从洞里看出去是亮的"""
    n = 90; r = rng(31); a = np.tile(np.linspace(-math.pi, math.pi, n, endpoint=False), 2) + np.repeat([0., .035], n); R_ = 27.; P = np.stack([np.stack([np.sin(a) * R_, 0 * a + y, -np.cos(a) * R_], 1) for y in np.linspace(-1.5, 8.5, 5)], 1); W_ = rgb('#ffffff', '#f7f3ea', '#eef0f2', '#ffffff', '#e4e2de'); return ink(P.astype(F), -nz(P[:, 2] * [1, 0, 1]), np.full(2 * n, 2.2), h=.05, a=any_of(W_, 2 * n, r), b=any_of(W_, 2 * n, r), seed=3, e=r.uniform(.62, .84, 2 * n), g=.9)
@hold
def brow(n=22, k=13):
    """墙到头顶合拢：里面除了砸出来的光，没有别的光"""
    r = rng(83); m = n * k; s = np.arange(m) / m; f = s * 1.52; a = (np.arange(m) / k + r.random(m) * .1) * 6.2832; q = np.linspace(-.5, .5, 5)[None] * 6.2832 / k * 1.35; aa = a[:, None] + q; rr = 15.15 * np.cos(f)[:, None] + .4; y = 22.4 + 11. * np.sin(f)[:, None] + .25 * np.sin(aa * 5); P = np.stack([np.sin(aa) * rr, y, -np.cos(aa) * rr], -1); ca, cb = CR.oily(np.stack([a * 15., y[:, 2]], 1), m, r); K = ink(P.astype(F), -nz(P - F([0, 14., 0])), r.uniform(.66, .80, m), h=.3, a=ca, b=cb, seed=12, g=.24); return cat(K, new(ink((P * F([1.05, 1., 1.05]) + F([0, .75, 0])).astype(F), -nz(P - F([0, 14., 0])), np.full(m, 1.25), h=.1, a=rgb('#0a0710'), b=rgb('#141018'), seed=13, g=.5)))
@hold
def ground():
    """脚下这块地：滴了多少年颜料"""
    r = rng(71); P, N, w, x = [], [], [], []
    for i in range(24): R = .4 + i * .64; k = max(4, int(R * 6.2832 / 3.0)); a = (np.arange(k) + r.random()) / k * 6.2832; aa = a[:, None] + np.linspace(-.58, .58, 5)[None] * 6.2832 / k; rr = R + .10 * np.sin(aa * 3 + i); P.append(np.stack([np.sin(aa) * rr, -.70 + .03 * r.random((k, 1)) + 0 * aa, -np.cos(aa) * rr], -1)); N.append(np.tile(F([0, 1, 0]), (k, 5, 1))); w.append(np.full(k, .43)); x.append(np.stack([a * 15, np.full(k, R)], 1))
    P, N, w, x = (np.concatenate(v) for v in (P, N, w, x)); ca, cb = CR.oily(x, len(P), r, .07, .7); O = [ink(P.astype(F), N, w, h=.25, a=ca, b=cb, seed=72, g=.30)]; n = 190; a = r.random(n) * 6.283; R = 14.4 * np.sqrt(r.random(n)); d = r.random(n) * 6.283; l = r.uniform(.2, 1.5, n); c = np.stack([np.sin(a) * R, 0 * a - .63, -np.cos(a) * R], 1); t_ = np.stack([np.cos(d), 0 * d, np.sin(d)], 1) * l[:, None]; O.append(pull_(c - t_, c + t_, r.uniform(.05, .34, n), seed=73, m=5, face=(0, 1, 0), col=any_of(VIVID[[0, 2, 3, 4, 5, 8, 9]], n, r) * F(.7), col2=any_of(VIVID[[0, 2, 3, 4, 5]], n, r) * F(.6), h=.3))
    for j in range(5): k = 44; a = (np.arange(k) + r.random()) / k * 6.2832; aa = a[:, None] + np.linspace(-.6, .6, 5)[None] * 6.2832 / k; rr = 15.1 - .12 * j; O.append(ink(np.stack([np.sin(aa) * rr, -.75 - .60 * j + .05 * np.sin(aa * 9), -np.cos(aa) * rr], -1).astype(F), np.stack([np.sin(aa), 0 * aa, -np.cos(aa)], -1), np.full(k, .42), h=.35, a=any_of(rgb('#0a090c', '#141217', '#1c1a20'), k, r), b=any_of(rgb('#2c2a31', '#3a1030', '#40200a'), k, r), seed=74 + j, g=.25))
    return cat(*O)
@hold
def vault(C=None): H = dome((0, 0, 0), (0, -1), rgb('#ffffff', '#f6faff', '#e4effc', '#ffffff', '#d2e4f8') if C is None else C, seed=4, lum=lambda x, u: .05 + u * .9, slope=.10, bow=.05, wide=560., D=330., h0=-14., h1=260., ln=46., w=7.5, n=1200, jit=.20); H['e'][:] = .62; return H
def wall(t0, t1, words=None, open_=None, throw=None, last_=('bull_head', 6.4), water=None, sky=None, size=None):
    """open_: 整面墙什么时候飞（None：最后一个字之后、离结束至少 1.4 秒的最后一下鼓；False：不飞）；throw: 依次扔什么（扫描件的名字）；last_: 最后砸开整面墙的是谁、多大；water: 外面的海，七种颜色；size: 字多大（默认看字数，保证全在画面里）"""
    W = words_(words, t0, t1, 12); n = len(W); T = [t for _, t in W]; TH = list(throw or THROW); WT = BLUE if water is None else np.atleast_2d(water); lastw = T[-1] if T else t0
    if open_ is None: H_ = [h for h in drums(lastw + .55, t1 - 1.4)]; open_ = H_[-1] if H_ else (lastw + .9 if lastw + .9 < t1 - 1.0 else False)
    GOES = float(open_) if open_ is not False else 1e9; PREV = [h for h in beats(lastw + .3, t1) if .22 < GOES - h < .62]; HITT = PREV[-1] if PREV else GOES - .32; HITT = max(HITT, lastw + .25) if GOES < 1e8 else 1e9; JOLT = HITT + .10
    row = [n] if n <= 7 else [n // 2, n - n // 2]; m_ = max(row[-1], 1); size = size or ([9., 7.4, 6.2, 5.4, 4.7, 4.1, 3.6][m_ - 1] if len(row) < 2 else min(23.5 / m_, 4.6)); sp = 5.3 * size / 4.7; r0 = rng(17); U = [(i - (c - 1) / 2) * sp for c in row for i in range(c)]; Y0 = [(7.8 if len(row) < 2 else 7.6 + (.5 - j) * size * 1.12) + .05 * size * r0.normal() for j, c in enumerate(row) for _ in range(c)]; HITU = [(U[i] + .5 * r0.normal(), Y0[i] + .4 * r0.normal()) for i in range(n)]; UL = 0.; HIT9 = (UL, 8.6); WHEN = T + [JOLT]; turn_ = .10; az = lambda u: u / CR.RW * turn_
    AZ = [(t0, az(U[0]) if n else 0.)] + [(T[i] + .02, az(U[i])) for i in range(n)]; AZ = [a for a, b in zip(AZ, AZ[1:] + [(1e9, 0)]) if b[0] > a[0] + .05] + ([(HITT - .05, 0.), (GOES + 1, 0.)] if GOES < 1e8 and HITT - .05 > lastw + .1 else [])
    BL = [(T[i], HITU[i], .75 + .10 * (i % 4)) for i in range(n)] + ([(HITT, HIT9, .62, 2.6, 70.), (JOLT, HIT9, .40, 60., 150.)] if GOES < 1e8 else [])
    def baked():
        """墙怎么裂，只算一次，存进 cache"""
        import hand; tile = [(W[i][0], round(U[i], 3), round(Y0[i], 3), size, 1.) for i in range(n)]; h = hashlib.md5(repr((tile, HITU, 3)).encode()).hexdigest()[:12]; d = os.path.join(ROOT, 'cache'); f = os.path.join(d, 'wall_%s.npz' % h)
        if not os.path.exists(f): os.makedirs(d, exist_ok=True); q = os.path.join(d, 'wall_%s_%d.npz' % (h, os.getpid())); CR.bake(-47.1239, 47.1239, -2., 23., TILE=tile, HIT=HITU, file=q); os.replace(q, f)
        return f
    PREP.append(baked)
    @hold
    def WL(): return CR.Wall(baked())
    @hold
    def drop_():
        """字和字之间哪些碎片撑不住，什么时候掉"""
        w = WL(); r = rng(79); m = len(w.cen); o = np.full(m, 1e9); k = (w.owner < 0) & (w.first < n) & (w.size < 1.7) & ~w.rim & (r.random(m) < .30); o[k] = np.asarray(T)[w.first[k]] + .12 + 1.3 * r.random(k.sum()) ** 1.5; return o
    FL = tempo([(GOES, 1.), (GOES + .09, 1.), (GOES + .145, .20), (GOES + .42, .20), (GOES + .54, 1.15), (GOES + 1.2, 1.0), (GOES + 1.6, .8), (max(t1, GOES + 2.), .8)]) if GOES < 1e8 else None
    @hold
    def SL(): return slabs(WL(), 0.)
    def swelling(t):
        """最后一下之后它还站着，只差一口气：裂缝跑到哪，哪儿就往外鼓，发抖"""
        w = WL(); d = np.hypot(w.cen[:, 0] - UL, w.cen[:, 1] - HIT9[1]); a = JOLT + d / 190.; x = np.clip((t - a) / np.maximum(GOES - a, .04), 0, 1); b = (1.30 * x ** 2.0)[:, None]; r = w.r; tr = .040 * x[:, None] * np.sin(t * 151. + r[:, :1] * 9.); up = np.clip((w.c3[:, 1] - 1.) / 9., 0, 1)[:, None]; return (w.n * (b * (.55 + .30 * np.abs(r[:, :1])) + tr) + UPV * (b * .10 * r[:, 1:2])) * up, r[:, 3:6] * (.085 * b * up)
    def glow_(t):
        """裂缝里站着的光：先是砸中的地方一颗星，再顺着墙跑满"""
        if t < HITT: return None
        w = WL(); d = np.hypot(w.cen[:, 0] - UL, w.cen[:, 1] - HIT9[1]); q = t - HITT; o = 2.4 * np.exp(-(d / (1.2 + 3.4 * (1 - math.exp(-q / .03)))) ** 2) * math.exp(-max(t - JOLT, 0) / .08)
        if t > JOLT: x = np.clip((t - JOLT - d / 170.) / .03, 0, 1); y = clamp((t - JOLT) / max(GOES - JOLT, .05)); o = np.maximum(o, x * (.55 + .8 * np.exp(-np.maximum(t - JOLT - d / 170., 0) / .05) + .6 * y ** 2))
        return o
    @hold
    def thing(i): nm, s = (TH[i % len(TH)], None) if i < n else last_; s = s or SIZE.get(nm, 3.6); return statue(part(nm) if nm in PIECE else nm, look_of(nm), light=(-.4, .6, .7), seed=i, streak=.3, s=s, k=1.3, lvl=1), s
    def eye(t):
        a = path(t, AZ) if len(AZ) > 1 else (AZ[0][1] if AZ else 0.); a = float(np.asarray(a)); q, i = last(T + ([HITT] if GOES < 1e8 else []), t); f = math.exp(-q / .16) if i >= 0 else 0.; tight = ss(HITT - .55, HITT - .05, t) * (t < HITT + .5) if GOES < 1e8 else 0.; back_ = 5.6 - 1.1 * tight + .9 * f - .5 * ss(t0, t0 + 3, t); d = np.array([math.sin(a), 0, -math.cos(a)]); E = np.array([0, 5.2, 0]) - d * back_; A = d * CR.RW + UPV * (8.0 - .15 * f); fov = 54. - 5. * tight - 2. * f
        if t > GOES: q = t - GOES; k = ease(q - .12, 1.5); E = E * (1 - k) + np.array([0, 8.4, -7.]) * k + np.array([0, 0, 1.3 * math.exp(-q / .16)]); A = A * (1 - k) + np.array([0, 7.2, -34.]) * k; fov = fov + 13. * snap(q, .5, 3.) - 5 * k
        return E, A, fov
    def come(i, t):
        """飞过来的那一样：从身后擦着镜头过去；最大的那个先在空中停一口气"""
        th, (hu, hy) = (T[i], HITU[i]) if i < n else (HITT, HIT9); big = i >= n; d = .46 if not big else float(np.clip(HITT - lastw - .02, .30, 1.1))
        if not th - d < t < th: return []
        K, s = thing(i); Z = CR.bent(np.array([hu]), np.array([hy]), .40 * s)[0]; a = az(hu) if not big else 0.; dr = np.array([math.sin(a), 0, -math.cos(a)]); sd = np.array([-dr[2], 0, dr[0]]); o = -dr * 7.5 + sd * (5.2 * (-1) ** i) + UPV * (2.0 if i % 3 else 9.5) if not big else -dr * 6.5 + UPV * -1.5; r = rng([i, 44]); v = r.normal(size=3) * 2.4; hang = -dr * -1.5 + UPV * 7.6
        def at(x):
            u = clamp((x - th + d) / d)
            if not big: return o + (Z - o) * u ** 1.25 + UPV * 2.2 * math.sin(math.pi * u) * (1 - u), v * (1 - u) * 1.3
            k = clamp(1 - (th - x) / .17) ** 1.9; h = snap(clamp(u / .75), 1., 3.); p = o + (hang - o) * h; p = p - dr * -.6 * h + UPV * .15 * math.sin(x * 7); return p + (Z - p) * k, np.array([.35, .8, .2]) * (1.6 - 1.9 * u) * (1 - k)
        p, w = at(t); O = [turn(K, axis(w)[0], tuple(p))]; e = at(t - .05)[0]; g = p - e; l = float(np.linalg.norm(g))
        if l > .8: m = 26; b = p + r.normal(size=(m, 3)) * s * .22; O.append(pull_(b - g * r.uniform(.5, 1.6, (m, 1)), b, r.uniform(.02, .085, m), seed=60 + i, m=5, face=tuple(nz(eye(t)[0] - p)), col=any_of(look_of(TH[i % len(TH)] if not big else last_[0]), m, r), col2=any_of(HOT, m, r), h=.5))
        return O
    def smashed(i, t, E):
        """砸上去：它自己也碎成笔触"""
        th, (hu, hy) = (T[i], HITU[i]) if i < n else (HITT, HIT9); e = t - th
        if not 0 <= e < 1.2: return []
        K, s = thing(i); w = CR.bent(np.array([hu]), np.array([hy]), .40 * s)[0]; a = hu / CR.RW; nn = np.array([-math.sin(a), 0, math.cos(a)]); r = rng([i, 45]); m = len(K['P']); c = mid(K); side_ = c - nn * (c @ nn)[:, None]; v = nz(side_ + r.normal(size=(m, 3)) * .5) * r.uniform(3., 15., m)[:, None] + nn * r.uniform(1., 11., m)[:, None] + UPV * 2.; x = (1 - math.exp(-e * 2.2)) / 2.2; sq = nn * (-(c @ nn) * .75 * min(e / .03, 1))[:, None]; at = CR.bent(np.array([hu]), np.array([hy]), .45)[0]; O = [turn(each(K, v=r.normal(size=(m, 3)) * e * 6., t=v * x + sq - UPV * 9. * e * e, s=np.maximum(1 - (e / r.uniform(.45, 1.15, m)) ** 1.5, 0.) + 1e-3), None, tuple(w))]
        O.append(chunks(t, th, at, 170 if i < n else 420, 50 + i, CRUMB, v=(4., 19.) if i < n else (10., 44.), g=19., ax=tuple(nn + np.array([0, .3, 0])), spread=1.0, l=(.05, .46), w=(.03, .18), wide=(1.9, 1.7, .3), life=1.15, spin=11.))
        if e < .20: O.append(pow_(at, e, rgb('#ffffff', '#fffdf0', '#ffe9a0'), n=110 if i < n else 260, seed=i, v=(6., 26.) if i < n else (12., 56.), s=1.4, eye=tuple(E), w=(.012, .07), life=.20))
        return O
    def beams(t, a, k=1.):
        O = []
        for i in range(n):
            q = t - T[i]; d = abs((math.degrees(U[i] / CR.RW - a) + 180.) % 360. - 180.)
            if q <= 0 or d > 80: continue
            b = U[i] / CR.RW * .55 + .05 * math.sin(t * .8); el = math.radians(36.); to = CR.bent(np.array([U[i]]), np.array([Y0[i]]))[0]; at = to + np.array([math.sin(b) * math.cos(el), math.sin(el), -math.cos(b) * math.cos(el)]) * 38.; c = np.asarray(BEAM_[i % len(BEAM_)]); O.append((q + d * .02, lamp(tuple(at), to=tuple(to), w=.8, h=.8, e=c / (c @ np.array([.30, .59, .11])) ** .55 * 4600. * ss(0., .05, q) * (1. + 1.3 * math.exp(-q / .10)) * k, mir=0, hard=1, cone=4.0 * size / 4.7)))
        return [x[1] for x in sorted(O, key=lambda x: x[0])[:5]]
    CARGO = [(nm, SIZE.get(nm, 3.6) * 1.2, x) for nm, x in zip((TH + THROW)[:8], (18., -24., 41., -47., 63., -8., 8., -66.))]
    @hold
    def cargo(j): nm, s, _ = CARGO[j]; return statue(part(nm) if nm in PIECE else nm, look_of(nm), light=(-.5, .6, .7), seed=j, streak=.3, s=s, k=1.3, lvl=1)
    def freight(t):
        """墙里糊着的东西，也都飞出来"""
        S_ = FL(t); q = t - GOES; k = 1 - math.exp(-q / .05); O = []
        for j, (_, s, a) in enumerate(CARGO):
            r = rng([j, 33]); a = math.radians(a); o = np.array([math.sin(a), 0, -math.cos(a)]); at = o * (15.6 + (5. + 5. * r.random()) * k + (20. + 16. * r.random()) * S_) + UPV * (3. + 14. * r.random() + (9. + 8. * r.random()) * S_ - 13. * S_ * S_)
            if at[1] > LV_ - 2: O.append(turn(cargo(j), axis(r.normal(size=3) * (.8 + 1.0 * k + 2.4 * S_))[0], tuple(at), 1.))
        return O
    @hold
    def scraps(m=1500): r = rng(414); a = r.random(m) * 6.2832; o = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); y = r.uniform(-.5, 23., m); C1 = VIVID[[0, 1, 2, 3, 4, 5, 8, 9]] * F(.72); return o * 15.4 + UPV * y[:, None], o * (14. + 60. * r.random(m) ** 1.4)[:, None] + UPV * (2. + 16. * r.random(m) + .7 * (y - 6.))[:, None] + r.normal(size=(m, 3)) * 4., r.uniform(.03, .10, m), .05 + .24 * r.random(m) ** 2.2, any_of(C1, m, r), any_of(C1, m, r), 3. + 9. * r.random(m)
    def blown(t, E): P0, V, tl, w, ca, cb, j = scraps(); S_ = FL(t); q = t - GOES; o = nz(V * F([1, .3, 1])); return streak(thrown(P0 + o * (j * (1 - math.exp(-q / .045)))[:, None], V, 22., .8), max(S_, 1e-3), np.minimum(tl, .02 + S_), E, w * (1 - ss(.7, 1.5, S_)) + 1e-4, a=ca, b=cb, seed=41, h=.45)
    @hold
    def lands():
        """哪一大块什么时候、在哪儿掉进水里"""
        w = WL(); st = SL()[-1]; tt = np.arange(GOES + .05, t1 + .1, .03); Y = np.stack([flight(w, SL(), x - GOES, FL(x))[0] for x in tt]) + w.c3; y = Y[..., 1]; i = np.nonzero(~st & (w.size > .9) & (y[0] > LV_) & (y[-1] < LV_))[0]; k = (y[:, i] < LV_).argmax(0) if len(i) else np.zeros(0, int); return tt[k], Y[k, i], w.size[i]
    def splashes(t, E):
        a, X, z = lands(); q = t - a; k = np.nonzero((q > 0) & (q < 1.0))[0]
        if not len(k): return []
        m = 15; r = rng(92); R = r.random((len(a), m, 6)); j = np.repeat(k, m); u = R[k].reshape(-1, 6); b = u[:, 0] * 6.283; g = np.minimum(z[j], 3.4); s = (2.2 + 4.5 * u[:, 1]) * g ** .6; V = np.stack([np.cos(b) * s, (5. + 15. * u[:, 2]) * g ** .55, np.sin(b) * s], 1); return [streak(thrown(X[j] * [1, 0, 1] + UPV * LV_, V, 24., .5), q[j], .09 + .10 * u[:, 3], E, (.05 + .13 * u[:, 4] ** 2) * g ** .5 * (1 - q[j]) ** .5 + 1e-4, a=any_of(FOAM, len(j), rng(1)), b=any_of(WT[4:6], len(j), rng(2)), seed=93, h=.4, i=np.repeat(k, m) * m + np.tile(np.arange(m), len(k)))]
    def front(p, t): q = max(t - GOES - .16, 0.); d = np.maximum(np.hypot(p[:, 0], p[:, 2]) - 15., 0.); w = 9. * np.sin(p[:, 0] * .11 + 1.) * np.sin(p[:, 2] * .13) + 5. * np.sin(p[:, 0] * .31 + p[:, 2] * .27); return np.clip((640. * q * q + 26. * q - d + w * min(1., q * 6)) / (4. + .12 * d), 0, 1) * (q > 0)
    def fn(t):
        E, A, fov = eye(t); d = A - E; a = math.atan2(d[0], -d[2]); w = WL(); f_, i = last(T + ([HITT, GOES] if GOES < 1e8 else []), t); f = math.exp(-f_ / .10) if i >= 0 else 0.; q = t - GOES; K = [ground()]; sh = shake(t, T, a=.13) + (shake(t, [HITT], a=.30, tau=.12) + np.array([math.sin(t * 131), math.cos(t * 117), 0]) * .060 * clamp((t - JOLT) / max(GOES - JOLT, .05)) ** 1.5 * (JOLT < t < GOES) + shake(t, [GOES], a=.7, tau=.09) * [1, 1, .3] if GOES < 1e8 else 0)
        for i in range(n + (GOES < 1e8)): K += come(i, t) + smashed(i, t, E)
        roll = 2.2 * math.sin((t - t0) * 1.3)
        if t < GOES:
            K += w(t, WHEN, BL, drop_(), view=(math.degrees(a), 100.), burst=swelling(t) if t > JOLT else None, glow=glow_(t)); K += [skirt(), brow()]; lit = .10 + .9 * ss(0, max(n, 1), sum(ss(x, x + .05, t) for x in T)); calm = ss(HITT - .55, HITT - .1, t) * (t < HITT); x_ = clamp((t - JOLT) / max(GOES - JOLT, .05)) if t > JOLT else 0.; L = beams(t, a, 1 - .35 * calm) + [lamp((0, 21., 0), to=(0, 0, 0), w=9., h=9., e=np.array([1., .97, .94]) * (.5 + 1.9 * lit) * (1 - .6 * calm), mir=0, hard=0, lit=.25)]; m_ = E + d * .55; L.append(lamp(tuple(E + np.array([2.5, 5., 1.])), to=tuple(m_), w=1.4, h=1.4, e=np.array([1., .96, .90]) * (26. + 34. * lit + 60 * calm), mir=0, hard=1, lit=.2))
            return dict(cam=shook(rolled(look(E, A, fov=fov, ap=.02, fd=17.), roll), sh), lamps=L, ink=K, bg=(.84, .83, .81, .07), far=(120., 12.), floor=(-.85, 1., 1., 0., BLACK), haze=(.0075, 60., .45, .55), halo=(.35, .55, .55), ex=1.05 * (1 + .30 * f) * (1 - .18 * calm) * (1 + .55 * x_ ** 2), vig=.25)
        S_ = FL(t); blue = ss(GOES + .16, GOES + .55, t); X, Q = flight(w, SL(), q, S_); X0, Q0 = swelling(GOES - 1e-3); w0 = math.exp(-q / .30); X, Q = X + X0 * w0, Q + Q0 * w0; keep = w.c3[:, 1] + X[:, 1] > LV_ - 2.; K += w(t, WHEN, BL, drop_(), burst=(X, Q), keep=keep, glow=1.1 * math.exp(-q / .07) * np.ones(len(w.cen)) if q < .4 else None)
        if q < .78: b = brow(); r = rng(84); m = len(b['P']); o = nz(mid(b) - F([0, 12., 0])); kk = 1 - math.exp(-q / .045); K.append(each(b, v=r.normal(size=(m, 3)) * (.4 * kk + 2.6 * S_), t=o * (9. * kk + (26. + 24. * r.random(m)) * S_)[:, None] - UPV * (13. * S_ * S_), s=1 - .97 * ss(.54, .76, q)))
        K.append(blown(t, E)); K += freight(t) + splashes(t, E); kw = dict(W=CALM, sun=(-.35, -.9), lum=.40, tilt=.40, high=.24, far_calm=.6); X0, X1 = OC(t, E, (0, -1), GLARE, **kw), OC(t, E, (0, -1), WT[:6], glit=np.stack([WH, WT[-1], WT[-2]]), gl_e=.35, foam=np.stack([WH, WT[-2]]), **kw)
        for b0, b1 in zip(X0, X1): x = front(mid(b1), t); g = x[:, None].astype(F); ed = (4 * x * (1 - x))[:, None].astype(F); K.append(turn(new(b1, a=b0['a'] * (1 - g) + b1['a'] * g + ed * F(.35), b=b0['b'] * (1 - g) + b1['b'] * g, e=(b1['e'] * x + .22 * (1 - x)).astype(F)), None, (0, LV_, 0)))
        K.append(turn(deep(WT[1:3]), None, (0, LV_, 0))) if q > .5 else None; K.append(vault(None if sky is None else np.atleast_2d(sky))); g0 = 1 - blue; cam = shook(rolled(look(E, A, fov=fov, ap=.02, fd=18. + 10 * blue), roll), sh)
        return dict(cam=cam, lamps=[key((-58., 62., 44.), (0, 4., -20.), 3500 * (1 + .35 * f), 2.0), lamp((-34., 40., -80.), to=(0, 5., -10.), w=5., h=5., e=np.array([1., .98, .94]) * 40, mir=0, hard=1), bar((-20., 40., 30.), (0, 6, -30), 1., 14., 2.4), bar((24., 30., 20.), (0, 6, -30), 9., .6, 2.)], ink=K, bg=(1.0 * g0 + .92 * blue, .985 * g0 + .96 * blue, .96 * g0 + 1.0 * blue, .62), far=(900., 14.), floor=(LV_ - 1.4, 1., 1., 0., RED), pal=dict(p3=tuple(np.array([.80, .81, .83]) * g0 + np.asarray(WT[1]) * blue)), halo=(.25, .4, .5), vig=.12, ex=1.0 * (1 + 1.1 * math.exp(-q / .045)))
    return shot(t0, t1, fn)
HOT = rgb('#ffffff', '#fff6d0', '#ffe070', '#ffb020', '#ff6a10', '#ff2a30', '#f0107a')
