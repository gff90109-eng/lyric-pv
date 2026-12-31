# -*- coding: utf-8 -*-
"""what is going on in the rooms he falls through. every room has to be understood at one glance"""
from props import *
from moves import bt, pump, swing, squash, lin
from puffer import pupil
FLESHY = rgb('#5a0320', '#c8184e', '#ff5f86', '#ffb8b8')
# ---- an eye as big as the room
@hold
def white_(R): r = rng(5); K = ball((0, 0, 0), R, rgb('#fff6ea', '#ffffff', '#ffe9e0', '#ffdcd6'), 300, 3); n = 13; a = np.arange(n) / n * 6.2832 + r.normal(size=n) * .12; s = np.linspace(0, 1, 9)[None]; el = 1.50 - s * r.uniform(.35, .75, n)[:, None]; aa = a[:, None] + .10 * np.sin(s * 11 + r.random(n)[:, None] * 6.28) * s; P = np.stack([np.sin(el) * np.cos(aa), np.sin(el) * np.sin(aa), np.cos(el)], -1); return [K, ink((P * R * 1.012).astype(F), P.astype(F), (R * .016 * (1.1 - s)) * np.ones((n, 1)), h=.4, a=RD, b=rgb('#7a040a'), seed=6)]
def iris_(at, R, l, pup, iris, C, seed=0):
    """what looks: a ring of paints, a black line round it, the pupil"""
    at = np.asarray(at, F); l = nz(np.asarray(l, F)); t1 = nz(np.cross(np.array([0, 1., 0], F), l)); t2 = np.cross(l, t1); Rl = np.stack([t1, t2, l], 1); n = 54; r = rng(seed + 9); C = np.stack(C); c = C[r.integers(len(C), size=n)]; a = np.arange(n) / n * 6.2832; e = np.linspace(pup * .8, iris, 5)[None] * np.ones((n, 1)); aa = a[:, None] + 0 * e; P = np.stack([np.sin(e) * np.cos(aa), np.sin(e) * np.sin(aa), np.cos(e)], -1).astype(F) @ Rl.T; K = [ink(at + P * F(R * 1.055), P, R * np.sin(e) * 6.2832 / n * .72, h=.34, a=c, b=c[r.permutation(n)], seed=seed + 1)]
    a = np.arange(16) / 16 * 6.2832; g = a[:, None] + np.linspace(-.24, .24, 5)[None]; P = (np.stack([math.sin(iris) * np.cos(g), math.sin(iris) * np.sin(g), math.cos(iris) + 0 * g], -1).astype(F)) @ Rl.T; return K + [ink(at + P * F(R * 1.068), P, R * .035, h=.4, a=K0, b=rgb('#04200f'), seed=seed + 2), pupil(at, R * 1.015, l, pup, seed + 60)], Rl
def eye(at, R, look_, lid=0., pup=.30, iris=.66, C=(GR, rgb('#0a5a34'), rgb('#7fe08a'), YE), seed=0):
    """look_: where it looks, lid 0 to 1: how far it is shut, pup, iris: how wide (radians)"""
    at = np.asarray(at, F); I, Rl = iris_(at, R, look_, pup, iris, C, seed); K = [turn(k, Rl, at) for k in white_(R)] + I
    s = np.linspace(.04, math.pi - .04, 13)[None]
    def lids(f0, f1, n, seed, w): f = np.linspace(f0, f1, n)[:, None]; P = np.stack([-np.cos(s) + 0 * f, np.sin(s) * np.sin(f), np.sin(s) * np.cos(f)], -1).astype(F); v = np.linspace(.0, 1., n); return ink(at + P * F(R * 1.10), P, (R * abs(f1 - f0) / n * 1.0) * (.30 + .70 * np.sin(s)) * np.ones((n, 1)), h=.4, a=ramp(FLESHY, 1 - .75 * v), b=ramp(FLESHY, .8 - .7 * v), seed=seed)
    up, lo = .80 - 1.15 * lid, -.66 + .28 * lid; K += [lids(up, 1.75, 11, seed + 21, .1), lids(lo, -1.75, 9, seed + 22, .1)]; m = 15; x = np.linspace(.42, math.pi - .42, m); d = np.stack([-np.cos(x), np.sin(x) * math.sin(up), np.sin(x) * math.cos(up)], 1).astype(F); o = nz(d + np.array([0, .75 - 1.2 * lid, .35], F) + np.stack([-np.cos(x) * .5, 0 * x, 0 * x], 1).astype(F)); q = np.linspace(0, 1, 5, dtype=F)[None, :, None]; P = at + d[:, None] * F(R * 1.12) + (o[:, None] * q + np.array([0, .35, 0], F) * q * q) * F(R * .42); K.append(ink(P.astype(F), (0, 0, 1), (R * .045 * (1.1 - q[..., 0])) * np.ones((m, 1), F), h=.4, a=K0, b=K0, seed=seed + 23)); return K
# ---- a birthday cake, and somebody comes down through the middle of it
def cake(t, at, s=1., hit=None):
    """hit: (when, x)"""
    K = [cake_(), sticks_()] + ([flames(t)] if hit is None or t < hit[0] + .03 else []); K = [squash(k, .16 * pump(t, 3.) - .04, (0, 0, 0), sh=(.05 * swing(t, 2), 0)) for k in K]
    if hit is not None and t > hit[0] - .02:
        for i, k in enumerate(K): c = mid(k); r = rng([7, i]); n = len(c); q = np.maximum(t - hit[0] - np.maximum(2.4 - c[:, 1], 0) * .17 - .10 * np.abs(c[:, 0] - hit[1]), 0); d = nz(c * np.array([1.3, .25, 1.3]) + np.array([-hit[1] * .6, .75, .45]) + r.normal(size=(n, 3)) * .35); v = r.uniform(1.5, 7., n); T = d * (v * (1 - np.exp(-2.4 * q)) / 1.6)[:, None]; T[:, 1] -= 5.2 * q * q; T[:, 1] = np.maximum(T[:, 1], .08 - c[:, 1] + .12 * r.random(n)); K[i] = each(k, v=r.normal(size=(n, 3)) * (np.minimum(q, .8) * 6)[:, None], t=T.astype(F))
    return [turn(k, None, at, s) for k in K]
# ---- a clock that has gone mad
@hold
def case_(C): K = raw('alarm_clock_01'); x = EXTRA_.pop('alarm_clock_01'); O = statue('alarm_clock_01', np.array(C, F), light=(-.4, .5, .7), seed=3, lvl=1); EXTRA_['alarm_clock_01'] = x; return five(O, dial(*ALARM))
import ink as _i
EXTRA_ = _i.EXTRA
def clock(C, R, at, s, a=0., b=0.): return turn(cat(case_(tuple(map(tuple, np.asarray(C).tolist()))), pointers(*ALARM, a, b)), R, at, s)
@hold
def set_(C, seed=5): x = EXTRA_.pop('Television_01'); O = statue('Television_01', np.array(C, F), light=(-.4, .5, .7), seed=seed); EXTRA_['Television_01'] = x; return O
def telly(t, C, R, at, s, seed=0, e=1.4): return turn(cat(set_(tuple(map(tuple, np.asarray(C).tolist()))), tube_on(t, seed, e)), R, at, s)      # and its picture jumps
# ---- one that is held up by the scruff of the neck
def hold_up(t, x, y, C=BLOOD, size=26.):
    """a giant's hand through the ceiling. gives the hand and where its finger tips are"""
    H_ = np.array([x + .30 * swing(t, 4), y + 3.55 + .20 * abs(swing(t, 2)), -1.75]); f = lambda H_: arm(H_ + np.array([-.034, .262, -.045]) * size, H_, pole=(1, 0, 0), fdir=(.10, -1, .16), palm=(.9, .1, .45), hand='pinch', size=size, C=C, seed=3, lvl=9, only='fore', light=(-.4, .5, .7))[0]; A = f(H_); k = tips_(size); return A, mid(A)[k].mean(0)
@hold
def tips_(size): H_ = np.array([0, 3.55, -1.75]); A = arm(H_ + np.array([-.034, .262, -.045]) * size, H_, pole=(1, 0, 0), fdir=(.10, -1, .16), palm=(.9, .1, .45), hand='pinch', size=size, C=BLOOD, seed=3, lvl=9, only='fore')[0]; return np.argsort(mid(A)[:, 1])[:24]
# ---- a wooden horse on its pole
def carousel(t, x, y0, y1, z, s, C, seed=0, ph=0.):
    """goes up and down for ever"""
    y = y0 + (y1 - y0) * .5 + .16 * s * math.sin(6.28318 * (bt(t) / 2 + ph)); n = 15; yy = np.linspace(y0, y1, n); P = pull_(np.stack([np.full(n, x - .10), yy, np.full(n, z)], 1), np.stack([np.full(n, x + .10), yy + (y1 - y0) / n * .8, np.full(n, z)], 1), (y1 - y0) / n * .80, seed=seed + 5, m=5, col=np.stack([RD, WHT])[np.arange(n) % 2], h=.4, wob=0.); H = statue('horse_statue_01', C, light=(-.4, .5, .7), R=rot(.62 + .20 * swing(t, 4, ph), 0, .10 * math.cos(6.28318 * (bt(t) / 2 + ph)))[0], t=(x, y, z + .1), s=s, seed=seed, streak=.26, ao=.8, cav=.4); return [P, H]
