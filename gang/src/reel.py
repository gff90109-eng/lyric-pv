# -*- coding: utf-8 -*-
"""time: what is painted when, from where it is seen, and what holds it together"""
import os, sys, json, math, time, subprocess, numpy as np
from paint import *
from boil import boil, beat; from ff import ffmpeg
SONG = os.environ.get('PV_SONG') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'demo', 'song')
BOIL = float(os.environ.get('BOIL', 1.))
HALO = 0.      # light that was too bright for the film: (near, wide, how red). only a scene that really shines asks for it
FPS = 30; LEAD = .022; DATA = hand.DATA; FF = ffmpeg()
clamp = lambda x, a=0., b=1.: a if x < a else b if x > b else x
mix = lambda a, b, t: a + (b - a) * t
def ss(a, b, x): t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t)
def spring(q, w=24., z=.42):
    if q <= 0: return 0.
    d = w * math.sqrt(1 - z * z); return 1 - math.exp(-z * w * q) * (math.cos(d * q) + z * w / d * math.sin(d * q))
def blow(q, tau=.10, a=.0): return 0. if q < 0 else math.exp(-q / tau) if a <= 0 else min(q / a, 1.) * math.exp(-max(q - a, 0) / tau)
def snap(q, d=.22, p=4.): q = clamp(q / d); return 1 - (1 - q) ** p
def ease(q, d=1.): q = clamp(q / d); return q * q * q * (q * (6 * q - 15) + 10)
def last(L, t): k = int(np.searchsorted(L, t + 1e-6)) - 1; return (t - L[k], k) if k >= 0 else (9., -1)
def run(t, K):
    """(time, value, how): 'c' cut, 's' spring, 'n' snap, a number: softly over so many seconds"""
    v = np.asarray(K[0][1], float)
    for tk, x, h in K[1:]:
        if t < tk: break
        x = np.asarray(x, float); q = t - tk; v = x if h == 'c' else v + (x - v) * (spring(q, 20., .5) if h == 's' else snap(q) if h == 'n' else ease(q, h))
    return v if v.ndim else float(v)
def orb(to=(0, 0, 0), dist=3., yaw=0., pitch=90., roll=0., fov=36., ap=0., fd=None):
    """pitch 90 looks straight down, yaw 0 from the near side"""
    y, p = math.radians(yaw), math.radians(pitch); to = np.asarray(to if len(to) == 3 else (to[0], 0., to[1]), float); ro = to + dist * np.array([math.sin(y) * math.cos(p), math.sin(p), math.cos(y) * math.cos(p)]); up = np.array([-math.sin(y) * math.sin(p), math.cos(p), -math.cos(y) * math.sin(p)]); z = nrm(to - ro); x = nrm(np.cross(z, up)); v = np.cross(x, z); r = math.radians(roll)
    return dict(ro=ro, cx=x * math.cos(r) + v * math.sin(r), cy=v * math.cos(r) - x * math.sin(r), cz=z, fov=math.tan(math.radians(fov) / 2), ap=ap, fd=dist if fd is None else fd)
def shake(t, H, V=None, a=.03, f=11., tau=.11, seed=0):
    """x, z, roll: what a blow does to whoever holds the camera"""
    o = np.zeros(3)
    for i, h in enumerate(H):
        q = t - h
        if 0 <= q < tau * 6: r = np.random.default_rng([seed, int(h * 1000)]); ph = r.random(3) * 6.28; o += (V[i] if V is not None else 1.) * math.exp(-q / tau) * np.sin(6.28 * f * q * np.array([1., 1.13, .8]) + ph) * [a, a, a * 40]
    return o
class Cues:
    def __init__(s, p=os.path.join(SONG, 'cues.json')):
        c = json.load(open(p, encoding='utf-8')); s.raw = c
        for k in ('kick', 'snare', 'tom', 'hat', 'crash', 'bass_on', 'gtr_on', 'hits'): setattr(s, k, np.array([q['t'] for q in c[k]])); setattr(s, k + '_v', np.array([q.get('v', 1.) for q in c[k]]))
        s.beats = np.array([b['t'] for b in c['beats']]); s.bars = np.array([b if not isinstance(b, dict) else b['t'] for b in c['bars']]); s.drum = np.sort(np.concatenate([s.kick, s.snare])); z = np.load(os.path.join(SONG, 'env60.npz')); s.env = {k: z[k] for k in z.files}; s.ly = [l for l in json.load(open(os.path.join(SONG, 'lyrics.json'), encoding='utf-8')) if l.get('chars')]
    def e(s, k, t): a = s.env[k]; x = clamp(t * 60, 0, len(a) - 1.001); i = int(x); return float(a[i] * (1 - x + i) + a[i + 1] * (x - i))
    def line(s, n): return [(c['s'], c['t0'], c['t1']) for c in next(l for l in s.ly if l['line'] == n)['chars']]
    def within(s, k, a, b): q = getattr(s, k); v = getattr(s, k + '_v') if hasattr(s, k + '_v') else np.ones(len(q)); m = (q >= a) & (q < b); return q[m], v[m]
class Air:
    """paint that flies; where it comes down it stays"""
    G = 7.
    def __init__(s, p): s.p = p; s.a = np.zeros((0, 9)); s.r = np.random.default_rng(3)
    def fling(s, x, z, t, n=60, v=2., up=2.2, col=0, r=.030, dir=None, spread=6.28, at=.05, y=.03, land=True, seed=None, ring=0.):
        """n drops from a place. dir: which way (radians), spread: how wide"""
        g = np.random.default_rng([int(t * 1000), int((x + 9) * 100), 7 if seed is None else seed]); a = (dir or 0.) + (g.random(n) - .5) * spread if dir is not None else g.random(n) * 6.283; k = g.random(n); sp = v * (.15 + .85 * k ** 1.5); vy = up * (.20 + .80 * g.random(n) ** 1.6); rad = r * (.10 + .90 * g.random(n) ** 3.2); q = ring + at * g.random(n) ** .5; X = np.broadcast_to(x, n) + np.cos(a) * q; Z = np.broadcast_to(z, n) + np.sin(a) * q; t0 = t + g.random(n) * .03
        A = np.stack([X, np.full(n, y), Z, np.cos(a) * sp, vy, np.sin(a) * sp, rad, t0, np.full(n, col)], 1); s.a = np.vstack([s.a, A]); T = (vy + np.sqrt(vy * vy + 2 * s.G * y)) / s.G
        if land:
            cx, cz, hx, hz = s.p.win
            for i in range(n):
                xx, zz = X[i] + A[i, 3] * T[i], Z[i] + A[i, 5] * T[i]
                if rad[i] > .004 and (s.p.roam or (abs(xx - cx) < hx and abs(zz - cz) < hz)): s.p.drop(xx, zz, rad[i] * 1.5, t0[i] + T[i], col, h=rad[i] * .55, dx=np.cos(a[i]) * sp[i] * .5, dz=np.sin(a[i]) * sp[i] * .5, seed=i)
    def pack(s, t):
        if not len(s.a): return np.zeros((0, 10))
        q = t - s.a[:, 7]; y = s.a[:, 1] + s.a[:, 4] * q - .5 * s.G * q * q; m = (q >= 0) & (y > -.01); A, q, y = s.a[m], q[m], y[m]
        if not len(A): return np.zeros((0, 10))
        V = np.stack([A[:, 3], A[:, 4] - s.G * q, A[:, 5]], 1); sp = np.linalg.norm(V, axis=1) + 1e-6; D = V / sp[:, None]; r = A[:, 6]; C = np.zeros((len(A), 3)); c = A[:, 8].astype(int); C[c > 0, c[c > 0] - 1] = 1; X = np.stack([A[:, 0] + A[:, 3] * q, y, A[:, 2] + A[:, 5] * q], 1); st = np.clip(sp * .35, .2, 1.6) * (1.2 - np.minimum(q, .8)); h = np.hstack([X, (r / (1 + .25 * st))[:, None], D * (r * .30 * st)[:, None], C]); m = r > .010; u = (A[:, 7] * 1e4 % 1.)
        nk = np.hstack([X - D * (r * (1.25 + .5 * st))[:, None], (r * (.30 + .12 * u))[:, None], D * (r * .85 * st)[:, None], C])[m]; bd = np.hstack([X - D * (r * (2.1 + 1.5 * st + u))[:, None], (r * (.24 + .22 * (1 - u)))[:, None], D * (r * .15)[:, None], C])[m]; o = np.vstack([h, nk, bd]); return o[o[:, 1] > -.01][:8000]
def rig(key=1., soft=1., side=1., yaw=0., low=0., near=1., size=.20):
    """one hard flash, two long lights that only the wet shows. yaw turns the flash round"""
    a = math.radians(yaw); R = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); x, z = np.array([-2.6, -1.9]) @ R * near; return [lamp((x, (1.7 - low) * near, z), w=size, h=size, e=270. * key * near ** 2 * (.2 / size) ** 2, mir=0., hard=1.), lamp((0., 3.0, -4.2), to=(0, 0, .2), w=2.6, h=.35, e=4. * soft, lit=0.), lamp((3.6, 1.5, -.4), w=.16, h=1.5, e=7. * side, lit=0.)]
class Scene:
    """one picture and what becomes of it"""
    def __init__(s, t0, t1, make, frame, pre=0., hx=2., sub=3, tick=None, roam=False, wet=True): s.t0, s.t1, s.make, s.frame, s.pre, s.hx, s.sub, s.tick, s.roam, s.wet = t0, t1, make, frame, pre, hx, sub, tick, roam, wet      # wet=False: there is no canvas at all, only strokes in space
class Reel:
    def __init__(s, W=960, H=540, spp=8, grid=(2560, 1440), fps=FPS): s.g = GPU(); s.p = Paint(s.g, *grid, vis=(W, H)); s.c = Cues(); s.W, s.H, s.spp, s.fps = W, H, spp, fps
    @staticmethod
    def check(L):
        for a, b in zip(L, L[1:]): assert abs(a.t1 - b.t0) < 1e-6, (a.t0, a.t1, b.t0)
    def scene(s, sc, sink, a=None, b=None, every=1):
        p = s.p; F = s.fps; f0 = int(math.ceil((sc.t0 - LEAD) * F - 1e-6)); f1 = int(math.ceil((sc.t1 - LEAD) * F - 1e-6)); fa = f0 if a is None else max(f0, int(math.ceil((a - LEAD) * F - 1e-6))); fb = f1 if b is None else min(f1, int(math.ceil((b - LEAD) * F - 1e-6)))
        if fa >= fb: return
        if sc.wet: p.clear(0, hx=sc.hx)
        p.roam = sc.roam; p.t = f0 / F + LEAD - sc.pre - 1 / F; s.air = Air(p); s.mem = {}; sc.make(p, s.c, s.air)
        if sc.wet: p.keep()
        if sc.pre > 0 and sc.wet: s.adv(sc, p.t + sc.pre, 1 / F)
        for i in range(f0 if sc.wet else fa, fb):
            t = i / F + LEAD
            if sc.wet: S = s.adv(sc, t, 1 / F)
            if i < fa or (i - fa) % every or (getattr(s, 'want', None) and i not in s.want): sc.wet and s.g.flush(); continue
            if sc.wet: p.wet = None; p.skin(wav=S.get('wav', 1.), k=S.get('fat', 1.)); S.get('sea') and p.sea(**S['sea']); p.loose(s.air.pack(t))
            else: p.him = p.men = p.wet = None; S = dict(top=-1., **{k: v for k, v in sc.frame(t, s.c, p).items() if k != 'top'}); p.loose(np.zeros((0, 10)))
            S1 = sc.frame(t + .5 / F, s.c, p); c, c1 = S['cam'], dict(S1['cam'])
            if S.get('ink') and BOIL: S['ink'] = boil(S['ink'], t, beat(s.c, t), BOIL * S.get('boil', 1.), c['ro']); S1['ink'] = boil(S1['ink'], t + .5 / F, beat(s.c, t + .5 / F), BOIL * S1.get('boil', 1.), c1['ro'])
            if S.get('dolly'): c1['ro'] = np.array([0., 0., 0.]) + np.asarray(c1['ro']) / S['dolly'] ** (.5 / F); c1['fd'] = c1['fd'] / S['dolly'] ** (.5 / F)
            if S.get('grow'): a = np.array([S['grow'][1], 0., S['grow'][2]]); c1['ro'] = a + (np.asarray(c1['ro']) - a) / S['grow'][0] ** (.5 / F); c1['fd'] = c1['fd'] / S['grow'][0] ** (.5 / F)      # it is the painting that grows, but the shutter sees somebody coming nearer
            cam = dict(c, ro1=c1['ro'], cx1=c1['cx'], cy1=c1['cy'], cz1=c1['cz'], fov1=c1['fov'], fd1=c1['fd'], shut=S.get('shut', 1.)); sink(i, p.shoot(cam, S.get('lamps') or rig(), spp=S.get('spp', s.spp), ex=S.get('ex', 1.1), rough=S.get('rough', .17), sky=S.get('sky', (.020, .021, .023)), vig=S.get('vig', .25), grain=S.get('grain', .035), sat=S.get('sat', 1.05), fade=S.get('fade', 1.), bounce=S.get('bounce', 1.), top=S.get('top', .22), vol=S.get('vol'), stp=S.get('stp', 1.), folk=S.get('folk'), folk1=S1.get('folk'), words=S.get('words'), words1=S1.get('words'), ink=S.get('ink'), ink1=S1.get('ink'), far=S.get('far', (40., 12.)), pal=S.get('pal'), yel=S.get('yel', (.98, .66, .012)), built=S.get('built'), sp=S.get('sp'), sb=S.get('sb', (0., 0., 0., 0.)), haze=S.get('haze'), bg=S.get('bg'), back=S.get('back', 0.), face=S.get('face'), halo=S.get('halo', HALO), defs=S.get('defs'), res=S.get('res'), pool=S.get('pool'), floor=S.get('floor'), edge=S.get('edge', 0. if S.get('him') else 1.), seed=i))
    def adv(s, sc, t, h):
        p = s.p; S = None
        while p.t < t - 1e-6:
            d = min(h, t - p.t); S = sc.frame(p.t + d, s.c, p); q = S.get('him')
            if q: q = dict(q); p.pose(q.pop('x'), **q)
            else: p.him = None
            if S.get('men'): p.crowd(**S['men'])
            else: p.men = None
            S.get('win') and p.move(*S['win']); S.get('grow') and p.move(k=S['grow'][0] ** d, at=S['grow'][1:3], turn=(S['grow'][3] if len(S['grow']) > 3 else 0.) * d, hk=S['grow'][0] ** (d * S.get('hk', .4))); sc.tick and sc.tick(p, s.c, s.air, p.t + d, d); p.tau = S.get('tau', .16); p.lev = S.get('lev', .25); p.step(d, sub=sc.sub, pull=S.get('pull', (0., 0.)), crisp=S.get('crisp', .5), drip=S.get('drip', (0., 0.)))
        return S or sc.frame(t, s.c, p)
VF = 'scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709'  # say the matrix out loud: an older ffmpeg converts with 601 and still writes 709 on the label
class Video:
    def __init__(s, path, W, H, crf=16, fps=FPS): s.p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-vf', VF, '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path], stdin=subprocess.PIPE); s.n = 0
    def __call__(s, i, a): s.p.stdin.write(np.ascontiguousarray(a[..., :3]).tobytes()); s.n += 1
    def close(s): s.p.stdin.close(); s.p.wait()
