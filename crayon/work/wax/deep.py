# -*- coding: utf-8 -*-
"""纸站起来。地面就是那张纸（x 右，y 往里，z 离开纸面）。镜头正对着纸往下看时，跟原来的平面画一模一样。
D = Deep(R, Cam3(...)); 先画地上的 → D.ground(n0)；画一个小人 → D.card(n0, 中心, 三维中心, 右, 上)；风 → D.line3(点, 宽, 色)；最后 D.flush()，画面用 cam=(0,0,1,0) 出"""
import math, numpy as np
from wax import rgb, smooth
ZN = .55
class Cam3:
    """T 盯着的点；D 离多远；pit 0=正上方往下看，90 度=平视；yaw 绕圈；f 焦距（越小越广角）"""
    def __init__(s, T=(0, 0, 0), D=12., pit=0., yaw=0., roll=0., f=12., off=(0, 0)):
        sp, cp, sy, cy = math.sin(pit), math.cos(pit), math.sin(yaw), math.cos(yaw); s.X, s.Y, s.F = np.array([cy, sy, 0.]), np.array([-sy * cp, cy * cp, sp]), np.array([-sy * sp, cy * sp, -cp]); c, n = math.cos(roll), math.sin(roll); s.X, s.Y = s.X * c - s.Y * n, s.X * n + s.Y * c; s.T = np.asarray(T, float); s.eye = s.T - s.F * D; s.f, s.D, s.off, s.pit, s.yaw, s.roll = f, D, np.asarray(off, float), pit, yaw, roll
    def p(s, P): q = np.asarray(P, float) - s.eye; d = q @ s.F; e = np.maximum(d, 1e-3); return np.stack([q @ s.X, q @ s.Y], -1) * (s.f / e)[..., None] + s.off, d
    def d(s, P): return float((np.asarray(P, float) - s.eye) @ s.F)
def cam2(x=0, y=0, z=1., r=0., f=12.): return Cam3((x, y, 0), f / z, 0, -r, 0, f)
def mixc(a, b, x, n=None):
    """两个镜头之间"""
    return a
class Deep:
    def __init__(s, R, cam, fog=None, fogd=(16, 46)): s.R, s.c, s.G, s.fog, s.fd = R, cam, [], None if fog is None else rgb(fog), fogd
    # ---- 把一批笔画搬到空间里 ----
    def _map(s, A, place, sub=0.):
        A = np.concatenate(A) if isinstance(A, list) else A
        if not len(A): return A
        if sub:
            L = np.linalg.norm(A[:, 2:4] - A[:, 0:2], axis=1); n = np.maximum(np.ceil(L / sub).astype(int), 1)
            if n.max() > 1: i = np.repeat(np.arange(len(A)), n); k = np.arange(len(i)) - np.repeat(np.cumsum(n) - n, n); u, v = (k / n[i])[:, None], ((k + 1) / n[i])[:, None]; B = A[i].copy(); B[:, 0:2] = A[i, 0:2] * (1 - u) + A[i, 2:4] * u; B[:, 2:4] = A[i, 0:2] * (1 - v) + A[i, 2:4] * v; B[:, 4:5] = A[i, 4:5] * (1 - u) + A[i, 5:6] * u; B[:, 5:6] = A[i, 4:5] * (1 - v) + A[i, 5:6] * v; B[:, 6:7] = A[i, 6:7] * (1 - u) + A[i, 7:8] * u; B[:, 7:8] = A[i, 6:7] * (1 - v) + A[i, 7:8] * v; A = B
        p0, p1 = A[:, 0:2].astype(float), A[:, 2:4].astype(float); c = s.c; d0, d1 = (place(p0) - c.eye) @ c.F, (place(p1) - c.eye) @ c.F; k = np.maximum(d0, d1) > ZN
        if not k.all(): A, p0, p1, d0, d1 = A[k], p0[k], p1[k], d0[k], d1[k]
        if not len(A): return A
        for a, b, da, db in ((p0, p1, d0, d1), (p1, p0, d1, d0)):
            q = da < ZN
            if q.any(): x = ((ZN - da[q]) / (db[q] - da[q] + 1e-9))[:, None]; a[q] = a[q] + (b[q] - a[q]) * np.clip(x, 0, 1)
        t = p1 - p0; L = np.linalg.norm(t, axis=1, keepdims=True); dot = L[:, 0] < 1e-2; t = np.where(L > 1e-6, t / np.maximum(L, 1e-6), [1., 0.]); n = np.stack([-t[:, 1], t[:, 0]], 1); q0, z0 = c.p(place(p0)); q1, z1 = c.p(place(p1)); O = np.empty_like(A); O[:] = A; O[:, 0:2], O[:, 2:4] = q0, q1; T = q1 - q0; Tl = np.linalg.norm(T, axis=1, keepdims=True); T = T / np.maximum(Tl, 1e-9)
        for p, w, o in ((p0, 4, 4), (p1, 5, 5)):
            h = A[:, w:w + 1] * .5; e = np.minimum(h, .05); a, _ = c.p(place(p + n * e)); b, _ = c.p(place(p - n * e)); N = (a - b) / (2 * e + 1e-9); a, _ = c.p(place(p + t * e)); b, _ = c.p(place(p - t * e)); M = (a - b) / (2 * e + 1e-9); area = np.abs(N[:, 0] * M[:, 1] - N[:, 1] * M[:, 0]); per = area / np.maximum(np.linalg.norm(M, axis=1), 1e-6); rd = np.sqrt(area); wl = np.clip(L[:, 0] / (A[:, w] + 1e-6), 0, 1); O[:, o] = np.maximum(A[:, w] * (rd * (1 - wl) + per * wl), .010)
        if s.fog is not None: x = np.clip(((z0 + z1) / 2 - s.fd[0]) / (s.fd[1] - s.fd[0]), 0, 1)[:, None] ** 1.2; O[:, 8:11] = O[:, 8:11] * (1 - x) + s.fog * x
        return O
    def take(s, n0): A = s.R.S[n0:]; del s.R.S[n0:]; return np.concatenate(A) if A else np.zeros((0, 16), np.float32)
    def add(s, depth, A):
        if len(A): s.G.append((depth, len(s.G), A))
    def ground(s, n0=0, sub=1.6, key=1e6, h=None):
        """平铺在纸上。h(P2)→高度"""
        z = (lambda P: np.zeros(len(P))) if h is None else h; s.add(key, s._map(s.take(n0), lambda P: np.column_stack([P, z(P)]), sub))
    def card(s, n0, C2, C3, X, Y, key=None, shade=None, dz=0., A=None):
        """n0 以后画的东西是一张卡片：页面坐标 C2 对到空间 C3，页面右、上变成 X、Y。shade=(颜色, 光斜多少) 就在地上留影子"""
        A = s.take(n0) if A is None else A; C2, C3, X, Y = (np.asarray(q, float) for q in (C2, C3, X, Y)); pl = lambda P: C3 + (P[:, 0:1] - C2[0]) * X + (P[:, 1:2] - C2[1]) * Y
        if shade is not None and len(A):
            col, L = shade; B = A[(A[:, 14] > .5) & (A[:, 4] > .03)].copy(); B[:, 8:11] = rgb(col); B[:, 11] = 1.05; B[:, 13] = .2; L = np.asarray(L, float)
            def gp(P): q = pl(P); z = np.maximum(q[:, 2:3], 0); return np.column_stack([q[:, :2] + L * z, np.zeros(len(q))])
            s.add(9e5 + s.c.d(C3), s._map(B, gp))
        s.add((s.c.d(C3) if key is None else key) + dz, s._map(A, pl)); return A
    def line3(s, P, w, c, chunk=5, key=None, dz=0., **o):
        """空间里的一笔。按段排远近"""
        P = np.asarray(P, float); q, d = s.c.p(P); ww = (np.broadcast_to(np.asarray(w, float), len(P)) if np.ndim(w) == 0 or len(np.atleast_1d(w)) == len(P) else np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(w)), w)) * s.c.f / np.maximum(d, ZN); tp = o.pop('taper', 0.)
        if tp: x = np.linspace(0, 1, len(P)); ww = ww * np.clip(np.minimum(x, 1 - x) / tp, .12, 1)
        n0 = len(s.R.S); s.R.line(q, ww, c, **o); A = s.take(n0); ok = (d[:-1] > ZN) & (d[1:] > ZN)
        if len(A) != len(ok): s.add(float(d.mean()) + dz if key is None else key, A); return
        if s.fog is not None: x = np.clip(((d[:-1] + d[1:]) / 2 - s.fd[0]) / (s.fd[1] - s.fd[0]), 0, 1)[:, None] ** 1.2; A[:, 8:11] = A[:, 8:11] * (1 - x) + s.fog * x
        if chunk <= 0 or key is not None: s.add(float(d[:-1][ok].mean() if ok.any() else 0) + dz if key is None else key, A[ok]); return
        for i in range(0, len(A), chunk): k = ok[i:i + chunk]; s.add(float(d[i:i + chunk].mean()) + dz, A[i:i + chunk][k]) if k.any() else None
    def flush(s):
        for d, i, A in sorted(s.G, key=lambda g: (-g[0], g[1])): s.R.S.append(A.astype(np.float32))
        s.G = []; return (0, 0, 1, 0)
def lay(e, d): e, d = np.asarray(e, float), np.asarray(d, float); return e, d
def hinge(d, th, c=None, bill=0.):
    """一个躺在纸上、头朝 d 的小人，绕脚下的凳子立起来 th。bill 转过来面对镜头几成。→ 页面右、上在空间里的方向，头朝哪"""
    d = np.asarray(d, float); d = d / np.linalg.norm(d); e = np.array([d[1], -d[0]]); a = math.atan2(e[1], e[0])
    if c is not None and bill > 0: b = math.atan2(c.X[1], c.X[0]); q = (b - a + math.pi) % (2 * math.pi) - math.pi; q = q if abs(q) < math.pi - 1e-3 else math.pi; a = a + q * bill
    E = np.array([math.cos(a), math.sin(a), 0.]); k = np.array([-math.sin(a), math.cos(a), 0.]); U = k * math.cos(th) + np.array([0, 0, math.sin(th)]); return e[0] * E + d[0] * U, e[1] * E + d[1] * U, U
def paper(D, n0, C2, d, base, phi, L=2.4, s=1., bill=0., sway=None, shade=None, key=None, dz=0.):
    """能弯的纸片小人。page 上脚在 C2、头朝 d；phi(σ) 从脚(0)到头(1)每一处立起多少（弧度），一点点掀；sway(σ) 往旁边弯多少（页面单位）"""
    d = np.asarray(d, float); d = d / np.linalg.norm(d); e = np.array([d[1], -d[0]]); a = math.atan2(e[1], e[0]); c = D.c; C2 = np.asarray(C2, float); base = np.asarray(base, float)
    if bill > 0: b = math.atan2(c.X[1], c.X[0]); q = (b - a + math.pi) % (2 * math.pi) - math.pi; q = q if abs(q) < math.pi - 1e-3 else math.pi; a = a + q * bill
    E = np.array([math.cos(a), math.sin(a), 0.]); k = np.array([-math.sin(a), math.cos(a), 0.]); g = np.linspace(-.6, 1.6, 45); f = np.broadcast_to(phi(np.clip(g, 0, 1.25)), g.shape); h = (g[1] - g[0]) * L; m = np.cos(f), np.sin(f); I = [np.concatenate([[0], np.cumsum((q[1:] + q[:-1]) / 2 * h)]) for q in m]; I = [q - np.interp(0, g, q) for q in I]; sw = np.zeros(45) if sway is None else np.broadcast_to(sway(g), g.shape)
    def pl(P): q = P - C2; x, y = q @ e, q @ d / L; u = x + np.interp(y, g, sw); return base + s * (u[:, None] * E + np.interp(y, g, I[0])[:, None] * k + np.interp(y, g, I[1])[:, None] * np.array([0, 0, 1.]))
    A = D.take(n0)
    if shade is not None and len(A):
        col, Lt = shade; B = A[(A[:, 14] > .5) & (A[:, 4] > .03)].copy(); B[:, 8:11] = rgb(col); B[:, 11] = 1.05; B[:, 13] = .2; Lt = np.asarray(Lt, float)
        def gp(P): q = pl(P); z = np.maximum(q[:, 2:3], 0); return np.column_stack([q[:, :2] + Lt * z, np.zeros(len(q))])
        D.add(9e5 + c.d(base), D._map(B, gp, .5))
    D.add((c.d(base + s * np.array([0, 0, 1.]) * float(np.interp(.5, g, I[1]))) if key is None else key) + dz, D._map(A, pl, .28)); return pl
def peel(p, flut=0., t=0., i=0, top=1.45, wild=1.):
    """揭贴纸：p 0 平躺，1 站直。头先被掀起来，过头一点，再把脚带起来"""
    def f(s):
        s = np.asarray(s, float); q = np.clip(p * 1.75 - (1 - np.minimum(s, 1)) * .75, 0, 1.0); q = q * q * (3 - 2 * q); cu = 1.1 * math.sin(math.pi * min(max(p, 0), 1)) * (s - .35) * wild
        return top * q + cu * (q > 0) + flut * np.sin(s * 3.4 - t * 21 - i * 1.7) * s
    return f
