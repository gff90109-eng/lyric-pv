# -*- coding: utf-8 -*-
"""小孩的字。同一根蜡笔、同一张纸：笔画是直棍子，搭不准，大小不一，描两遍，不描边。每个字像是不同的小孩写的。"""
import math, zlib, numpy as np
from wax import smooth, rgb
def rdp(P, e):
    if len(P) < 3: return P
    a, b = P[0], P[-1]; d = b - a; L = np.linalg.norm(d); q = np.abs(d[0] * (P[:, 1] - a[1]) - d[1] * (P[:, 0] - a[0])) / L if L > 1e-6 else np.linalg.norm(P - a, axis=1); i = int(q.argmax())
    return np.vstack([rdp(P[:i + 1], e)[:-1], rdp(P[i:], e)]) if q[i] > e else np.array([a, b])
_C = {}
def strokes(med, ch, seed=0, wild=1.):
    """把标准字的骨架写成小孩的字，大小约 1"""
    k = (ch, seed, round(wild, 2))
    if k in _C: return _C[k]
    r = np.random.default_rng(zlib.crc32(ch.encode()) + seed * 7919); O = []; n = len(med); cor = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * .5 + r.normal(size=(4, 2)) * .055 * wild; bow = r.normal(size=2) * .10 * wild; sh = r.normal() * .10 * wild
    for m in med:
        P = (np.asarray(m, float) - [512, 388]) / 1024; P = rdp(P, .045); L = np.linalg.norm(np.diff(P, axis=0), axis=1)
        if len(P) > 2 and L[-1] < .10: P[-1] = P[-2] + (P[-1] - P[-2]) * r.uniform(.5, 1.1)
        c = P.mean(0); a = r.normal() * .055 * wild; R_ = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); P = (P - c) @ R_ * (1 + abs(r.normal()) * .09 * wild) + c + r.normal(size=2) * .017 * wild
        u, v = P[:, :1] + .5, P[:, 1:] + .5; P = (1 - u) * (1 - v) * cor[0] + u * (1 - v) * cor[1] + u * v * cor[2] + (1 - u) * v * cor[3]; P = P + np.stack([bow[0] * (P[:, 1] ** 2 - .08) + sh * P[:, 1], bow[1] * (P[:, 0] ** 2 - .08)], 1)
        Q = [P[0]]                                                     # 每一段中间加一点手抖
        for p, q in zip(P[:-1], P[1:]):
            d = q - p; l = np.linalg.norm(d); nn = np.array([-d[1], d[0]]) / (l + 1e-6); k_ = max(int(l / .16), 1); b = r.normal() * .07 * l * wild
            Q += [p + d * s + nn * (b * 4 * s * (1 - s) + r.normal() * .007 * wild * (s < 1)) for s in np.arange(1, k_ + 1) / k_]
        O.append(np.array(Q))
    if ch == '什': O = [o + [(-.05 if i < 2 else .08), 0] for i, o in enumerate(O)]      # 左右靠太近会认成“卄”
    lo, hi = np.vstack(O).min(0), np.vstack(O).max(0); c = (lo + hi) / 2; O = [o - c * .6 for o in O]; _C[k] = O; return O
lum = lambda c: float(np.dot(rgb(c), [.2126, .7152, .0722]))
def con(a, b): x, y = sorted((lum(a), lum(b))); return (y + .05) / (x + .05)
