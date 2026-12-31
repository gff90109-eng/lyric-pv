# -*- coding: utf-8 -*-
"""蜡笔小人和东西。小人没有关节，只有 12 个被风拽着的点，胳膊腿是软线。"""
import os, json, math, numpy as np
from numba import njit
import wax
from wax import smooth, rgb
from hand import strokes, con
HERE = os.path.dirname(os.path.abspath(__file__)); MED = json.load(open(os.path.join(HERE, '..', 'src', 'data', 'medians.json'), encoding='utf-8'))['medians']
_extra = os.path.join(HERE, '..', '..', 'mine', 'strokes.json')
if os.path.isfile(_extra):
    with open(_extra, encoding='utf-8') as f:
        MED.update(json.load(f))
HEAD, CHEST, HIP, EL, HL, ER, HR, KL, FL, KR, FR, ST = range(12); INK = '#1A1030'
TA = np.linspace(0, 2 * np.pi, 27)[:-1]
def ell(c, a, b, u=(0, 1), n=26): u = np.asarray(u, float); v = np.array([u[1], -u[0]]); t = np.linspace(0, 2 * np.pi, n + 1)[:-1]; return np.asarray(c) + np.outer(np.cos(t) * a, v) + np.outer(np.sin(t) * b, u)
def ring(R, P, w, c, k=2, jit=.02, pr=.9, **o):
    """描边：多描两遍，每遍都不重合"""
    P = np.asarray(P)
    if wax.RAW and len(P) > 7 and w > .02:                                # 多走一遍，走偏一点，收口的地方叉过去
        j = R.rng.integers(len(P)); n_ = len(P); Q = np.vstack([np.roll(P, -j, 0), np.roll(P, -j, 0)[:max(n_ // 5, 2)]]); m = Q.mean(0); a = np.linspace(0, 1, len(Q))[:, None]; g = R.rng.normal(size=2); Q = m + (Q - m) * (1 + .055 * np.sin(a * 5 + g[0] * 3) * (.6 + .4 * abs(g[1]))) + g * w * .30; R.line(Q, w * .62, c, pr, jit=jit, **o)
    for i in range(k): j = R.rng.integers(len(P)); Q = np.roll(P, -j, 0); Q = np.vstack([Q, Q[:3]]) + R.rng.normal(size=2) * jit; R.line(Q, w * R.rng.uniform(.8, 1.15), c, pr, jit=jit, **o)
# ---------- 每个人是谁：一个一个想出来的，不是随机 ----------
# 头(宽, 高, 下巴胖+/尖-, 方)、身子胖、眼、眉、鼻、嘴、衣服花、零碎、鞋
WHO = [dict(hd=(1.16, .94, .10, .3), fat=1.42, eye='o', brow='angry', nose='pig', mouth='gap', pat='bars', x=('ears',), shoe='#E3182D'),
       dict(hd=(.90, 1.06, 0, 0), fat=.88, eye='lash', brow='up', nose='dot', mouth='buck', pat='dots', x=('freck', 'skirt'), shoe='#FFFFFF'),
       dict(hd=(.84, 1.18, -.05, .1), fat=.78, eye='bean', brow='up', nose='L', mouth='open', pat='seven', x=('ears',), shoe='#FFE100'),
       dict(hd=(1.06, .96, .16, 0), fat=1.05, eye='half', brow='none', nose='c', mouth='smirk', pat='heart', x=('cheek', 'skirt'), shoe='#1B49FF'),
       dict(hd=(1.0, 1.0, 0, 0), fat=.95, eye='glass', brow='up', nose='dot', mouth='teeth', pat='straps', x=('cheek',), shoe='#1A1030'),
       dict(hd=(1.08, 1.02, -.20, 0), fat=.80, eye='dot', brow='worry', nose='snot', mouth='open', pat='star', x=('cheek',), shoe='#FF7A00'),
       dict(hd=(1.10, 1.02, .04, .85), fat=1.25, eye='o', brow='uni', nose='tri', mouth='teeth', pat='plaid', x=(), shoe='#7A1FD1'),
       dict(hd=(1.14, .88, 0, .1), fat=1.0, eye='dot', brow='up', nose='c', mouth='big', pat='vbars', x=('band', 'skirt'), shoe='#E3182D'),
       dict(hd=(.86, 1.14, -.10, 0), fat=.82, eye='lash', brow='angry', nose='L', mouth='lip', pat='collar', x=('skirt',), shoe='#FF2E63'),
       dict(hd=(1.0, 1.04, .06, 0), fat=.95, eye='odd', brow='worry', nose='tri', mouth='tongue', pat='zig', x=('ears', 'freck'), shoe='#00A862'),
       dict(hd=(1.20, .98, .22, 0), fat=1.5, eye='o', brow='up', nose='pig', mouth='open', pat='bolt', x=('cheek',), shoe='#FFFFFF'),
       dict(hd=(.92, 1.08, .05, .5), fat=.9, eye='half', brow='worry', nose='snot', mouth='gap', pat='pocket', x=('bags',), shoe='#1B49FF'),
       dict(hd=(1.08, 1.0, .10, 0), fat=1.1, eye='big', brow='none', nose='dot', mouth='cat', pat='heart', x=('cheek', 'skirt'), shoe='#FFE100'),
       dict(hd=(1.06, 1.06, -.30, 0), fat=.76, eye='bean', brow='angry', nose='none', mouth='shark', pat='cross', x=('scar',), shoe='#1A1030'),
       dict(hd=(.94, 1.10, .02, 0), fat=.86, eye='glass', brow='worry', nose='L', mouth='smirk', pat='buttons', x=('skirt',), shoe='#00B8D9'),
       dict(hd=(1.02, .98, 0, .3), fat=1.08, eye='odd', brow='angry', nose='c', mouth='teeth', pat='bars', x=('paper', 'freck'), shoe='#FF7A00')]
ME_ = dict(hd=(1.0, 1.0, .03, 0), fat=1.0, eye='odd', brow='up', nose='none', mouth='gap', pat='none', x=('band', 'bare'), shoe='#E3182D')
PLAIN = dict(hd=(1, 1, 0, 0), fat=1., eye='o', brow='none', nose='none', mouth='teeth', pat='none', x=(), shoe=None)
class Sty(tuple):
    """样式，外加他是谁"""
    def __new__(c, q, who=None): o = tuple.__new__(c, q); o.who = who; return o
def who_(sty, who=None):
    if who is None: who = getattr(sty, 'who', None)
    if isinstance(who, dict): return who
    if who is None: q = str(sty[1]) + str(sty[2]) + str(sty[4]); return PLAIN if str(sty[0]).upper() == '#FFFFFF' and str(sty[1]).upper() == '#FFFFFF' else ME_ if str(sty[0]).upper() == '#FFFFFF' and str(sty[3]).upper() in ('#E3182D', '#1A1030') and sty[5] == '#C80F26' else WHO[sum(map(ord, q)) % 16]
    return ME_ if who < 0 else WHO[who % 16]
def headline(c, r, u, hd, n=30):
    """头的轮廓：宽窄、下巴胖瘦、方不方"""
    ax, ay, pe, sq = hd; u = np.asarray(u, float); v = np.array([u[1], -u[0]]); t = np.linspace(0, 2 * np.pi, n + 1)[:-1]; x, y = np.cos(t), np.sin(t)
    if sq > 0: m = 1 + sq * .30 * (np.abs(np.sin(2 * t)) ** 1.5); x, y = x * m * (1 - .06 * sq), y * m * (1 - .06 * sq)
    x = x * (1 - pe * y); return np.asarray(c) + np.outer(x * ax * r, v) + np.outer(y * ay * .95 * r, u)
def face(R, c, u, s, mood='grin', look=(0, 0), eye=1., puff=0., gape=0., ink=INK, w=.07, mouthc='#C4102E', T=PLAIN, skin=None, turn=0., blink=False):
    """五官。c 脸心，u 头顶方向，s 半径；gape 嘴张多大 0–1；T 他是谁"""
    c, u = np.asarray(c, float), np.asarray(u, float); v = np.array([u[1], -u[0]]); ax, ay = T['hd'][0], T['hd'][1]; at = lambda x, y: c + (v * (x * (1 - .20 * abs(turn)) + .34 * turn) * ax + u * y * ay) * s; lk = np.asarray(look, float); lk = np.array([lk @ v, lk @ u]); ek = T['eye']; xt = T['x']; big = gape > .5; det = s > .2; skin = skin or '#FFE3CF'
    if det and 'cheek' in xt and puff <= 0: [R.line(smooth([at(x - .13, -.24), at(x, -.16), at(x + .13, -.26), at(x, -.32), at(x - .1, -.22)], 3), w * 1.5, '#FF6F9A', .85) for x in (-.70, .70)]
    if det and 'freck' in xt: [R.line([at(x, y), at(x + .01, y)], w * .75, '#C0501E', 1.) for x, y in ((-.62, -.10), (-.50, -.20), (-.70, -.26), (.62, -.10), (.50, -.20), (.70, -.26))]
    for k, x in enumerate((-.38, .38)):
        q0 = {'big': (.33, .33), 'odd': (.19, .34), 'bean': (.20, .20), 'dot': (.15, .15), 'half': (.27, .27), 'glass': (.22, .22), 'lash': (.24, .24)}.get(ek, (.23, .27))[k]; e = q0 * (eye if ek != 'dot' else min(eye, 1.2)) * (1.12 if big else 1) * (1 - .32 * max(turn * (1 if k else -1), 0)); ey = 1.55 if ek == 'bean' else 1.1; p = at(x + lk[0] * .12 * q0 / .25, .16 + lk[1] * .13 * q0 / .25)
        if mood == 'ha' and not blink and eye < 1.4: R.line(smooth([at(x - .25, .04), at(x - .10, .22), at(x + .08, .23), at(x + .25, .05)], 4), w * 1.55, ink, 1.2); e = .22; ey = 1.1
        elif blink: R.line(smooth([at(x - .20, .17), at(x, .10), at(x + .20, .17)], 4), w * 1.35, ink, 1.2)
        elif ek == 'dot' and not big: R.line([p, p + u * .05 * s], e * 1.55 * s, ink, 1.25); R.line([p + (v * .04 + u * .07) * s, p + (v * .05 + u * .07) * s], .07 * s, '#FFFFFF', 1.2) if det else None
        else:
            q = ell(at(x, .16), e * s, e * s * ey, u, 14); R.fill(q, '#FFFFFF', w=w * 1.5, gap=.5, pr=1., ov=0, seed=.3 + k * .1); ring(R, q, w * .75, ink, 1, .008 * s); R.line([p, p + R.rng.normal(size=2) * .02 * s], min(.23, q0 * .9) * s * eye, ink, 1.2)
            if ek == 'half' and not big: R.fill(np.array([at(x + math.cos(a) * e * 1.08 / ax, .16 + math.sin(a) * e * 1.2 / ay) for a in np.linspace(.15, np.pi - .15, 8)]), skin, w=w * 1.4, gap=.45, pr=1.2, ov=0); R.line([at(x - e * 1.1, .20), at(x + e * 1.1, .20)], w * 1.1, ink, 1.1)
        if not det: continue
        sg = 1 if k else -1
        if ek == 'lash': [R.line([at(x + sg * a, .16 + b), at(x + sg * a * 1.45, .16 + b * 1.55)], w * .8, ink, 1.1) for a, b in ((.08, .27), (.18, .22), (.25, .13))]
        if ek == 'glass': ring(R, ell(at(x, .15), .37 * s, .36 * s, u, 16), w * 1.05, '#E3182D' if T is WHO[4] else '#1B49FF', 2, .012 * s)
        by = .16 + e * ey + .15 + .14 * big; bt = T['brow']; bi, bo = {'angry': (-.10, .10), 'worry': (.11, -.09), 'up': (.05, 0.)}.get(bt, (0, 0)); bi, bo = (bi + .05, bo - .02) if big and bt != 'angry' else (bi, bo)
        if bt in ('angry', 'worry', 'up'): R.line(smooth([at(x - sg * .20, by + bi), at(x + sg * .02, by + .05), at(x + sg * .24, by + bo)], 3), w * 1.35, ink, 1.1)
        if 'bags' in xt: R.line(smooth([at(x - .2, -.14), at(x, -.21), at(x + .2, -.14)], 3), w * .7, '#7A5BB0', .9)
    if det and T['brow'] == 'uni': R.line(smooth([at(-.62, .50), at(-.3, .60 + .1 * big), at(0, .50), at(.3, .60 + .1 * big), at(.62, .50)], 4), w * 2.1, ink, 1.1, jit=.02 * s)
    if det and ek == 'glass': R.line([at(-.04, .2), at(.04, .2)], w, ink, 1.1)
    if det:
        n = T['nose']
        if n == 'dot': R.line([at(0, -.08), at(.01, -.07)], w * 1.4, ink, 1.1)
        elif n == 'L': R.line([at(.02, .12), at(-.12, -.18), at(.04, -.19)], w * .85, ink, 1.)
        elif n == 'tri': R.line([at(0, .10), at(-.13, -.16), at(.13, -.16), at(0, .10)], w * .8, ink, 1.)
        elif n in ('c', 'snot'): R.line(smooth([at(-.09, -.02), at(-.10, -.14), at(.02, -.18), at(.11, -.10)], 3), w * .85, ink, 1.)
        elif n == 'pig': ring(R, ell(at(0, -.10), .17 * s, .12 * s, u, 10), w * .75, ink, 1, .006 * s); [R.line([at(x, -.10), at(x, -.09)], w * .8, ink, 1.) for x in (-.06, .06)]
        if n == 'snot': R.line(smooth([at(.04, -.18), at(.06, -.30), at(.02, -.40)], 3), w * 1.7, '#7BE000', 1.1)
    if det and 'band' in xt: q = np.array([at(.36, .74), at(.80, .52)]); R.line(q, w * 3.0, '#FFB36B', 1.2); n = (q[1] - q[0]); n = np.array([-n[1], n[0]]) / (np.linalg.norm(n) + 1e-6) * w * .9; [R.line([q[0] * (1 - z) + q[1] * z - n, q[0] * (1 - z) + q[1] * z + n], w * .7, '#C0501E', 1.) for z in (.38, .62)]
    if det and 'scar' in xt: R.line([at(.50, .62), at(.66, -.10)], w * .8, '#E3182D', 1.1); [R.line([at(.50 + .16 * z - .10, .62 - .72 * z), at(.50 + .16 * z + .10, .62 - .72 * z + .05)], w * .65, '#E3182D', 1.) for z in (.2, .5, .8)]
    m = T['mouth']; ml = lambda *Q: R.line(smooth([at(*q) for q in Q], 4), w, ink, 1.05); yy = -.07 if T['nose'] in ('snot', 'pig') else 0
    if puff > 0:                                                        # 鼓着腮帮子吹
        for x in (-.70, .70): R.fill(ell(at(x, -.36), .27 * s * puff, .23 * s * puff, u, 12), '#FF9DB8', w=w * 1.5, gap=.5, pr=.95, ov=0, ang=1.1); R.line(smooth([at(x * .62, -.10), at(x * .52, -.36), at(x * .66, -.62)], 4), w * .8, ink, 1.)
        q = ell(at(0, -.44), .17 * s, .19 * s, u, 12); R.fill(q, '#5A0018', w=w * 1.3, gap=.45, pr=1.3, ov=0); ring(R, q, w * 1.7, '#FF2E4B', 2, .008 * s); return
    if mood == 'ha':                                                     # 笑：上边是平的，两头翘，下巴往下掉
        g = float(np.clip(gape, 0, 1)); W = {'big': .66, 'open': .58, 'cat': .46, 'lip': .46}.get(m, .54); dp = .20 + .50 * g; tp = lambda x, o=0.: at(x * W, -.22 + yy * .6 + .11 * x * x - o); q = np.vstack([[tp(x) for x in np.linspace(-1, 1, 7)], [at(math.cos(z) * W * .96, -.16 + yy * .6 - math.sin(z) * dp * 1.06) for z in np.linspace(0, np.pi, 11)[1:-1]]]); R.fill(q, '#7A0A22', w=w * 1.4, gap=.45, pr=1.25, ov=0)
        R.fill(ell(at(0, -.16 + yy * .6 - dp * .80), .26 * s * W / .54, .20 * dp / .6 * s, u, 12), '#FF5A6E', w=w * 1.2, gap=.5, pr=1.1, ov=0) if g > .12 else None
        for i in range(-3, 4):
            if m == 'gap' and i == 0 or m == 'buck' and abs(i) > 1: continue
            x = i * .27; R.line([tp(x, .055), tp(x * .97, .13 + (.06 if m == 'buck' else 0))], .115 * s * W / .54, '#FFFFFF', 1.2)
        ring(R, q, w * .95, ink, 2, .008 * s)
    elif mood == 'grin' and gape < .05 and m in ('teeth', 'gap', 'big', 'shark'):
        t = np.linspace(-1, 1, 9); W = .80 if m == 'big' else .62; up = np.array([at(x * W, -.30 + yy + (.10 if m != 'big' else .17) * x * x) for x in t]); dn = np.array([at(x * W * .94, -.66 + yy * .5 + .34 * x * x) for x in t]); q = np.vstack([up, dn[::-1]]); R.fill(q, '#FFFFFF', w=w * 1.3, gap=.5, pr=1.1, ov=0)
        if m == 'gap': R.fill(np.array([up[4], up[5], dn[5], dn[4]]), '#5A0018', w=w * 1.2, gap=.45, pr=1.2, ov=0)
        ring(R, q, w * .8, ink, 1, .008 * s)
        if m == 'shark': z = np.array([(up if i % 2 else dn)[i // 2] for i in range(1, 17)]); R.line(z, w * .7, ink, 1.)
        else:
            for i in range(1, 8): R.line([up[i], dn[i]], w * .55, ink, .9)
            R.line([at(-.6 * W / .62, -.46 + yy), at(0, -.50 + yy), at(.6 * W / .62, -.46 + yy)], w * .5, ink, .9)
    elif mood == 'grin' and gape < .05:
        if m == 'buck': ml((-.42, -.32), (-.15, -.44), (.15, -.44), (.42, -.32)); q = np.array([at(-.14, -.43), at(.14, -.43), at(.13, -.68), at(-.13, -.68)]); R.fill(q, '#FFFFFF', w=w * 1.3, gap=.45, pr=1.2, ov=0); ring(R, q, w * .7, ink, 1, .004 * s); R.line([at(0, -.43), at(0, -.68)], w * .6, ink, 1.)
        elif m == 'smirk': ml((-.20, -.48), (.08, -.50), (.34, -.38), (.46, -.22)); ml((.38, -.20), (.50, -.20))
        elif m == 'cat': ml((-.38, -.34), (-.28, -.48), (-.08, -.46), (0, -.34), (.08, -.46), (.28, -.48), (.38, -.34))
        elif m == 'lip': R.line(smooth([at(-.24, -.38), at(-.09, -.32), at(0, -.37), at(.09, -.32), at(.24, -.38), at(0, -.52), at(-.24, -.38)], 3), w * 1.4, '#FF1F4B', 1.2); ml((-.36, -.32), (0, -.42), (.36, -.32))
        else:                                                           # 咧开了笑
            q = np.vstack([[at(x * .46, -.28 + yy) for x in np.linspace(-1, 1, 5)], [at(math.cos(a) * .46, -.28 + yy - math.sin(a) * .40) for a in np.linspace(0, np.pi, 9)[1:-1]]]); R.fill(q, '#7A0A22', w=w * 1.4, gap=.45, pr=1.2, ov=0); R.fill(np.array([at(-.34, -.29 + yy), at(.34, -.29 + yy), at(.30, -.38 + yy), at(-.30, -.38 + yy)]), '#FFFFFF', w=w, gap=.45, pr=1.2, ov=0); R.line(smooth([at(-.16, -.56 + yy), at(0, -.50 + yy), at(.16, -.56 + yy)], 3), w * 1.8, '#FF5A6E', 1.1) if m != 'tongue' else R.fill(np.array([at(-.12, -.46), at(.16, -.46), at(.17, -.84), at(.02, -.92), at(-.11, -.84)]), '#FF5A6E', w=w * 1.2, gap=.45, pr=1.2, ov=0); ring(R, q, w * .85, ink, 1, .008 * s)
    elif mood == 'flat' and gape < .05: R.line(smooth([at(-.22, -.44 + yy), at(0, -.41 + yy), at(.24, -.45 + yy)], 4), w, ink, 1.)
    else:
        g = max(gape, .12); wd = {'big': 1.25, 'cat': .8, 'lip': .8, 'open': 1.12}.get(m, 1.); q = ell(at(0, -.42 - .10 * g), (.16 + .34 * g) * s * wd, (.10 + .44 * g) * s, u, 18); R.fill(q, '#5A0018', w=w * 1.5, gap=.45, pr=1.2, ov=0); R.fill(ell(at(0, -.62 - .22 * g), .22 * g * s * wd, .16 * g * s, u, 12), '#FF5A6E', w=w * 1.3, gap=.5, pr=1.) if g > .35 else None; ring(R, q, w, mouthc, 2, .01 * s)
        if g > .3:
            for i in range(-2, 3):
                if m == 'gap' and i == 0: continue
                if m == 'buck' and abs(i) > 1: continue
                R.line([at(i * .085 * (1 + g) * wd, -.42 + .26 * g - abs(i) * .03), at(i * .085 * (1 + g) * wd, -.42 + .15 * g - abs(i) * .03 - (.1 if m == 'buck' else 0))], .09 * s, '#FFFFFF', 1.1)
def hair(R, c, u, s, kind, col, w, flow=(0, 0), ax=1., ay=1.):
    c, u = np.asarray(c, float), np.asarray(u, float); v = np.array([u[1], -u[0]]); at = lambda x, y: c + (v * x * ax + u * y * ay) * s; f = np.asarray(flow, float); z = lambda P, ww=w * 1.6: R.line(P, ww, col, 1., jit=.025 * s)
    if kind == 0: z(smooth(np.array([at(x, y) + f * (y - .5) * .8 for x, y in ((-.95, .3), (-.85, 1.35), (-.6, .75), (-.38, 1.55), (-.15, .85), (.12, 1.62), (.3, .85), (.6, 1.45), (.7, .7), (.98, 1.1), (.93, .25))]), 3))
    elif kind == 1:
        z([at(x, y) for x, y in ((-.98, .25), (-.7, .85), (0, 1.05), (.7, .85), (.98, .25))], w * 2.6)
        for q in (-1, 1): z(smooth([at(q * .95, .45), at(q * 1.45, .6) + f * .5, at(q * 1.75, .1) + f * 1.2, at(q * 1.6, -.5) + f * 2.2], 4), w * 2.4); R.line([at(q * .98, .42), at(q * 1.12, .62)], w * 2, '#FF2E63', 1.)
    elif kind == 2: R.fill([at(x, y) for x, y in ((-1.02, -.05), (-.95, .7), (-.4, 1.12), (.4, 1.12), (.95, .7), (1.02, -.05), (.72, .42), (-.72, .42))], col, w=w * 1.8, gap=.5, pr=1.1, ang=1.4)
    elif kind == 3:
        for x in (-.25, .02, .28): z(smooth([at(x, .95), at(x * 1.4, 1.3) + f * .4, at(x * 2.2 + .1, 1.55) + f * 1.2], 3), w)
    elif kind == 4: R.fill(ell(at(0, 1.18) + f * .3, .36 * s, .33 * s, u, 12), col, w=w * 1.5, gap=.5, pr=1.); z([at(x, y) for x, y in ((-.96, .3), (-.6, .9), (0, 1.02), (.6, .9), (.96, .3))], w * 2.4)
    elif kind == 6:                                                     # 秃了：两撮边毛，三根往一边梳
        for q in (-1, 1): z(smooth([at(q * .98, -.05), at(q * 1.16, .22), at(q * .96, .5)], 3), w * 2.6)
        for q in (.92, 1.02, 1.12): z(smooth([at(-.72, q * .72), at(-.1, q * 1.06) + f * .3, at(.72, q * .66) + f * .8], 4), w * .8)
    elif kind == 7: [R.line(ell(at(math.cos(a) * 1.02, .22 + math.sin(a) * .98) + f * .2, .26 * s, .24 * s, u, 9), w * 1.7, col, 1., jit=.02 * s) for a in np.linspace(-.25, 3.4, 9)]   # 烫了头
    elif kind == 5: z(smooth([at(math.cos(a) * r, .55 + math.sin(a) * r * .8) for a, r in zip(np.linspace(-.3, 16, 34), np.tile([.95, .62], 17))], 2), w * 1.2)
    elif kind == 8:                                                     # 冲天辫：头顶一小把，根上扎着
        z(smooth([at(-.42, .90), at(-.12, .80), at(.16, .86), at(.40, .92)], 3), w * 1.1)
        for q in (-.62, -.24, .16, .56): z(smooth([at(q * .16, .96), at(q * .30, 1.32) + f * .3, at(q * 1.05, 1.62 - abs(q) * .10) + f * 1.0], 4), w * 1.5)
        R.line([at(-.15, 1.10), at(.15, 1.10)], w * 2.0, col, 1.2)
def fingers(R, p, d, s, w, sk, k=4, sp=1., ink=None):
    """手：一把伸开的指头"""
    a0 = math.atan2(d[1], d[0]); L = [(np.array([p, p + np.array([math.cos(a0), math.sin(a0)]) * .06 * s]), 2.3)]
    for j in range(k): a = a0 + (j - (k - 1) / 2) * .52 * sp; u = np.array([math.cos(a), math.sin(a)]); L.append((np.array([p + u * .06 * s, p + u * (.235 if j else .20) * s]), .85))
    if ink is not None: [R.line(q, w * (z + .95), ink, 1.1) for q, z in L]
    for q, z in L: R.line(q, w * z, sk, 1.25)
def knuck(R, p, d, s, w, sk, ink=None, big=1.):
    """拳头：一团，三道指缝"""
    p, d = np.asarray(p, float), np.asarray(d, float); u = d / (np.linalg.norm(d) + 1e-6); v = np.array([-u[1], u[0]]); c = p + u * .07 * s; q = ell(c, .135 * s * big, .125 * s * big, u, 12)
    if ink is not None: R.line(np.vstack([q, q[:1]]), w * 1.35, ink, 1.15)
    R.fill(q, sk, w=w * 1.1, gap=.45, pr=1.3, ov=0); R.line([c, c + [.004, 0]], .17 * s * big, sk, 1.4)
    if ink is not None: [R.line([c + (u * .03 + v * z) * s * big, c + (u * .125 + v * z * 1.05) * s * big], w * .55, ink, 1.1) for z in (-.055, .0, .055)]
def limb(R, Q, w, c, ink, e=.95):
    """胳膊腿：先走一道边，再走一道颜色"""
    R.line(Q, w * (1 + e), ink, 1.1); R.line(Q, w, c, 1.25)
def cloth(R, tn, T, s, w, sh, ink):
    """衣服上的花。tn(x, y)：身子里的坐标，x −1..1，y 0 下摆 1 领口"""
    k = T['pat']; W_ = '#FFFFFF'; q = np.dot(rgb(sh), [.21, .72, .07]); hi = '#FFE100' if q < .45 else '#E3182D'; L = lambda P, c, ww=1.5, sm=0: R.line(smooth([tn(*p) for p in P], 4) if sm else np.array([tn(*p) for p in P]), w * ww, c, 1.1)
    if k == 'bars': [L([(-.92, y), (.92, y)], W_, 1.7) for y in (.18, .48, .78)]
    elif k == 'vbars': [L([(x, .04), (x * .8, .94)], W_, 1.2) for x in (-.6, -.2, .2, .6)]
    elif k == 'dots': [L([(x, y), (x + .02, y)], W_, 2.0) for x, y in ((-.55, .2), (0, .12), (.55, .2), (-.3, .48), (.3, .48), (0, .78))]
    elif k == 'seven': L([(-.42, .80), (.42, .80), (-.05, .15)], W_, 1.9)
    elif k == 'heart': L([(0, .22), (-.48, .58), (-.25, .82), (0, .62), (.25, .82), (.48, .58), (0, .22)], '#FF2E63' if q > .12 or True else W_, 1.6, 1)
    elif k == 'straps': [L([(x, .98), (x * .9, .42)], '#1B49FF', 2.) for x in (-.5, .5)]; R.fill(np.array([tn(-.85, .02), tn(.85, .02), tn(.7, .46), tn(-.7, .46)]), '#1B49FF', w=w * 1.3, gap=.5, pr=1.1, ov=0); [L([(x, .42), (x + .01, .42)], '#FFE100', 1.6) for x in (-.5, .5)]
    elif k == 'star': L([(math.cos(a) * .55, .46 + math.sin(a) * .36) for a in np.pi / 2 + np.arange(6) * 4 * np.pi / 5], '#FFE100', 1.2)
    elif k == 'plaid': [L([(-.9, y), (.9, y)], '#0B7A53', 1.2) for y in (.25, .65)]; [L([(x, .03), (x * .85, .95)], '#0B7A53', 1.2) for x in (-.4, .4)]
    elif k == 'collar': L([(-.5, 1.), (0, .66), (.5, 1.)], W_, 2.2); L([(0, .62), (0, .1)], W_, .9)
    elif k == 'zig': L([(-.95, .40), (-.6, .62), (-.3, .36), (0, .62), (.3, .36), (.6, .62), (.95, .40)], hi, 1.8)
    elif k == 'bolt': L([(.25, .92), (-.25, .50), (.18, .50), (-.22, .06)], hi, 1.8)
    elif k == 'pocket': L([(.12, .72), (.60, .72), (.56, .36), (.14, .36), (.12, .72)], ink, .8); L([(.28, .70), (.28, .95)], '#FFE100', 1.2); L([(.44, .70), (.44, .92)], '#E3182D', 1.2)
    elif k == 'cross': L([(-.45, .75), (.45, .22)], W_, 1.9); L([(.45, .75), (-.45, .22)], W_, 1.9)
    elif k == 'buttons': L([(0, .98), (0, .04)], ink, .7); [L([(.16, y), (.17, y)], W_, 1.6) for y in (.2, .48, .76)]
def blinks(now, T, gape, eye, mood):
    """每个人隔几秒眨一下，各眨各的"""
    if now is None or gape > .35 or eye > 1.45 or mood == 'scream': return False
    q = (id(T) >> 4) % 97 / 97; q = (T['hd'][0] * 7.3 + T['fat'] * 3.1) % 1; return (now * (.31 + .12 * q) + q * 5) % 1 < .045
def backhead(R, c, u, r, col, w, hd):
    """后脑勺"""
    v = np.array([u[1], -u[0]]); R.fill(headline(c + u * .06 * r, r * .97, u, hd), col, w=w * 1.7, gap=.5, pr=1.1, ang=1.4, ov=0)
def kid(R, P, V, sty, s=1., mood='grin', look=(0, 0), gape=0., puff=0., eye=1., stool=True, w=.085, hs=1., who=None, sq=0., turn=None, back=False, toe=0., blink=None, hide='', fist='', noface=False):
    """P (12,2) 点，V 速度；sty：衣服、裤子、脸、头发颜色、发型、描边；who 他是谁；sq 压扁(+)拉长(-)；hide 哪只手背在身后 'L'/'R'；fist 哪只手攥着"""
    T = who_(sty, who); sh, tr, sk, hc, hk, ink = sty; w = w * s; u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-6); lk0 = float(np.dot(look, [u[1], -u[0]])); turn = .38 * np.clip(lk0, -1, 1) if turn is None else turn; now = getattr(R, 'now', None); b = P[CHEST] - P[HIP]; bl = np.linalg.norm(b) + 1e-6; b = b / bl; n = np.array([b[1], -b[0]]); fat = T['fat'] * (1 + .5 * sq); xt = T['x']; suit = str(sh).upper() == INK and sty is not None; sk_ = 'skirt' in xt and not suit; fine = s > .33; me = 'bare' in xt; edge = ink if fine else None; tc = sk if sk_ and str(tr).upper() != INK else tr
    if stool: seat(R, P[ST], P[HIP] - P[ST], s, w)
    hw, tw = (.37 + .10 * sk_) * fat, .24 * (.55 + .45 * fat); B = bl + .16 * s; b0 = P[HIP] - b * .1 * s; bw = 1.7 * float(np.clip(u @ n, -.8, .8)) * B      # 脊梁会弯：头往哪边倒，身子跟着弓
    tn = lambda x, y: b0 + b * B * y - n * bw * y * (1 - y) * .5 + (n + b * bw * (.5 - y) / B) * x * s * (hw * (1 - y) + tw * y)
    def leg(a, f, g):
        h0 = P[HIP] + n * g * .13 * s * min(fat, 1.3); Q = smooth([h0, P[a], P[f]], 5); e = P[f] - P[a]; e = e / (np.linalg.norm(e) + 1e-6); o = np.array([-e[1], e[0]]) * ((1 if f == FR else -1) if abs(toe) < .1 else (1 if toe > 0 else -1)); sc = T['shoe'] if T['shoe'] and not suit else ink
        if fine: limb(R, Q, w * 1.9, tc, ink, .75)
        else: R.line(Q, w * 1.9, tc, 1.)
        if me and f == FL:
            if fine: R.line([P[f], P[f] + o * .17 * s], w * 3.0, ink, 1.1)
            R.line([P[f], P[f] + o * .16 * s], w * 1.9, sk, 1.2); [R.line([P[f] + o * .16 * s + e * k * .055 * s, P[f] + o * .23 * s + e * k * .06 * s], w * .8, ink, 1.) for k in (-1, 0, 1)]; return
        R.line([P[f] - o * .03 * s, P[f] + o * .20 * s], w * 3.0, ink, 1.1); R.line([P[f] - o * .02 * s, P[f] + o * .19 * s], w * 1.65, sc, 1.25) if sc != ink else None
    def arm_(a, f, g):
        c0 = tn(g * .62, .90) if fine else P[CHEST]; Q = smooth([c0, P[a], P[f]], 6); e = P[f] - P[a]; fs = ('L' if f == HL else 'R') in fist
        if fine: limb(R, Q, w * 1.7, sh, ink, .80)
        else: R.line(Q, w * 1.7, sh, 1.)
        if not fine: R.line([P[f], P[f] + e * .12], w * 2.1, sk, 1.1)
        elif fs: knuck(R, P[f], e, s, w, sk, ink)
        else: fingers(R, P[f], e, s, w, sk, ink=ink)
    leg(KL, FL, -1); leg(KR, FR, 1)
    if 'L' in hide: arm_(EL, HL, -1)
    if 'R' in hide: arm_(ER, HR, 1)
    m = .10 * (fat - 1) if fat > 1.15 else 0; y = np.linspace(0, 1, 6); X = np.interp(y, [0, .28, .62, 1.], [.92, 1.18, 1.10, 1.]) if m else np.ones(6); q = np.vstack([[tn(x, z) for x, z in zip(X[::-1], y[::-1])], [tn(-x, z) for x, z in zip(X, y)]])
    R.fill(q, sh, w=w * 1.35, gap=.5, pr=.95, ang=math.atan2(b[1], b[0]) + .5, ov=.04 * s); cloth(R, tn, T, s, w, sh, ink) if fine and not suit else None; k_ = len(q); ring(R, np.vstack([np.linspace(q[i], q[(i + 1) % k_], 3)[:-1] for i in range(k_)]), w * .8, ink, 1, .012 * s)
    if 'L' not in hide: arm_(EL, HL, -1)
    if 'R' not in hide: arm_(ER, HR, 1)
    if noface: return tn
    g0, g1 = P[CHEST] - u * .02 * s, P[HEAD] - u * .56 * s * hs; [R.line([g0 + n * z * .12 * s, g1 + n * z * .12 * s], w * .8, ink, 1., jit=.004) for z in (-1, 1)] if np.dot(g1 - g0, u) > .05 * s else None; R.line([g0, g1], w * 2.3, sk, 1.2, jit=.004)
    v = V[HEAD]; sp = np.linalg.norm(v); d = v / (sp + 1e-6); k = min(sp * .020, .75); r = .62 * s * hs; c = P[HEAD]; hd = T['hd'] if puff <= 0 else (T['hd'][0] + .10 * puff, T['hd'][1] - .05 * puff, T['hd'][2] * (1 - puff) + .36 * puff, T['hd'][3] * (1 - .6 * puff)); vv = np.array([u[1], -u[0]])
    def warp_(H): H = np.asarray(H, float); H = c + (H - c) + np.outer((H - c) @ d, d) * k * .9 - np.outer((H - c) @ np.array([-d[1], d[0]]), [-d[1], d[0]]) * k * .28; return H if not sq else c + np.outer((H - c) @ vv, vv) * (1 + .30 * sq) + np.outer((H - c) @ u, u) * (1 - .30 * sq)
    if hk in (1,): hair(R, c, u, r, hk, hc, w, -v * .012, *hd[:2])
    if 'ears' in xt:
        for g in (-1, 1): E = ell(c + (vv * g * 1.05 * hd[0] - u * .02) * r, .24 * r, .28 * r, u, 12); R.fill(E, sk, w=w * 1.3, gap=.5, pr=1., ov=0); ring(R, E, w * .85, ink, 1, .008 * s)
    H = warp_(headline(c, r, u, hd)); R.fill(H, sk, w=w * 1.7, gap=.48, pr=.95, ang=.9, ov=.0); ring(R, H, w * .95, ink, 2, .016 * s); hair(R, c, u, r, hk, hc, w, -v * .012, *hd[:2]) if hk != 1 else None; (backhead(R, c, u, r, hc, w, hd) if back else face(R, c, u, r, mood, look, eye, puff, gape, ink, w * .72, T=T, skin=sk, turn=turn, blink=blinks(now, T, gape, eye, mood) if blink is None else blink))
    if 'paper' in xt and not suit: g = lambda x, y: c + (vv * x * hd[0] + u * y * hd[1]) * r - v * .012 * max(y - .8, 0); q = np.array([g(-1.25, .62), g(1.25, .62), g(.95, .98), g(0, 1.95), g(-.95, .98)]); R.fill(q, '#FFFFFF', w=w * 1.4, gap=.5, pr=1.1, ov=0); [R.line([g(-x, y), g(x, y)], w * .5, '#7A86A8', .8) for x, y in ((.62, 1.18), (.42, 1.38), (.22, 1.58))]; ring(R, np.vstack([np.linspace(q[i], q[(i + 1) % 5], 4)[:-1] for i in range(5)]), w * .85, ink, 1, .01 * s); R.line([g(-.98, .96), g(.98, .96)], w * .8, ink, 1.)
    return tn
def seat(R, c, up, s=1., w=.08):
    """红塑料凳：上窄下宽，四条腿"""
    up = np.asarray(up, float); up = up / (np.linalg.norm(up) + 1e-6); v = np.array([up[1], -up[0]]); at = lambda x, y: np.asarray(c) + (v * x + up * y) * s; q = np.array([at(-.36, .10), at(.36, .10), at(.52, -.62), at(.30, -.62), at(.20, -.18), at(-.20, -.18), at(-.30, -.62), at(-.52, -.62)])
    for a, b in ((q[[0, 5, 6, 7]], 1.4), (q[[1, 2, 3, 4]], 1.7)): R.fill(a, '#F0142F', w=w * 1.3, gap=.5, pr=1., ang=b, ov=0)
    R.line([at(-.40, .10), at(.40, .10)], w * 2.4, '#FF3B3B', 1.1); R.line([at(-.33, .15), at(.33, .15)], w * .7, '#FFB3A8', .9)
def ink_on(R, c, lim=2.35):
    """看得清优先：跟这页底色太接近就换成黑或白"""
    b = getattr(R, 'bg', None); return c if b is None or con(c, b) >= lim else max((INK, '#FFFFFF'), key=lambda q: con(q, b))
def thin(n):
    """笔画多的字，笔要细，不然糊成一团"""
    return float(np.interp(n, [4, 7, 9, 11, 13, 16, 20], [1.04, .95, .84, .75, .68, .60, .54]))
def han(R, ch, x, y, size, p=1., c='#FFFFFF', under=None, w=None, uw=None, jit=.007, warp=None, pr=1.15, rot=0., seed=None, wild=.8, wt=.098, keep=False):
    """一笔一笔写一个小孩的字。p 0–1 写到哪；under、w、uw 是旧参数，不再描边。描两遍，两遍不重合"""
    if ch not in MED or getattr(R, 'mute', 0): return                       # mute：只要画，不要字（高潮里把前面的画当一页页纸用）
    if seed is None: seed = int(abs(x) * 0 + len(ch)) if False else 3
    S = [m * size * 1.04 for m in strokes(MED[ch], ch, seed, wild)]; L = np.array([np.linalg.norm(np.diff(m, axis=0), axis=1).sum() for m in S]) + .10 * size; e = np.concatenate([[0], np.cumsum(L)]) / L.sum(); cr, sr = math.cos(rot), math.sin(rot); c = c if keep else ink_on(R, c); wt = wt * thin(len(S))
    for si, (m, a, b) in enumerate(zip(S, e[:-1], e[1:])):
        if p <= a: break
        q = m @ np.array([[cr, sr], [-sr, cr]]) + [x, y]; q = warp(smooth(q, 3), si) if warp else q; k = min((p - a) / (b - a), 1); R.line(q, wt * size * 1.10, c, pr, jit=jit * size, b=k, h=.9); R.line(q + R.rng.normal(size=2) * .020 * size, wt * size * .72, c, 1.2, jit=jit * size * 1.3, b=k, h=1.)
def flood(R, c, p=1., ang=.5, w=1.15, pr=.78, seed=7, cam=(0, 0, 1, 0), gap=.6):
    """一把涂满整张纸"""
    if p <= 0: return
    q, R.rng = R.rng, np.random.default_rng(seed); x, y, z, r = cam; a, b = 9.3 / z, 5.4 / z; w = w / z; P = np.array([[-a, -b], [a, -b], [a, b], [-a, b]]); cr, sr = math.cos(-r), math.sin(-r); P = P @ np.array([[cr, sr], [-sr, cr]]) + [x, y]; R.fill(P, c, w=w, gap=gap, ang=ang, pr=pr, ov=.0, h=.8, seed=.21, b=p)
    if wax.RAW and gap < .9 and np.dot(rgb(c), [.21, .72, .07]) < .86 and p > .35:                          # 没涂到的地方：顺着笔势漏出来的白道
        rr = np.random.default_rng(seed * 7 + 1); u, v = np.array([math.cos(ang), math.sin(ang)]), np.array([-math.sin(ang), math.cos(ang)]); L = math.hypot(a, b)
        for i in range(int(15 * min((p - .35) / .5, 1))): y = rr.uniform(-1, 1) * L * .95; x0 = rr.uniform(-1, .6) * L; l = rr.uniform(.35, 1.5) * L; t_ = np.linspace(0, 1, 7); R.line(np.array([cam[0], cam[1]]) + np.outer(x0 + l * t_, u) + np.outer(y + rr.normal(size=7) * .02 * L * .3, v), rr.uniform(.04, .15) / z, '#FFFDF6', rr.uniform(.62, .95), taper=.35, seed=rr.random(), h=.5)
    R.rng = q
# ---------- 物理 ----------
EDG = np.array([[HEAD, CHEST], [CHEST, HIP], [CHEST, EL], [EL, HL], [CHEST, ER], [ER, HR], [HIP, KL], [KL, FL], [HIP, KR], [KR, FR]]); LEN = np.array([.86, .78, .50, .52, .50, .52, .46, .48, .46, .48])
REST = np.array([[0, 2.0], [0, 1.14], [0, .36], [-.55, .82], [-.42, .22], [.55, .82], [.42, .22], [-.34, .20], [-.36, -.52], [.34, .20], [.36, -.52], [0, 0.]])          # 坐在凳子上：y 沿着“凳子→头”
MAS = np.array([1.5, 1., 1.2, .5, .5, .5, .5, .5, .6, .5, .6, 1.6])
@njit(cache=True)
def step(P, Q, T, KP, W, KW, sc, EDG, LEN, dt, damp, stf, cling):
    """P 点 Q 上一刻 T 目标 KP 每点的拉力 W 风速 KW 受风"""
    n, m = P.shape[0], P.shape[1]
    for i in range(n):
        for j in range(m):
            for c in range(2):
                v = (P[i, j, c] - Q[i, j, c]) / dt; a = KP[i, j] * (T[i, j, c] - P[i, j, c]) - 2 * damp[i] * math.sqrt(KP[i, j] + 1e-9) * v + KW[i, j] * (W[i, j, c] - v); q = P[i, j, c] + (v + a * dt) * dt; Q[i, j, c] = P[i, j, c]; P[i, j, c] = q
        for _ in range(3):
            for e in range(len(EDG)):
                a, b = EDG[e]; dx, dy = P[i, b, 0] - P[i, a, 0], P[i, b, 1] - P[i, a, 1]; d = math.sqrt(dx * dx + dy * dy) + 1e-9; k = .5 * stf * (d - LEN[e] * sc[i]) / d; P[i, a, 0] += dx * k; P[i, a, 1] += dy * k; P[i, b, 0] -= dx * k; P[i, b, 1] -= dy * k
            if cling[i] > 0:
                for h in (4, 6):
                    dx, dy = P[i, 11, 0] - P[i, h, 0], P[i, 11, 1] - P[i, h, 1]; P[i, h, 0] += dx * cling[i]; P[i, h, 1] += dy * cling[i]
def pose(S, d, sc):
    """S 凳子位置 (n,2)，d 头的方向 (n,2)，sc 大小 → (n,12,2)"""
    e = np.stack([d[:, 1], -d[:, 0]], 1); return S[:, None] + (REST[None, :, 0:1] * e[:, None] + REST[None, :, 1:2] * d[:, None]) * sc[:, None, None]
