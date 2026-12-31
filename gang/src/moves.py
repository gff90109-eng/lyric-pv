# -*- coding: utf-8 -*-
"""what keeps a thing alive between two blows: it hangs, it swings, it is squashed, it flaps, it talks"""
from stage import *
_B = C_.beats
def bt(t): return float(np.interp(t, _B, np.arange(len(_B))))      # how many beats have gone by
def pump(t, k=3.2, n=1., ph=0.): return math.exp(-((bt(t) / n + ph) % 1.) * k * n)      # struck on every n-th beat, then let go
def swing(t, n=2., ph=0.): return math.sin(6.28318 * (bt(t) / n + ph))      # there and back in n beats
def voice(t, g=2., k='voc_rms'): return clamp(C_.e(k, t) * g)
def lin(K, M, at=(0, 0, 0), t=(0, 0, 0)):
    """squashed, sheared, drawn out: any straight change about one point"""
    M = np.asarray(M, F).reshape(3, 3); at = np.asarray(at, F); N = K['N']; T = nz(K['P'][:, -1:] - K['P'][:, :1]); S = nz(np.cross(N, T)) @ M.T; return new(K, P=((K['P'] - at) @ M.T + at + np.asarray(t, F)).astype(F), N=nz(N @ np.linalg.inv(M).astype(F)).astype(F), w=(K['w'] * np.sqrt(dot(S, S))).astype(F))
def squash(K, q, at=(0, 0, 0), ax=1, sh=(0., 0.)):
    """q > 0: pressed flat and so much the wider, q < 0: drawn out. sh: how far the top leans over, sideways and towards us"""
    s = np.full(3, 1 / math.sqrt(max(1 - q, .1))); s[ax] = 1 - q; M = np.diag(s); M[0, 1] += sh[0]; M[2, 1] += sh[1]; return lin(K, M, at)
def gape(K, at, g, hw, R=np.eye(3)):
    """a mouth: what is above the middle goes up, what is below goes down, and at the corners they stay together"""
    c = (mid(K) - np.asarray(at, F)) @ np.asarray(R, F); k = np.clip(1 - (c[:, 0] / hw) ** 2, 0, 1) ** .7; return each(K, t=(np.where(c[:, 1] > 0, .40, -.60) * g * k)[:, None] * np.asarray(R, F)[:, 1][None])
def maw(at, g, hw, R=np.eye(3), z=0., C=rgb('#060304', '#12060a'), T=rgb('#c01432', '#ff4a24'), seed=0):
    """and what one sees when it is open"""
    m = 7; y = np.linspace(-.92, .92, m); x = np.sqrt(np.maximum(1 - y * y, .02)) * hw * .86; g = max(g, .02); o = np.zeros(m); A = pull_(np.stack([-x, -.1 * g + y * g * .5, o + z], 1), np.stack([x, -.1 * g + y * g * .5, o + z], 1), g * .5 / m * 1.9, seed=seed, m=9, col=C[0], col2=C[1], h=.3, wob=.0); tx = hw * .46; B = pull_([(-tx, -.42 * g, z + .02), (-tx * .8, -.30 * g, z + .03)], [(tx, -.42 * g, z + .02), (tx * .8, -.30 * g, z + .03)], g * .11, seed=seed + 1, m=9, col=T[0], col2=T[1], h=.4, bow=-.06, wob=0.); return turn(cat(A, B), R, at)
def flag(K, t, x0, y0, s, k=.05, f=9., ph=0.):
    """hangs by its left end in the wind: a wave runs through it and is highest at the loose end"""
    def g(Q): x = (Q[..., 0] - x0) / s; a = s * k * np.clip(.25 + x, .1, 1.4); return np.stack([Q[..., 0] - .35 * a * (1 - np.cos(5.2 * x - f * t + ph)), Q[..., 1] + a * np.sin(4.6 * x + 1.1 * (Q[..., 1] - y0) / s - f * t + ph), Q[..., 2] + 1.9 * a * np.sin(4.0 * x - f * t + ph + 1.1)], -1)
    return warp(K, g, 2e-3)
def rings(t, t0, at, dirn, C, n=2, v=5., R=(.2, .9), life=.36, w=.035, seed=0, gap=.07):
    """a voice one can see"""
    d = nz(np.asarray(dirn, F)); O = []
    for j in range(n):
        q = t - t0 - gap * j
        if 0 < q < life: x = q / life; K = hoop(np.asarray(at, F) + d * F(v * q * (1 - .35 * x)), R[0] + (R[1] - R[0]) * x, w * (1.2 - x), np.atleast_2d(C), n=9, axis_=tuple(d), seed=seed + j, m=9); O.append(grow(K, np.clip(np.full(len(K['P']), 1.15 - x), .05, 1)))
    return O
