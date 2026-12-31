"""python still.py module W H spp t...: single pictures out of the film, everything before them in the scene simulated"""
import sys, importlib, time
from PIL import Image
from reel import *
m, W, H, spp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); T = [float(x) for x in sys.argv[5:]]; t0 = time.time(); r = Reel(W, H, spp); r.p.clean = __import__('clean').Clean(r.g, mix=.05) if not __import__('os').environ.get('RAW') else None; L = [s for q in m.split(',') for s in importlib.import_module(q).S]
for s in L:
    W_ = sorted(t for t in T if s.t0 <= t < s.t1)
    if not W_: continue
    want = {int(math.ceil((t - LEAD) * FPS - 1e-6)): t for t in W_}; ks = sorted(want)
    def sink(i, a):
        if i in want: Image.fromarray(a).save(f'../out/{m}_{want[i]:.2f}.png'); print(want[i], round(time.time() - t0, 1), flush=True)
    shoot = r.p.shoot
    f0 = int(math.ceil((s.t0 - LEAD) * FPS - 1e-6)); r.want = set(ks); r.scene(s, sink, None, (ks[-1] + 1) / FPS + LEAD - 1e-4)
