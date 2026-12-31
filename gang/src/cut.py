"""python cut.py name module a b W H spp [every]: a stretch of the film as a silent picture file"""
import os, sys, importlib, time
from reel import *
n, m, a, b, W, H, spp = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]); t0 = time.time(); r = Reel(W, H, spp); r.p.clean = __import__('clean').Clean(r.g, mix=.05) if not __import__('os').environ.get('RAW') else None; L = [s for q in m.split(',') for s in importlib.import_module(q).S]; Reel.check(L); v = Video(f'../out/{n}.mp4', W, H, int(os.environ.get('PV_CRF', 15)))
for s in L:
    if s.t1 > a and s.t0 < b: k = v.n; q = time.time(); r.scene(s, v, a, b); print(f'{s.t0:.3f} {s.t1:.3f} {v.n - k} pictures {time.time() - q:.1f} s', flush=True)
v.close(); print('done', v.n, round(time.time() - t0, 1), 's')
