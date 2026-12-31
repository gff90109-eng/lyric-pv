# -*- coding: utf-8 -*-
"""what every part of the film is made with"""
from reel import *
R = np.random.default_rng
def slam(p, air, c, t, x=0., z=0., W=2.2, H=1.6, col=BLACK, seed=0, dur=.10, each=.05, n=60, hit=.5, r=.028, up=1.7, **k):
    """a character thrown onto the canvas at t, with what flies off the brush"""
    q = p.write(c, x, z, W, H, t0=t - .012, dur=dur, each=each, col=col, seed=seed, **k)
    for j in q:
        for l, d in ((j.L, 1), (0, -1)): e, T, w = j.at(l); air.fling(e[0], e[1], j.t0 + (j.dur if d > 0 else 0), n=max(2, int(n / len(q) * (.75 if d > 0 else .25))), v=1.9, up=up, col=col, r=r, dir=math.atan2(T[1] * d, T[0] * d), spread=1.5, at=float(w))
    if hit: p.hit(x, z, .34, hit, t)
    return q
def man(p, x, z, h, t, col=WHITE, rot=0., seed=0, dur=.035, thick=None, wide=1., gait=0., jobs=True, speed=.008):
    """two strokes, and somebody stands there. gait: how he strides, or falls"""
    r = R([seed, 91]); c, s = math.cos(rot), math.sin(rot); g = gait; A = np.array([[.05, -.50], [.02, -.14], [-.15 - .06 * g, .20], [-.36 - .10 * g, .50 - .10 * abs(g)]]); B = np.array([[.02, -.16], [.12, .08], [.25 - .05 * g, .30 - .10 * g], [.42 + .04 * g, .50 - .22 * max(g, 0)]]); o = []
    for i, (Q, w) in enumerate(((A, [.082, .088, .080, .062]), (B, [.060, .085, .098, .092]))): Q = Q + r.normal(size=Q.shape) * .018; P = np.stack([x + (Q[:, 0] * c - Q[:, 1] * s) * h, z + (Q[:, 0] * s + Q[:, 1] * c) * h], 1); o.append(hand.Swipe(hand.cr(P, 7), np.interp(np.linspace(0, 3, 7), range(4), w) * h * wide, t + i * dur * .5, dur * .6, col, seed * 7 + i * 3 + 1, thick=thick or .016 + .05 * h, dirt=.06, raw=.35, speed=speed, load=h * 4))
    if jobs: p.jobs += o
    return o
def blot(p, x, z, w, h, t, col=BLACK, seed=0, thick=.014): return line(p, (x - w, z), (x + w, z), h, t, .012, col, seed, load=30., speed=0., thick=thick, dirt=0., raw=.15)
def line(p, a, b, w, t, dur, col, seed=0, bow=0., **k):
    P = np.array([a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + bow], b], float); return p.pull(hand.cr(P, 14), w, t, dur, col=col, seed=seed, **k)
def face(p, x, pos, k, keep=.3, flip=1., what='fc'):
    """keeps his face (or his mouth, eye, hand) at a place while he throws himself about"""
    f = np.array(p.actor().info(x)[what]); m = np.array([-.25, .35]); q = f + (m - f) * keep; return (pos[0] - k * q[0] * flip, pos[1] + k * q[1])
def cam_hit(t, t0, dist=3.0, yaw=0., pitch=74., fov=36., punch=.16, to=(0., .02), roll=0., drift=0., ap=.010, H=(), a=.03, w=22.):
    """the camera takes the blow: near, over the mark, and home"""
    q = t - t0; s = shake(t, H, a=a); return orb((to[0] + s[0], to[1] + s[1]), dist * (1 - punch * (1 - spring(q, w, .5))) * (1 + drift * q), yaw + drift * 22 * q, pitch, roll + s[2], fov, ap)
S = []
def begin(): global S; S = []; return S
def scene(t0, t1, **k):
    if not k.get('wet', True): k['hx'] = 2.
    def deco(cls): S.append(Scene(t0, t1, getattr(cls, 'make', lambda p, c, air: None), cls.frame, tick=getattr(cls, 'tick', None), **k)); return cls
    return deco
C_ = Cues()
def strip(g, f, w=.10, h=1.6, hi=2.5, turn=0., cam=(0., 2.91, 1.06)):
    """a long light that the wet black mirrors at the place g"""
    q = cam[1] / (cam[1] + hi); at = np.array([cam[0] + (g[0] - cam[0]) / q, hi, cam[2] + (g[1] - cam[2]) / q]); L = lamp(at, to=(g[0], 0, g[1]), w=1., h=1., e=f, lit=0.); u, v = L[4:7].copy(), L[8:11].copy(); c, s = math.cos(turn), math.sin(turn); L[4:7] = (u * c + v * s) * w; L[8:11] = (v * c - u * s) * h; return L
def quick(i, t0, t1, w, gr, co, yaw, pitch, roll, W, H, x=0., z=0., dist=2.9, seed=0, **k):
    def make(p, c, air): p.coat(gr, seed=seed + 11, rot=.0 if seed % 2 else .5); slam(p, air, w, t0, x, z, W, H, co, seed, dur=.085, **k)
    def frame(t, c, p): return dict(cam=cam_hit(t, t0, dist, yaw, pitch, roll=roll, drift=.10, H=[t0], a=.03), lamps=rig(1. + .9 * blow(t - t0, .06), yaw=seed * 37.))
    S.append(Scene(t0, t1, make, frame, hx=2.4))
def count(t0, t1, gr, co, Y, yaw, dist, pitch, seed, hw=.20, to=(0, .03)):
    def make(p, c, air):
        p.coat(gr, seed=seed, rot=.04)
        for i, (y, l) in enumerate(Y): d = 1 if i % 2 == 0 else -1; q = line(p, (-1.72 * l * d, y + .05), (1.78 * l * d, y - .07), hw, t0 - .02 + i * .022, .075, co, seed + i, bow=-.03, thick=.034); e, T, w = q.at(q.L); air.fling(e[0], e[1], q.t0 + q.dur, n=70, v=3.0, up=1.5, col=co, r=.04, dir=0. if d > 0 else math.pi, spread=.7, at=hw)
        p.hit(0, 0, .5, .5, t0)
    def frame(t, c, p): return dict(cam=cam_hit(t, t0, dist, yaw, pitch, drift=-.12, H=[t0], a=.035, punch=.22, to=to), lamps=rig(1. + 1.2 * blow(t - t0, .05)))
    S.append(Scene(t0, t1, make, frame, hx=2.4))
def part(t0, t1, x, pos, k, yaw, pitch, dist=2.6, gr=BLACK, mono=None, ln=.012, flash=1.4, what='fc', **o):
    def make(p, c, air): p.coat(gr, seed=int(t0 * 10)); p.hit(0, 0, .5, .9, t0)
    def frame(t, c, p): X = x + (t - t0) * 10; return dict(cam=cam_hit(t, t0, dist, yaw, pitch, H=[t0], a=.05, punch=.2, drift=-.10), lamps=rig(.9 + flash * blow(t - t0, .06), yaw=t0 * 80), him=dict(x=X, at=face(p, X, pos, k, .0, what=what), k=k, bg=gr, room=1., rate=.9 if t < t0 + .04 else .5, line=ln, mono=mono, dome=.07, seed=int(t * 10), **o))
    S.append(Scene(t0, t1, make, frame, pre=.1))
def riff(t0, t1, K, gr, xs, pos, k, yaw, pitch, dist, ln=.03, keep=.25, flip=1., cols=(BLACK, WHITE), what='fc', copies=None, ring=.8, n=170, soft=1., extra=None, hx=2.4, orbit=5., size=.055, stop=99999., heal=(.07, .26), **o):
    """K: the blows in it; xs: from which moment of his to which, for every blow"""
    H = [t0] + list(K)
    def make(p, c, air):
        p.coat(gr, seed=int(t0 * 7) % 97, rot=.06); r = R(int(t0 * 100))
        for i, h in enumerate(H):
            p.hit(r.normal() * .3, r.normal() * .2, .45, 1.0 if i == 0 else .7, h)
            if i: s = 1 if i % 2 else -1; p.blow(pos[0] - .25 * s, pos[1] - .10, .42, 3.6 * soft, h, .05, kind=2, dx=s, dz=r.normal() * .4); p.blow(pos[0] + .3 * s, pos[1] + .45, .5, 2.6 * soft, h, .05, kind=2, dx=-s, dz=r.normal() * .4); p.blow(pos[0], pos[1], .35, 2.0 * s * soft, h, .06, kind=1)
            air.fling(pos[0], pos[1] + .1, h, n=n if i == 0 else n // 2, v=3.4, up=3.0, col=cols[i % len(cols)], r=size, ring=ring, at=.4)
        extra and extra(p, c, air)
    def frame(t, c, p):
        q, i = last(H, t); i = max(i, 0); a, b = xs[i]; X = a + (b - a) * snap(q, .30, 2.6) + 9 * max(q - .30, 0); rt = .95 if i == 0 else .05 if q < heal[0] else .12 + .7 * ss(*heal, q); cp = None
        if copies: cp = [dict(fig=(*face(p, X, (cx, cz), kk, 0., fl, 'mid'), kk, 0.), flip=fl) for cx, cz, kk, fl in copies]
        return dict(cam=cam_hit(t, H[i], dist, yaw + orbit * (t - t0) * 2, pitch, H=H, a=.055, punch=.14 if i else .30, drift=-.04, roll=(-1) ** i * 2.), lamps=rig(1. + 1.1 * blow(q, .06), yaw=20 * i), him=None if t > stop else dict(x=X, at=face(p, X, pos, k, keep, flip, what), k=k, bg=gr, room=1., rate=rt, line=ln, seed=int(t * 12), flip=flip, gape=.25 * blow(q, .12), jaw=.35 * blow(q, .12), copies=cp, **o), tau=.20)
    S.append(Scene(t0, t1, make, frame, pre=.04, hx=hx))
def wipe(t, y=0., w=.55, col=BLACK, d=1, dur=.16): return lambda p, c, air: (line(p, (-2.9 * d, y + .1), (2.9 * d, y - .1), w, t, dur, col, int(t * 10), thick=.05, load=20., speed=.03), air.fling(1.9 * d, y, t + dur * .6, n=160, v=3.4, up=1.6, col=col, r=.05, dir=0. if d > 0 else math.pi, spread=1.2, at=.5))
