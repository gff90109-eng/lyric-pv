# -*- coding: utf-8 -*-
"""（从 work/paper/paper.py 抄来改的：背景透明，好叠在蜡笔画面上）纸片引擎。世界：x 右，y 上，z 朝镜头；墙是 z=0。一帧累积 N 个子帧 → 运动模糊、软影、环境遮蔽、景深、抗锯齿。
R = Paper(W, H)
R.tex(名, 图RGBA, 级)     图片（alpha 是剪边的距离场，0.5 是剪口）。级：256 512 1024 2048 4096
i = R.mat(front=名, ...)   材质 → 编号
R.add(V, F)               V: (n,15) = p0 p1 n0 n1 uv mat
R.frame(cam, ...)         → HxWx3
"""
import os, math, numpy as np, cv2, wgpu
HERE = os.path.dirname(os.path.abspath(__file__)); WG = open(os.path.join(HERE, 'pap.wgsl')).read(); TU, BU = wgpu.TextureUsage, wgpu.BufferUsage; CLS = [256, 512, 1024, 2048, 4096]
def look(eye, at, up=(0, 1, 0), roll=0.):
    e, a = np.asarray(eye, float), np.asarray(at, float); f = a - e; f /= np.linalg.norm(f); r = np.cross(f, up); r /= np.linalg.norm(r); u = np.cross(r, f); c, s = math.cos(roll), math.sin(roll); r, u = r * c + u * s, u * c - r * s; M = np.eye(4); M[0, :3], M[1, :3], M[2, :3] = r, u, -f; M[:3, 3] = -M[:3, :3] @ e; return M
def persp(fov, asp, n=.3, f=300.): t = 1 / math.tan(math.radians(fov) / 2); return np.array([[t / asp, 0, 0, 0], [0, t, 0, 0], [0, 0, f / (n - f), n * f / (n - f)], [0, 0, -1, 0]])
def ortho(rx, ry, n, f): return np.array([[1 / rx, 0, 0, 0], [0, 1 / ry, 0, 0], [0, 0, 1 / (n - f), n / (n - f)], [0, 0, 0, 1.]])
def lin(c): c = np.asarray(c, float); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def hexc(h): h = h.lstrip('#'); return lin([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def rgb(c): return hexc(c) if isinstance(c, str) else np.asarray(c, float)
def fibre(n=512, seed=3):
    """纸纤维：法线 xy、斑点 z"""
    r = np.random.default_rng(seed); h = np.zeros((n, n), np.float32)
    for s, a in ((1, .30), (2, .5), (5, .7), (14, .6)): q = cv2.GaussianBlur(np.tile(r.standard_normal((n, n)).astype(np.float32), (3, 3)), (0, 0), s)[n:2 * n, n:2 * n]; h += q / q.std() * a
    L = np.zeros((3 * n, 3 * n), np.float32)
    for _ in range(2600): p = r.random(2) * n; a = r.random() * 6.28; l = r.uniform(6, 26); b = a + r.normal() * .5; P = np.array([p, p + l * np.array([np.cos(a), np.sin(a)]), p + l * np.array([np.cos(a), np.sin(a)]) + l * np.array([np.cos(b), np.sin(b)])]) + n; cv2.polylines(L, [np.round(P * 8).astype(np.int32)], False, float(r.uniform(.4, 1)), 1, cv2.LINE_AA, 3)
    L = sum(np.roll(L, (i * n, j * n), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1))[n:2 * n, n:2 * n]; h += cv2.GaussianBlur(L, (0, 0), .7) * 2.2; gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * .5; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * .5; z = cv2.GaussianBlur(np.tile(h, (3, 3)), (0, 0), 1.2)[n:2 * n, n:2 * n]; z = (z - z.mean()) / z.std()
    return np.dstack([np.clip(.5 + gx * .16, 0, 1), np.clip(.5 + gy * .16, 0, 1), np.clip(.5 + z * .16, 0, 1), np.ones_like(h)]).__mul__(255).astype(np.uint8)
MAT = dict(front=None, back=None, col=(1, 1, 1), bcol=(.93, .92, .88), sat=1., gloss=.45, bgloss=.15, uv=(1, 1, 0, 0), buv=(1, 1, 0, 0), size=(1., 1.), trans=.16, cut=None, edge=(1, 1, 1), edgew=1.6, flash=0., fcol=1., fib=.13, spec=.05, glow=0.)
class Paper:
    def __init__(s, W=1280, H=720, SM=2048, sub=16):
        s.W, s.H, s.SM, s.N = W, H, SM, sub; A = wgpu.gpu.request_adapter_sync(power_preference='high-performance'); s.d = d = A.request_device_sync(required_limits={'max-storage-buffer-binding-size': 1 << 28, 'max-buffer-size': 1 << 30, 'max-texture-dimension-2d': 8192, 'max-texture-array-layers': 1024}); s.q = d.queue; s.m = d.create_shader_module(code=WG)
        tex = lambda w, h, f, u=TU.RENDER_ATTACHMENT | TU.TEXTURE_BINDING: d.create_texture(size=(w, h, 1), format=f, usage=u)
        s.tc, s.tz, s.ta, s.to = tex(W, H, 'rgba16float'), tex(W, H, 'depth32float'), tex(W, H, 'rgba16float'), tex(W, H, 'rgba8unorm', TU.RENDER_ATTACHMENT | TU.COPY_SRC); s.dk, s.ds = tex(SM, SM, 'depth32float'), tex(SM, SM, 'depth32float')
        s.ub = d.create_buffer(size=512 * 64, usage=BU.UNIFORM | BU.COPY_DST); s.mb = d.create_buffer(size=160 * 4096, usage=BU.STORAGE | BU.COPY_DST); s.pb = d.create_buffer(size=256, usage=BU.UNIFORM | BU.COPY_DST); s.vb = s.ib = None
        s.sm = d.create_sampler(mag_filter='linear', min_filter='linear', mipmap_filter='linear', max_anisotropy=8); s.rp = d.create_sampler(address_mode_u='repeat', address_mode_v='repeat', mag_filter='linear', min_filter='linear', mipmap_filter='linear', max_anisotropy=4); s.cmp = d.create_sampler(compare='less', mag_filter='linear', min_filter='linear'); s.ls = d.create_sampler(mag_filter='linear', min_filter='linear')
        VF = wgpu.ShaderStage.VERTEX | wgpu.ShaderStage.FRAGMENT; FS = wgpu.ShaderStage.FRAGMENT; TA = lambda b: dict(binding=b, visibility=FS, texture=dict(sample_type='float', view_dimension='2d-array')); T2 = lambda b, t='float': dict(binding=b, visibility=FS, texture=dict(sample_type=t, view_dimension='2d'))
        s.l0 = d.create_bind_group_layout(entries=[dict(binding=0, visibility=VF, buffer=dict(type='uniform', has_dynamic_offset=True)), dict(binding=1, visibility=VF, buffer=dict(type='read-only-storage')), dict(binding=2, visibility=FS, sampler=dict(type='filtering')), *[TA(k) for k in range(3, 8)], T2(8), dict(binding=9, visibility=FS, sampler=dict(type='filtering'))])
        s.l1 = d.create_bind_group_layout(entries=[T2(0, 'depth'), T2(1, 'depth'), dict(binding=2, visibility=FS, sampler=dict(type='comparison'))]); s.la = d.create_bind_group_layout(entries=[T2(0, 'unfilterable-float')]); s.lp = d.create_bind_group_layout(entries=[T2(0), dict(binding=1, visibility=FS, buffer=dict(type='uniform')), dict(binding=2, visibility=FS, sampler=dict(type='filtering'))])
        A_ = lambda l, o, f: dict(shader_location=l, offset=o, format=f); vb = [dict(array_stride=60, step_mode='vertex', attributes=[A_(0, 0, 'float32x3'), A_(1, 12, 'float32x3'), A_(2, 24, 'float32x3'), A_(3, 36, 'float32x3'), A_(4, 48, 'float32x2'), A_(5, 56, 'float32')])]; vs = [dict(array_stride=60, step_mode='vertex', attributes=[A_(0, 0, 'float32x3'), A_(1, 12, 'float32x3'), A_(4, 48, 'float32x2'), A_(5, 56, 'float32')])]
        L = lambda *l: d.create_pipeline_layout(bind_group_layouts=list(l)); pr = dict(topology='triangle-list', cull_mode='none'); Z = lambda **k: dict(format='depth32float', depth_write_enabled=True, depth_compare='less', **k)
        s.p_k = d.create_render_pipeline(layout=L(s.l0), vertex=dict(module=s.m, entry_point='vk', buffers=vs), primitive=pr, depth_stencil=Z(depth_bias=1, depth_bias_slope_scale=1.6), fragment=dict(module=s.m, entry_point='fz', targets=[])); s.p_a = d.create_render_pipeline(layout=L(s.l0), vertex=dict(module=s.m, entry_point='va', buffers=vs), primitive=pr, depth_stencil=Z(depth_bias=1, depth_bias_slope_scale=1.6), fragment=dict(module=s.m, entry_point='fz', targets=[]))
        s.p_m = d.create_render_pipeline(layout=L(s.l0, s.l1), vertex=dict(module=s.m, entry_point='vs', buffers=vb), primitive=pr, depth_stencil=Z(), fragment=dict(module=s.m, entry_point='fs', targets=[dict(format='rgba16float')]))
        s.p_s = d.create_render_pipeline(layout=L(s.la), vertex=dict(module=s.m, entry_point='vq', buffers=[]), primitive=pr, fragment=dict(module=s.m, entry_point='add', targets=[dict(format='rgba16float', blend=dict(color=dict(src_factor='one', dst_factor='one', operation='add'), alpha=dict(src_factor='one', dst_factor='one', operation='add')))])); s.p_o = d.create_render_pipeline(layout=L(s.lp), vertex=dict(module=s.m, entry_point='vq', buffers=[]), primitive=pr, fragment=dict(module=s.m, entry_point='post', targets=[dict(format='rgba8unorm')]))
        v = lambda t: t.create_view(); s.g1 = d.create_bind_group(layout=s.l1, entries=[dict(binding=0, resource=v(s.dk)), dict(binding=1, resource=v(s.ds)), dict(binding=2, resource=s.cmp)]); s.ga = d.create_bind_group(layout=s.la, entries=[dict(binding=0, resource=v(s.tc))]); s.gp = d.create_bind_group(layout=s.lp, entries=[dict(binding=0, resource=v(s.ta)), dict(binding=1, resource=dict(buffer=s.pb, offset=0, size=256)), dict(binding=2, resource=s.ls)])
        f = fibre(); s.fib = s._mk([f], 512, 'rgba8unorm', arr=False); s.T = {}; s.lay = [dict() for _ in CLS]; s.arr = [None] * 5; s.cap = [0] * 5; s._img = {}; s.mats = []; s.geo = []; s.g0 = None; s.dirty = True
    # ---------- 图 ----------
    def _mips(s, im):
        o = [im]
        while o[-1].shape[0] > 1: o.append(cv2.resize(o[-1], (o[-1].shape[1] // 2, o[-1].shape[0] // 2), interpolation=cv2.INTER_AREA))
        return o
    def _mk(s, ims, n, fmt, arr=True):
        t = s.d.create_texture(size=(n, n, max(len(ims), 1)), format=fmt, usage=TU.TEXTURE_BINDING | TU.COPY_DST, mip_level_count=int(math.log2(n)) + 1)
        for k, im in enumerate(ims): s._put(t, k, im)
        return t
    def _put(s, t, k, im):
        for l, m in enumerate(s._mips(im)): s.q.write_texture(dict(texture=t, mip_level=l, origin=(0, 0, k)), np.ascontiguousarray(m), dict(offset=0, bytes_per_row=m.shape[1] * 4, rows_per_image=m.shape[0]), (m.shape[1], m.shape[0], 1))
    def tex(s, name, im=None, cls=None):
        """登记一张图；同名只传一次。im 可以是函数（用到才读）"""
        if name in s.T: return name
        im = im() if callable(im) else im; im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]) if im.shape[2] == 3 else im; c = cls or next((k for k in CLS if k >= max(im.shape[:2]) * .8), 4096); i = CLS.index(c); im = im if im.shape[:2] == (c, c) else cv2.resize(im, (c, c), interpolation=cv2.INTER_AREA if max(im.shape[:2]) > c else cv2.INTER_CUBIC); k = len(s.lay[i]); s.lay[i][name] = k; s.T[name] = (i, k); s._img[name] = im; s.dirty = True; return name
    def drop(s):
        """换场：图全清掉"""
        s.T = {}; s.lay = [dict() for _ in CLS]; s._img = {}; s.arr = [None] * 5; s.cap = [0] * 5; s.dirty = True; s.mats = []
    def _bind(s):
        if not s.dirty: return
        for i, n in enumerate(CLS):
            L = s.lay[i]; need = max(len(L), 1)
            if s.arr[i] is None or s.cap[i] < need: s.arr[i] = s.d.create_texture(size=(n if L else 4, n if L else 4, need), format='rgba8unorm-srgb', usage=TU.TEXTURE_BINDING | TU.COPY_DST, mip_level_count=(int(math.log2(n)) + 1) if L else 1); s.cap[i] = need; new = list(L)
            else: new = [k for k in L if k in s._new]
            for nm in new: s._put(s.arr[i], L[nm], s._img[nm])
        s._new = set(); s.dirty = False; v = lambda t: t.create_view(dimension='2d-array')
        s.g0 = s.d.create_bind_group(layout=s.l0, entries=[dict(binding=0, resource=dict(buffer=s.ub, offset=0, size=512)), dict(binding=1, resource=dict(buffer=s.mb, offset=0, size=s.mb.size)), dict(binding=2, resource=s.sm), *[dict(binding=3 + i, resource=v(s.arr[i])) for i in range(5)], dict(binding=8, resource=s.fib.create_view()), dict(binding=9, resource=s.rp)])
    # ---------- 材质 ----------
    def mat(s, **k):
        o = {**MAT, **k}; o['cut'] = (o['front'] is not None) if o['cut'] is None else o['cut']; s.mats.append(o); return len(s.mats) - 1
    def _mats(s):
        A = np.zeros((max(len(s.mats), 1), 40), np.float32)
        for i, o in enumerate(s.mats):
            f = s.T.get(o['front'], (0, 0)); b = s.T.get(o['back'], (0, 0)); a = A[i]; a[0:4] = f[1], f[0], o['front'] is not None, o['gloss']; a[4:8] = b[1], b[0], o['back'] is not None, o['bgloss']; a[8:12] = o['uv']; a[12:16] = o['buv']; a[16:19] = rgb(o['col']); a[19] = o['sat']; a[20:23] = rgb(o['bcol']); a[24:27] = rgb(o['edge']); a[27] = o['edgew']; a[28:30] = np.asarray(o['size']) * .45; a[30] = o['trans']; a[31] = 1. if o['cut'] else 0.; a[32:36] = o['fcol'], o['flash'], o['fib'], o['spec']; a[39] = o['glow']
        s.q.write_buffer(s.mb, 0, A.tobytes())
    # ---------- 几何 ----------
    def add(s, V, F): s.geo.append((np.asarray(V, np.float32), np.asarray(F, np.uint32)))
    def frame(s, eye, at, fov=40., eye1=None, at1=None, fov1=None, roll=0., roll1=None, up=(0, 1, 0), light=(-.45, .75, 1.), key=.98, kcol=(1., .985, .955), soft=.085, sky=.40, scol=(.95, .98, 1.), bounce=(.05, .05, .05), focus=(0, 0, 0), reach=9., bg=(1, 1, 1), lens=0., fdist=None, sub=None, expo=1., grain=.012, fade=(1, 1, 1, 0.), seed=0, read=True, depth=30., fog=None):
        N = sub or s.N; s._new = getattr(s, '_new', set()); s._bind(); s._mats(); n = sum(len(g[0]) for g in s.geo); nf = sum(g[1].size for g in s.geo)
        if not n: s.geo = [(np.zeros((3, 15), np.float32), np.array([[0, 1, 2]], np.uint32))]; n, nf = 3, 3
        if s.vb is None or s.vb.size < n * 60: s.vb = s.d.create_buffer(size=int(n * 60 * 1.5) // 4 * 4, usage=BU.VERTEX | BU.COPY_DST)
        if s.ib is None or s.ib.size < nf * 4: s.ib = s.d.create_buffer(size=int(nf * 6), usage=BU.INDEX | BU.COPY_DST)
        V = np.empty((n, 15), np.float32); F = np.empty(nf, np.uint32); a = b = 0
        for g, f in s.geo: V[a:a + len(g)] = g; F[b:b + f.size] = f.ravel() + a; a += len(g); b += f.size
        s.q.write_buffer(s.vb, 0, V); s.q.write_buffer(s.ib, 0, F); s.geo = []; e0, a0 = np.asarray(eye, float), np.asarray(at, float); e1, a1 = e0 if eye1 is None else np.asarray(eye1, float), a0 if at1 is None else np.asarray(at1, float); f1 = fov if fov1 is None else fov1; r1 = roll if roll1 is None else roll1; L = np.asarray(light, float); L /= np.linalg.norm(L); t1 = np.cross(L, (0, 1, 0)); t1 /= np.linalg.norm(t1); t2 = np.cross(L, t1); fo = np.asarray(focus, float); U = np.zeros((N, 128), np.float32); G = 2.399963; rg = np.random.default_rng(1000 + seed); pz = rg.permutation(N); pl = rg.permutation(N); ps = rg.permutation(N); ph = rg.random(4) * 6.283
        rx, ry = (reach if np.ndim(reach) else (reach, reach))
        for k in range(N):
            w = (k + .5) / N; E, Q = e0 + (e1 - e0) * w, a0 + (a1 - a0) * w; j = pz[k]; pr = math.sqrt((j + .5) / N) * .62; jx, jy = pr * math.cos(j * G + ph[0]), pr * math.sin(j * G + ph[0]); Vw = look(E, Q, up, roll + (r1 - roll) * w)
            if lens > 0: fd = fdist or np.linalg.norm(Q - E); j = pl[k]; lr = lens * math.sqrt((j + .5) / N); lx, ly = lr * math.cos(j * G + ph[1]), lr * math.sin(j * G + ph[1]); Vw[0, 3] -= lx; Vw[1, 3] -= ly
            P = persp(fov + (f1 - fov) * w, s.W / s.H)
            if lens > 0: P[0, 2] += -lx / fd * P[0, 0]; P[1, 2] += -ly / fd * P[1, 1]
            P[0] += P[3] * (2 * jx / s.W); P[1] += P[3] * (2 * jy / s.H); j = ps[k]; q = soft * math.sqrt((j + .5) / N); D = L + t1 * q * math.cos(j * G + ph[2]) + t2 * q * math.sin(j * G + ph[2]); D /= np.linalg.norm(D); z = math.sqrt(1 - .92 * (((k * 7) % N) + .5) / N) if N % 7 else math.sqrt(1 - .92 * (k + .5) / N); sr = math.sqrt(1 - z * z); Sd = np.array([sr * math.cos(k * G + ph[3]), sr * math.sin(k * G + ph[3]), z])
            LV = lambda D: ortho(rx * 1.04, ry * 1.04, .1, depth * 2) @ look(fo + D * depth, fo, (0, 1, 0) if abs(D[1]) < .95 else (1, 0, 0)); U[k, 0:16] = (P @ Vw).T.ravel(); U[k, 16:32] = LV(D).T.ravel(); U[k, 32:48] = LV(Sd).T.ravel(); U[k, 48:52] = [*E, w]; U[k, 52:56] = [*D, key]; U[k, 56:60] = [*kcol, soft * .9 / math.sqrt(N) / rx * .5]; U[k, 60:64] = [*Sd, sky * 1.35]; U[k, 64:68] = [*scol, .045 / rx]; U[k, 68:72] = [*bounce, 0 if fog is None else fog[2]]; U[k, 76:80] = [0, 0, 0, 0] if fog is None else [*rgb(fog[0]), fog[1]]; U[k, 72:76] = [s.W, s.H, k + seed * 1.37 % 97, seed]
        s.q.write_buffer(s.ub, 0, U.tobytes()); p = np.zeros(64, np.float32); p[0:4] = N, expo, grain, 0; p[4:6] = rg.random(2); p[8:12] = fade; s.q.write_buffer(s.pb, 0, p.tobytes()); bgc = rgb(bg); v = lambda t: t.create_view(); en = s.d.create_command_encoder()
        for k in range(N):
            o = [k * 512]
            for pl_, t in ((s.p_k, s.dk), (s.p_a, s.ds)): r = en.begin_render_pass(color_attachments=[], depth_stencil_attachment=dict(view=v(t), depth_clear_value=1., depth_load_op='clear', depth_store_op='store')); r.set_pipeline(pl_); r.set_bind_group(0, s.g0, o); r.set_vertex_buffer(0, s.vb); r.set_index_buffer(s.ib, 'uint32'); r.draw_indexed(nf); r.end()
            r = en.begin_render_pass(color_attachments=[dict(view=v(s.tc), clear_value=(0, 0, 0, 0), load_op='clear', store_op='store')], depth_stencil_attachment=dict(view=v(s.tz), depth_clear_value=1., depth_load_op='clear', depth_store_op='store')); r.set_pipeline(s.p_m); r.set_bind_group(0, s.g0, o); r.set_bind_group(1, s.g1); r.set_vertex_buffer(0, s.vb); r.set_index_buffer(s.ib, 'uint32'); r.draw_indexed(nf); r.end()
            r = en.begin_render_pass(color_attachments=[dict(view=v(s.ta), clear_value=(0, 0, 0, 0), load_op='clear' if k == 0 else 'load', store_op='store')]); r.set_pipeline(s.p_s); r.set_bind_group(0, s.ga); r.draw(3); r.end()
        r = en.begin_render_pass(color_attachments=[dict(view=v(s.to), clear_value=(0, 0, 0, 0), load_op='clear', store_op='store')]); r.set_pipeline(s.p_o); r.set_bind_group(0, s.gp); r.draw(3); r.end(); s.q.submit([en.finish()])
        if read: bpr = (s.W * 4 + 255) // 256 * 256; return np.frombuffer(s.q.read_texture(dict(texture=s.to), dict(bytes_per_row=bpr, rows_per_image=s.H), (s.W, s.H, 1)), np.uint8).reshape(s.H, bpr)[:, :s.W * 4].reshape(s.H, s.W, 4).copy()
