# -*- coding: utf-8 -*-
"""A thin layer over wgpu: WGSL files with includes, bindings by name, uniforms by name."""
import os, re, sys, time, struct
import numpy as np, wgpu
HERE = os.path.dirname(os.path.abspath(__file__))
TU, BU, SS = wgpu.TextureUsage, wgpu.BufferUsage, wgpu.ShaderStage
FM = {'rgba16float': (np.float16, 4), 'rgba32float': (np.float32, 4), 'r32float': (np.float32, 1), 'rg32float': (np.float32, 2), 'r16float': (np.float16, 1), 'rg16float': (np.float16, 2),
      'rgba8unorm': (np.uint8, 4), 'r8unorm': (np.uint8, 1), 'rg8unorm': (np.uint8, 2), 'r32uint': (np.uint32, 1), 'rgba16unorm': (np.uint16, 4), 'r16unorm': (np.uint16, 1), 'depth32float': (np.float32, 1)}
TY = {'f32': (4, 4), 'i32': (4, 4), 'u32': (4, 4), 'vec2f': (8, 8), 'vec3f': (16, 12), 'vec4f': (16, 16), 'mat4x4f': (16, 64), 'vec4u': (16, 16), 'vec4i': (16, 16), 'vec2u': (8, 8), 'vec2i': (8, 8)}


def source(name, defs=None, seen=None):
    """text of a WGSL file: //#include x.wgsl, //#ifdef A / //#else / //#endif, {{NAME}}"""
    defs = defs or {}; seen = set() if seen is None else seen; out = []; on = [True]
    if name in seen: return ''
    seen.add(name)
    for ln in open(os.path.join(HERE, name), encoding='utf-8').read().split('\n'):
        s = ln.strip()
        if s.startswith('//#ifdef'): on.append(on[-1] and bool(defs.get(s.split()[1]))); continue
        if s.startswith('//#ifndef'): on.append(on[-1] and not bool(defs.get(s.split()[1]))); continue
        if s.startswith('//#else'): v = on.pop(); on.append(on[-1] and not v); continue
        if s.startswith('//#endif'): on.pop(); continue
        if not on[-1]: continue
        if s.startswith('//#include'): out.append(source(re.sub(r'\{\{(\w+)\}\}', lambda m: str(defs[m.group(1)]), s.split()[1]), defs, seen)); continue
        out.append(ln)
    t = '\n'.join(out)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(defs[m.group(1)]), t)


def slot(n=3, d=os.environ.get('PV_LOCK', '')):
    """when several of us share one card, PV_LOCK names a folder for the locks: wait until one of n places is free, and keep it until the process ends"""
    if sys.platform != 'win32' or not d: return None
    os.makedirs(d, exist_ok=True)
    import msvcrt
    t0 = time.time(); said = 0
    while True:
        for i in range(n):
            f = open(os.path.join(d, f'slot_{i}.lock'), 'a+b')
            try: f.seek(0); msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1); return f
            except OSError: f.close()
        if time.time() - t0 > 20 * (said + 1): said += 1; print(f'waiting for the card, {int(time.time() - t0)} s', flush=True)
        time.sleep(.4)


class Tex:
    def __init__(s, g, w, h, d, fmt, mips, dim, usage):
        s.g, s.w, s.h, s.d, s.fmt, s.mips, s.dim = g, w, h, d, fmt, mips, dim
        s.t = g.dev.create_texture(size=(w, h, d), format=fmt, usage=usage, mip_level_count=mips, dimension='3d' if dim == '3d' else '2d'); s.v = {}
    def view(s, mip=None, store=False):
        k = (mip, store)
        if k not in s.v:
            vd = {'2d': '2d', '3d': '3d', 'array': '2d-array', 'cube': 'cube'}[s.dim]
            if store and s.dim == 'cube': vd = '2d-array'
            s.v[k] = s.t.create_view(dimension=vd, base_mip_level=mip or 0, mip_level_count=1 if (store or mip is not None) else s.mips)
        return s.v[k]
    def put(s, a, layer=0, mip=0):
        a = np.ascontiguousarray(a); h, w = a.shape[:2] if s.dim != '3d' else a.shape[1:3]; dt, c = FM[s.fmt]
        assert a.dtype == dt, (a.dtype, dt)
        s.g.q.write_texture({'texture': s.t, 'origin': (0, 0, layer), 'mip_level': mip}, a, {'bytes_per_row': w * c * a.itemsize, 'rows_per_image': h}, (w, h, a.shape[0] if s.dim == '3d' else 1)); return s
    def get(s, layer=0, mip=0):
        s.g.flush(); dt, c = FM[s.fmt]; w, h = max(1, s.w >> mip), max(1, s.h >> mip); d = max(1, s.d >> mip) if s.dim == '3d' else 1; bpr = w * c * np.dtype(dt).itemsize
        m = s.g.q.read_texture({'texture': s.t, 'mip_level': mip, 'origin': (0, 0, layer)}, {'offset': 0, 'bytes_per_row': bpr, 'rows_per_image': h}, (w, h, d))
        a = np.frombuffer(m, dt); return a.reshape((d, h, w, c) if s.dim == '3d' else (h, w, c))
    def free(s): s.t.destroy()


class Buf:
    def __init__(s, g, n, usage): s.g, s.n, s.b = g, n, g.dev.create_buffer(size=n, usage=usage)
    def put(s, a, off=0): s.g.q.write_buffer(s.b, off, np.ascontiguousarray(a)); return s
    def get(s, dt=np.float32, off=0, n=None): s.g.flush(); return np.frombuffer(s.g.q.read_buffer(s.b, off, n or s.n), dt)
    def free(s): s.b.destroy()


def parse_struct(txt, name):
    m = re.search(r'struct\s+' + name + r'\s*\{(.*?)\}', txt, re.S)
    if not m: return None
    o, F = 0, {}
    body = re.sub(r'//[^\n]*', '', m.group(1))
    for f in re.finditer(r'(\w+)\s*:\s*(array<\s*(\w+)\s*,\s*(\d+)\s*>|\w+)', body):
        n, ty = f.group(1), f.group(2)
        if ty.startswith('array'): e, c = f.group(3), int(f.group(4)); assert e in ('vec4f',), 'arrays in uniforms: vec4f only'; al, sz = 16, 16 * c
        else: al, sz = TY[ty]
        o = (o + al - 1) // al * al; F[n] = (o, sz, ty); o += sz
    return F, (o + 15) // 16 * 16


class Pipe:
    def __init__(s, g, name, entry='main', defs=None, kind='compute', vs=None, targets=None, depth=None, topo='triangle-list', cull='none', blend=None, vbuf=None):
        s.g, s.name, s.entry, s.kind = g, name, entry, kind; t0 = time.time()
        txt = source(name, defs); s.b = []; k = 0; out = []
        for ln in txt.split('\n'):
            m = re.match(r'\s*@bind\s+var(<([^>]*)>)?\s+(\w+)\s*:\s*(.+?);', ln)
            if m: s.b.append((k, (m.group(2) or '').replace(' ', ''), m.group(3), m.group(4).strip())); ln = ln.replace('@bind', f'@group(0) @binding({k})'); k += 1
            out.append(ln)
        s.txt = '\n'.join(out); vis = SS.COMPUTE if kind == 'compute' else SS.VERTEX | SS.FRAGMENT; L = []; s.u = None; s.dyn = False
        for i, sp, n, ty in s.b:
            e = {'binding': i, 'visibility': vis}
            if sp.startswith('uniform'):
                s.u = parse_struct(s.txt, ty); assert s.u, 'no struct ' + ty; e['buffer'] = {'type': 'uniform', 'has_dynamic_offset': True, 'min_binding_size': s.u[1]}; s.un = n
            elif sp.startswith('storage'): e['buffer'] = {'type': 'storage' if 'read_write' in sp else 'read-only-storage'}; e['visibility'] = vis if 'read_write' not in sp or kind == 'compute' else SS.FRAGMENT
            elif ty == 'sampler': e['sampler'] = {'type': 'filtering'}
            elif ty.startswith('texture_storage'):
                m = re.match(r'texture_storage_(\w+)<\s*(\w+)\s*,\s*(\w+)\s*>', ty); e['storage_texture'] = {'access': {'write': 'write-only', 'read': 'read-only', 'read_write': 'read-write'}[m.group(3)], 'format': m.group(2), 'view_dimension': {'2d': '2d', '3d': '3d', '2d_array': '2d-array'}[m.group(1)]}
                if kind != 'compute': e['visibility'] = SS.FRAGMENT
            elif ty.startswith('texture_depth'): e['texture'] = {'sample_type': 'depth', 'view_dimension': '2d'}
            else:
                m = re.match(r'texture_(\w+)<\s*(\w+)\s*>', ty); e['texture'] = {'sample_type': {'f32': 'float', 'u32': 'uint', 'i32': 'sint'}[m.group(2)], 'view_dimension': {'2d': '2d', '3d': '3d', '2d_array': '2d-array', 'cube': 'cube'}[m.group(1)]}
            L.append(e)
        s.bgl = g.dev.create_bind_group_layout(entries=L); pl = g.dev.create_pipeline_layout(bind_group_layouts=[s.bgl])
        try: mod = g.dev.create_shader_module(code=s.txt)
        except Exception as ex:
            open(os.path.join(HERE, '_bad.wgsl'), 'w', encoding='utf-8').write(s.txt); print('shader', name, entry); print(str(ex)[:3500]); raise SystemExit(3)
        s.wg = (1, 1, 1); s.cache = {}
        if kind == 'compute':
            m = re.search(r'@workgroup_size\(([^)]*)\)\s*(?:@compute\s*)?fn\s+' + entry + r'\b', s.txt); assert m, 'no entry ' + entry; w = [int(x) for x in m.group(1).split(',')]; s.wg = tuple(w + [1] * (3 - len(w)))
            s.p = g.dev.create_compute_pipeline(layout=pl, compute={'module': mod, 'entry_point': entry})
        else:
            fr = {'module': mod, 'entry_point': entry, 'targets': [{'format': f, **({'blend': blend} if blend else {})} for f in targets]} if targets is not None else None
            s.p = g.dev.create_render_pipeline(layout=pl, vertex={'module': mod, 'entry_point': vs, 'buffers': vbuf or []}, primitive={'topology': topo, 'cull_mode': cull}, depth_stencil=({'format': 'depth32float', 'depth_write_enabled': True, 'depth_compare': 'less'} if depth else None), fragment=fr)
        g.say(f'  shader {name}:{entry} {time.time()-t0:.2f}s')
    def group(s, res):
        E = []; key = []
        for i, sp, n, ty in s.b:
            if sp.startswith('uniform'): r = {'buffer': s.g.ring, 'offset': 0, 'size': s.u[1]}; key.append(0)
            elif ty == 'sampler': r = res.get(n) or s.g.samp[n]; key.append(n)
            else:
                v = res[n]
                if isinstance(v, tuple): v, mip = v
                else: mip = None
                if isinstance(v, Buf): r = {'buffer': v.b, 'offset': 0, 'size': v.n}; key.append(id(v))
                else: r = v.view(mip if mip is not None or not ty.startswith('texture_storage') else 0, ty.startswith('texture_storage')); key.append((id(v), mip))
            E.append({'binding': i, 'resource': r})
        key = tuple(key)
        if key not in s.cache:
            if len(s.cache) > 400: s.cache.clear()
            s.cache[key] = (s.g.dev.create_bind_group(layout=s.bgl, entries=E), [res.get(n) for _, _, n, _ in s.b])
        return s.cache[key][0]
    def pack(s, vals):
        F, n = s.u; b = bytearray(n)
        for k, v in vals.items():
            if k not in F: raise KeyError(f'{s.name}: no uniform {k}')
            o, sz, ty = F[k]; a = np.atleast_1d(np.asarray(v, dtype=np.uint32 if ty in ('u32', 'vec4u', 'vec2u') else np.int32 if ty in ('i32', 'vec4i', 'vec2i') else np.float32)).ravel()
            assert a.nbytes <= sz, (k, a.shape, ty); b[o:o + a.nbytes] = a.tobytes()
        return bytes(b)


class GPU:
    def __init__(s, verbose=False, ring=8 << 20):
        s._slot = slot()
        s.verbose = verbose; want = os.environ.get('PV_BACKEND', 'Metal' if sys.platform == 'darwin' else 'Vulkan'); A = wgpu.gpu.enumerate_adapters_sync()
        A = [a for a in A if a.info['backend_type'] == want and a.info['adapter_type'] != 'CPU'] or A; A.sort(key=lambda a: a.info['adapter_type'] != 'DiscreteGPU'); ad = A[0]; s.info = dict(ad.info)
        W = ['float32-filterable', 'float32-blendable', 'timestamp-query', 'texture-adapter-specific-format-features', 'texture-format16bit-norm', 'bgra8unorm-storage', 'shader-float32-atomic', 'subgroup', 'clear-texture']; F = [f for f in W if f in ad.features]; s.feat = set(F)
        lim = {k: ad.limits[k] for k in ('max-texture-dimension-2d', 'max-texture-dimension-3d', 'max-buffer-size', 'max-storage-buffer-binding-size', 'max-storage-buffers-per-shader-stage', 'max-storage-textures-per-shader-stage', 'max-sampled-textures-per-shader-stage', 'max-compute-workgroups-per-dimension', 'max-compute-invocations-per-workgroup', 'max-compute-workgroup-storage-size', 'max-compute-workgroup-size-x', 'max-compute-workgroup-size-y', 'max-compute-workgroup-size-z', 'max-color-attachment-bytes-per-sample', 'max-uniform-buffer-binding-size') if k in ad.limits}
        s.dev = ad.request_device_sync(required_features=F, required_limits=lim); s.q = s.dev.queue; s.enc = None; s.pas = None
        s.rn = ring; s.ring = s.dev.create_buffer(size=ring, usage=BU.UNIFORM | BU.COPY_DST); s.off = 0; s.pend = bytearray()
        mk = lambda f, a: s.dev.create_sampler(mag_filter=f, min_filter=f, mipmap_filter=f, address_mode_u=a, address_mode_v=a, address_mode_w=a)
        s.samp = {'sL': mk('linear', 'clamp-to-edge'), 'sR': mk('linear', 'repeat'), 'sN': mk('nearest', 'clamp-to-edge'), 'sM': mk('linear', 'mirror-repeat')}; s.pipes = {}
        s.say(s.info.get('device'), s.info.get('backend_type'), sorted(s.feat))
    def say(s, *a):
        if s.verbose: print(*a, flush=True)
    def tex(s, w, h=None, d=1, fmt='rgba16float', mips=1, dim='2d', data=None, extra=0):
        h = h or w; us = TU.TEXTURE_BINDING | TU.COPY_DST | TU.COPY_SRC | extra
        if fmt not in ('r8unorm', 'rg8unorm', 'depth32float'): us |= TU.STORAGE_BINDING
        if dim == '2d' and fmt in ('rgba16float', 'rgba8unorm', 'r32float', 'rgba32float', 'depth32float', 'rg16float', 'r16float'): us |= TU.RENDER_ATTACHMENT
        t = Tex(s, w, h, d, fmt, mips, dim, us)
        if data is not None: t.put(data)
        return t
    def buf(s, n, extra=0):
        d = None
        if not isinstance(n, int): d = np.ascontiguousarray(n); n = d.nbytes
        b = Buf(s, (n + 3) // 4 * 4, BU.STORAGE | BU.COPY_DST | BU.COPY_SRC | BU.VERTEX | BU.INDEX | BU.INDIRECT | extra)
        if d is not None: b.put(d)
        return b
    def comp(s, name, entry='main', **defs):
        k = (name, entry, tuple(sorted(defs.items())))
        if k not in s.pipes: s.pipes[k] = Pipe(s, name, entry, defs)
        return s.pipes[k]
    def uni(s, p, u):
        if p.u is None: return []
        d = p.pack(u); n = (len(d) + 255) // 256 * 256
        if s.off + n > s.rn: s.flush(); s.off = 0
        o = s.off; s.q.write_buffer(s.ring, o, d); s.off += n; return [o]
    def __call__(s, p, size, u=None, **res):
        """run a compute shader over size=(w,h[,d]) cells"""
        if isinstance(p, str): p = s.comp(*p.split(':')) if ':' in p else s.comp(p)
        o = s.uni(p, u or {}); bg = p.group(res)
        if s.enc is None: s.enc = s.dev.create_command_encoder()
        if s.pas is None: s.pas = s.enc.begin_compute_pass()
        s.pas.set_pipeline(p.p); s.pas.set_bind_group(0, bg, o); size = tuple(size) if isinstance(size, (tuple, list)) else (size,)
        s.pas.dispatch_workgroups(*[-(-int(n) // w) for n, w in zip(size + (1,) * (3 - len(size)), p.wg)])
    def end(s):
        if s.pas is not None: s.pas.end(); s.pas = None
    def flush(s):
        s.end()
        if s.enc is not None: s.q.submit([s.enc.finish()]); s.enc = None; s.off = 0
    def wait(s):
        s.flush(); s.q.read_buffer(s.ring_probe(), 0, 4)
    def ring_probe(s):
        if not hasattr(s, '_pr'): s._pr = s.dev.create_buffer(size=16, usage=BU.COPY_SRC | BU.COPY_DST)
        return s._pr
    def clear(s, b):
        s.end()
        if s.enc is None: s.enc = s.dev.create_command_encoder()
        s.enc.clear_buffer(b.b, 0, b.n)
