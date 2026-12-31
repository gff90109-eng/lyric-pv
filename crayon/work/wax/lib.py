# -*- coding: utf-8 -*-
"""各段共用：纸底、歌词、通用物理、妈妈那根线、更多东西"""
import sys, os, math, json, zlib, inspect, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from song import K, S as SN, kick, snare, ss, out, bar, BEAT; from wax import *; from kid import *
import o1; from o1 import CH, STY, HSTY, HS, slot, crumbs, crayon, thing, FPS, MESS
BLUE, RED = '#0A3CFF', '#E3182D'; hash_ = lambda q: zlib.crc32(q.encode())
STAND = REST.copy(); STAND[[KL, KR], 1] = -.12; STAND[[FL, FR], 1] = -.68; STAND[[FL, FR], 0] = (-.2, .2); STAND[[HL, HR], 0] = (-.62, .62); STAND[[HL, HR], 1] = .05
LG = np.array([.6, .7, .6, 1.1, .9, 1.1, .9, 1.2, 1.4, 1.2, 1.4, .2]); KPS = np.array([95, 130, 260, 70, 420, 70, 420, 90, 90, 90, 90, 6000.]); SAME = ('#FFFFFF', '#1B49FF', '#FFD9B8', '#1A1030', 2, INK)
def pose2(S, d, sc, rest):
    S, d, sc = np.atleast_2d(S), np.atleast_2d(d), np.atleast_1d(np.asarray(sc, float)); e = np.stack([d[:, 1], -d[:, 0]], 1); r = np.broadcast_to(rest, (len(S), 12, 2)); return S[:, None] + (r[..., 0:1] * e[:, None] + r[..., 1:2] * d[:, None]) * sc[:, None, None]
def P2(a): return np.array([math.cos(a), math.sin(a)])
def page(R, L, t, cam, bg='#FFFDF6'):
    """L：[(时刻, 颜色, 涂的方向)…]，到时刻就一把涂满"""
    x, y, z, r = cam; last = bg
    for i, (t0, c, a) in enumerate(L):
        if t < t0: break
        if i + 1 < len(L) and t > L[i + 1][0] + .25: last = c; continue
        q = (x, y, z * .97, 0) if r == 0 else (x, y, z * .86, 0)
        if t > t0 + .15: flood(R, c, min((t - t0 - .15) / .28, 1), a + 1.25, seed=30 + i, w=1.5, pr=.95, cam=q)
        flood(R, c, min((t - t0) / .19, 1), a, seed=10 + i, cam=q); R.bg = c
    R.mark = len(R.S); return last
def onpaper(R, n0, front=False):
    """把刚写的字挪到人的下面：字写在纸上，人踩着字"""
    m = getattr(R, 'mark', None)
    if front or m is None or m > n0: return
    new = R.S[n0:]; del R.S[n0:]; R.S[m:m] = new; R.mark = m + len(new)
def say(R, li, t, where, cam, j0=0, off=None, wt=.105, uw=None, front=False):
    """歌词。where：每个字 (x, y, 大小, 颜色, _, 歪)，屏幕坐标（16×9）；off：从哪一刻起一个个甩走。默认写在纸上、人的下面"""
    cx, cy, z, r = cam; C = CH(li); n0 = len(R.S)
    for j, w in enumerate(where):
        ch, a, b = C[j0 + j]
        if t < a - .02 or w is None: continue
        x, y, s, c, u, ro = (*w, INK, 0.)[:6] if len(w) < 6 else w; k = t - a; q = s * 1.12 * (1 + .30 * math.exp(-max(k - .1, 0) / .055) * (k > .1)); g = 0.
        if off and t > off: e = (t - off) * 3 - j * .12; g = max(e, 0) ** 2;
        if g > 14: continue
        p = np.array([x + g * (1 if x >= 0 else -1), y + g * .4]); cr, sr = math.cos(-r), math.sin(-r); p = np.array([p[0] * cr - p[1] * sr, p[0] * sr + p[1] * cr]) / z + [cx, cy]; han(R, ch, p[0], p[1], q / z, min((k + .02) / .15, 1), c, rot=ro * 1.6 - r + g * .3, wt=wt * (1 + .22 * math.sin(j * 5.1 + li)), seed=li * 31 + j0 + j)
    onpaper(R, n0, front)
def shake(R, t, a=.035, z=1.): return np.random.default_rng(int(t * 60) + 9).normal(size=2) * a * (kick(t, .06) + .8 * snare(t, .05)) / z
def sim(name, n, t0, t1, fn, init, stf=.9):
    """通用：fn(t, P, Q, sc, dt) 改 T, KP, W, KW, dmp, cl。结果缓存"""
    p = os.path.join(HERE, '..', '..', '.cache', f'wax_{name}.npz'); key = float(hash_(inspect.getsource(fn) + inspect.getsource(init) + inspect.getsource(step) + str((n, t0, t1, stf))))
    if os.path.exists(p):
        d = np.load(p)
        if float(d['key']) == key: return d['P'], d['C'], t0
    dt = 1 / 480; P, sc = init(); P = P.copy(); Q = P.copy(); sc = np.asarray(sc, float).copy(); nf = int((t1 - t0) * FPS) + 2; O = np.zeros((nf, n, 12, 2), np.float32); C = np.zeros((nf, n), np.float32)
    for f in range(nf):
        for s in range(8):
            t = t0 + f / FPS + s * dt; g = dict(T=P.copy(), KP=np.tile(KPS, (n, 1)), W=np.zeros_like(P), KW=np.zeros((n, 12)), dmp=np.full(n, .16), cl=np.zeros(n)); fn(t, P, Q, sc, dt, g); step(P, Q, g['T'], g['KP'], g['W'], g['KW'], sc, EDG, LEN, dt, g['dmp'], stf, g['cl'])
        O[f] = P; C[f] = sc
    np.savez(p, P=O, C=C, key=key); return O, C, t0
def grab(D, t): O, C, t0 = D; f = min(max((t - t0) * FPS, 0), len(O) - 2.001); i = int(f); e = f - i; return O[i] * (1 - e) + O[i + 1] * e, (O[i + 1] - O[i]) * FPS, C[i]
# ---------- 妈妈：一笔画成。起点是牵着他的那只手 ----------
_M = [(0, 0), (.24, .13), (.31, -.10), (.08, -.22), (-.14, -.02), (.08, .21), (.42, .60), (.92, 1.55), (1.42, 2.50), (1.82, 2.98), (2.22, 3.16), (2.36, 3.42), (2.30, 3.60), (1.86, 3.78), (1.56, 4.28), (1.56, 4.92), (1.90, 5.42), (2.48, 5.62), (3.06, 5.42), (3.40, 4.92), (3.38, 4.28), (3.06, 3.78), (2.62, 3.60), (3.02, 3.60), (3.52, 3.86), (3.84, 4.44), (3.86, 5.14), (3.56, 5.78), (3.10, 6.08), (2.98, 6.42), (3.22, 6.80), (3.66, 6.82), (3.92, 6.48), (3.76, 6.10), (3.30, 5.98), (2.70, 6.12), (2.02, 5.98), (1.46, 5.52), (1.26, 4.86), (1.36, 4.40), (1.62, 4.92), (2.20, 5.16), (2.86, 4.98), (3.30, 4.56), (3.40, 4.0), (3.16, 3.44), (3.24, 3.16), (3.66, 2.96), (3.98, 2.44), (4.14, 1.60), (4.10, .86), (4.26, .50), (4.12, .26), (3.88, .44), (3.84, .92), (3.70, 1.70), (3.52, 2.30), (3.50, 1.40), (3.72, .20), (4.24, -1.42), (3.80, -1.60), (3.36, -1.46), (2.90, -1.62), (2.44, -1.46), (1.98, -1.62), (1.54, -1.46), (1.22, -1.56), (1.62, -.10), (1.90, 1.20), (2.02, 2.36), (2.06, 1.20), (2.02, -.40), (2.16, -1.56), (2.18, -2.40), (1.78, -2.60), (2.42, -2.62), (2.42, -1.58), (3.12, -1.58), (3.14, -2.40), (3.60, -2.60), (3.02, -2.62), (3.02, -2.3)]
def _bow(P, a=.20, c=(2.75, 3.30)):
    """头往他那边低一点"""
    q = np.array(P, float); k = np.clip((q[:, 1] - c[1]) / .5, 0, 1) * a; d = q - c; return np.stack([c[0] + d[:, 0] * np.cos(k) - d[:, 1] * np.sin(k), c[1] + d[:, 0] * np.sin(k) + d[:, 1] * np.cos(k)], 1)
_M = _bow(_M)
MOM = smooth(np.array(_M, float), 8); _ml = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(MOM, axis=0), axis=1))]); MOML = _ml[-1]
def momat(u): return np.array([np.interp(u * MOML, _ml, MOM[:, i]) for i in (0, 1)])
def mom(R, p, s=1., a=0., b=1., w=.13, jit=.012, flip=1, lean=0.):
    """p：她的手在哪；a–b 画出来的是哪一段"""
    q = MOM * [flip, 1]; q = q + np.outer(np.maximum(q[:, 1], 0) * lean, [1, 0]); R.line(np.asarray(p) + q * s, w * s, RED, 1.15, a=a, b=b, jit=jit * s, seed=.31, h=1.2)
def sleeves(R, P, s, c=None):
    """以前白袖子看不见，要另外描红边；现在 kid 自己就描了边，这里什么也不用做"""
    return
def cord(R, a, b, sag=0., w=.12, c=RED, wob=0., t=0.):
    """手里的那根线"""
    x = np.linspace(0, 1, 26)[:, None]; a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6); R.line(a + d * x + np.array([0, -1]) * sag * 4 * x * (1 - x) + n * np.sin(x * 9 + t * 30) * wob * np.sin(x * np.pi), w, c, 1.15, seed=.31, h=1.2)
def toy(R, k, x, y, a, s, t=0):
    """只在这儿有的玩具，其余交给 thing"""
    c, n = math.cos(a), math.sin(a); M = np.array([[c, n], [-n, c]]) * s; g = lambda *P: np.array(P, float) @ M + [x, y]; w = .10 * s; F = lambda P, col, an=.7: (R.fill(g(*P), col, w=w * 1.7, gap=.5, pr=1., ang=an + a, ov=.02 * s), ring(R, np.vstack([np.linspace(g(P[i])[0], g(P[(i + 1) % len(P)])[0], 4)[:-1] for i in range(len(P))]), w * .9, INK, 1, .012 * s)); E = lambda cx, cy, r, col, ry=None: (R.fill(ell(g((cx, cy))[0], r * s, (ry or r) * s, (-n, c)), col, w=w * 1.7, gap=.5, pr=1.), ring(R, ell(g((cx, cy))[0], r * s, (ry or r) * s, (-n, c)), w * .9, INK, 1, .012 * s))
    if k == 'bear': E(-.36, .82, .2, '#C93A7A'); E(.36, .82, .2, '#C93A7A'); E(0, -.35, .58, '#FF5A9E'); E(0, .45, .5, '#FF5A9E'); [R.line(g((q, .52), (q + .01, .53)), w * 1.6, INK, 1.2) for q in (-.17, .17)]; E(0, .30, .13, '#FFFFFF', .1)
    elif k == 'duck': E(0, -.15, .75, '#FFE100', .5); E(.45, .5, .36, '#FFE100'); F([(.75, .55), (1.15, .42), (.75, .32)], '#FF5A1F'); R.line(g((.5, .6), (.51, .61)), w * 1.7, INK, 1.2)
    elif k == 'drum': F([(-.6, -.45), (.6, -.45), (.6, .4), (-.6, .4)], '#E3182D'); E(0, .4, .6, '#FFFFFF', .2); [R.line(g((q, -.42), (q + .2, .3), (q + .4, -.42)), w, '#FFE600', 1.1) for q in (-.6, -.2, .2)]
    elif k == 'top': F([(-.6, .3), (.6, .3), (0, -.7)], '#7B2BFF'); F([(-.6, .3), (.6, .3), (.45, .55), (-.45, .55)], '#FFE100'); R.line(g((0, .55), (0, .95)), w * 1.6, INK, 1.1)
    elif k == 'block': [F([(q - .3, r - .3), (q + .3, r - .3), (q + .3, r + .3), (q - .3, r + .3)], cc) for q, r, cc in ((-.32, -.3, '#0A5BFF'), (.32, -.3, '#00A862'), (0, .32, '#FF7A00'))]
    else: thing(R, k, x, y, a, s)
def ghost(R, c, u, s, col, t, i=0, p=1., gape=.5, look=(0, 0), eye=1.):
    """被涂掉的人：一团颜色，两个窟窿"""
    c, u = np.asarray(c, float), np.asarray(u, float); v = np.array([u[1], -u[0]]); at = lambda x, y: c + (v * x + u * y) * s; th = np.linspace(0, np.pi, 12); top = [at(math.cos(a) * .95, .15 + math.sin(a) * .95) for a in th]; bt = [at(-.95 + 1.9 * q / 8, (-1.55 if q % 2 else -1.05) + .12 * math.sin(t * 9 + q + i)) for q in range(9)]; Q = np.array(top + bt[:]); R.fill(Q, col, w=.24 * s, gap=.42, pr=1.2, ang=.9 + i, ov=.10 * s, b=p, h=1.2)
    if p < 1: return
    R.line(np.vstack([Q, Q[:1]]), .12 * s, col, 1.2, jit=.03 * s)
    for x in (-.36, .36): e = ell(at(x, .28), .25 * s * eye, .32 * s * eye, u, 14); R.fill(e, '#FFFFFF', w=.13 * s, gap=.45, pr=1.2, ov=0); q = at(x + .1 * (np.asarray(look) @ v), .28 + .12 * (np.asarray(look) @ u)); R.line([q, q + [.005, .005]], .20 * s, INK, 1.3)
    if gape > .05: R.fill(ell(at(0, -.38), .22 * s, .34 * gape * s, u, 14), INK, w=.12 * s, gap=.45, pr=1.2, ov=0)
# ---------- 一圈人，脑袋之间隔得一样远（两边不再叠成一坨） ----------
def _even():
    a = np.linspace(0, 2 * math.pi, 2001); P = np.stack([np.cos(a) * 7.45, np.sin(a) * 3.12], 1); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); old = (o1.TH + o1.RHO) % (2 * math.pi); so = np.interp(old, a, L); st = L[-1] / 16; off = min(np.linspace(0, L[-1], 961), key=lambda q: sum(((s - q - i * st + L[-1] / 2) % L[-1] - L[-1] / 2) ** 2 for i, s in enumerate(so))); s = (off + np.arange(16) * st) % L[-1]; b = np.interp(s, L, a); H = np.stack([np.cos(b) * 7.45, np.sin(b) * 3.12], 1); d = np.stack([np.cos(b) / 7.45, np.sin(b) / 3.12], 1); d = d / np.linalg.norm(d, axis=1, keepdims=True) * .6 + np.stack([np.cos(b), np.sin(b)], 1) * .4; return H, d / np.linalg.norm(d, axis=1, keepdims=True)
EH, ED = _even()
def ringE(k=1.):
    """→ 凳子在哪、朝里的方向"""
    return EH * k + ED * 1.84, -ED
