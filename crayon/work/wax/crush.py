# -*- coding: utf-8 -*-
"""一张真的纸：揉成一团（几乎不能拉长，只能折；折过的地方记住），松手以后自己慢慢撑开。
单位：纸宽 2，高 1.125。结果存 .cache/crush.npz：A 揉（每秒 60 帧），B 松开"""
import os, sys, math, numpy as np
from numba import njit, prange
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', '.cache', 'crush.npz'); NX, NY = 97, 55; NC = 390
@njit(cache=True)
def solve(P, V, W, C, L0, Lp, kind, dt, it, cen, rad, sq, kb, damp, th, plast, floor, fric, grav, bump):
    n = len(P); Q = P.copy()
    for i in range(n):
        V[i, 2] -= grav * dt
        for k in range(3): V[i, k] *= damp; P[i, k] += V[i, k] * dt
    # 自己碰自己：格子里找邻居
    cell = th * 1.5; keys = np.empty(n, np.int64)
    for i in range(n): a, b, c = int(math.floor(P[i, 0] / cell)), int(math.floor(P[i, 1] / cell)), int(math.floor(P[i, 2] / cell)); keys[i] = ((a * 73856093) ^ (b * 19349663) ^ (c * 83492791)) & 16383
    head = np.full(16384, -1, np.int64); nxt = np.full(n, -1, np.int64)
    for i in range(n): nxt[i] = head[keys[i]]; head[keys[i]] = i
    pair = []
    for i in range(n):
        a, b, c = int(math.floor(P[i, 0] / cell)), int(math.floor(P[i, 1] / cell)), int(math.floor(P[i, 2] / cell))
        for da in range(-1, 2):
            for db in range(-1, 2):
                for dc in range(-1, 2):
                    j = head[(((a + da) * 73856093) ^ ((b + db) * 19349663) ^ ((c + dc) * 83492791)) & 16383]
                    while j >= 0:
                        if j > i:
                            r0 = (W[i, 0] - W[j, 0]) ** 2 + (W[i, 1] - W[j, 1]) ** 2
                            if r0 > (1.6 * th) ** 2:
                                d = math.sqrt((P[i, 0] - P[j, 0]) ** 2 + (P[i, 1] - P[j, 1]) ** 2 + (P[i, 2] - P[j, 2]) ** 2)
                                if d < cell: pair.append((i, j))
                        j = nxt[j]
    m = len(C)
    for _ in range(it):
        for e in range(m):
            i, j = C[e, 0], C[e, 1]; dx, dy, dz = P[j, 0] - P[i, 0], P[j, 1] - P[i, 1], P[j, 2] - P[i, 2]; d = math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9; k = .5 if kind[e] == 0 else .5 * kb; L = L0[e] if kind[e] == 0 else Lp[e]; s = k * (d - L) / d; P[i, 0] += dx * s; P[i, 1] += dy * s; P[i, 2] += dz * s; P[j, 0] -= dx * s; P[j, 1] -= dy * s; P[j, 2] -= dz * s
        for i, j in pair:
            dx, dy, dz = P[j, 0] - P[i, 0], P[j, 1] - P[i, 1], P[j, 2] - P[i, 2]; d = math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9
            if d < th: s = .5 * (d - th) / d; P[i, 0] += dx * s; P[i, 1] += dy * s; P[i, 2] += dz * s; P[j, 0] -= dx * s; P[j, 1] -= dy * s; P[j, 2] -= dz * s
        for i in range(n):
            if rad > 0:
                x, y, z = (P[i, 0] - cen[0]) / sq[0], (P[i, 1] - cen[1]) / sq[1], (P[i, 2] - cen[2]) / sq[2]; d = math.sqrt(x * x + y * y + z * z) + 1e-9; ux, uy, uz = x / d, y / d, z / d; rr = rad * (1 + bump * (math.sin(4.1 * ux + 2.3 * uy + 1.) * math.sin(3.7 * uy - 2.9 * uz + 2.) + .7 * math.sin(6.3 * uz + 4.7 * ux + .5) * math.sin(5.9 * uy + 3.)))
                if d > rr: s = rr / d; P[i, 0] = cen[0] + x * s * sq[0]; P[i, 1] = cen[1] + y * s * sq[1]; P[i, 2] = cen[2] + z * s * sq[2]
            if P[i, 2] < floor: P[i, 2] = floor; P[i, 0] += (Q[i, 0] - P[i, 0]) * fric; P[i, 1] += (Q[i, 1] - P[i, 1]) * fric
    for i in range(n):
        for k in range(3): V[i, k] = (P[i, k] - Q[i, k]) / dt
    if plast > 0:                                                       # 折狠了就记住
        for e in range(m):
            if kind[e] == 1:
                i, j = C[e, 0], C[e, 1]; d = math.sqrt((P[j, 0] - P[i, 0]) ** 2 + (P[j, 1] - P[i, 1]) ** 2 + (P[j, 2] - P[i, 2]) ** 2)
                if d < Lp[e] * .93: Lp[e] += (d / .93 - Lp[e]) * plast
def grid():
    x, y = np.meshgrid(np.linspace(-1, 1, NX), np.linspace(.5625, -.5625, NY)); W = np.stack([x.ravel(), y.ravel()], 1); I = np.arange(NX * NY).reshape(NY, NX); C, K_ = [], []
    f = lambda a, b, k: (C.append(np.stack([a.ravel(), b.ravel()], 1)), K_.append(np.full(a.size, k)))
    f(I[:, :-1], I[:, 1:], 0); f(I[:-1], I[1:], 0); f(I[:-1, :-1], I[1:, 1:], 0); f(I[:-1, 1:], I[1:, :-1], 0); f(I[:, :-2], I[:, 2:], 1); f(I[:-2], I[2:], 1); f(I[:, :-4], I[:, 4:], 1); f(I[:-4], I[4:], 1); C, K_ = np.vstack(C), np.concatenate(K_); o = np.random.default_rng(1).permutation(len(C)); C, K_ = C[o], K_[o]; F = np.vstack([np.stack([I[:-1, :-1].ravel(), I[1:, :-1].ravel(), I[:-1, 1:].ravel()], 1), np.stack([I[:-1, 1:].ravel(), I[1:, :-1].ravel(), I[1:, 1:].ravel()], 1)]); return W, C, K_, F
def run():
    W, C, K_, F = grid(); L0 = np.linalg.norm(W[C[:, 0]] - W[C[:, 1]], axis=1); Lp = L0.copy(); r = np.random.default_rng(6); P = np.column_stack([W, np.zeros(len(W))]); z = sum(a * np.sin(W[:, 0] * fx + W[:, 1] * fy + p) for a, fx, fy, p in ((.035, 3.1, 1.3, .4), (.03, -2.2, 4.4, 1.9), (.022, 6.1, -3.2, 2.2), (.014, 9., 7., .7), (.010, -13., 6., 3.), (.008, 4., 17., 5.))); P[:, 2] = z; V = np.zeros_like(P); A = []; B = []; cen = np.zeros(3); n1 = 46
    for f in range(n1):                                                 # 先从两边挤，再攥成团
        for s in range(10):
            x = (f + s / 10) / (n1 - 1); x = min(x, 1); q = x * x * (3 - 2 * x); rad = 1.22 * (1 - q) + .205 * q; sq = np.array([1 - .42 * math.sin(math.pi * x), 1. + .10 * math.sin(math.pi * x), .60 + .40 * q]); solve(P, V, W, C, L0, Lp, K_, 1 / 600, 5, cen, rad, sq, .05, .86, .022, .16, -9., 0., 0., .22 * q)
        A.append(P.astype(np.float32).copy())
    for f in range(20): [solve(P, V, W, C, L0, Lp, K_, 1 / 600, 6, cen, .205, np.ones(3), .05, .7, .022, .2, -9., 0., 0., .22) for s in range(8)]
    A.append(P.astype(np.float32).copy()); fl = P[:, 2].min(); nb = 660; Lt = L0[K_ == 1]; Lb = Lp[K_ == 1].copy()
    for f in range(nb):                                                 # 没人攥着了，躺在地上，咔咔地松开
        x = f / nb; rad = .21 + 1.4 * (1 - math.exp(-f / 150.)); pop = 1. if f in (12, 40, 83, 131, 197, 262, 344, 431) else 0.
        Lp[K_ == 1] = Lb + (Lt - Lb) * (.18 * (1 - math.exp(-f / 60.)) + .52 * x ** .8)
        for s in range(5): solve(P, V, W, C, L0, Lp, K_, 1 / 300, 5, np.array([0, 0, fl + .2]), rad, np.array([1., 1., .7]), .035 + .05 * pop, .55, .020, 0., fl, .5, .5, 0.)
        B.append(P.astype(np.float32).copy())
        if f == NC: P1, V1, Lp1 = P.copy(), np.zeros_like(P), Lp.copy()
    # 有人捡起来，抓着两边扯开：扯得平，褶子还在
    P, V, Lp = P1, V1, Lp1; D = []; pin = np.where((np.abs(W[:, 0]) > .985) & (np.abs(W[:, 1] + .05) < .16))[0]; p0 = P[pin].copy(); tg = np.column_stack([W[pin] * [.965, 1.], np.full(len(pin), .12)]); L1 = Lp[K_ == 1].copy(); c0 = P.mean(0)
    for f in range(150):
        x = min(f / 84, 1); q = x * x * (3 - 2 * x); Lp[K_ == 1] = L1 + (Lt * .992 - L1) * (.80 * q)
        for s in range(8):
            solve(P, V, W, C, L0, Lp, K_, 1 / 480, 8, np.zeros(3), -1., np.ones(3), .05 + .06 * q, .80, .012, 0., -9., 0., 0., 0.); P[pin] = p0 * (1 - q) + tg * q; V[pin] = 0; P[:, 2] *= 1 - .012 * q
        D.append(P.astype(np.float32).copy())
    np.savez(OUT, A=np.array(A), B=np.array(B), C=np.array(D), W=W, F=F); print(len(A), len(B), len(D), np.abs(A[-1]).max(0), np.ptp(B[NC], axis=0), np.ptp(D[-1], axis=0))
if __name__ == '__main__': run()
