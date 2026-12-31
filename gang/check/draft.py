# -*- coding: utf-8 -*-
"""python draft.py 文件：按歌里的小节、歌词和响度，先排一份时间线。它不懂这首歌在说什么，只保证接得上、字写得完、一个效果不连着用两回"""
import sys, json, os
import numpy as np
from reel import Cues, SONG
C = Cues(); dur = float(C.raw['duration']); B = [float(b) for b in C.bars if b > .3 and b < dur - .8]; B = B or list(np.arange(2., dur - 1, 2.)); bar = float(np.median(np.diff(B))) if len(B) > 1 else 2.
loud = lambda a, b: float(np.mean([C.e('loud', t) for t in np.linspace(a, b, 24)])) if 'loud' in C.env else .5
CH = [(q['s'], q['t0'], l['line']) for l in C.ly for q in l['chars']]; E = [0.] + B + [dur]
MOST = dict(rim=12, splash=6, heads=8, wind=9, table=9, wall=10, sea=7, whirl=12); LONG = dict(rim=(2., 9.), splash=(1.5, 8.), heads=(1.5, 9.), wind=(3., 10.), table=(4., 10.), wall=(4., 10.), sea=(2.5, 8.), whirl=(4., 12.))
VARY = dict(rim=['', "body=FIRE", "body=BONE, paint=('#e3120b', '#560a62')"], splash=['cols=RED_', 'cols=BLUE_', "back=(*rgb('#0b0a0c'), 1.)", ''], heads=['', "names=['david', 'goethe', 'marble_bust_01', 'skull2']", "names=['eagle', 'horsehead', 'bull_head', 'lion_head', 'horned']"], wind=['', "head='david'", "head='marble_bust_01', back=(.90, .74, .20, .6)"], table=['', "linen=('#0b46e6', '#03103a', '#1f86ff')", "linen=('#f2b200', '#a85a00', '#ffd83a')"], wall=['', "throw=['bottle1', 'Camera_01', 'boombox', 'CashRegister_01', 'Ukulele_01']"], sea=['', "water=rgb('#0a0004', '#3a0014', '#8a0420', '#d01030', '#ff4a30', '#ffa070', '#ffe8d8'), sky=rgb('#ffd9b0', '#ffc890', '#ffe8c8')", ''], whirl=['', "water=rgb('#0a0410', '#2a0a4a', '#5b1a8c', '#9a2ad0', '#d86aff', '#f0b0ff', '#fff0ff')"])
seg = []; i = 0
while i < len(E) - 1:      # 攒小节：字够多了、时间够长了、或者空着的地方到了，就另起一个镜头
    j = i + 1
    while j < len(E) - 1:
        a, b = E[i], E[j]; n = sum(a - .04 <= c[1] < b - .04 for c in CH); nx = [c for c in CH if b - .04 <= c[1] < E[j + 1] - .04]; cut = any(abs(q['t0'] - b) < .1 for q in C.raw.get('sections', [])); mid_ = [c for c in CH if c[1] < b - .04]; whole = not nx or not mid_ or mid_[-1][2] != nx[0][2]
        if (b - a > max(3.4, 1.8 * bar) and whole and (n + len(nx) > 7 or b - a > 5.5 or cut or bool(n) != bool(nx))) or b - a + (E[j + 1] - b) > 9.5: break
        j += 1
    seg.append([E[i], E[j]]); i = j
if len(seg) > 1 and (seg[-1][1] - seg[-1][0] < 2. or seg[-1][1] - seg[-1][0] < 4.5 and not any(c[1] >= seg[-1][0] - .04 for c in CH)): seg[-2][1] = seg[-1][1]; seg.pop()
L = np.array([loud(a, b) for a, b in seg]); rank = L.argsort().argsort() / max(len(L) - 1, 1); used = {k: 0 for k in MOST}; prev = before = None; O = []
for (a, b), r in zip(seg, rank):
    W = [c for c in CH if a - .04 <= c[1] < b - .04]; n = len(W); d = b - a; like = dict(rim=1 - abs(r - .35), wind=1.15 - r, table=1 - abs(r - .5), splash=.4 + .5 * r, whirl=.5 + .45 * r, sea=.45 + .5 * r, wall=.3 + .8 * r, heads=.3 + .7 * r)
    ok = [k for k in like if LONG[k][0] <= d and (0 < n <= MOST[k] or n == 0 and k in ('heads', 'wind'))] or (['rim'] if n else ['heads']); sc = {k: like[k] - .35 * used[k] - (9 if k == prev else .6 if k == before else 0) + (.8 if k == 'sea' and prev == 'wall' else 0) - (.5 if d > LONG[k][1] else 0) - (.6 if k == 'splash' and n > 4 else 0) for k in ok}; k = max(sc, key=sc.get); v = VARY[k][used[k] % len(VARY[k])]; used[k] += 1; before, prev = prev, k; O.append((k, a, b, ''.join(c[0] for c in W) if all(len(c[0]) == 1 for c in W) else ' '.join(c[0] for c in W), r, (', words=None' if k != 'heads' or not n else ', words=chars({:.3f}, {:.3f})'.format(a, b)) + (', ' + v if v else '')))
t = ['# -*- coding: utf-8 -*-', '"""时间线。一行一个镜头，头尾要接上。这是照着歌自动排的草稿，不懂歌在唱什么：', '每个镜头先想清楚这一句说的是什么、画面里谁在动、字从哪儿来，再决定用哪个效果，或者照 docs/做法.md 自己写一个"""', 'from fx import *', '']
for k, a, b, w, r, v in O: t += [f'# {a:.2f} – {b:.2f}  ' + (f'唱“{w}”' if w else '没有人唱') + f'，响度排在第 {int(round((1 - r) * (len(O) - 1))) + 1}', f'{k}({a:.3f}, {b:.3f}{v.replace(", words=None", "")})']
t += ['', '# 转场：颜料扑到镜头上再淌下去。只在换段的地方用，两三处就够；其余的直接切在鼓上']; S = [q['t0'] for q in C.raw.get('sections', [])][1:]; t += [f'wash({b:.3f}, {"RED_" if i % 2 == 0 else "BLUE_"})' for i, b in enumerate([b for _, _, b, *_ in O[:-1] if any(abs(b - s) < .3 for s in S)][:6])]
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(t) + '\n'); print(f'排了 {len(O)} 个镜头：' + '、'.join(o[0] for o in O)); print('在', sys.argv[1])
