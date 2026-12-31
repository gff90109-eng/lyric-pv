# -*- coding: utf-8 -*-
"""乱涂。一张画 = 一团线：每一笔都是甩出来的，圈画两三遍对不上，涂色涂不满、涂出界。
同一团线散开、甩过去，就是下一张画（morph）。线有前后（z），镜头是真的在里头走。"""
import math, numpy as np
from wax import rgb, smooth
M = 48
def P2(a): return np.array([math.cos(a), math.sin(a)])
def ease(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def nz(r, n, k=6, a=1.):
    """平滑的随机起伏，n 个点，k 个节"""
    q = r.normal(size=k + 2); return a * np.interp(np.linspace(0, k + 1, n), np.arange(k + 2), q)
def rs(P, m=M):
    P = np.asarray(P, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); x = np.linspace(0, L[-1], m); return np.stack([np.interp(x, L, P[:, i]) for i in range(P.shape[1])], 1)
class Sk:
    """一团线。l 一笔；loop 绕几圈；scr 来回涂；spir 螺旋；zig 锯齿"""
    def __init__(s, seed=1): s.sd, s.i = seed, 0; s.n_(); s.P, s.W, s.C, s.B = [], [], [], []; s.k = np.eye(2); s.o = np.zeros(3); s.kk = 1.; s.zz = 0.
    def n_(s): s.i += 1; s.r = np.random.default_rng((s.sd, s.i))               # 每一笔自己的随机数：别的笔变了它不跟着跳
    def at(s, x=0, y=0, k=1., rot=0., z=0., flip=1): c, n = math.cos(rot) * k, math.sin(rot) * k; s.k = np.array([[c * flip, n * flip], [-n, c]]); s.o = np.array([x, y, z], float); s.kk = k; return s
    def put(s, P, w, c, b=1.):
        P = np.asarray(P, float); z = P[:, 2:3] * s.kk if P.shape[1] > 2 else np.zeros((len(P), 1)) + s.zz * s.kk; s.P.append(rs(np.hstack([P[:, :2] @ s.k, z]) + s.o)); x = np.linspace(0, 1, M); w = np.interp(x, np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(M, float(w)); s.W.append(w * s.kk * (1 + .16 * nz(s.r, M, 5)) * np.clip(np.minimum(x, 1 - x) * 14 + .55, 0, 1)); s.C.append(rgb(c)); s.B.append(b)
    def l(s, P, w=.12, c='#E3182D', n=1, off=.05, sm=True, b=1.):
        """一条路走 n 遍，每遍都走偏一点"""
        P = np.asarray(P, float); s.n_()
        for i in range(n): q = P.copy(); e = s.r.normal(size=(len(P), 2)) * off * (.4 if i == 0 else 1); q[:, :2] += e; s.put(smooth(q, 5) if sm and len(q) > 2 else q, w * s.r.uniform(.8, 1.15), c, b)
    def loop(s, c, rx, ry=None, w=.12, col='#E3182D', turns=2.7, wob=.05, a0=None, z=0., dz=0., rot=0.):
        s.n_(); ry = ry or rx; n = int(30 * turns); a = (s.r.uniform(0, 6.28) if a0 is None else a0) + np.linspace(0, 6.283 * turns, n) * s.r.choice([-1, 1]); k = max(int(turns * 4), 4); f = 1 + nz(s.r, n, k, wob); g = 1 + nz(s.r, n, k, wob); dx, dy = nz(s.r, n, k, wob * .5) * rx, nz(s.r, n, k, wob * .5) * ry; X, Y = np.cos(a) * rx * f + dx, np.sin(a) * ry * g + dy; co, si = math.cos(rot), math.sin(rot); q = np.stack([c[0] + X * co - Y * si, c[1] + X * si + Y * co, np.full(n, z) + dz * np.linspace(0, 1, n)], 1); m = max(int(math.ceil(turns / 1.4)), 1)
        for i in range(m): s.put(q[i * (n - 1) // m:(i + 1) * (n - 1) // m + 1], w, col)
    def spir(s, c, r, w=.1, col='#1A1030', turns=4, ry=1., r0=.05, z=0., dz=0., a0=0., wob=.05):
        s.n_(); n = int(26 * turns); u = np.linspace(0, 1, n); a = a0 + u * 6.283 * turns; f = (r0 + (r - r0) * u) * (1 + nz(s.r, n, int(turns * 4), wob)); q = np.stack([c[0] + np.cos(a) * f, c[1] + np.sin(a) * f * ry, z + dz * (1 - u)], 1); m = max(int(math.ceil(turns / 1.6)), 1)
        for i in range(m): s.put(q[i * (n - 1) // m:(i + 1) * (n - 1) // m + 1], w, col)
    def scr(s, poly, c, w=.3, gap=1.0, ang=.8, over=.18, z=0., wild=.25, rows=9):
        """来回涂：手甩出去再甩回来，两头是圆的，长短不齐，有的地方漏着纸"""
        s.n_(); P = np.asarray(poly, float)[:, :2]; u, v = P2(ang), P2(ang + math.pi / 2); X, Y = P @ u, P @ v; y = Y.min(); O = []; f = 0; g = w * gap; n = len(P)
        while y <= Y.max():
            j2 = np.roll(np.arange(n), -1); k = (Y <= y) != (Y[j2] <= y)
            if k.sum() >= 2:
                x = X[k] + (X[j2][k] - X[k]) * (y - Y[k]) / (Y[j2][k] - Y[k]); a, b = x.min(), x.max(); L = b - a; a += (s.r.normal() * wild - over) * min(w * 2.4, L * .4 + .02); b += (s.r.normal() * wild + over) * min(w * 2.4, L * .4 + .02); m_ = (a + b) / 2; q = [(a, y - g * .2), (m_, y + s.r.normal() * g * .35), (b, y + g * .25)]; O += q if f % 2 == 0 else q[::-1]; f += 1
            y += g * s.r.uniform(.7, 1.3)
        if len(O) < 3: return
        O = np.array(O); O = np.stack([O[:, 0] * u[0] + O[:, 1] * v[0], O[:, 0] * u[1] + O[:, 1] * v[1], np.full(len(O), z)], 1); st = rows * 3
        for i in range(0, len(O) - 2, st): q = O[i:i + st + 1]; s.put(smooth(q, 4) if len(q) > 2 else q, w, c)
    def ell(s, c, rx, ry, col, w=.3, gap=1., ang=.8, over=.18, z=0., wild=.25, rows=9): a = np.linspace(0, 6.283, 40, endpoint=False); s.scr(np.stack([c[0] + np.cos(a) * rx, c[1] + np.sin(a) * ry], 1), col, w, gap, ang, over, z, wild, rows)
    def out(s): return np.array(s.P), np.array(s.W), np.array(s.C), np.array(s.B)
def swirlE(A, B, u, seed, spin=1.6, grow=.5, lag=.35, ctr=(0, 0)):
    """一团线从 A 甩成 B。u 0–1。每一笔头先走、尾巴跟着甩，绕着中间打转"""
    (PA, WA, CA, BA), (PB, WB, CB, BB) = A, B; n = max(len(PA), len(PB)); ia, ib = (np.arange(n) * len(PA)) // n, (np.arange(n) * len(PB)) // n; r = np.random.default_rng(seed); d = r.uniform(0, .30, n)[:, None]; s = np.linspace(0, 1, M)[None]; s = np.where(r.random(n)[:, None] < .5, s, 1 - s); x = np.clip((u * (1 + .30 + lag) - d - lag * s) / 1., 0, 1); e = 1 - (1 - x) ** 3 * (1 + 0 * x); e = np.where(x < .4, 1.6 * x * x / .64 * (1 - (1 - .4) ** 3) * (.64 / (1.6 * .16)) * 1., e) if False else ease(x) * .35 + e * .65; b = np.sin(np.pi * np.clip(x, 0, 1)); q = PA[ia] * (1 - e)[..., None] + PB[ib] * e[..., None]; an = b * spin * r.uniform(.5, 1.5, n)[:, None]; g = 1 + b * grow * r.uniform(-.2, 1.5, n)[:, None]; X, Y = q[..., 0] - ctr[0], q[..., 1] - ctr[1]; c, m = np.cos(an) * g, np.sin(an) * g; q = np.stack([ctr[0] + X * c - Y * m, ctr[1] + X * m + Y * c, q[..., 2] + b * r.uniform(-1.5, 3.5, n)[:, None]], -1); ew = e.mean(1)[:, None]; return q, WA[ia] * (1 - e) + WB[ib] * e, CA[ia] * (1 - ew) + CB[ib] * ew, BA[ia] * (1 - ew[:, 0]) + BB[ib] * ew[:, 0]
def swirl8(A, B, u, seed, spin=1.6, grow=.5, lag=.35, ctr=(0, 0)):
    """跟 swirlE 一样，但是越甩越快，u=1 那一刻全部砸到位"""
    (PA, WA, CA, BA), (PB, WB, CB, BB) = A, B; u = min(max(u, 0), 1); n = max(len(PA), len(PB)); ia, ib = (np.arange(n) * len(PA)) // n, (np.arange(n) * len(PB)) // n; r = np.random.default_rng(seed); d = r.uniform(0, .30, n)[:, None]; s = np.linspace(0, 1, M)[None]; s = np.where(r.random(n)[:, None] < .5, s, 1 - s); x = np.clip(u * (1.30 + lag) - d - lag * s, 0, 1); e = x ** 2.3; b = np.sin(np.pi * x ** 1.35); q = PA[ia] * (1 - e)[..., None] + PB[ib] * e[..., None]; an = b * spin * r.uniform(.5, 1.5, n)[:, None]; g = 1 + b * grow * r.uniform(-.2, 1.5, n)[:, None]; X, Y = q[..., 0] - ctr[0], q[..., 1] - ctr[1]; c, m = np.cos(an) * g, np.sin(an) * g; q = np.stack([ctr[0] + X * c - Y * m, ctr[1] + X * m + Y * c, q[..., 2] + b * r.uniform(-1.5, 3.5, n)[:, None]], -1); ew = e.mean(1)[:, None]; return q, WA[ia] * (1 - e) + WB[ib] * e, CA[ia] * (1 - ew) + CB[ib] * ew, BA[ia] * (1 - ew[:, 0]) + BB[ib] * ew[:, 0]
class Eye:
    """镜头：站在 (x,y)，离纸 d，左右 yaw、上下 pit、歪 roll"""
    def __init__(s, x=0., y=0., d=12., yaw=0., pit=0., roll=0., f=12., sh=(0, 0)):
        cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pit), math.sin(pit); s.F = np.array([-sy * cp, -sp, -cp]); s.X = np.array([cy, 0, -sy]); s.Y = np.cross(s.X, s.F); s.Y = s.Y / np.linalg.norm(s.Y); c, n = math.cos(roll), math.sin(roll); s.X, s.Y = s.X * c + s.Y * n, -s.X * n + s.Y * c; s.e = np.array([x, y, 0.]) - s.F * d; s.f, s.sh = f, np.asarray(sh, float)
    def p(s, P): q = P - s.e; d = q @ s.F; e = np.maximum(d, .2); return np.stack([q @ s.X, q @ s.Y], -1) * (s.f / e)[..., None] + s.sh, d
def draw(R, D, cam, tick, boil=.022, pr=1.05, h=1.):
    """把一团线画出来。tick 变一次，线就重画一遍（抖）"""
    P, W, C, B = D; n = len(P)
    if not n: return
    r = np.random.default_rng(int(tick) * 7 + 3); k = 7; q = r.normal(size=(n, k, 2)); x = np.linspace(0, k - 1, M); i = np.minimum(x.astype(int), k - 2); f = (x - i)[None, :, None]; f = f * f * (3 - 2 * f); jt = q[:, i] * (1 - f) + q[:, i + 1] * f; S, d = cam.p(P); sc = cam.f / np.maximum(d, .2); S = S + jt * boil * (B[:, None, None] * np.sqrt(sc)[..., None]); w = W * sc; ok = (d[:, :-1] > .4) & (d[:, 1:] > .4); o = np.empty((n, M - 1, 16), np.float32); L = np.concatenate([np.zeros((n, 1)), np.cumsum(np.linalg.norm(np.diff(S, axis=1), axis=2), axis=1)], 1); o[..., 0:2], o[..., 2:4] = S[:, :-1], S[:, 1:]; o[..., 4], o[..., 5] = w[:, :-1], w[:, 1:]; o[..., 6], o[..., 7] = L[:, :-1], L[:, 1:]; o[..., 8:11] = C[:, None]; o[..., 11] = pr; o[..., 12] = (np.arange(n) * .618 % 1)[:, None]; o[..., 13] = h; o[..., 14] = 1; o[..., 15] = 0; o = o[ok & (np.abs(S[:, :-1]).max(2) < 900)]
    if len(o): R.S.append(o)
def ground(R, c, p=1., ang=.35, seed=3, w=.62, gap=.86, pr=.95, tick=0):
    """底色也是甩着涂上去的：看得见一道道，边上漏着白纸"""
    if p <= 0: return
    r = np.random.default_rng(seed); s = Sk(seed); P = np.array([(-8.7, -5.1), (8.7, -5.1), (8.7, 5.1), (-8.7, 5.1)]); s.scr(P, c, w, gap, ang, .1, 0, .3, 7); n = len(s.P); m = p * n
    for i in range(int(math.ceil(m))): R.line(s.P[i][:, :2], s.W[i], c, pr, b=min(m - i, 1), seed=i * .37, h=.7)
