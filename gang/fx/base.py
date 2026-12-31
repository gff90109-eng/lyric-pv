# -*- coding: utf-8 -*-
"""八个效果共用的东西：从歌里取字、取鼓点、取小节，排字，登记镜头，颜料扑镜头的转场"""
import os, math, numpy as np
import kit
from gang import *
from rig import *
from moves import bt, pump, swing, voice, lin, squash, flag, gape, maw, rings
import splash as SP, props
C = C_; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def chars(t0, t1):
    """t0 到 t1 之间唱出来的字：[(字, 什么时候)]"""
    return [(q['s'], q['t0']) for l in C.ly for q in l['chars'] if t0 - .04 <= q['t0'] < t1 - .04]
def words_(w, t0, t1, most=99):
    """None：这一段唱的字；数字：第几行歌词；字符串：没有唱、但要写出来的字，匀在鼓点上；或者直接给 [(字, 时间)]"""
    if w is None: w = chars(t0, t1)
    elif isinstance(w, int): w = [(c, a) for c, a, _ in C.line(w)]
    elif isinstance(w, str):
        import listen; u = listen.units(w); H = [h for h in beats(t0, t1)] or [t0]; w = [(c, H[min(int(i * len(H) / len(u)), len(H) - 1)]) for i, c in enumerate(u)]
    w = [(str(c), float(t)) for c, t in w if hand.known(str(c))]; return w[:most]
def within(k, t0, t1): return [float(x) for x in getattr(C, k) if t0 - .01 <= x < t1 - .01]
def beats(t0, t1): return within('beats', t0, t1)
def bars(t0, t1): return within('bars', t0, t1)
def drums(t0, t1, gap=.30):
    """这一段里最该动手的几下：军鼓和吊镲先算，太密就只留重的；没有鼓就用拍子"""
    H = sorted([(t, v + .3) for t, v in zip(*C.within('snare', t0, t1))] + [(t, v + .4) for t, v in zip(*C.within('crash', t0, t1))] + [(t, v * .8) for t, v in zip(*C.within('kick', t0, t1))], key=lambda x: -x[1]); O = []
    for t, v in H:
        if all(abs(t - o) > gap for o in O): O.append(float(t))
    return sorted(O) or beats(t0, t1)
def snares(t0, t1): return within('snare', t0, t1) or beats(t0, t1)[1::2]
PREP = []      # 开画之前要先算一次的东西（墙怎么裂）
# ---- 转场：一大把颜料扑到镜头上，再从镜头上淌下去，底下已经是另一个地方。两边用的是同一批笔
WASH = []
RED_ = rgb('#180430', '#560a62', '#b80a52', '#f0281c', '#ff8418', '#ffe070'); BLUE_ = rgb('#03103a', '#0726a0', '#0b46e6', '#1f86ff', '#d6ecff', '#ffffff'); INK_W = rgb('#030304', '#0a0a0c', '#1c1a20', '#5a0a14', '#e3120b', '#f4efe2')
def wash(t, cols=RED_, dur=.24, od=.28, src=(0., -.35), away=(0., -1.2), n=150, seed=8): WASH.append(dict(t=float(t), cols=np.atleast_2d(cols), dur=dur, od=od, src=src, away=away, n=n, seed=seed + len(WASH)))
def washed(d, t):
    for w in WASH:
        a, b = w['t'] - w['dur'], w['t'] + w['od'] + .16
        if not a - .02 < t < b: continue
        cam = d['cam']; d['ink'].append(SP.wash(cam, t, w['cols'], t0=a, dur=w['dur'], src=w['src'], open_=w['t'], od=w['od'], n=w['n'], seed=w['seed'], far_=9., since=a, away=w['away'])); k = ss(w['t'] - .5 * w['dur'], w['t'] - .1 * w['dur'], t) * (1 - ss(w['t'] + .3 * w['od'], w['t'] + .75 * w['od'], t))
        if k > .01: d['lamps'] = d['lamps'][:7] + [SP.glow(cam, k)]
    return d
def shot(t0, t1, fn):
    """登记一个镜头。fn(t) 说这一刻有哪些笔触、镜头在哪、灯在哪；只许看 t，不许记住上一帧"""
    t0, t1 = float(t0), float(t1)
    class x:
        def frame(t, c, p):
            d = fn(t); d['ink'] = [k for k in d['ink'] if k is not None and len(k['P'])]; d['lamps'] = d['lamps'][:8]; d = washed(d, t); d['ink'] = [k for k in d['ink'] if k is not None and len(k['P'])]; return d
    scene(t0, t1, wet=False)(x); return x
# ---- 排字
def rows(n, most=4):
    """n 个字分成几行，上面的行不比下面的行长"""
    if n <= most: return [n]
    k = -(-n // most); q = [n // k] * k
    for i in range(n - sum(q)): q[k - 1 - i] += 1
    return q
def layout(n, box=(4., 4.), most=4, shrink=1., seed=0, jit=.03):
    """每个字放哪、多大：[(x, y, size, 歪多少)]，中心在 0,0。shrink < 1：一行比一行小"""
    if n < 1: return []
    q = rows(n, most); s = np.array([min(box[0] / (c * 1.04), box[1]) * shrink ** i for i, c in enumerate(q)]); s = s * min(1., box[1] / (s.sum() * 1.06)); y = s.sum() * 1.06 / 2; r = rng([seed, 5]); O = []
    for c, z in zip(q, s):
        y -= z * .53; O += [((i - (c - 1) / 2) * z * 1.04 + r.normal() * jit * z, y + r.normal() * jit * z, z * .96, r.normal() * .045) for i in range(c)]; y -= z * .53
    return O
@hold
def deep(C, y=-1.05):
    """海的底色：笔触之间露出来的是深水，不是反光的地"""
    z = np.concatenate([np.linspace(24, -60, 22), np.linspace(-68, -260, 20)]); w = np.where(z > -61, 3.2, 7.5); C = np.atleast_2d(C); a = np.stack([-150 + 0 * z, y - .02 * np.arange(len(z)) / len(z), z], 1); b = a * [-1, 1, 1]; O = []
    for k in range(6): q0, q1 = a + (b - a) * (k / 6 - .01), a + (b - a) * ((k + 1) / 6 + .01); O.append(pull_(q0, q1, w, seed=900 + k, m=5, face=(0, 1, 0), col=C[0], col2=C[1], h=.08, g=.8, wob=.004))
    return cat(*O)
def paints(P, i): return P[i % len(P)]
def dark(P, k=.62): return np.asarray(P, F) * F(k)
HEADS = ['lion_head', 'skull2', 'goethe', 'david', 'horned', 'bull_head', 'Television_01', 'marble_bust_01', 'grotesque', 'horsehead', 'eagle']
def look_of(n):
    """这颗头惯用的颜色"""
    return LOOKS[n][0] if n in LOOKS else FIRE
CARDS = [rgb('#f01a08'), rgb('#ffd400'), rgb('#f2eee4'), rgb('#e8107a'), rgb('#0c9c55'), rgb('#ff6a00'), rgb('#5b1a8c')]
