# -*- coding: utf-8 -*-
"""the wet painting: pulls of the brush, drops, blows, and the picture of it"""
import numpy as np, math, os, sys
from gpu import GPU
import hand
from perf import Perf
from folk import Folk, cells
nrm = lambda v: np.asarray(v, float) / np.linalg.norm(v)
BLACK, WHITE, YELLOW, RED = 0, 1, 2, 3
def look(ro, to, up=(0, 1, 0), fov=35., ap=0., fd=None):
    ro, to = np.asarray(ro, float), np.asarray(to, float); z = nrm(to - ro); x = nrm(np.cross(z, up)); y = np.cross(x, z)
    return dict(ro=ro, cx=x, cy=y, cz=z, fov=math.tan(math.radians(fov) / 2), ap=ap, fd=float(np.linalg.norm(to - ro)) if fd is None else fd)
def lamp(at, to=(0, 0, 0), w=1., h=1., e=30., up=(0, 1, 0), mir=1., lit=1., hard=0., cone=0.):
    at = np.asarray(at, float); z = nrm(np.asarray(to, float) - at); u = np.cross(z, up); u = nrm(u) if np.linalg.norm(u) > 1e-3 else np.array([1., 0, 0]); v = np.cross(u, z); e = np.atleast_1d(np.asarray(e, float)); e = np.repeat(e, 3) if e.size == 1 else e
    return np.concatenate([[*at, mir], [*(u * w), lit], [*(v * h), hard], [*e, math.cos(math.radians(cone)) if cone else 0.]])
class Paint:
    def __init__(s, g, W=2560, H=1440, hx=2., vis=(1280, 720)):
        s.g = g; s.W, s.H = W, H; s.win = (0., 0., hx, hx * H / W); T = g.tex; s.C, s.C1 = T(W, H), T(W, H); s.Z, s.Z1 = T(W, H, fmt='rgba32float'), T(W, H, fmt='rgba32float'); w, h = W // 2, H // 2; s.U, s.U1 = T(w, h), T(w, h); s.mg = []; a, b = w, h
        while min(a, b) > 14 and len(s.mg) < 7: s.mg.append([T(a, b, fmt='rgba32float'), T(a, b, fmt='rgba32float')]); a, b = a // 2, b // 2
        w, h = W // 4, H // 4; s.V, s.V1 = T(w, h, fmt='rgba32float'), T(w, h, fmt='rgba32float'); s.R0, s.R = T(W, H, fmt='rgba32float'), T(W, H, fmt='rgba32float'); s.wet = None; s.clean = None
        s.GC, s.GR, s.GZ = T(W, H), T(W, H, fmt='rgba32float'), T(W, H, fmt='rgba32float'); s.tk = 0; s.size(*vis); s.th, s.gc, s.gi = g.buf(8192 * 48), g.buf(64 * 24 * 64 * 8), g.buf(4 * 131072); s.none = dict(gb=(0, 0, 0, 1), gn=(1, 1, 1, 0)); s.gu = s.none; s.jobs = []; s.blows = []; s.hits = []; s.drops = []; s.t = 0.; s.tau = .16; s.lev = .25; s.perf = None; s.him = None; s.pool = []; s.clear()
    def size(s, w, h): s.vw, s.vh = w, h; s.acc = s.g.buf(w * h * 16); s.out = s.g.tex(w, h, fmt='rgba8unorm')
    def clear(s, col=BLACK, hx=None):
        if hx: s.win = (0., 0., hx, hx * s.H / s.W)
        s.win = (0., 0., *s.win[2:]); s.gw = s.win; s.roam = False; c = np.zeros((s.H, s.W, 4), np.float16)
        if col: c[..., col - 1] = 1
        s.C.put(c); s.Z.put(np.zeros((s.H, s.W, 4), np.float32)); s.U.put(np.zeros((s.U.h, s.U.w, 4), np.float16)); s.mg[0][0].put(np.zeros((s.U.h, s.U.w, 4), np.float32)); s.V.put(np.zeros((s.V.h, s.V.w, 4), np.float32)); s.jobs, s.blows, s.hits, s.drops, s.top = [], [], [], [], []; s.him = None; s.men = None
    # ---- events
    def write(s, *a, **k): q = hand.write(*a, **k); s.jobs += q; return q
    def pull(s, P, w, t0, dur, **k): q = hand.Swipe(P, w, t0 or 0., dur, **k); s.put(q.piece(0, q.L)) if t0 is None else s.jobs.append(q); return q      # t0 None: it is there already
    def blow(s, x, z, r, v, t, dur=.05, kind=0, dx=0., dz=0.): s.blows.append((x, z, r, v, t, dur, kind, dx, dz))
    def hit(s, x, z, r, v, t, dur=.04): s.hits.append((x, z, r, v, t, dur))
    def drop(s, x, z, r, t, col=0, h=None, dx=0., dz=0., seed=0): s.drops.append((x, z, r, t, col, h or r * .30, dx, dz, seed))
    def coat(s, col, seed=0, n=7, rot=0., dirt=.10, thick=.016, over=None):
        """a ground of a few wide pulls"""
        r = np.random.default_rng(seed); hx, hz = s.win[2], s.win[3]; R = math.hypot(hx, hz) * 1.05 if rot else hx * 1.15; E = (hz if not rot else R) / n * 1.32; co, si = math.cos(rot), math.sin(rot); o = []
        for i in range(n):
            y = ((i + .5) / n * 2 - 1) * (hz if not rot else R); d = 1 if i % 2 else -1; a = np.array([-R * d, y + r.normal() * .02]); b = np.array([R * d, y + r.normal() * .02]); t = np.linspace(0, 1, 7)[:, None]; P = a * (1 - t) + b * t; P[:, 1] += np.sin(t[:, 0] * 3.1 + r.random() * 6) * .012; o.append(hand.Swipe(np.stack([P[:, 0] * co - P[:, 1] * si, P[:, 0] * si + P[:, 1] * co], 1), E, -1., .01, col, seed * 13 + i * 5 + 3, load=R * 7, thick=thick, dirt=dirt, speed=0., raw=.6))
        s.put(sum([q.piece(0, q.L) for q in o], []))
    def keep(s): s.skin(wav=0.); s.g(s.g.comp('copy.wgsl', FMT='rgba16float'), (s.W, s.H), a=s.C, o=s.GC); s.g(s.g.comp('copy.wgsl', FMT='rgba32float'), (s.W, s.H), a=s.R, o=s.GR); s.g(s.g.comp('copy.wgsl', FMT='rgba32float'), (s.W, s.H), a=s.Z, o=s.GZ); s.gw = s.win      # the bare ground, for what lies past the edge
    def move(s, x=None, z=None, k=1., at=(0., 0.), turn=0., hk=None):
        """the window goes along to x, z; or all of it grows by k about a place, and turns"""
        q = 16 * s.win[2] / s.W; nx = s.win[0] if x is None else round(x / q) * q; nz = s.win[1] if z is None else round(z / q) * q; old = s.win; still = k == 1. and turn == 0.
        if still and abs(nx - old[0]) < 1e-9 and abs(nz - old[1]) < 1e-9: return
        s.win = (nx, nz, old[2], old[3]); a = np.asarray(at, float)
        if k != 1.: c = a + k * (np.array(s.gw[:2]) - a); s.gw = (c[0], c[1], s.gw[2] * k, s.gw[3] * k)
        u = dict(win=s.win, old=old, gw=s.gw, at=at, k=k, same=1. if still else 0., turn=turn); f = lambda fm: s.g.comp('move.wgsl', FMT=fm)
        s.g(f('rgba16float'), (s.W, s.H), dict(u, hk=1.), a=s.C, g=s.GC, o=s.C1); s.C, s.C1 = s.C1, s.C; s.g(f('rgba32float'), (s.W, s.H), dict(u, hk=k if hk is None else hk), a=s.Z, g=s.GZ, o=s.Z1); s.Z, s.Z1 = s.Z1, s.Z
        if still: n = s.nil(); s.g(f('rgba16float'), (s.U.w, s.U.h), dict(u, hk=1.), a=s.U, g=n, o=s.U1); s.U, s.U1 = s.U1, s.U; s.g(f('rgba32float'), (s.V.w, s.V.h), dict(u, hk=1.), a=s.V, g=n, o=s.V1); s.V, s.V1 = s.V1, s.V
    def nil(s):
        if not hasattr(s, '_n'): s._n = s.g.tex(4, 4, fmt='rgba32float'); s._n.put(np.zeros((4, 4, 4), np.float32))
        return s._n
    # ---- time
    def put(s, S, D=()):
        g = s.g; S = np.asarray(S, np.float32).reshape(-1, 20); D = np.asarray(D, np.float32).reshape(-1, 8)
        for i in range(0, max(len(S), len(D), 1), 64):
            a, b = S[i:i + 64], D[i:i + 64]
            if len(a) + len(b) == 0: break
            A = np.zeros((320, 4), np.float32); A[:len(a) * 5] = a.reshape(-1, 4); B = np.zeros((256, 4), np.float32); B[:len(b) * 2] = b.reshape(-1, 4); g('stamp.wgsl', (s.W, s.H), dict(win=s.win, tx=2 * s.win[2] / s.W, n=len(a), m=len(b), S=A, D=B), aC=s.C, aZ=s.Z, oC=s.C1, oZ=s.Z1); s.C, s.C1, s.Z, s.Z1 = s.C1, s.C, s.Z1, s.Z
    def step(s, dt, sub=3, pull=(0., 0.), crisp=.5, dryk=0., drip=(0., 0.)):
        g = s.g; h = dt / sub; w2 = (s.W // 2, s.H // 2); w4 = (s.W // 4, s.H // 4)
        for k in range(sub):
            a, b = s.t, s.t + h; S = []; Dg = []
            for j in s.jobs:
                if j.t0 < b and j.t0 + j.dur > a - 1e-9:
                    x, y = j.head(a), j.head(b)
                    if y - x > 1e-5: S += j.piece(x, y)
                    if j.speed > 0 and y - x > 1e-5: Dg += j.piece(j.head(a - 3 * h), y)
            D = [(x, z, r, sd, c, hh, dx, dz) for x, z, r, t, c, hh, dx, dz, sd in s.drops if a <= t < b]; s.put(S, D)
            B = [(x, z, r, v * h / d, kd, dx, dz, 0) for x, z, r, v, t, d, kd, dx, dz in s.blows if t < b and t + d > a][:32]; A = np.zeros((320, 4), np.float32); q = np.asarray(Dg[:64], np.float32).reshape(-1, 4); A[:len(q)] = q; Q = np.zeros((64, 4), np.float32); q = np.asarray(B, np.float32).reshape(-1, 4); Q[:len(q)] = q
            g('drag.wgsl', w2, dict(win=s.win, n=min(len(Dg), 64), m=len(B), dt=h, tau=s.tau, S=A, D=Q, pull=pull, tx=2 * s.win[2] / s.W), aU=s.U, oU=s.U1); s.U, s.U1 = s.U1, s.U
            u = dict(win=s.win, dt=h); g('flow.wgsl:carry', w2, u, a=s.U, b=s.mg[0][0], o=s.U1); s.U, s.U1 = s.U1, s.U; s.press(u, w2)
            g('carry.wgsl', (s.W, s.H), dict(win=s.win, dt=h, lev=s.lev, crisp=crisp, dryk=dryk, drip=drip), aU=s.U, aC=s.C, aZ=s.Z, oC=s.C1, oZ=s.Z1); s.C, s.C1, s.Z, s.Z1 = s.C1, s.C, s.Z1, s.Z
            s.live()
            if s.top and k == sub - 1: s.put(sum([f(b) if callable(f) else f.piece(0, f.head(b)) if b > f.t0 else [] for f in s.top], []))      # what is written on him is written anew
            c = 2.6; dx = 2 * s.win[2] / w4[0]; m = int(math.ceil(h * c / (.6 * dx))); f = h / m
            for i in range(m):
                t = a + i * f; H = np.zeros((32, 4), np.float32); q = np.asarray([(x, z, r, v / d) for x, z, r, v, t0, d in s.hits if t0 <= t < t0 + d][:32], np.float32).reshape(-1, 4); H[:len(q)] = q; g('wave.wgsl', w4, dict(win=s.win, dt=f, c=c, damp=3.2, visc=.0012, m=len(q), D=H), a=s.V, o=s.V1); s.V, s.V1 = s.V1, s.V
            s.t = b
    def pose(s, x, at=(0., 0.), k=1., rot=0., bg=BLACK, rate=.5, seed=0., line=.030, flip=1., dome=.05, rough=1., room=0., clear=1., mono=None, copies=None, bone=0., lvl=99., **o):
        """he, as he is at this moment. bg: None leaves what lies behind him"""
        s.actor()
        s.perf.pose(s.PT, x, **o); T = s.PT; b = [0, 0, 0, clear if bg is not None else 0]
        if bg: b[bg - 1] = 1
        s.him = dict(win=s.win, fig=(*at, k, rot), bg=b, fc=T['m']['fc'], rate=rate, seed=seed, line=line, flip=flip, dome=dome, rough=rough, tx=2 * s.win[2] / s.W, room=room, bone=bone, lvl=lvl, bE=T['m']['eye'], bM=T['m']['mid'], bH=T['m']['hand'], bO=T['m']['mouth'], mono=(0, 0, 0, 0) if mono is None else (*[1. if mono == q else 0. for q in (1, 2, 3)], 1.), many=(1., 0.)); s.big = s.PT; s.mask = s.mask1 = s.glyph(None)
        s.cop = []
        for i, q in enumerate(copies or [{}]):
            q = dict(q); T = s.PT
            if 'x' in q:      # another moment of him
                while len(s.pool) <= i: s.pool.append(s.perf.make(1024, 768))
                T = s.pool[i]; s.perf.pose(T, q.pop('x'), **q.pop('act', o)); q['fc'] = T['m']['fc']; q.update(bE=T['m']['eye'], bM=T['m']['mid'], bH=T['m']['hand'], bO=T['m']['mouth'])
            if 'wall' in q:      # many of him: heads on a wall. wall: dict(d=how far apart, mid=, turn=, n=how many moments, i=which, show=(now, before), tr=, seed=, small=, pop=, big=(how far apart, how big the drawing), bx=his moment there, gl=(char, x, z, w, h), gm=(what was there before))
                m = q.pop('wall'); q.update(tile=(m['d'], *m.get('mid', (0., 0.)), m.get('turn', 0.)), many=(m.get('n', 1), m.get('i', 0)), md=m.get('show', (0, 0)), tr=m.get('tr', 99.), tseed=m.get('seed', 5), small=m.get('small', .2), pop=m.get('pop', (9., 0., 0., 1.)), big=(*m.get('big', (1., 2.3)), 0., 0.), bfl=m.get('bfl', 1.))
                if i == 0:
                    if not hasattr(s, 'BT'): s.BT = s.perf.make(768, 768)
                    s.perf.pose(s.BT, m.get('bx', 304), **m.get('act', {})); s.big = s.BT; G, K = m.get('gl'), m.get('gm'); s.mask, s.mask1 = s.glyph(G and G[0]), s.glyph(K and K[0])
                G, K = m.get('gl'), m.get('gm'); q.update(bfc=s.BT['m']['fc'], gl=G[1:] if G else (0, 0, 1, 1), gm=K[1:] if K else (0, 0, 1, 1), gp=m.get('gp', (2, 1, 1, .3)), gq=m.get('gq', (2, 1, 1, .3)))      # gp: paint and size of the heads in the character, and of those around it
            if 'mono' in q: m = q['mono']; q['mono'] = (0, 0, 0, 0) if m is None else (*[1. if m == v else 0. for v in (1, 2, 3)], 1.)
            if 'bg' in q and not isinstance(q['bg'], (tuple, list)): m = q['bg']; q['bg'] = (*[1. if m == v else 0. for v in (1, 2, 3)], 1.)
            s.cop.append((q, T))
    def crowd(s, at=(0., 0.), cs=.05, x=None, fig=None, flip=1., glyph=None, gl=None, pal=(WHITE, WHITE), hop=0., wt=9., ws=.16, rate=1., inz=1.15, outz=.62, spin=0., seed=5, hole=0., cutr=99., lean=0., act=None, over=0., swim=None, few=9., tall=.6, ring=None):
        """people, as many as there is room for. x, fig: he is made of them; glyph: they stand as a character"""
        s.actor(); T = s.PT; m = 0
        if x is not None and x != 'him': s.perf.pose(T, x, **(act or {})); m = 1
        elif x == 'him': m = 3      # upon him, as he lies there just now
        elif not T.get('m'): s.perf.pose(T, 304)
        if glyph is not None: m = 2
        sw = swim or ((ring[0], 0.) if ring else (0., 0.)); rg = ring or (0., 0., 0.)
        s.men = dict(win=s.win, at=at, cs=cs, hop=hop, fig=fig or (0, 0, 1, 0), fc=T['m']['fc'], flip=flip, mode=m, pal=(*pal, 0, 0), wt=wt, ws=ws, rate=rate, inz=inz, outz=outz, spin=spin, seed=seed, gl=gl or (0, 0, 1, 1), hole=hole, cutr=cutr, lean=lean, over=over, swim=1. if swim else 2. if ring else 0., arm=rg[1], warp=rg[2], t=sw[0], spd=sw[1], few=few, tall=tall); s.mask = s.glyph(glyph) if glyph is not None else s.glyph(None)
    def glyph(s, c):
        if not hasattr(s, 'gly'): s.gly = {}
        if c not in s.gly: d = hand.sdf(c, fat=.92, wild=.8) if c else np.full((8, 8), -9., np.float32); a = np.zeros((*d.shape, 4), np.float16); a[..., 0] = np.clip(d, -9, 9); s.gly[c] = s.g.tex(d.shape[1], d.shape[0], data=a)
        return s.gly[c]
    def actor(s):
        if s.perf is None: s.perf = Perf(s.g); s.PT = s.perf.make()
        return s.perf
    def live(s):
        if s.men and s.men['over'] < .5: s.folk()
        if s.him: s.fig()
        if s.men and s.men['over'] > .5: s.folk()
    def folk(s):
        s.tk = (s.tk + 1) % 997; T = s.PT; q = dict(fig=s.cop[0][0].get('fig', s.him['fig']), flip=s.him['flip']) if s.men['mode'] == 3 and s.him else {}; s.g('crowd.wgsl', (s.W, s.H), dict(s.men, win=s.win, tick=float(s.tk), **q), tA=T['A'], tF=T['F'], tE=T['E'], tM=s.mask, aC=s.C, aZ=s.Z, oC=s.C1, oZ=s.Z1); s.C, s.C1, s.Z, s.Z1 = s.C1, s.C, s.Z1, s.Z
    def fig(s):
        L = s.cop if len(s.cop) == 1 or any('clip' in q or 'bg' in q or 'tile' in q for q, _ in s.cop) else [(dict(fig=(99., 99., 1., 0.)), s.PT)] + [(dict(q, bg=[*s.him['bg'][:3], 0.]), T) for q, T in s.cop]      # first what is behind them all, then every one of them
        s.tk = (s.tk + 1) % 997
        for q, T in L: s.g('him.wgsl', (s.W, s.H), {**s.him, **q, 'win': s.win, 'tick': float(s.tk)}, tA=T['A'], tB=T['B'], tF=T['F'], tE=T['E'], tP=s.big['A'], tQ=s.big['F'], tM=s.mask, tN=s.mask1, aC=s.C, aZ=s.Z, oC=s.C1, oZ=s.Z1); s.C, s.C1, s.Z, s.Z1 = s.C1, s.C, s.Z1, s.Z
    def press(s, u, w2, cyc=2):
        g = s.g; M = s.mg; d = s.blank32()
        def ev(l, k):
            for _ in range(k): m = M[l]; g('press.wgsl:even', (m[0].w, m[0].h), dict(u, a=.8), a=m[0], b=d, o=m[1]); m.reverse()
        m = M[0]; g('press.wgsl:div', w2, u, a=s.U, b=m[0], o=m[1]); m.reverse()
        for _ in range(cyc):
            for l in range(len(M) - 1): ev(l, 2); g('press.wgsl:down', (M[l + 1][0].w, M[l + 1][0].h), u, a=M[l][0], b=d, o=M[l + 1][0])
            ev(len(M) - 1, 24)
            for l in range(len(M) - 2, -1, -1): m = M[l]; g('press.wgsl:up', (m[0].w, m[0].h), u, a=m[0], b=M[l + 1][0], o=m[1]); m.reverse(); ev(l, 2)
        g('flow.wgsl:less', w2, dict(u, b=1.), a=s.U, b=M[0][0], o=s.U1); s.U, s.U1 = s.U1, s.U
    def skin(s, k=1., wav=1., soft=.5): s.g('relief.wgsl:up', (s.W, s.H), dict(win=s.win, k=k, wav=wav, soft=soft), aZ=s.Z, aW=s.V, b=s.blank32(), o=s.R0); s.g('relief.wgsl:steep', (s.W, s.H), dict(win=s.win), aZ=s.Z, aW=s.V, b=s.R0, o=s.R)
    def sea(s, t, sc=1., amp=1., foam=1., turn=.35, chop=1., far=12., at=None, bowl=(0., 0., 9., 0.), heave=(0., 0., 0., 0.), mask=False, gx=1., yel=0., calm=(0., 0., 0., 0.), seed=0.):
        """the picture becomes water. to be called when the skin is made; far: half the width of what is seen beyond the window, at: about where"""
        g = s.g
        if not hasattr(s, 'CS'): s.CS, s.FC = g.tex(s.W, s.H), g.tex(s.W, s.H); s.R1, s.FR = g.tex(s.W, s.H, fmt='rgba32float'), g.tex(s.W, s.H, fmt='rgba32float')
        T = s.PT if mask else None; F = s.actor() and (s.PT['F']); u = dict(t=t, sc=sc, amp=amp, foam=foam, turn=turn, chop=chop, bowl=bowl, heave=heave, gx=gx, yel=yel, calm=calm, seed=seed, mask=1. if mask else 0., fig=s.him['fig'] if mask else (0, 0, 1, 0), fc=s.him['fc'] if mask else (0, 0), flip=s.him['flip'] if mask else 1.)
        g('sea.wgsl', (s.W, s.H), dict(u, win=s.win, src=s.win, fold=0.), aC=s.C, aR=s.R0, tF=F, oC=s.CS, oR=s.R1); g('relief.wgsl:steep', (s.W, s.H), dict(win=s.win), aZ=s.Z, aW=s.V, b=s.R1, o=s.R); a = at or s.win[:2]; w = (*a, far, far * s.H / s.W)
        g('sea.wgsl', (s.W, s.H), dict(u, win=w, src=s.gw, fold=1.), aC=s.GC, aR=s.GR, tF=F, oC=s.FC, oR=s.R1); g('relief.wgsl:steep', (s.W, s.H), dict(win=w), aZ=s.Z, aW=s.V, b=s.R1, o=s.FR); s.wet = w
    def blank32(s):
        if not hasattr(s, '_d'): s._d = s.g.tex(4, 4, fmt='rgba32float')
        return s._d
    def loose(s, P):
        """drops in the air: middle, radius, half length as a vector, colour weights"""
        P = np.asarray(P, np.float32).reshape(-1, 10); n = len(P); s.gu = s.none
        if not n: return
        r = P[:, 3] + np.linalg.norm(P[:, 4:7], axis=1); ab = np.abs(P[:, 4:7]) + P[:, 3:4]; lo, hi = P[:, :3] - ab, P[:, :3] + ab; b, N, C, I = cells(lo, hi, cell=max(float(((hi.max(0) - lo.min(0)) / [64, 24, 64]).max()), .02), most=(64, 24, 64)); B = np.zeros((n, 12), np.float32); B[:, :4] = P[:, :4]; B[:, 4:7] = P[:, 4:7]; B[:, 7] = r; B[:, 8:11] = P[:, 7:10]; s.th.put(B); s.gc.put(C); s.gi.put(I[:131072]); s.gu = dict(gb=b, gn=(*N, n))
    def head(s, x, size=.30, off=(.045, .045), **act):
        """his face for a ball in the air: which moment of him, how much of the head a radius holds"""
        s.actor()
        if not hasattr(s, 'HT'): s.HT = s.perf.make(1024, 768); s.perf.pose(s.HT, 304)
        if x is None: return s.HT
        s.perf.pose(s.HT, x, **act); m = s.HT['m']; c = .5 * (np.asarray(m['mouth']) + np.asarray(m['eye'])) + off; return dict(hq=(*c, size, 0.), hc=(*m['fc'], 0., 0.))
    @staticmethod
    def balls(L):
        """(x, y, z, radius, turned by, flip)"""
        A = np.zeros((8, 4), np.float32)
        for i, (x, y, z, r, a, f) in enumerate(list(L)[:4]): A[2 * i] = (x, y, z, r); A[2 * i + 1] = (math.cos(a), math.sin(a), f, 0.)
        return A
    def shoot(s, cam, lamps, spp=8, per=2, rough=.17, bounce=1., top=.22, sky=(.020, .021, .023), back=0., yel=(.98, .66, .012), ex=1.1, grain=.03, vig=.25, sat=1.05, seed=1, fade=1., edge=0., vol=None, stp=1., folk=None, folk1=None, built=None, sp=None, sb=(0., 0., 0., 0.), haze=None, bg=None, face=None, defs=None, res=None, pool=None, floor=None, words=None, words1=None, ink=None, ink1=None, far=(40., 12.), pal=None, halo=0.):
        """halo: how much light comes back through the film; folk: people (see folk.py), folk1 the same when the shutter closes; built: a file with map(p) and stuff(p, n), sp its numbers, sb a ball round it (middle, radius); haze: how dense, how far, how much it takes away, how much it throws forward; bg: colour of what lies behind everything, and how much light comes from there; face: which moment of him the faces show; pool: (x, z, radius) the painting is only there; floor: (height, scale of its brushwork, how rough, hole for the pool, which paint) a plain floor everywhere"""
        g = s.g; li = np.zeros((32, 4), np.float32); a = np.concatenate(lamps).reshape(-1, 4)[:32]; li[:len(a)] = a; c = dict(ro1=cam['ro'], cx1=cam['cx'], cy1=cam['cy'], cz1=cam['cz'], fov1=cam['fov'], fd1=cam['fd'], shut=0.); c.update(cam); D = dict(defs or {}); v = {}; r = dict(res or {})
        if vol is not None: D['VOL'] = 1; v.update(vo=(*vol['org'], vol['k']), vd=(*vol['size'], 1.), vt=(*[1. if vol.get('col') == q else 0. for q in (1, 2, 3)], vol.get('much', 1.) if vol.get('col') is not None else 0.), vb=vol.get('base', 0.), vpx=vol['size'][0] / vol['tex'].w, bq=vol.get('hq', (0, 0, 1, 0)), vt2=vol.get('hc', (0, 0, 0, 0)), bl=s.balls(vol.get('balls', ()))); r['tV'] = vol['tex']
        q = None
        if folk is not None:
            if not hasattr(s, 'fo'): s.fo = Folk(g)
            q = s.fo.put(folk, folk1)
        if q: D['FOLK'] = 1; v.update(q[0]); r.update(q[1])
        if face is not None: f = s.head(face) if not isinstance(face, dict) else face; v.update(bq=f['hq'], vt2=f['hc'])
        elif q and vol is None: f = s.head(304); v.update(bq=f['hq'], vt2=f['hc'])
        if built: D['SET'] = built; P = np.zeros((24, 4), np.float32); w = np.asarray([] if sp is None else sp, np.float32).reshape(-1, 4); P[:len(w)] = w; v.update(sp=P, sb=sb)
        if words:
            if not hasattr(s, 'lt'): from words import Letters; s.lt = Letters(g)
            D['WORDS'] = 1; r.update(s.lt.put(words, words1)); v.update(fb=(len(words), 0, 0, 0))
        if ink:
            if not hasattr(s, 'ik'): from ink import Ink; s.ik = Ink(g)
            D['INK'] = 1; a_ = s.ik.put(ink, ink1); D.update({'MOVE': 1} if a_[0]['kn'][3] else {}); v.update(a_[0]); r.update(a_[1])
        P_ = dict(p0=(.010, .010, .011), p1=(.80, .785, .75), p3=(.70, .020, .007)); P_.update(pal or {}); v.update(P_); v.update(zf=(*far, .0002, 2 * cam['fov'] / s.vh))      # pal: other paints for this world: p0 black, p1 white, p3 red (yel is the second)
        if haze: D['HAZE'] = 1; v.update(hz=haze)
        if bg: v.update(bgc=bg)
        if pool: v.update(pool=(*pool, 1.))
        if floor is not None: v.update(fl=(floor[0], floor[1] if len(floor) > 1 else 1., floor[2] if len(floor) > 2 else 1., 2. if pool and (len(floor) < 4 or floor[3]) else 1.))
        if floor is not None and len(floor) > 4 and floor[4] is not None: v.update(fp=(*[1. if floor[4] == q else 0. for q in (1, 2, 3)], 1.))
        if vol is not None or q: D['HEAD'] = 1; T = s.head(None); r.update(hA=T['A'], hF=T['F'], hE=T['E'])
        if s.clean:
            D['AUX'] = 1
            if getattr(s, 'aux', None) is None or s.aux.n < s.vw * s.vh * 32: s.aux = g.buf(s.vw * s.vh * 32)
            r['aux'] = s.aux
        f = g.comp('show.wgsl', **D)
        for i in range(0, spp, per): g(f, (s.vw, s.vh), dict(c, **v, **s.gu, win=s.win, res=(s.vw, s.vh), s0=i, ns=min(per, spp - i), nl=len(a) // 4, rough=rough, bounce=bounce, top=top, sky=(*sky, back), yel=(*yel, 0), gw=s.wet or s.gw, edge=1. if s.wet else edge, stp=stp, li=li), tY=s.R, tC=s.CS if s.wet else s.C, gY=s.FR if s.wet else s.GR, gC=s.FC if s.wet else s.GC, th=s.th, gc=s.gc, gi=s.gi, acc=s.acc, **r); g.flush()
        acc = s.clean(s, seed) if s.clean else s.acc      # clean: something that takes the noise out, given the light and what it fell on
        q = dict(acc=acc, o=s.out); f = 'post.wgsl'
        if s.clean and np.max(halo) > 0: q['hal'] = s.glow(ex, halo); f = g.comp('post.wgsl', HALO=1)
        g(f, (s.vw, s.vh), dict(res=(s.vw, s.vh), ex=ex, grain=grain, seed=seed, vig=vig, sat=sat, fade=fade), **q); return s.out.get()[..., :3]
    def glow(s, ex, k):
        """what is too bright for the film goes through it and comes back red. k: how much, or (how much near by, how much far off, how red from 0 to 1)"""
        k = tuple(np.atleast_1d(k)) + (1., 1., 1.); near, wide, red = (k[0], k[0], 1.) if len(k) == 4 else k[:3]; H, W = s.vh, s.vw; h, w = H // 4, W // 4; a = np.frombuffer(s.clean._host, np.float16).reshape(H, W, 4)[:h * 4, :w * 4, :3].astype(np.float32) * np.float32(ex); m = a.max(-1, keepdims=True); x = np.clip((m - .95) / 1.4, 0, 1); a = (a * (x * x * (3 - 2 * x)) * np.minimum(1, 5 / (m + 1e-6))).reshape(h, 4, w, 4, 3).mean((1, 3)); o = np.zeros((h, w, 4), np.float32)
        if a.max() > 0:
            def G(n, r): d = np.arange(n); q = np.exp(-.5 * ((d[:, None] - d[None]) / r) ** 2); return (q / q.sum(1, keepdims=True)).astype(np.float32)
            for r, c in ((1.5 * h / 135, np.array([.34, .34 - .25 * red, .34 - .30 * red]) * near), (8.5 * h / 135, np.array([.20, .20 - .160 * red, .20 - .178 * red]) * wide)): o[..., :3] += np.tensordot(np.tensordot(G(h, r), a, 1), G(w, r), ((1,), (1,))).transpose(0, 2, 1) * c.astype(np.float32)
        if getattr(s, 'hb', None) is None or s.hb.n != o.nbytes: s.hb = s.g.buf(o.nbytes)
        return s.hb.put(o)
