# -*- coding: utf-8 -*-
"""the original performance: 441 frames of him, and any moment between them"""
import os, sys, json, numpy as np
WN, FH, N = 1.36209989, .42, 441
DIR = os.environ.get('PV_PERF', '')
LAY = (('A', 400), ('B', 400), ('H', 400), ('F', 288), ('E', 288), ('W', 192), ('V', 200))
class Perf:
    def __init__(s, g, size=1536, face=1024):
        s.g = g; s.meta = np.array(json.load(open(os.path.join(DIR, 'meta.json'))), np.float32); s.C = {}; s.size, s.face = size, face
        s.pb = g.comp('perf.wgsl', 'body'); s.pf = g.comp('perf.wgsl', 'face')
    def make(s, size=None, face=None):
        a, f = size or s.size, face or s.face; g = s.g; return dict(A=g.tex(a), B=g.tex(a), F=g.tex(f), E=g.tex(f))
    def raw(s, k):
        a = np.fromfile(os.path.join(DIR, 'bin', f'{k:03d}.bin'), np.float16); o = 0; r = {}
        for n, w in LAY: m = w * w * 4; r[n] = a[o:o + m].reshape(w, w, 4); o += m
        return r
    def load(s, k):
        if k not in s.C:
            if len(s.C) > 70:
                for q in list(s.C)[:20]:
                    for t in s.C.pop(q).values(): t.free()
                s.pb.cache.clear(); s.pf.cache.clear()
            r = s.raw(k); s.C[k] = {n: s.g.tex(w, data=r[n]) for n, w in LAY if n in 'ABFEV'}
        else: s.C[k] = s.C.pop(k)
        return s.C[k]
    def fr(s, x): x = min(max(x, 1.), float(N)); k = min(int(x), N - 1); return k, x - k
    def info(s, x):
        k, f = s.fr(x); m = s.meta[k - 1] * (1 - f) + s.meta[k] * f; return dict(mouth=m[0:2], th=m[2], fc=m[3:5], eye=m[5:7], crown=m[7:9], open=m[9], mid=m[10:12], hand=m[12:14])
    def pose(s, T, x, down=0., gape=0., jaw=0., full=0.):
        k, f = s.fr(x)
        if len(s.C) > 68: s.g.flush()
        a, b = s.load(k), s.load(k + 1); m = s.info(x); u = dict(f=f, down=down, nod=-.085 * down, gape=.16 * max(down, 0) + gape, c0=s.meta[k - 1][3:5], c1=s.meta[k][3:5], c=m['fc'], mid=m['mid'], mouth=m['mouth'], jaw=jaw, full=full)
        r = dict(A0=a['A'], A1=b['A'], B0=a['B'], B1=b['B'], V0=a['V'], F0=a['F'], F1=b['F'], E0=a['E'], E1=b['E'], oA=T['A'], oB=T['B'], oF=T['F'], oE=T['E'])
        s.g(s.pb, (T['A'].w, T['A'].h), u, **r); s.g(s.pf, (T['F'].w, T['F'].h), u, **r); T['m'] = m; return T
