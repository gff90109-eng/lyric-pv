# -*- coding: utf-8 -*-
"""the last one left: a puffer fish. whenever somebody next to it goes off it takes fright and swells"""
from stage import *
BODY = rgb('#120006', '#5a0320', '#c8184e', '#ff5f86', '#ffb8b8', '#fff0ea')      # the flesh of the face it is going to be (sk_D)
def fib(n, seed=0, jit=0.):
    i = np.arange(n) + .5; z = 1 - 2 * i / n; a = i * 2.39996323; q = np.sqrt(1 - z * z); d = np.stack([q * np.cos(a), q * np.sin(a), z], 1); return nz((d + rng([seed, 3]).normal(size=(n, 3)) * jit).astype(F))
def aft(d):
    """on the ball, towards the tail"""
    z = np.array([0, 0, -1.], F); return nz(z - d * (d @ z)[:, None] + 1e-6)
@hold
def skin(n=1100):
    """nose at +z. where every dab sits, which way it runs, what colour it is"""
    d = fib(n, 1, .02); r = rng(17); up = d[:, 1]; v = .60 - .42 * np.clip(up * 1.5 + .10, -1, 1) + r.normal(size=n) * .07; v = v + .20 * np.clip(d @ nz(np.array([-.5, .6, .75], F)), 0, 1); spots = fib(74, 5, .10); spots = spots[(spots[:, 1] > .10)]; near = (d @ spots.T).max(1) > math.cos(.115); v = np.where(near, .06 + r.random(n) * .10, v); return d, nz(aft(d) + r.normal(size=(n, 3)).astype(F) * .22), np.clip(v, 0, 1), r.random(n)
EYE = nz(np.array([.60, .20, .775], F)); MOUTH = nz(np.array([0, -.20, 1.], F))
@hold
def thorns(n=170):
    d = fib(n, 9, .03); k = (np.abs(d[:, None] - np.stack([EYE, EYE * np.array([-1, 1, 1], F)])[None]) ** 2).sum(-1).min(1) > .36 ** 2; k &= ((d - MOUTH) ** 2).sum(1) > .34 ** 2; d = d[k]; r = rng(23); return d, r.uniform(.75, 1.25, len(d)), any_of(np.stack([K0, K0, WH]), len(d), rng(24)), r.random(len(d))
WHITE = rgb('#fffaf0', '#fff0e4', '#ffffff')
def pupil(at, R_, l, sr, seed):
    """round, laid on in rings, and a light in it. l: where it looks, in the world"""
    t1 = nz(np.cross(np.array([0, 1., 0], F), l)); t2 = np.cross(l, t1); O = []
    for j, (k, n) in enumerate(((.84, 9), (.50, 6), (.16, 3))): g = (np.arange(n) / n * 6.2832)[:, None] + np.linspace(-.62, .62, 7)[None] * (1 + .5 * j) * 6.2832 / n; a = sr * k; P = l * F(math.cos(a)) + (t1 * np.cos(g)[..., None] + t2 * np.sin(g)[..., None]) * F(math.sin(a)); O.append(ink((np.asarray(at, F) + P * F(R_ * (1.078 + .012 * j))).astype(F), P.astype(F), R_ * sr * .44, h=.12, a=K0, b=K0 + .01, seed=seed + 7 * j, g=.05))
    d = nz(l - t1 * F(sr * .40) + t2 * F(sr * .42)); O.append(pull_(at + (d - t1 * F(.07)) * F(R_ * 1.134), at + (d + t1 * F(.07)) * F(R_ * 1.134), R_ * .075, seed=seed + 40, m=7, face=d, col=np.array([1., 1., 1.]), h=.3, wob=0.)); return cat(*O)
def fish(t, r, sp, eye, R=np.eye(3), at=(0, 0, 0), look_=(0, 0, 1), wake=0., gawp=0., flap=1., long_=.30, flush=0., BODY=BODY):
    """r: how big it is, sp 0 to 1: how far the thorns stand, eye: the camera, wake: how wide the eyes are, gawp: the mouth, flush: how red"""
    R = np.asarray(R, F); at = np.asarray(at, F); ax = np.array([1., .95 + .05 * sp, 1. + long_ * (1 - sp)], F) * F(r); put = lambda P: (np.asarray(P, F) @ R.T + at).astype(F); K = []
    d, a, v, u = skin(); s = np.linspace(-1, 1, 5, dtype=F); q = 2.9 / math.sqrt(len(d)); P = nz(d[:, None] + a[:, None] * (s * q * 1.35)[None, :, None]); N = nz(P / ax); lift = 1. + .035 * u; K.append(ink(put(P * ax * lift[:, None, None].astype(F)), N @ R.T, q * r * .95 * (.8 + .5 * u), h=.30, a=ramp(BODY, v * (1 - .36 * flush)), b=ramp(BODY, np.clip(v + .16, 0, 1) * (1 - .36 * flush)), seed=31, g=.12))
    d, l, c, u = thorns(); b = aft(d); lie = nz(d * (.16 + sp) + b * (1.05 - sp)); L = r * (.16 + .40 * sp) * l; x = np.linspace(0, 1, 5, dtype=F); bend = (.10 * np.sin(t * 13 + u * 6.283) * flap)[:, None] * np.cross(d, b); root = d * ax * .97; P = root[:, None] + (lie[:, None] * x[None, :, None] + bend[:, None] * (x ** 2)[None, :, None]) * L[:, None, None]; P = put(P); K.append(ink(P, facing(P, eye), (r * .062 * (1.1 - x) ** .8)[None] * l[:, None], h=.42, a=c, b=c * .6 + .03, seed=32, g=.08))
    for sg in (-1, 1):      # the eyes stand out of the head, with a thick lid round them
        e0 = EYE * np.array([sg, 1, 1], F); R_ = r * (.235 + .06 * wake); c = e0 * ax * (1.0 + .03 * wake); K.append(turn(ball((0, 0, 0), R_, WHITE, 130, 5 + sg), R, put(c[None])[0])); K.append(pupil(put(c[None])[0], R_, nz(np.asarray(look_, F)), .50 - .16 * wake, 51 + sg))
        ph = np.linspace(0, 6.2832, 15)[:-1]; t1 = nz(np.cross(e0, np.array([0, 1., 0], F))); t2 = np.cross(t1, e0); w_ = np.linspace(-.30, .30, 5); g = ph[:, None] + w_[None]; P = c + (t1 * np.cos(g)[..., None] + t2 * np.sin(g)[..., None]) * F(R_ * 1.06) + e0 * F(.05 * r); K.append(ink(put(P), (P - c * .2) @ R.T, r * .055, h=.4, a=BODY[2], b=BODY[1], seed=33 + sg, g=.1))
    m = MOUTH * ax; t1 = np.array([1., 0, 0], F); t2 = nz(np.cross(MOUTH, t1)); o = r * (.115 + .06 * gawp); ph = np.linspace(0, 6.2832, 13)[:-1]; g = ph[:, None] + np.linspace(-.36, .36, 5)[None]; ring = lambda k, z, y=1.: m * F(1.) + (t1 * np.cos(g)[..., None] + t2 * np.sin(g)[..., None] * F(y)) * F(o * k) + MOUTH * F(z * r)      # a small round mouth, blown out like a trumpet
    K.append(ink(put(ring(1.18, .05, .8)), MOUTH @ R.T, r * .062, h=.5, a=BODY[3], b=BODY[2], seed=36, g=.1)); K.append(ink(put(ring(.55, .045, .8)), MOUTH @ R.T, r * .075, h=.1, a=K0, b=K0, seed=37, g=.1)); y = np.linspace(-.5, .5, 5)[None]; two = np.array([-1., 1.])[:, None]
    for q, ln in ((-1, .55), (1, .55)): P = m + (t1 * (two * o * .30 + 0 * y)[..., None] + t2 * (0 * two + q * o * .52 + y * o * ln)[..., None]) + MOUTH * F(.085 * r); K.append(ink(put(P), MOUTH @ R.T, r * .032, h=.4, a=(.95, .93, .86), b=(.8, .76, .66), seed=38 + q, g=.1))
    x = np.linspace(0, 1, 7, dtype=F)      # fins: they go like mad and it does not get anywhere
    def fan(o0, out, side, n, l, w, k, seed, C): f = np.linspace(-1, 1, n, dtype=F)[:, None]; dr = nz(out * np.cos(f * .75) + side * np.sin(f * .75)); nn = nz(np.cross(out, side)); P = o0 + (dr[:, None] * x[None, :, None] + nn * F(1.) * (k * np.sin(x * 2.2)[None] * (1 - .25 * np.abs(f)))[..., None].astype(F)) * F(l); P = put(P); return ink(P, facing(P, eye), (w * (.55 + .75 * x) * (1 - x ** 8 * .6))[None] * np.ones((n, 1), F), h=.4, a=ramp(C, np.linspace(.35, .9, n)), b=ramp(C, np.linspace(.2, .7, n)), seed=seed, g=.1)
    for sg in (-1, 1): K.append(fan(np.array([sg * .97, -.12, .10], F) * ax, nz(np.array([sg, -.10, -.35], F)), np.array([0, 1., 0], F), 7, r * .62, r * .085, .75 * math.sin(t * 34 + sg) * flap, 41 + sg, BODY[1:5]))
    K.append(fan(np.array([0, .95, -.30], F) * ax, nz(np.array([0, 1., -.7], F)), np.array([0, 0, 1.], F), 6, r * .42, r * .075, .4 * math.sin(t * 21) * flap, 44, BODY[1:4])); K.append(fan(np.array([0, .05, -1.02], F) * ax, np.array([0, 0, -1.], F), np.array([0, 1., 0], F), 9, r * .85, r * .10, .6 * math.sin(t * 17) * flap, 45, BODY[1:5])); return K
