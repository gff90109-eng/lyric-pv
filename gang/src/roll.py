"""python roll.py name module a b W H spp [seconds in one go] [t0-t1 ...]: a stretch of the film, piece by piece, each in a process of its own; a piece that breaks is done again. with t0-t1 only the pieces that touch those times, the others stay as they are"""
import sys, os, subprocess, time, importlib
from reel import FF, LEAD, FPS
import math
n, m, a, b, W, H, spp = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7]; d = float(sys.argv[8]) if len(sys.argv) > 8 else 3.; k = max(1, round((b - a) / d)); fr = lambda t: math.ceil((t - LEAD) * FPS - 1e-6); e = [fr(a) + round((fr(b) - fr(a)) * i / k) for i in range(k + 1)]; T = [a] + [x / FPS + LEAD - .25 / FPS for x in e[1:-1]] + [b]; P = {}; t0 = time.time(); only = [tuple(map(float, x.split('-'))) for x in sys.argv[9:] if x[:4] != 'cont']; left = [i for i in range(k) if not only or any(T[i] < y and T[i + 1] > x for x, y in only)]; tries = {}; os.makedirs('../out/bits', exist_ok=True); L = lambda i: f'../out/bits/{n}_{i:03d}'; bad = []
for c in [x[4:] for x in sys.argv[9:] if x[:4] == 'cont']:      # going on after a broken line: cont20261228031500, what was finished since then stays
    c = time.mktime(time.strptime(c, '%Y%m%d%H%M%S')); had = [i for i in left if os.path.exists(L(i) + '.log') and os.path.getmtime(L(i) + '.log') > c and '\ndone ' in '\n' + open(L(i) + '.log', encoding='utf-8', errors='replace').read() and os.path.getsize(L(i) + '.mp4') > 1000]; left = [i for i in left if i not in had]; print('already there', had, flush=True)
while left or P:
    while left and len(P) < int(os.environ.get('PV_N', 2)): i = left.pop(0); tries[i] = tries.get(i, 0) + 1; P[i] = subprocess.Popen([sys.executable, '-X', 'utf8', '-B', '-u', 'cut.py', f'bits/{n}_{i:03d}', m, repr(T[i]), repr(T[i + 1]), W, H, spp], stdout=open(L(i) + '.log', 'w'), stderr=subprocess.STDOUT)
    time.sleep(.3)
    for i, p in list(P.items()):
        if p.poll() is None: continue
        del P[i]; out = open(L(i) + '.log', encoding='utf-8', errors='replace').read(); ok = p.returncode == 0 and 'done' in out; print(f'{T[i]:.2f}-{T[i + 1]:.2f}', 'ok' if ok else 'BROKE', out.strip().split('\n')[-1][-160:] if ok else out[-700:], round(time.time() - t0, 1), flush=True)
        if not ok: (left.append(i) if tries[i] < 3 else bad.append(i))
assert not bad, bad
open(L(0) + '.txt', 'w').write(''.join(f"file '{n}_{i:03d}.mp4'\n" for i in range(k))); subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', L(0) + '.txt', '-c', 'copy', '-movflags', '+faststart', f'../out/{n}.mp4'], check=True); print('done', round(time.time() - t0, 1), 's')
