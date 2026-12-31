# -*- coding: utf-8 -*-
"""the vat. one endless stroke wound up from the foot to the lip; there is no other place in this film"""
from stage import *
_y = np.array([0, .05, .14, .28, .43, .58, .72, .84, .93, 1.0]); _r = np.array([.62, .650, .725, .845, .950, 1.030, 1.065, 1.050, 1.015, 1.0]); _pf = np.polyfit(_y, _r, 6); _pd = np.polyder(_pf)
def rad(v): return np.polyval(_pf, np.clip(v, 0, 1))
def drad(v): return np.polyval(_pd, np.clip(v, 0, 1))
def coil(R, H, n, C, side=1, k=7, seed=0, upto=None, C2=None, h=.5, fat=1.28, p=None, prof=rad, dprof=drad, ln=1.3, m=9, g=.12, wob=.10, y0=0., spin=0., light=None, sh=.5, jit=.12):
    """n turns of one stroke, k pulls to a turn. side: 1 seen from outside, -1 from inside. upto: how many turns are lying there. C: paints to choose from, or with light a ramp from shade to light"""
    r = rng([seed, 201]); N_ = n * k; s = np.arange(N_); th0 = s / k * 6.2832 + r.normal(size=N_) * .05; q = np.linspace(0, 1, m); th = th0[:, None] + (6.2832 / k * ln * r.uniform(.92, 1.12, N_))[:, None] * q[None]; y = th / 6.2832 / n * H + (wob * H / n * np.sin(q[None] * r.uniform(2, 6, (N_, 1)) + r.uniform(0, 6, (N_, 1)))); v = y / H; rr = R * prof(v) + side * (r.random(N_) * .05 * H / n)[:, None]; a = th + spin; c, si = np.cos(a), np.sin(a); d = R / H * dprof(v); P = np.stack([c * rr, y + y0, si * rr], -1); N = nz(np.stack([c, -d, si], -1)) * side; w = H / n * .5 * fat * r.uniform(.88, 1.12, N_)
    if light is not None: x = (.5 + .5 * N[:, m // 2] @ nz(np.asarray(light, F))) ** 1.3 * 1.15 * sh * 2 + r.normal(size=N_) * jit; ca, cb = ramp(C, x), ramp(C, x + r.normal(size=N_) * .25)
    else: C = np.atleast_2d(C); ca = any_of(C, N_, r, p); cb = any_of(C if C2 is None else C2, N_, r, None if C2 is not None else p)
    K = ink(P.astype(F), N.astype(F), w.astype(F), h=h, a=ca, b=cb, seed=seed, g=g)
    return K if upto is None else grow(K, np.clip((upto * 6.2832 - th0) / (th[:, -1] - th0), 0, 1))
def lip(R, a, C, y=0., k=13, nt=7, seed=0, h=.35, g=.12, p=None, m=9, spin=0., C2=None, arc=(-.35, 1.25)):
    """the rolled edge: long pulls along a ring as thick as an arm"""
    r = rng([seed, 202]); O = []
    for i in range(nt): f = math.pi * (arc[0] + (arc[1] - arc[0]) * i / (nt - 1)); th = (np.arange(k)[:, None] + r.random() + np.linspace(-.12, 1.14, m)[None]) / k * 6.2832 + spin; rr = R + a * math.cos(f); P = np.stack([np.cos(th) * rr, np.full_like(th, y + a * math.sin(f)) + a * .05 * np.sin(th * 5 + i), np.sin(th) * rr], -1); N = np.stack([np.cos(th) * math.cos(f), np.full_like(th, math.sin(f)), np.sin(th) * math.cos(f)], -1); O.append(ink(P.astype(F), N.astype(F), a * math.pi * (arc[1] - arc[0]) / nt * .80 * r.uniform(.9, 1.15, k), h=h, a=any_of(C, k, r, p), b=any_of(C if C2 is None else C2, k, r), seed=seed + i, g=g))
    return cat(*O)
def runs(R, H, C, n=60, seed=0, l=(.05, .45), w=(.012, .03), g=.10, prof=rad, dprof=drad, off_=.03, top=1., C2=None, m=9, grown=None):
    """glaze that ran down from the lip"""
    r = rng([seed, 203]); a = (np.arange(n) + r.random(n)) / n * 6.2832; L_ = (l[0] + (l[1] - l[0]) * r.random(n) ** 2.2) * (1. if grown is None else np.clip(grown * r.uniform(.7, 1.3, n), .01, 1.3)); q = np.linspace(0, 1, m); v = top - L_[:, None] * q[None]; aa = a[:, None] + .02 * np.sin(q[None] * 5 + r.random((n, 1)) * 6); rr = R * (prof(v) + off_); P = np.stack([np.cos(aa) * rr, v * H, np.sin(aa) * rr], -1); d = R / H * dprof(v); N = nz(np.stack([np.cos(aa), -d, np.sin(aa)], -1)); W = (w[0] + (w[1] - w[0]) * r.random(n))[:, None] * R * (.75 + .5 * q[None] ** 4 + .25 * (q[None] < .1)); return ink(P.astype(F), N.astype(F), W.astype(F), h=.7, a=any_of(C, n, r), b=any_of(C if C2 is None else C2, n, r), seed=seed, g=g)
def on(K, R, H, phi, y, s, off_=.06, side=1, prof=rad, dprof=drad, tall=1.):
    """painted on the wall of the vat: something flat (box -.5 to .5), s high, its middle at the angle phi and the height y. side 1 outside, -1 inside"""
    def f(P):
        P = np.asarray(P, float); v = (y + P[..., 1] * s * tall) / H; rr = R * prof(v); a = phi - side * P[..., 0] * s / (R * prof(y / H)); q = rr + side * (off_ + P[..., 2] * s); return np.stack([np.cos(a) * q, v * H, np.sin(a) * q], -1)
    return warp(finer(K, 13), f, 2e-3)
def stands(R, phi, y=0.): return np.array([math.cos(phi) * R, y, math.sin(phi) * R])
def faces(phi, out=1): return math.atan2(math.cos(phi) * out, math.sin(phi) * out)      # yaw for somebody on the edge who looks out (1) or in (-1)
BLK = rgb('#060507', '#0a090c', '#0d0c10', '#141217'); MILK = rgb('#f6f2e8', '#fffdf6', '#e9e4d8', '#d8d2c6'); GREY = rgb('#050506', '#121114', '#3a3940', '#8f8d8a', '#dcd8ce', '#ffffff')
@hold
def black(R, H, n=22, seed=1, k=7): return coil(R, H, n, BLK, 1, k, seed, C2=rgb('#0a090c', '#1c1a20', '#2c2a31', '#060507'), h=.55, g=.10)
