# -*- coding: utf-8 -*-
"""python dry.py 时间线 起 止 [隔几格]：不画画，把每一格的笔触都算一遍，报出错的、算坏的、灯太多的"""
import sys, math, traceback, importlib, warnings; warnings.simplefilter('ignore')
import numpy as np
from reel import LEAD
m = importlib.import_module(sys.argv[1]); a, b, st = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1; n = 0; bad = {}
def oops(t, what, more=''):
    if what not in bad: print(f'{t:.2f} 秒：{what}'); more and print(more)
    bad[what] = bad.get(what, 0) + 1
for i in range(math.ceil((a - LEAD) * 30 - 1e-6), math.ceil((b - LEAD) * 30 - 1e-6), st):
    for t in (i / 30 + LEAD, (i + .5) / 30 + LEAD):
        s = next((s for s in m.S if s.t0 <= t < s.t1), None)
        if s is None: continue
        n += 1
        try: d = s.frame(t, None, None)
        except Exception as e: oops(t, f'{type(e).__name__}: {e}', ''.join(traceback.format_exc().splitlines(True)[-7:])); continue
        N = 0
        for k, q in enumerate(d.get('ink', ())):
            N += len(q['P'])
            if len(q.get('i', ())) != len(q['P']): oops(t, f'第 {k} 把笔触没有自己的编号（用 pick 挑过之后别丢掉 i）')
            z = [x for x in ('P', 'N', 'w', 'a', 'b', 'e') if not np.isfinite(np.asarray(q[x], float)).all()]
            if z: oops(t, f'第 {k} 把笔触里有算坏的数：{z}')
        if N > 250000: oops(t, f'这一格有 {N} 笔，太多了，会很慢，显存也可能不够')
        L = d.get('lamps') or []
        if len(L) > 8: oops(t, f'{len(L)} 盏灯，最多 8 盏')
        if any(not np.isfinite(np.asarray(x, float)).all() for x in L): oops(t, '有一盏灯的数算坏了')
        if any(not np.isfinite(np.asarray(d['cam'][x], float)).all() for x in ('ro', 'cx', 'cy', 'cz', 'fov', 'fd')): oops(t, '镜头的数算坏了')
print(f'空跑了 {n} 格，' + ('没有问题' if not bad else f'{sum(bad.values())} 处有问题')); sys.exit(1 if bad else 0)
