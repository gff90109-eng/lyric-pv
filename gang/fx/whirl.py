# -*- coding: utf-8 -*-
"""漩涡：从天上往下看，水流把唱到的字用泡沫写出来，排成越转越大的一圈；镜头一次次往后退，最后退到看见缸沿"""
from .base import *
from .sea import BLUE, FOAM, burst_
KAP, ARMS_ = 5.2, 4
def psi_(a, l, t): return ARMS_ * a + KAP * l - .9 * t + 1.1 * np.sin(l * 2.3 + a * 2) + .6 * np.sin(l * 5.1 - a * 3)
@hold
def pol(n, seed, lo, hi): r = rng(seed); return r.random(n) * 6.2832, lo + (hi - lo) * r.random(n), r.random((n, 6)).astype(F)
def brine(t, V, C, lo=-1.2, hi=12.6, dens=1750, seed=520, foam=FOAM, turn_=.05, r1=None, amp=.035, out=4.6):
    """不管离多远看都一个样的海：离中心越远，笔越大。V: 看见多宽"""
    n = int(dens * (hi - lo)); a, l, U = pol(n, seed, lo, hi); k = (l > math.log(V * .012)) & (l < math.log(V * out))
    if r1 is not None: k &= l < math.log(r1)
    a, l, U, no = a[k], l[k], U[k], np.nonzero(k)[0]; a = a + turn_ * t; q = np.linspace(-.5, .5, 5)[None]; ln = .13 + .22 * U[:, :1]; aa = a[:, None] + q * ln; ll = l[:, None] + .22 * q * ln; h = lambda a_, l_: np.sin(psi_(a_, l_, t)); r = np.exp(ll); H = h(aa, ll); P = np.stack([np.cos(aa) * r, amp * r * H + .004 * r * U[:, 1:2], np.sin(aa) * r], -1); e = .03; dr = (h(aa, ll + e) - H) / e; da = (h(aa + e, ll) - H) / e; ca, sa = np.cos(aa), np.sin(aa); N = nz(np.stack([-(dr * ca - da * sa) * amp * 2.2, np.ones_like(aa), -(dr * sa + da * ca) * amp * 2.2], -1)); f = h(a, l); v = .42 + .25 * f + (U[:, 2] - .5) * .30; A = ramp(C, v); B = ramp(C, v + (U[:, 3] - .5) * .5); fo = U[:, 4] < np.clip((f - .72) * 1.5, .012, 1); A[fo] = foam[(U[fo, 5] * len(foam)).astype(int)]; B[fo] = C[-2]; return ink(P.astype(F), N.astype(F), (np.exp(l) * (.024 + .026 * U[:, 5]))[:, None] * np.array([.7, 1.05, 1.1, 1., .6])[None], h=.24, a=A, b=B, seed=7, g=.13, i=no)
def whirl(t0, t1, words=None, water=None, foam=None, back=(.80, .90, 1.0, .5), pot=True, middle='rubber_duck_toy', turn_=61., grow_=1.285):
    """water: 水从深到亮的七种颜色；foam: 字的颜料；pot: 结尾露出缸沿；middle: 漩涡中间漂着谁（None 就没有）；turn_: 每个字转多少度；grow_: 每个字比上一个大多少"""
    C1 = BLUE if water is None else np.atleast_2d(water); FM_ = FOAM if foam is None else np.atleast_2d(foam); W = words_(words, t0, t1, 14); n = max(len(W), 1); T = [t for _, t in W] or [t0]; RH, DA, PH0 = 3.9, math.radians(turn_), math.radians(188.); grow_ = min(grow_, 1.285 ** (9 / max(n, 9)))
    def spot(i): r = RH * grow_ ** i; a = PH0 - DA * i; return r * math.cos(a), -r * math.sin(a), r * .90 * min(1., (grow_ - 1) / .285 + .25)
    rad_ = lambda i: math.hypot(*spot(i)[:2]) + spot(i)[2] * .62; ST = [i for i in range(1, n) if i == 1 or i % 2 == 1 or n <= 5]; V0 = max(rad_(0) * 1.10, 7.0); ST = [i for i in ST if rad_(min(i + (1 if n > 5 else 0), n - 1)) * 1.02 > V0]; want, v = [], V0
    for i in ST: w = max(rad_(min(i + (1 if n > 5 else 0), n - 1)) * 1.04, v * 1.02); want.append((T[i], w / v)); v = w
    VE = v; RP = VE * 1.32; END = max(T[-1] + .45, t1 - 1.0); STEPS = [h for h, _ in want]
    def view(t):
        v = V0 * math.exp(.03 * (t - t0))
        for h, k in want: v *= 1 + (k - 1) * snap(t - h + .02, .24, 3.)
        return v * (1 + (.30 * ease(t - END, max(t1 - END, .5)) if pot else 0.))
    @hold
    def foam_(i): return SP.Flow(W[i][0], 760, seed=530 + i, wild=.36, fat=1.0, ln=.15, w=.023, thick=.035, cols=np.concatenate([FM_, FM_[:2]]), mix_=.0)
    @hold
    def deep_(i): return SP.Flow(W[i][0], 230, seed=530 + i, wild=.36, fat=2.0, ln=.26, w=.060, thick=.004, cols=np.stack([C1[1], C1[0] * F(.5) + C1[1] * F(.5), C1[1] * F(1.2)]), mix_=.0)
    def lying(t, i, V):
        """水流用自己的泡沫拼成的字：从上游下来，合拢，一边流一边散，跟着转走"""
        e = t - T[i]; x, z, s = spot(i); O = []
        if e < -.42: return []
        ph = .05 * (t - t1); cp, sp = math.cos(ph), math.sin(ph); amp = .035
        for f, lift, late, dk in ((deep_(i), .030, .05, 1), (foam_(i), .080, 0., 0)):
            G, along, ff = f.lay(.34 * e + i, wave=.45, spit=.10); U = f.U; m_, m = G.shape[:2]; X, Z, H = G[..., 0] * s + x, -G[..., 1] * s + z, G[..., 2] * s; wt = np.ones((m_, 1), F); u = np.clip((e + .40 - late - .20 * U[:, 6]) / (.30 + .10 * U[:, 7]), 0, 1); w = f.w * s * ff
            if u.min() < 1:
                r1, a1 = np.hypot(X[:, m // 2], Z[:, m // 2]), np.arctan2(Z[:, m // 2], X[:, m // 2]); a0 = a1 - (.9 + 1.5 * U[:, 8]); r0 = r1 * (1 + (U[:, 5] - .40) * .9); ut = np.clip(u[:, None] - .13 * np.linspace(1, 0, m)[None], 0, 1); k = 1 - (1 - ut) ** 2.; aa = a0[:, None] + (a1 - a0)[:, None] * k; rr = r0[:, None] + (r1 - r0)[:, None] * ut ** 1.4; b_ = SP.sm(u, .62, 1.)[:, None]; wt = (.20 + .80 * b_).astype(F); X = np.cos(aa) * rr * (1 - b_) + X * b_; Z = np.sin(aa) * rr * (1 - b_) + Z * b_; H = H * b_; w = w * np.where(u > 0, .35 + .65 * u, 0.)
            if not dk: go = U[:, 5] > .86; q = np.clip((e * (.45 + .5 * U[:, 3]) + U[:, 4]) % 1., 0, 1) * go * (e > .15); a_ = np.arctan2(Z, X) + (.55 * q * q)[:, None]; r_ = np.hypot(X, Z) * (1 + (U[:, 2] - .5) * .25 * q)[:, None]; X, Z = np.where(go[:, None], np.cos(a_) * r_, X), np.where(go[:, None], np.sin(a_) * r_, Z); w = w * (1 - q * .85)
            R_ = np.hypot(X, Z) + 1e-6; Y = amp * R_ * np.sin(psi_(np.arctan2(Z, X) + ph, np.log(R_), t)) * .75 + (lift + .02 * dk) * s + H; P = np.stack([X * cp - Z * sp, Y, X * sp + Z * cp], -1).astype(F); k = w > 1e-4 * s
            if k.any(): RUN = np.asarray(C1[4], F); ca, cb = (f.a, f.b) if dk else (f.a * wt + RUN * (1 - wt), f.b * wt + RUN * (1 - wt)); O.append(ink(P[k], (0, 1, 0), w[k][:, None] * np.linspace(.8, 1.12, m)[None], h=.4, a=ca[k], b=cb[k], seed=60 + i, g=.16, i=np.nonzero(k)[0] + dk * 5000, L=SP.fl_look(m_)[k], e=0. if dk else (.24 * wt[k, 0])))
        c_ = (x * cp - z * sp, .1, x * sp + z * cp); O.append(burst_(t, T[i], c_, 110, 80 + i, FM_, v=(s * .4, s * 1.5), ax=(0, 1, 0), sp=1.0, g=s * 2.2, w=(.004 * s, .018 * s), life=.8, eye=(0, V * 2, V))); rr = s * (.42 + .92 * (1 - math.exp(-max(e, 0) / .30)))
        if 0 < e < .75: O.append(ripple((c_[0], .05 * s, c_[2]), rr, s * .062 * (1 - e / .75) ** 1.2 + 1e-4, FM_, 9, seed=40 + i, C2=C1[4:6], g=.14))
        return O
    def rounds(t, V):
        O = []
        for j, h in enumerate(STEPS):
            q = t - h
            if 0 < q < 1.1:
                for m in range(2):
                    r = V * (.10 + 1.5 * snap(q, 1.1, 2.) - .10 * m)
                    if .05 * V < r < (RP * .95 if pot else 1e9): O.append(ripple((0, .02 * V, 0), r, V * .040 * (1 - q / 1.1) ** 1.2 + 1e-3, np.concatenate([FM_, C1[5:6]]), 13, seed=j * 2 + m, gap=.30, C2=C1[4:6], g=.14))
        return O
    @hold
    def edge(): return cat(finer(lip(RP, RP * .062, MILK, RP * .055, seed=3, k=17, C2=rgb('#cfc9bc', '#f4efe4')), 9)), finer(coil(RP, RP * 1.7, 17, BLK, 1, 9, 3, C2=rgb('#0a090c', '#1c1a20', '#3a383e', '#060507'), h=.55, prof=lambda v: 1 - .16 * (1 - v) ** 2, dprof=lambda v: .32 * (1 - v), y0=-RP * 1.66), 9), runs(RP, RP * 1.7, VIVID, 80, 14, l=(.10, .70), w=(.010, .030), off_=.045, C2=VIVID, prof=lambda v: 1 - .16 * (1 - v) ** 2, dprof=lambda v: .32 * (1 - v))
    @hold
    def mid_thing(): return statue(part(middle) if middle in PIECE else middle, look_of(middle) if middle in LOOKS else LEMON, light=(-.5, .8, .3), seed=2, streak=.3, k=1.3, lvl=1)
    def fn(t):
        V = view(t); q, i = last(T, t); sq, si = last(STEPS, t) if STEPS else (9., -1); f = (.6 * math.exp(-q / .10) if i >= 0 else 0.) + (.8 * math.exp(-sq / .12) if si >= 0 else 0.); K = [brine(t, V, C1, r1=RP * .97 if pot else None, out=6.)]; m = min(1., 40. / V); fin = ease(t - END, max(t1 - END, .5)) if pot else 0.
        for j in range(len(W)): K += lying(t, j, V)
        K += rounds(t, V)
        if pot and V * 2.6 > RP: a, b, c = edge(); K += [a, turn(b, None, (0, 0, 0)), turn(c, None, (0, -RP * 1.66, 0))]
        if middle: a_ = .35 * t; h = .05 * math.sin(t * 1.7); K.append(turn(mid_thing(), rot(a_, .10 * math.sin(t * 1.3), .10 * math.sin(t * 1.9))[0], (.25 * math.cos(a_), .42 + h, .25 * math.sin(a_)), 1.5)); e = (t * .8) % 1.; K.append(ripple((0, .10, 0), .8 + 1.2 * e, .05 * (1 - e) + 1e-4, FM_, 9, seed=77, C2=C1[4:6], g=.14))
        x = (t - t0) / (t1 - t0); el = math.radians(50. + 24. * ss(.1, .9, x) - 18. * fin); d = V / math.tan(math.radians(20.)); xi, zi, si_ = spot(max(i, 0)); w = .16 * (1 - ss(T[-1], t1, t)); A = np.array([w * float(np.clip(xi / V, -1, 1)) * V, -.10 * RP * fin, w * float(np.clip(zi / V, -1, 1)) * V + .02 * V]); PS = [(tk + .1, np.array([np.clip(spot(j)[0] / view(tk + .25), -1, 1), np.clip(spot(j)[1] / view(tk + .25), -1, 1)])) for j, tk in enumerate(T)]; PS = [PS[0]] + [b for a, b in zip(PS[:-1], PS[1:]) if b[0] > a[0] + .03]; g = path(t, PS) if len(PS) > 1 else PS[0][1]; A[0], A[2] = w * g[0] * V, w * g[1] * V + .02 * V; E = A + d * np.array([0, math.sin(el), math.cos(el)]); K = [k for k in K if k is not None and len(k['P'])]; K = K if m == 1 else [turn(k, None, (0, 0, 0), m) for k in K]; V_ = V * m
        return dict(cam=shook(rolled(look(E * m, A * m, up=(0, 0, -1), fov=40., ap=.012 * V_ / 8.4, fd=d * m), 5 * math.sin((t - t0) * .5)), (shake(t, STEPS, a=.10) + shake(t, T, a=.02)) * np.array([V_ / 8, V_ / 8, 1.])), lamps=[key((-1.9 * V_, 3.0 * V_, -1.4 * V_), (0, 0, 0), 1150 * (1 + .5 * f), .108 * V_), lamp((1.6 * V_, 2.4 * V_, 1.4 * V_), to=(0, 0, 0), w=.5 * V_, h=.5 * V_, e=np.array([.8, .92, 1.]) * 2.0, mir=0), bar((0, 2.2 * V_, -2.4 * V_), (0, 0, 0), 1.6 * V_, .06 * V_, 7.), bar((-2.0 * V_, 1.0 * V_, .3 * V_), (0, 0, 0), .05 * V_, 1.2 * V_, 6.)], ink=K, bg=back, far=(1500., 14.), floor=None if pot else (-.06 * V_, 1., 1., 0., RED), pal=dict(p3=tuple(C1[1] * F(.9))), ex=1., vig=.12)
    return shot(t0, t1, fn)
