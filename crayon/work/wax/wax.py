# -*- coding: utf-8 -*-
"""蜡笔引擎。页：x 右 y 上，16×9 单位正好一屏。先画的在下面。
R = Wax(W, H); R.line(点, 宽, 颜色, ...); R.fill(多边形, 颜色, ...); R.shot(cam=(x, y, 放大, 转角), bg=纸色) → 图"""
import os, math, numpy as np, cv2, wgpu
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); WG = open(os.path.join(HERE, 'wax.wgsl')).read(); TU, BU = wgpu.TextureUsage, wgpu.BufferUsage
def rgb(h):
    if not isinstance(h, str): return np.asarray(h, float)
    c = np.array([int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def grain(n=2048, seed=5):
    """x 纸的高低（牙口）、y 细条痕噪声、z 大块不匀"""
    r = np.random.default_rng(seed); W = lambda s, sy=None: cv2.GaussianBlur(r.standard_normal((n, n)).astype(np.float32), (0, 0), s, sigmaY=sy or s, borderType=cv2.BORDER_WRAP) if False else np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * np.exp(-2 * (np.pi * s) ** 2 * (np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None] ** 2)))).astype(np.float32)
    N = lambda q: q / q.std(); rank = lambda q: (np.argsort(np.argsort(q.ravel()[::1])) / q.size).reshape(q.shape).astype(np.float32); a = rank(N(W(1.7)) + .55 * N(W(3.6)) + .22 * N(W(.8))); b = rank(N(W(1.3)) + .5 * N(W(4.))); c = rank(N(W(9.)) + .6 * N(W(30.))); return (np.dstack([a, b, c, np.ones_like(a)]) * 255).astype(np.uint8)
def smooth(P, n=6):
    """过每个点的圆滑线（Catmull-Rom）"""
    P = np.asarray(P, float)
    if len(P) < 3: return np.linspace(P[0], P[-1], n + 1) if len(P) == 2 else P
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = Q[:-3], Q[1:-2], Q[2:-1], Q[3:]; o = [.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t ** 2 + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in range(len(b))]; return np.vstack(o + [P[-1:]])
@njit(cache=True)
def _hatch(P, ca, sa, gap, off, ov, J):
    """多边形里来回涂：每条扫描线取最左和最右的交点，头尾相连成一笔"""
    n = len(P); X = P[:, 0] * ca + P[:, 1] * sa; Y = -P[:, 0] * sa + P[:, 1] * ca; y0, y1 = Y.min(), Y.max(); m = int((y1 - y0) / gap) + 2; O = np.empty((2 * m, 2)); k = 0; f = False
    for i in range(m):
        y = y0 + (i + off) * gap; a, b = 1e9, -1e9
        if y > y1: break
        for j in range(n):
            j2 = (j + 1) % n; u, v = Y[j], Y[j2]
            if (u <= y) != (v <= y): x = X[j] + (X[j2] - X[j]) * (y - u) / (v - u); a = min(a, x); b = max(b, x)
        if b < a: continue
        a -= ov * J[(2 * i) % len(J)]; b += ov * J[(2 * i + 1) % len(J)]; e = gap * .5 * J[(3 * i + 5) % len(J)]
        p, q = (a, b) if not f else (b, a); f = not f; O[k, 0], O[k, 1] = p, y - e; O[k + 1, 0], O[k + 1, 1] = q, y + e; k += 2
    Q = O[:k].copy();
    for i in range(k): x, y = Q[i]; Q[i, 0] = x * ca - y * sa; Q[i, 1] = x * sa + y * ca
    return Q
RAW = 1.                                                                  # 手有多野：0 是以前的稳手，1 跟高潮同一只手
class Wax:
    def __init__(s, W=1280, H=720, ss=1.5):
        s.W, s.H, s.w, s.h = W, H, int(W * ss), int(H * ss); s.d = d = wgpu.gpu.request_adapter_sync(power_preference='high-performance').request_device_sync(); s.q = d.queue; m = d.create_shader_module(code=WG); tex = lambda f, w=s.w, h=s.h, us=TU.RENDER_ATTACHMENT | TU.TEXTURE_BINDING: d.create_texture(size=(w, h, 1), format=f, usage=us)
        s.tc, s.th, s.to = tex('rgba16float'), tex('rgba16float'), tex('rgba8unorm', us=TU.RENDER_ATTACHMENT | TU.COPY_SRC); s.ub = d.create_buffer(size=256, usage=BU.UNIFORM | BU.COPY_DST); s.vb = None; g = grain(); n = g.shape[0]; s.tg = d.create_texture(size=(n, n, 1), format='rgba8unorm', usage=TU.TEXTURE_BINDING | TU.COPY_DST); s.q.write_texture(dict(texture=s.tg), g, dict(bytes_per_row=n * 4, rows_per_image=n), (n, n, 1)); rp = d.create_sampler(address_mode_u='repeat', address_mode_v='repeat', mag_filter='linear', min_filter='linear'); li = d.create_sampler(mag_filter='linear', min_filter='linear')
        A = lambda l, o: dict(shader_location=l, offset=o, format='float32x4'); over = dict(color=dict(src_factor='one', dst_factor='one-minus-src-alpha', operation='add'), alpha=dict(src_factor='one', dst_factor='one-minus-src-alpha', operation='add'))
        s.p = d.create_render_pipeline(layout='auto', vertex=dict(module=m, entry_point='vs', buffers=[dict(array_stride=64, step_mode='instance', attributes=[A(0, 0), A(1, 16), A(2, 32), A(3, 48)])]), primitive=dict(topology='triangle-strip'), fragment=dict(module=m, entry_point='fs', targets=[dict(format='rgba16float', blend=over), dict(format='rgba16float', blend=over)])); s.po = d.create_render_pipeline(layout='auto', vertex=dict(module=m, entry_point='vq', buffers=[]), primitive=dict(topology='triangle-list'), fragment=dict(module=m, entry_point='post', targets=[dict(format='rgba8unorm')]))
        v = lambda t: t.create_view(); s.g = d.create_bind_group(layout=s.p.get_bind_group_layout(0), entries=[dict(binding=0, resource=dict(buffer=s.ub, offset=0, size=256)), dict(binding=1, resource=v(s.tg)), dict(binding=2, resource=rp)]); s.gp = d.create_bind_group(layout=s.po.get_bind_group_layout(0), entries=[dict(binding=0, resource=dict(buffer=s.ub, offset=0, size=256)), dict(binding=1, resource=v(s.tg)), dict(binding=2, resource=rp), dict(binding=3, resource=v(s.tc)), dict(binding=4, resource=v(s.th)), dict(binding=5, resource=li)]); s.S = []; s.rng = np.random.default_rng(0)
    def boil(s, k): s.rng = np.random.default_rng(int(k) & 0x7fffffff)
    def line(s, P, w=.1, c='#111111', pr=.75, h=1., op=1., jit=0., seed=None, taper=0., a=0., b=1., wav=None):
        """a,b：只画这一笔的哪一段（0–1）；taper：两头收尖"""
        P = np.asarray(P, float)
        if len(P) < 2 or b <= a: return
        L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); T = L[-1]
        if T < 1e-6: P = np.vstack([P[0], P[0] + [1e-3, 0]]); L = np.array([0, 1e-3]); T = 1e-3
        if a > 0 or b < 1: l0, l1 = a * T, min(b, 1) * T; k = (L > l0) & (L < l1); n = np.concatenate([[l0], L[k], [l1]]); P = np.stack([np.interp(n, L, P[:, i]) for i in (0, 1)], 1); L = n
        if jit: q = s.rng.normal(size=P.shape) * jit; q[1:-1] = (q[:-2] + q[1:-1] + q[2:]) / 1.8; P = P + q
        ww = np.broadcast_to(np.asarray(w, float), len(P)).copy() if np.ndim(w) == 0 or len(np.atleast_1d(w)) == len(P) else np.interp(L / T, np.linspace(0, 1, len(w)), w)
        if taper: x = (L - L[0]) / max(L[-1] - L[0], 1e-6); ww = ww * np.clip(np.minimum(x, 1 - x) / taper, .15, 1)
        n = len(P) - 1; o = np.empty((n, 16), np.float32); o[:, 0:2], o[:, 2:4] = P[:-1], P[1:]; o[:, 4], o[:, 5] = ww[:-1], ww[1:]; o[:, 6], o[:, 7] = L[:-1], L[1:]; o[:, 8:11] = rgb(c); o[:, 11] = pr; o[:, 12] = (s.rng.random() if seed is None else seed) % 1; o[:, 13] = h; o[:, 14] = op; o[:, 15] = 0; s.S.append(o)
    def fill(s, P, c, w=.12, gap=.6, ang=.8, pr=.62, ov=.03, h=.7, seed=None, a=0., b=1., op=1., jit=.0):
        """来回涂满一块。gap 是行距占笔宽的比例；b<1 就是还没涂完"""
        P = np.asarray(P, float); J = s.rng.uniform(-.6, 1.2, 97); r_ = RAW * (gap <= .62) * (w < .5); gap = gap * (1 + .42 * r_); ov = ov + .20 * w * r_; w = w * (1 + .10 * r_); Q = _hatch(P, math.cos(ang), math.sin(ang), w * gap, s.rng.random(), ov, J)
        if len(Q) > 1: s.line(Q, w, c, pr, h, op, jit, seed, a=a, b=b)
    def shot(s, cam=(0, 0, 1, 0), bg='#ffffff', light=(-.55, .7, .62), lit=.55, tooth=.35, wax=.55, rel=1.5, gloss=.10, seed=0, read=True, rgba=False):
        x, y, z, r = cam; A = s.w / s.h; c, n = math.cos(r) * z, math.sin(r) * z; sx, sy = 1 / 8 / (A / (16 / 9)), 1 / 4.5; m = np.array([[c * sx, -n * sx], [n * sy, c * sy]]); t = -m @ [x, y]; U = np.zeros(64, np.float32); U[0:4] = m.ravel(); U[4:8] = *t, z * s.h / 9, 0; U[8:12] = s.w, s.h, seed % 97, 0; U[12:15] = rgb(bg); U[16:20] = *light, lit; U[20:24] = tooth, wax, rel, gloss; s.q.write_buffer(s.ub, 0, U.tobytes()); D = np.concatenate(s.S) if s.S else np.zeros((0, 16), np.float32); s.S = []
        if len(D):                                                   # 画面外的不画
            a, b = D[:, 0:2] @ m.T + t, D[:, 2:4] @ m.T + t; e = D[:, 4:6].max(1) * z * .3; k = (np.minimum(a, b).min(1) < 1 + e) & (np.maximum(a, b)[:, 0] > -1 - e) & (np.maximum(a, b)[:, 1] > -1 - e); D = D[k]
        if len(D):
            if s.vb is None or s.vb.size < D.nbytes: s.vb = s.d.create_buffer(size=int(D.nbytes * 1.5) // 4 * 4, usage=BU.VERTEX | BU.COPY_DST)
            s.q.write_buffer(s.vb, 0, np.ascontiguousarray(D))
        v = lambda t: t.create_view(); e = s.d.create_command_encoder(); C = lambda t: dict(view=v(t), clear_value=(0, 0, 0, 0), load_op='clear', store_op='store'); p = e.begin_render_pass(color_attachments=[C(s.tc), C(s.th)])
        if len(D): p.set_pipeline(s.p); p.set_bind_group(0, s.g); p.set_vertex_buffer(0, s.vb); p.draw(4, len(D))
        p.end(); p = e.begin_render_pass(color_attachments=[C(s.to)]); p.set_pipeline(s.po); p.set_bind_group(0, s.gp); p.draw(3); p.end(); s.q.submit([e.finish()]); s.n = len(D)
        if read: bp = (s.w * 4 + 255) // 256 * 256; im = np.frombuffer(s.q.read_texture(dict(texture=s.to), dict(bytes_per_row=bp, rows_per_image=s.h), (s.w, s.h, 1)), np.uint8).reshape(s.h, bp)[:, :s.w * 4].reshape(s.h, s.w, 4)[:, :, :4 if rgba else 3]; return im.copy() if (s.w, s.h) == (s.W, s.H) else cv2.resize(im, (s.W, s.H), interpolation=cv2.INTER_AREA)
