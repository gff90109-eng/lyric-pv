# -*- coding: utf-8 -*-
"""他手里那张画：全片唯一一样真的东西。真的纸、真的折痕、真的影子，叠在蜡笔画面里。
页坐标 1 单位 = 纸世界 1 单位，镜头正对着页面（z 朝我们）"""
import math, os, numpy as np, cv2
from pap import Paper, look
import crush
HERE = os.path.dirname(os.path.abspath(__file__)); CR = None; FOV = 2 * math.degrees(math.atan(4.5 / 30))
def data():
    global CR
    if CR is None: d = np.load(crush.OUT); CR = {k: d[k] for k in d.files}
    return CR
def normals(P, F): n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); N = np.zeros_like(P); [np.add.at(N, F[:, k], n) for k in range(3)]; return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)
def rot(ax, a): ax = np.asarray(ax, float); ax = ax / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
def flat(t=0., curl=.10, wave=.02, gust=0.):
    """拿在手里的一张纸：有点卷，边上轻轻抖"""
    W = data()['W']; x, y = W[:, 0], W[:, 1]; z = curl * (x ** 2 - .4) + .05 * np.sin(y * 3 + .6) * x + wave * np.sin(x * 4 + t * 7) * (.3 + np.abs(y)) + gust * (np.sin(x * 5 - t * 21) * .5 + np.sin(x * 3 + y * 6 - t * 17) * .5) * (.2 + np.abs(y + .1)); return np.column_stack([x * (1 - .10 * curl * x ** 2), y, z])
def mix(a, b, x): return a * (1 - x) + b * x
class Sheet:
    def __init__(s, tex, W=1280, H=720, sub=12):
        """tex：纸上画的东西（RGB 图）"""
        s.p = Paper(W, H, SM=2048, sub=sub); im = np.dstack([tex, np.full(tex.shape[:2], 255, np.uint8)]); s.p.tex('f', im, 2048); s.m = s.p.mat(front='f', col=(1.05, 1.05, 1.05), bcol=(.97, .965, .94), size=(9., 5.), trans=.10, cut=False, gloss=.12, bgloss=.12, fib=.16, spec=.05); s.W, s.H = W, H
    def draw(s, items, light=(-.5, .8, 1.15), seed=0):
        """items：[(点, 上一刻的点, 放大, 旋转, 位置, 上一刻位置)…] → RGBA"""
        F = data()['F']; uv = (data()['W'] * [.5, -.5 / .5625 * 1.] + .5)
        for P0, P1, k, R0, R1, c0, c1 in items:
            a = P0 @ R0.T * k + c0; b = P1 @ R1.T * k + c1; V = np.empty((len(a), 15), np.float32); V[:, 0:3], V[:, 3:6], V[:, 6:9], V[:, 9:12], V[:, 12:14], V[:, 14] = a, b, normals(a, F), normals(b, F), uv, s.m; s.p.add(V, F)
        c = np.mean([i[6] for i in items], 0); return s.p.frame((0, 0, 30), (0, 0, 0), FOV, light=light, focus=c, reach=max(1.5 * max(i[2] for i in items), 1.5), depth=20., seed=seed, sky=.44, key=.92, soft=.10)
def over(bg, im, sh=.42, off=(.16, -.20), blur=.10, tint=(26, 16, 48)):
    """叠到蜡笔画面上，地上留一块影子"""
    H, W = bg.shape[:2]; u = H / 9; a = im[:, :, 3].astype(np.float32) / 255; o = bg.astype(np.float32)
    if sh > 0: s = cv2.warpAffine(a, np.float32([[1, 0, off[0] * u], [0, 1, -off[1] * u]]), (W, H)); s = cv2.GaussianBlur(s, (0, 0), max(blur * u, .5))[..., None] * sh; o = o * (1 - s) + o * np.array(tint, np.float32) / 255 * 1.6 * s
    a = a[..., None]; return np.clip(o * (1 - a) + im[:, :, :3] * a, 0, 255).astype(np.uint8)
