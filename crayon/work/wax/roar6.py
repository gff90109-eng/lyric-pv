# -*- coding: utf-8 -*-
"""177.24–197.44 秒：一张嘴里吐出另一张嘴。
那张大脸在哭，嘴里是他；他嘴里是婴儿时候的他，再往里是一张没涂颜色的纸，妈妈站在那儿。她手里递过来一个机器人，
机器人嘴里是小汽车，汽车嘴里是收银机……书包、校门、大喇叭、孔雀、太阳，最后是一个个同学。同一句话，一张嘴传给一张嘴。
最里头又是那张大脸，“吧”把它吼裂，193.70 那一脚鼓整张脸炸碎，里头站着他。人和东西往里挤，他踩着鼓一口一口全吼出去。
197.10 吼完最后一口，人都没了，只剩蓝天。红线缠上他的手，接 end5.back5。"""
from g1 import *; import g1, mouths as MO_
W4 = [CH(i) for i in (34, 35, 36, 37)]; WD = [(ch, a, k) for k, L in enumerate(W4) for ch, a, b in L]; A_ = np.array([a for _, a, _ in WD]); BOOM = 193.70
INH = [(184.62, 185.10), (190.02, 190.56)]                                  # 憋气
def since(t): j = int(np.searchsorted(A_, t, 'right')) - 1; return j, (t - A_[j] if j >= 0 else 9.)
def inh(t): return max([ss(a, b - .06, t) * (1 - ss(b - .05, b, t)) for a, b in INH] or [0])
def env(t, tau=.16): j, e = since(t); return math.exp(-e / tau) if j >= 0 else 0.
def op6(t):
    """嘴：一个字比一个字大"""
    j, e = since(t); b = float(np.interp(t, [177.24, 179.7, 181.3, 181.4, 184.6, 185.1, 189.6, 190.56, 192.3, 193.3, 193.7], [.95, 1.05, 1.22, 1.30, 1.45, 1.55, 1.80, 1.85, 2.10, 2.30, 2.75])); pre = max([math.exp(-((t - a + .035) / .028) ** 2) for a in A_ if abs(t - a) < .2] or [0])
    o = b * (.86 + .26 * math.exp(-max(e, 0) / .20) - .16 * pre) * out(177.20, 177.30, t, 2) * (1 + .025 * math.sin(t * 73)); i = inh(t); return o * (1 - i) + .17 * i
RX0, RY0 = 1.265, .53
def rad6(th, op): c, s = np.cos(th), np.sin(th); rx = RX0 + .80 * op; ry = np.where(s > 0, RY0 + 1.12 * op, RY0 + 1.42 * op); return (1 - .055 * min(op, 1) * np.cos(4 * th)) / np.sqrt((c / rx) ** 2 + (s / ry) ** 2)
def warp6(P, op, puff=0., q=None):
    """嘴撑开，周围的脸全被它往外顶：眼睛挤到额头上，下巴掉下去，腮帮子撑宽。皮是软的，不会叠"""
    P = np.array(P, float); d = P - MO; r = np.linalg.norm(d, axis=1) + 1e-6; th = np.arctan2(d[:, 1], d[:, 0]); r0, r1 = rad6(th, 0.), rad6(th, op); k = np.where(r < r0, r * r1 / r0, r + (r1 - r0) * np.exp(-(np.maximum(r - r0, 0) / 3.4) ** 2)); P = MO + d * (k / r)[:, None]
    if puff > 0: x = P[:, 0]; P[:, 0] += np.sign(x) * puff * .85 * np.exp(-((np.abs(x) - 2.0) / 1.2) ** 2 - ((P[:, 1] - MO[1] - .15) / 1.15) ** 2)
    for a0, wd, am in (q or []): d = P - MO; r = np.linalg.norm(d, axis=1) + 1e-6; x = (r - a0) / wd; P += d / r[:, None] * (am * np.exp(-x * x))[:, None]
    return P
def shock6(t): return [(1.6 + 12 * (t - k), .60, .30 * math.exp(-(t - k) / .22)) for k in sorted(set(TK + list(A_))) if 177.1 < k <= t and t - k < .6]
def mouthc(op): return MO + [0, -.15 * op]
def lipP(op, k=1., n=64, t=0.):
    a = np.linspace(0, 2 * np.pi, n + 1)[:-1]; r = rad6(a, op) * k * (1 + .018 * np.sin(a * 5 + t * 31) + .012 * np.sin(a * 9 - t * 47)); return MO + np.stack([np.cos(a) * r, np.sin(a) * r], 1)
def lipw(op): return (RX0 + .8 * op) * .5
def skin(R, t, op, st, gone, E, i):
    """脸皮、头发、腮红、眉毛、眼睛（嘴另外画）"""
    H = ell(FC, RF, RF * .97, n=70); R.fill(H, '#FFF1E4', w=.40, gap=.40, pr=1.3, ov=0, ang=.9, seed=.4); R.fill(H, '#FFF1E4', w=.36, gap=.42, pr=1.2, ov=0, ang=2.2, seed=.6)
    for j, T_ in enumerate(HILL): R.fill(np.array(T_), '#D90F2B', w=.20, gap=.5, pr=1.05, ov=.02, ang=1.2, seed=.3)
    for sg, x, y in ((-1, -.70, -.34), (1, .72, -.30)): c = FC + np.array([x, y]) * RF; k = 1 + .9 * i; R.line(smooth(np.array([c + [.44 * k * (z % 2 - .5) * 2 * math.sqrt(max(1 - ((z - 7) / 7.5) ** 2, 0)), .36 * k * (1 - z / 7)] for z in range(15)]), 2), .11 * k, '#FF6F9C', .95 + .3 * i)
    fl = float(np.interp(st, [177.3, 181.3, 185.1, 189.6, 190.6, 193.4], [0, .22, .45, .72, .72, 1.])) * (1 - .3 * i)      # 脸越吼越红：额头、两腮，最后整张
    if fl > 0:
        r_ = np.random.default_rng(14)
        for m, (cx, cy, rx, ry, an) in enumerate(((-.62, -.36, .34, .50, .9), (.64, -.34, .34, .50, 2.2), (0, .56, .60, .26, 1.1), (-.74, .12, .22, .40, 1.3), (.76, .10, .22, .40, 1.8), (0, .16, .16, .34, 1.4))):
            k = np.clip(fl * 1.9 - .18 * m, 0, 1)
            if k > 0: R.fill(ell(FC + np.array([cx, cy]) * RF, rx * RF * (.55 + .45 * k), ry * RF * (.55 + .45 * k), n=30), ('#FF7F8E', '#FF7F8E', '#FF6A5E', '#FF7F8E', '#FF7F8E', '#FF6A5E')[m], w=.17, gap=1.25 - .45 * k, pr=.85 + .25 * k, ov=.05, ang=an, seed=.3 + m * .1)
    if gone('line') < 1: ring(R, H, .13, RED, 3, .012, pr=1.25)
    if gone('band') < 1: a, b = FC + np.array([.34, .60]) * RF, FC + np.array([.84, .40]) * RF; R.line([a, b], .52, '#FF7A00', 1.25); R.line([a, b], .42, '#FF8A1F', 1.2)
    for sg, y0, y1 in ((-1, .56, .40), (1, .60, .42)):                       # 眉毛：吼的时候拧到一起
        fr = .16 * E - .10 * i; R.line(smooth([FC + np.array([sg * .13, y0 - fr]) * RF, FC + np.array([sg * .40, (y0 + y1) / 2 + .055 + .03 * E]) * RF, FC + np.array([sg * .68, y1 - .03 + .06 * E]) * RF], 5), .34, INK, 1.25)
    for k in (0, 1):
        c, r = EYE[k]; e = ell(c, r * (1 + .10 * i), r * (.92 + .22 * i), n=44); R.fill(e, '#FFFDF6', w=.13, gap=.45, pr=1.2, ov=0); ring(R, e, .11, INK, 2, .008); a0 = np.linspace(0, 6.2832, 13)[:-1]; [R.line([c + P2(a) * r * .97, c + P2(a) * r * (.78 if j % 3 == 0 else .87)], .05, INK, 1.1) for j, a in enumerate(a0)]
        if fl > .3:
            r2 = np.random.default_rng(40 + k)
            for v_ in range(int(16 * min((fl - .3) * 1.6, 1))): a = r2.uniform(0, 6.283); x = np.linspace(.96, r2.uniform(.55, .72), 7); R.line(c + np.stack([np.cos(a + .16 * np.sin(x * 26 + v_)), np.sin(a + .16 * np.sin(x * 26 + v_))], 1) * (x * r)[:, None], .035, '#FF2E3F', 1.15, taper=.3)
        q = c + [.06 * (1 - 2 * k), -.02]; m = .50 - .20 * E + .06 * i; R.fill(ell(q, r * m, r * (m + .02), n=26), INK, w=.10, gap=.45, pr=1.3, ov=0); R.line([q + [r * .16, r * .2], q + [r * .18, r * .22]], .14 * r, '#FFFFFF', 1.3)
def maw(R, t, st, op):
    """嘴里头：一圈圈的声音从嗓子眼往外推"""
    O = lipP(op, 1.0, t=t); R.fill(O, RED, w=.16, gap=.45, pr=1.25, ov=0, ang=.7); ring(R, O, .09, '#A80C22', 2, .01); I = lipP(op, .87, t=t); c = mouthc(op)
    if op < .22: R.fill(I, '#7A0018', w=.12, gap=.45, pr=1.2, ov=0); return []
    n0 = len(R.S); R.fill(I, '#A8002A', w=.24, gap=.42, pr=1.3, ov=0, ang=1.2); R.fill(I, '#A8002A', w=.24, gap=.5, pr=1.2, ov=0, ang=.2); ph = (sum(1 - math.exp(-(st - a) / .16) for a in A_ if a < st) * .9 + st * .8) % 1
    R.fill(c + (I - c) * .52, '#6E0019', w=.2, gap=.42, pr=1.25, ov=0, ang=.6)
    for j in range(6): x = (j + ph) / 6; L = c + (I - c) * (.10 + .88 * x ** 1.25); L = L + R.rng.normal(size=L.shape) * .012; R.line(np.vstack([L, L[:2]]), .06 + .20 * x, ('#D8143C', '#7D001C')[(j + int(st * .8 + 1e-6)) % 2] if False else '#D8143C', 1.05)
    lo = (rad6(np.array([-np.pi / 2]), op)[0]) * .87; w_ = (RX0 + .8 * op) * .87; T_ = ell(MO + [.05 * math.sin(t * 57), -lo * .80], w_ * .52, lo * .22, n=30); R.fill(T_, '#FF5C80', w=.18, gap=.45, pr=1.25, ov=0, ang=.4); R.line([MO + [.05 * math.sin(t * 57), -lo * .66], MO + [.03, -lo * .92]], .07, '#C81E48', 1.1)
    A = np.concatenate(R.S[n0:]); del R.S[n0:]; return A
GONE6 = {}; LW = [a for _, a, _ in WD if a >= 190.5]        # 孩子合影
def folk(R, t, op, st):
    """站在脸上的人。前三句抓得牢牢的，最后一句一口吼掉一片"""
    G = []; md, gp = ('scream', .9); rnd = lambda n, s: np.random.default_rng(s).random(n)
    for T_, pos, u, s, tr, grp in insts(R, t, 1., 177.25):
        if grp in ('tooth',): continue
        n = len(np.atleast_1d(s)); i = len(G); tr = 1e9; G.append((T_, pos, u, s, np.full(n, tr + (.05 * ((i * .618) % 1) if tr < 1e8 else 0)), grp))
    return G
def teeth(R, t, op, E, bk):
    """嘴唇上趴的那圈大人，还是牙"""
    n = 20; G = []
    for i in range(n): a = np.pi / 2 + 2 * np.pi * (i + .5) / n; r = rad6(np.array([a]), op)[0]; p = MO + P2(a) * r * (1.09 + .02 * math.sin(t * 40 + i)); G.append((person(R, (i * 7 + 2) % 16, 35, 'scream', .9, 1, bk), [p], [-P2(a) + .25 * E * np.array([math.sin(t * 60 + i), 0])], [.185 + .02 * op], [1e9], 'tooth'))
    return G
# ---------- 一个字吐一口 ----------
# 用行内位置选择道具。相同的字可以连续出现，也可以出现在不同的行。
_TOYS = [('bear',), ('duck',), ('robot',), ('ball',), ('car', 'top'), ('drum',),
         ('bear', 'duck', 'robot', 'ball', 'drum', 'top')]
_OBJECTS = [('clock',), ('clock',), ('bag',), ('bag',), ('school',), ('school',),
            ('bag', 'clock'), ('school', 'bag'), ('school', 'bag', 'clock')]
_COLUMN = [j for row in W4 for j in range(len(row))]
def _accent(j):
    k, index = WD[j][2], _COLUMN[j]
    return index in (1, 3) if k == 0 else index == len(W4[k]) - 1

def kinds(j):
    k, index = WD[j][2], _COLUMN[j]
    if k == 0: return ('drop',)
    if k == 1: return _TOYS[index]
    if k == 2: return _OBJECTS[index]
    return ('kid',) if j % 2 else ('kid', 'man', 'stool') if _accent(j) else ('kid', 'man')
def _puke():
    r = np.random.default_rng(8); E = []
    for j, (ch, a, k) in enumerate(WD):
        n = (15, 11, 11, 13)[k] + (5 if _accent(j) else 0); o = r.uniform(0, 6.28); ks = kinds(j); hold = min((A_[j + 1] if j + 1 < len(WD) else BOOM) - a, 1.2); m = 1 + int(hold / .42)
        for w in range(m):                                                # 字拖得长，就再吐一口小的
            for i in range(n if w == 0 else n // 2 + 1): E.append((a + .40 * w + r.uniform(0, .05), o + w * .4 + 6.283 * (i + r.uniform(-.22, .22)) / (n if w == 0 else n // 2 + 1), r.random(), int(r.integers(16)), r.uniform(-1, 1), ks[(i + w) % len(ks)], k))
    return E
PK_ = _puke()
def puke(R, t, st, c3, op, L):
    bk = ANG(t)
    for te, a, u, i, sg, k, ln in PK_:
        e = st - te
        if not 0 < e < 1.15: continue
        sf = next((ss(q0, q1 - .04, st) for q0, q1 in INH if q0 - .7 < te < q0), 0.) if any(q0 <= st < q1 for q0, q1 in INH) else 0.
        r = rad6(np.array([a]), op)[0] * .55 + (2.4 + 1.2 * u) * e + 5.5 * e * e; z = -.6 + 2.6 * e + (6.5 + 4.5 * u) * e * e; b = a + sg * (1.5 + 3 * u) * e; T_ = drop(R, bk) if k == 'drop' else person(R, i, 10, 'scream', .9, 3, bk) if k == 'kid' else person(R, i, 35, 'scream', .9, 3, bk) if k == 'man' else stoolT(R, bk) if k == 'stool' else tint(R, k, bk)
        s = {'drop': .42, 'kid': .36, 'man': .34, 'stool': .55}.get(k, .46) * (.85 + .5 * u) * min(e / .10, 1); p = np.array([MO[0] + math.cos(a) * r, MO[1] + math.sin(a) * r, z]); b = b if k != 'drop' else a + math.pi / 2 * 0 + math.pi; place3(L, c3, T_, p[None], np.array([[math.cos(b), math.sin(b)]]) if k != 'drop' else np.array([[-math.cos(a), -math.sin(a)]]), np.array([s]), 0, True)
def suck(R, t, st, c3, op, L):
    """憋气：刚吐出去的又往嘴里吸，风也往里收"""
    for q0, q1 in INH:
        if not q0 < st < q1: continue
        x = (st - q0) / (q1 - q0 - .05); bk = ANG(t); r_ = np.random.default_rng(int(q0)); ks = ('bear', 'duck', 'robot', 'ball', 'drum', 'top') if q0 < 186 else ('school', 'bag', 'clock')
        for i in range(26): o = r_.uniform(0, .45); a = 6.283 * i / 26 + r_.uniform(-.1, .1); y = np.clip((x - o) / .55, 0, 1); y = y * y; a = a + 1.6 * y; r = 8.5 * (1 - y) + .1; z = 3.0 * (1 - y); s = .42 * (1 - .8 * y); (place3(L, c3, tint(R, ks[i % len(ks)], bk), np.array([[MO[0] + math.cos(a) * r, MO[1] + math.sin(a) * r, z]]), np.array([[math.cos(a * 3), math.sin(a * 3)]]), np.array([s]), 0, True) if 0 < y < .98 else None)
        for i in range(46): a = r_.uniform(0, 6.283); y = (x * 1.7 + r_.random()) % 1; rr = 9.5 * (1 - y * y) + np.linspace(0, 2.2, 12) * (1 - .6 * y); a_ = a + 1.3 * (1 - rr / 9.5); P = np.stack([MO[0] + np.cos(a_) * rr, MO[1] + np.sin(a_) * rr, np.full(12, .2)], 1); q, d = c3.p(P); R.line(q, r_.uniform(.05, .16) * c3.f / d.mean() * min(x * 5, 1), ('#FFFFFF', INK, '#FFFFFF', '#FFE100')[i % 4], 1.05, taper=.4); L.append((3., R.S.pop()))
def jets(R, t, st, c3, op, wq, L):
    """哭：眼泪从两只眼睛里滋出来"""
    k = min((st - 177.24) / .14, 1) * (1 - ss(181.28, 181.5, st)); j, e = since(st)
    if k <= 0: return
    pw = .82 + .34 * math.exp(-max(e, 0) / .25)
    for m in (0, 1):
        sg = -1 if m == 0 else 1; c, r = EYE[m]
        for h in range(4):
            p0 = warp6(np.array([c + [sg * r * (.35 + .16 * h), -r * (.62 - .16 * h)]]), op, 0, wq)[0]; T_ = np.linspace(0, 1, 26); vx, vy = (2.6 + 1.5 * h) * pw, (.6 + 2.3 * h) * pw; x = p0[0] + sg * vx * T_ * 1.5; y = p0[1] + vy * T_ * 1.5 - 5.4 * (T_ * 1.5) ** 2 * (.62 + .05 * h); z = .1 + 2.4 * T_ + .12 * h; P = np.stack([x, y, z], 1)[: max(int(26 * min((st - 177.24) / .22, 1)), 3)]; q, d = c3.p(P); w = (.30 + .55 * T_[:len(P)]) * (1.15 - .13 * h) * k * c3.f / d; R.line(q, w, ('#1B49FF', '#0A8CFF', '#1B49FF', '#19B5FF')[h], 1.3, jit=.02); L.append((d.mean() - .3, R.S.pop()))
            for o in range(3):                                           # 水里的白道子往下跑
                f = (st * 2.6 + o / 3 + h * .21) % 1; i0 = int(f * (len(P) - 6)); seg = q[max(i0, 0):i0 + 6]
                if len(seg) > 2: R.line(seg + [.05, .06], .09 * c3.f / d.mean(), '#FFFFFF', 1.1, taper=.3); L.append((d.mean() - .35, R.S.pop()))
# ---------- 背景：每吼一口，一圈粗线从脸后头冲出去 ----------
BG6 = [(177.24, '#FFD400', .3), (181.36, '#FF3D8F', -.6), (185.10, '#00C98D', .9), (190.56, '#FF7A00', -.3)]
RAY = [('#FFFFFF', '#FF7A00', '#FFFFFF', '#FF2F86'), ('#FFFFFF', '#FFE100', '#FFFFFF', '#8E1BD8'), ('#FFFFFF', '#FFE100', '#FFFFFF', '#0A5BFF'), ('#FFFFFF', '#FFE100', '#FFFFFF', '#E3122D')]
RY6 = sorted([(a, j, 1.) for j, a in enumerate(A_)] + [(k, int(np.searchsorted(A_, k, 'right')) - 1, .6) for k in TK if 177.3 < k < BOOM and np.abs(A_ - k).min() > .12])
def rays(R, st, o, z):
    for a, j, pw in RY6:
        e = st - a
        if not 0 <= e < .75 or inh(st) > .5: continue
        r_ = np.random.default_rng(int(a * 100)); n = int(60 * pw); cs = RAY[WD[j][2]]
        for i in range(n):
            q = 6.283 * (i + r_.uniform(-.4, .4)) / n; r0 = (2.6 + 24 * e * r_.uniform(.7, 1.3)) * z; l = r_.uniform(1.8, 5.5) * min(e / .06, 1) * (1 + 2 * e); w = r_.uniform(.12, .70) * (1 - e / .8) * (.5 + .5 * pw); x = np.linspace(0, 1, 9); p = o + np.stack([np.cos(q + .05 * np.sin(x * 7 + i)), np.sin(q + .05 * np.sin(x * 7 + i))], 1) * (r0 + l * x)[:, None]; R.line(p, w * (.4 + x), cs[i % 4], 1.05, taper=.12, seed=i * .13)
# ---------- 镜头 ----------
ZK = [(177.24, 1.02), (177.40, 1.20), (178.5, 1.28), (179.6, 1.42), (181.1, 1.62), (181.36, 1.24), (182.3, 1.32), (184.3, 1.52), (185.0, 1.06), (185.2, 1.30), (186.7, 1.36), (187.5, 1.46), (189.0, 1.66), (189.9, 1.74), (190.45, 1.00), (190.66, 1.22), (191.6, 1.36), (192.3, 1.50), (193.25, 1.72), (193.42, 1.30), (193.7, 1.10)]
PT = [(177.24, 0.), (178.0, .10), (181.1, .30), (181.4, .10), (182.5, .42), (184.4, .52), (184.9, .12), (185.3, .20), (187.0, .10), (189.7, .46), (190.4, .08), (191., .30), (192.3, .10), (193.3, .20), (193.7, .06)]
YW = [(177.24, 0.), (178.5, -.14), (179.8, .16), (181.3, .0), (182.2, .30), (183.6, .44), (184.4, .20), (184.8, .0), (185.6, -.10), (186.6, -.42), (188.4, -.30), (189.2, .24), (189.9, .10), (190.5, 0), (191.3, .24), (192.0, -.22), (193.2, .04), (193.7, 0)]
KSM = lambda K_, t: float(np.interp(t, [q[0] for q in K_], [q[1] for q in K_]))
def sm6(K_, t): return sum(KSM(K_, t + o) * w for o, w in ((-.10, .2), (-.05, .2), (0, .2), (.05, .2), (.10, .2)))
def cam6(t, op):
    j, e = since(t); E = math.exp(-max(e, 0) / .13); sg = 1 if j % 2 else -1; z = sm6(ZK, t) * (1 + .11 * E * min(e / .03, 1) + .035 * kick(t, .08)) * (1 + .10 * min(max(e, 0), 1.2) * (1 - inh(t))); sh = shk(t, .10) + np.random.default_rng(int(t * 60) + 9).normal(size=2) * (.05 * E + .10 * ss(193.3, 193.68, t)); hold = min(max(e, 0) / .9, 1)
    roll = sg * (.085 * math.exp(-max(e, 0) / .35) + .02) * (1 - inh(t)) * min((t - 177.2) / .1, 1) + .012 * math.sin(t * 50) * hold + .075 * math.sin(max(e - .22, 0) * 17.6) * ss(.22, .5, e) * (1 - inh(t)) * (1 - ss(193.3, 193.5, t)); c = mouthc(op); hi = 1.15 - .80 * ss(1.38, 1.72, z) - .25 * ss(1.6, 2.4, op); T_ = np.array([c[0] + sg * .10 * E, c[1] + hi + .55 * inh(t), 0.]); x = min(max((t - 177.24) / .16, 0), 1); T_ = T_ * x + np.array([0, 0, 0.]) * (1 - x); return Cam3(T_, 12. / z, sm6(PT, t) * x, sm6(YW, t), roll, 12., sh), z
def face6(R, t, st, maw_=True):
    """→ 镜头、嘴张多大。脸、嘴、站着的人、吐出来的东西、字，按前后画好"""
    op = op6(st); E = env(st, .22); i = 0.; wq = shock6(st); c3, z = cam6(st, op); bk = ANG(t); D = Deep(R, c3); o = c3.p(np.array([*mouthc(op), 0.]))[0]
    gone = lambda k: 1. if st > GONE6.get(k, 1e9) else 0.; n0 = len(R.S); skin(R, t, op, st, gone, E, i); crack(R, st)
    A = np.concatenate(R.S[n0:]); del R.S[n0:]; A[:, 0:2], A[:, 2:4] = warp6(A[:, 0:2], op, i, wq), warp6(A[:, 2:4], op, i, wq)
    if not maw_: m_ = (A[:, 0:2] + A[:, 2:4]) / 2 - MO; A = A[np.linalg.norm(m_, axis=1) > rad6(np.arctan2(m_[:, 1], m_[:, 0]), op) * .93]
    R.S.append(D._map(A, lambda P: np.column_stack([P, np.zeros(len(P))]), .6).astype(np.float32))
    n0 = len(R.S); I = maw(R, t, st, op) if maw_ else (ring(R, lipP(op, .94, t=t), .13 * lipw(op) * 2, RED, 2, .01) or []); A = np.concatenate(R.S[n0:]); del R.S[n0:]; R.S.append(D._map(A, lambda P: np.column_stack([P, np.zeros(len(P))]), .6).astype(np.float32))
    if len(I): R.S.append(D._map(I, lambda P: np.column_stack([P, -1.3 * (1 - np.minimum(np.linalg.norm(P - MO, axis=1) / (rad6(np.arctan2(P[:, 1] - MO[1], P[:, 0] - MO[0]), op) * .87), 1) ** 2)]), .6).astype(np.float32))
    L = []; stand = .0
    for T_, pos, u, s, tr, grp in folk(R, t, op, st) + teeth(R, t, op, E, bk):
        pos = np.asarray(pos, float); pos = warp6(pos, op, i, wq) if grp != 'tooth' else pos; u, s, tr = np.asarray(u, float), np.asarray(s, float), np.asarray(tr, float); e = st - tr; fl = e > 0; u = u / (np.linalg.norm(u, axis=1, keepdims=True) + 1e-9)
        if (~fl).any(): place3(L, c3, T_, np.column_stack([pos, np.zeros(len(pos))])[~fl], u[~fl], s[~fl], stand)
        if fl.any() and e[fl].min() < 1.2:
            q = e[fl]; d = pos[fl] - MO; r = np.linalg.norm(d, axis=1); a = np.arctan2(d[:, 1], d[:, 0]); h = (a * 1.7 + r) % 1; z_ = 1.6 * q + (5 + 5 * h) * q ** 2; r2 = r + 2.2 * q + 5 * q ** 2; p3 = np.column_stack([MO[0] + np.cos(a + .5 * q) * r2, MO[1] + np.sin(a + .5 * q) * r2, z_]); b = np.arctan2(u[fl][:, 1], u[fl][:, 0]) + (5 + 6 * h) * q * np.where(h > .5, 1, -1); place3(L, c3, T_, p3, np.stack([np.cos(b), np.sin(b)], 1), s[fl] * (1 + 2.2 * np.minimum(q, 1)), 0, True)
    jets(R, t, st, c3, op, wq, L); draw3(R, L); return c3, op, o, z
def _cr():
    r = np.random.default_rng(6); O = []
    for k in range(15):
        a = 6.283 * (k + r.uniform(-.3, .3)) / 15; q = [1.0]; b = a; P = []
        for m in range(8): P.append(MO + P2(b) * (rad6(np.array([b]), 0.)[0] + m * .52)); b += r.normal() * .16 / (1 + .3 * m) + (.12 if m % 2 else -.12)
        O.append((np.array(P), r.random()))
    return O
CRK = _cr()
def crack(R, st):
    """“吧”：脸从嘴角裂开"""
    if st < 193.30: return
    for P, o in CRK: x = np.clip((st - 193.30 - .10 * o) / .24, 0, 1); [R.line(P, w, c, 1.25, b=x, jit=.01) for w, c in ((.17, INK), (.09, '#E3122D'))] if x > 0 else None
def words6(R, t, st, c3, op, o, z, last=BOOM):
    """字从嗓子眼冲出来，站住，下一个字一到就被顶飞"""
    rx = (RX0 + .8 * op) * .87; hy = (2 * RY0 + 2.54 * op) * .87; c = np.array([*mouthc(op), .25]); q, d = c3.p(c); sc = c3.f / d
    for j, (ch, a, ln) in enumerate(WD):
        nx = A_[j + 1] if j + 1 < len(WD) else last
        if nx - a > 1.3: nx = min(nx, a + 1.2)
        nx = min([nx] + [q0 + .10 for q0, _ in INH if a < q0]) if ln in (1, 2) and _accent(j) else nx
        if not a - .03 < st < nx + (.06 if j + 1 < len(WD) else .16): continue
        k = st - a; x = np.clip((k + .03) / .085, 0, 1); S = min(2 * rx * 1.02, hy * .88) * sc * (.12 + .88 * x ** 1.5) * (1 + .20 * math.exp(-max(k - .055, 0) / .05) * (k > .055)) * (1 + .09 * min(k, 1)); S = min(S, 7.9); tr = .02 * math.sin(t * 95) * min(k * 3, 1); n = len(MED[ch]); han(R, ch, q[0], max(q[1] + .02, -(4.35 - S * .52)) if S < 8 else q[1], S, 1, '#FFFDF6', rot=c3.roll * -.0 + .07 * math.sin(j * 2.9) + tr, seed=30 + j, wild=1.1, wt=.138 if n < 8 else .116 if n < 12 else .096, keep=True, warp=fling6(st, nx - .055, S, q))
def fling6(t, t0, S, c0):
    k = max(t - t0, 0)
    def f(P, i): a = i * 2.4 + .6; d = np.array([math.cos(a) * 1.7, math.sin(a)]); return (P - c0) * (1 + 9 * k) + c0 + d * (k * 62) ** 1.25 * .5
    return f if k > 0 else None
def tide(R, t, bg):
    """哭：眼泪在底下涨起来"""
    e = t - 177.55
    if e <= 0: return
    y = -4.9 + 2.5 * ss(0, 1.05, e); x = np.linspace(-8.8, 8.8, 60)
    for k, (c, dy, ph, am) in enumerate((('#0A2BC0', .55, 1.9, .34), (BLUE, .0, 0., .30), ('#3F7BFF', -.75, 3.1, .26))):
        w = y + dy + am * np.sin(x * 1.5 + ph + t * (5 + k)) + .16 * np.sin(x * 3.7 - t * 9 + k); R.fill(np.vstack([np.stack([x, w], 1), [(8.8, -5.4), (-8.8, -5.4)]]), c, w=.36, gap=.44, pr=1.3, ov=0, ang=.12 + .1 * k, seed=.2 + k * .1); R.line(np.stack([x, w + .03], 1), .17, INK if k == 0 else '#FFFFFF', 1.25, jit=.015)
        for m in range(5): a = -7 + 3.3 * m + .8 * k + .5 * math.sin(t * 3 + m); R.line(smooth([(a, np.interp(a, x, w) - .32), (a + .5, np.interp(a, x, w) - .16), (a + 1.0, np.interp(a, x, w) - .34)], 4), .11, '#8FB4FF', 1.15)
def xf(R, n0, k, rot, to, piv):
    """n0 以后画的东西：绕 piv 放大 k、转 rot，piv 搬到 to"""
    A = np.concatenate(R.S[n0:]).astype(np.float64); del R.S[n0:]; c, n = math.cos(rot) * k, math.sin(rot) * k
    for q in (0, 2): x, y = A[:, q] - piv[0], A[:, q + 1] - piv[1]; A[:, q], A[:, q + 1] = to[0] + x * c - y * n, to[1] + x * n + y * c
    A[:, 4:8] *= k; m = np.abs(A[:, 0:4]).max(1) < 60; R.S.append(A[m].astype(np.float32))
# (第几个字开始, 谁, 多大, 歪多少, 往哪儿挪)
SG = [(0, None, 1., 0, (0, 0)), (2, 'him', 1., .05, (0, 0)), (4, 'baby', 1.04, -.07, (0, 0)), (6, 'momp', 1., 0, (0, 0)), (8, 'robot', .97, .05, (0, 0)), (10, 'car', 1.04, -.10, (0, 0)), (11, 'till', 1.0, .04, (0, 0)), (12, 'bear', 1.06, -.08, (0, 0)), (13, 'frog', 1.10, .08, (0, -.1)), (14, 'tiger', 1.04, -.03, (0, 0)),
      (15, 'clock', 1.0, .06, (0, .1)), (17, 'bag', 1.04, -.06, (0, 0)), (19, 'school', 1.02, .04, (0, .1)), (20, 'horn', 1.08, -.08, (0, .1)), (21, 'peacock', 1.0, .03, (0, .1)), (22, 'sun', 1.06, -.05, (0, .1)), (24, 'K0', 1.05, .05, (0, .15)), (25, 'K1', 1.10, -.10, (0, .25)), (26, 'K6', 1.10, .08, (0, .25)), (27, 'K4', 1.14, -.07, (0, .3)), (28, 'K13', 1.14, .09, (0, .3)), (29, 'K12', 1.18, -.06, (0, .3)), (30, None, 1., 0, (0, 0))]
ST_ = np.array([A_[q[0]] for q in SG]); LEAD = .055
def opm(t, k):
    """这张嘴张多大"""
    a0 = ST_[k]; n = [a for a in A_ if a0 - 1e-6 <= a <= t + .03]; e0 = t - a0; e = t - n[-1] if n else 0; o = .84 + .42 * math.exp(-max(e, 0) / .15) * min((e + .03) / .05, 1) + .03 * math.sin(t * 71) + .20 * kick(t, .1) * (e > .15); nx = [a for a in A_ if a > a0 + .01 and (k + 1 >= len(SG) or a < ST_[k + 1] - .01)]; o *= 1 - .42 * max([math.exp(-((t - a + .035) / .03) ** 2) for a in nx] or [0]); o *= ss(-.05, .05, e0); i = max([ss(q0, q0 + .17, t) * (1 - ss(q1 - .05, q1 + .02, t)) for q0, q1 in INH] or [0]); return o * (1 - i) + .06 * i
def pose6(t, k):
    """这张脸在屏上：多大、歪多少、挪哪儿"""
    _, _, s0, r0, p0 = SG[k]; j, e = since(t); e0 = t - ST_[k]; sg = 1 if j % 2 else -1; s = s0 * (1 + .10 * math.exp(-max(e, 0) / .10) * (e0 > .06) + .13 * min(max(e0, 0), 1.2) + .07 * kick(t, .08) * (e0 > .1)); ho = ss(.25, .55, e); i = max([ss(q0, q1 - .06, t) * (1 - ss(q1 - .06, q1, t)) for q0, q1 in INH] or [0]); s *= 1 - .16 * i; r = r0 * (1 - .25 * min(e0, 1)) + sg * .045 * math.exp(-max(e, 0) / .25) + .06 * ho * math.sin((e - .25) * 18.4) * (1 - i) + .02 * i * math.sin(t * 90); sh = shk(t, .09) + np.random.default_rng(int(t * 60) + 9).normal(size=2) * .07 * math.exp(-max(e, 0) / .12); return s, r, np.array(p0) + sh + [.12 * ho * math.sin((e - .25) * 18.4), 0]
def ray6(R, t, k, o, bg):
    """一口一圈粗线，从脸后头冲出去"""
    for a, _, pw in RY6:
        e = t - a
        if not 0 <= e < .6 or a < ST_[k] - .3: continue
        r_ = np.random.default_rng(int(a * 100)); n = int(60 * pw); cs = ('#FFFFFF', '#FFE100', MO_.dk(bg, .6), '#FFFFFF') if MO_.W != bg else (RED, '#FFB000', RED, BLUE)
        for i in range(n):
            q = 6.283 * (i + r_.uniform(-.4, .4)) / n; r0 = 2.6 + 22 * e * r_.uniform(.7, 1.3); l = r_.uniform(1.8, 5.5) * min(e / .05, 1) * (1 + 2 * e); w = r_.uniform(.12, .62) * (1 - e / .65); x = np.linspace(0, 1, 9); q_ = q + .05 * np.sin(x * 7 + i); R.line(o + np.stack([np.cos(q_), np.sin(q_)], 1) * (r0 + l * x)[:, None], w * (.35 + x), cs[i % 4], 1.05, taper=.12, seed=i * .13)
def one6(R, t, k):
    """第 k 张脸，画在它自己的位置上 → 嘴的中心、嘴多宽多高（都是屏上的）"""
    n0 = len(R.S); who = SG[k][1]
    if who is None:
        c3, op, o, z = face6(R, t, t); q, d = c3.p(np.array([*mouthc(op), .25])); sc = c3.f / d; tide(R, t, None) if k == 0 else None; return n0, np.array(q), 2 * (RX0 + .8 * op) * .87 * sc, (2 * RY0 + 2.54 * op) * .87 * sc
    M = getattr(MO_, who)(R, opm(t, k), max(t - ST_[k] + .04, 0), t); s, r, p = pose6(t, k); m = M.mean(0) if who == 'momp' else (M.max(0) + M.min(0)) / 2; wh = np.ptp(M, axis=0) * s; c, n = math.cos(r) * s, math.sin(r) * s; xf(R, n0, s, r, p, (0, 0)); return n0, p + np.array([m[0] * c - m[1] * n, m[0] * n + m[1] * c]), wh[0], wh[1]
def bg6(k): return BG6[0][1] if k == 0 else BLUE if k == len(SG) - 1 else MO_.BGS[SG[k][1]]
def wrd(R, t, q, w, h, k):
    """字。站在嘴里，下一个字一到就被顶飞"""
    for j, (ch, a, ln) in enumerate(WD):
        nx = A_[j + 1] if j + 1 < len(WD) else BOOM; nx = min([nx] + [q0 + .06 for q0, _ in INH if a < q0])
        if not a - .03 < t < nx + (.05 if j + 1 < len(WD) else .16): continue
        kk = t - a; x = np.clip((kk + .03) / .085, 0, 1); mm = SG[k][1] == 'momp' and j in (6, 7) or j == 7 and SG[k][1] == 'momp'; top = q[1] + h / 2; lo = max(q[1] - h / 2, -4.5); S = np.clip(min(w * .98, (top - lo) * .86), 3.7, 7.2) if not mm else 4.3; c = np.array([q[0], (top + lo) / 2 - .10 * S * (k > 0)]) if not mm else np.array([(-5.1, .5), (5.2, -.4)][j - 6]); n = len(MED[ch]); S = S * (.12 + .88 * x ** 1.5) * (1 + .20 * math.exp(-max(kk - .055, 0) / .05) * (kk > .055)) * (1 + .08 * min(kk, 1)); tr = .022 * math.sin(t * 95) * min(kk * 3, 1); c[1] = min(max(c[1], -(4.5 - S * .52)), 4.3 - S * .5); f = fling6(t, nx - .05, S, c); han(R, ch, c[0], c[1], S, 1, '#FFFDF6' if not (mm or bgw(k, j)) else RED, rot=.07 * math.sin(j * 2.9) + tr, seed=30 + j, wild=1.1, wt=.138 if n < 8 else .118 if n < 12 else .098, keep=True, warp=f)
def bgw(k, j): return j in (4, 5)                                            # 婴儿嘴里是白纸，字用妈妈那根红线写
def roar6(R, t):
    k = max(int(np.searchsorted(ST_, t + LEAD, 'right')) - 1, 0); e = t - (ST_[k] - LEAD); T_ = .20; bg = bg6(k); mv = k > 0 and e < T_
    if k == 0:
        sky(R, t, BG6); op = op6(t); c3, z = cam6(t, op); o = c3.p(np.array([*mouthc(op), 0.]))[0]; w0 = 1 - ss(177.24, 177.62, t); swirl(R, t, c3, 54, .5, w=w0, r0=4.1 + 5 * (1 - w0)) if w0 > 0 else None; rays(R, t, o, z); n0, q, w, h = one6(R, t, 0); wrd(R, t, q, w, h, 0); return (0, 0, 1, 0), BG6[0][1]
    if mv:                                                                # 钻进上一张嘴里
        x = e / T_; b0 = bg6(k - 1); back(R, b0, 5 + k); n0, q, w, h = one6(R, t, k - 1); g = math.exp(2.5 * x ** 1.5); q1 = q * (1 - x) + np.array([0, -.2]) * x; xf(R, n0, g, .25 * x * (1 if k % 2 else -1), q1, q); y = np.clip(x / .62, 0, 1); en = .06 + .94 * (1 - (1 - y) ** 2.2); en *= 1 + .16 * math.exp(-((x - .72) / .16) ** 2)
        if x > .45: ray6(R, t, k, q1, bg)
        n1, q2, w2, h2 = one6(R, t, k); xf(R, n1, en, -.5 * (1 - y) * (1 if k % 2 else -1), q1 * (1 - y), (0, 0)); R.bg = bg; q3 = q1 * (1 - y) + q2 * en; wrd(R, t, q3, w2, h2, k); return (0, 0, 1, 0), bg
    back(R, bg, 5 + k); R.bg = bg; m0 = len(R.S); n0, q, w, h = one6(R, t, k); A = R.S[m0:]; del R.S[m0:]; ray6(R, t, k, q, bg); suck6(R, t, q); R.S += A; wrd(R, t, q, w, h, k); return (0, 0, 1, 0), bg
def suck6(R, t, o):
    """憋气：风往嘴里收"""
    for q0, q1 in INH:
        if not q0 < t < q1: continue
        x = (t - q0) / (q1 - q0); r_ = np.random.default_rng(int(q0))
        for i in range(60): a = r_.uniform(0, 6.283); y = (x * 1.8 + r_.random()) % 1; rr = 11 * (1 - y * y) + np.linspace(0, 2.6, 12) * (1 - .6 * y); a_ = a + 1.1 * (1 - rr / 11); R.line(o + np.stack([np.cos(a_) * rr, np.sin(a_) * rr], 1), r_.uniform(.06, .24) * min(x * 5, 1), ('#FFFFFF', INK, '#FFFFFF', '#FFE100')[i % 4], 1.05, taper=.4)
# ================= 193.70 脸炸开，里头站着他 =================
# (时刻, 往哪边吼(None=四面), 多大劲)
HIT = [(193.70, None, 1.5), (194.04, 180, 1.), (194.37, 0, 1.1), (194.57, 215, .9), (194.90, -30, 1.), (195.07, 150, .9), (195.40, 20, 1.), (195.74, None, 1.9), (195.92, 200, .9), (196.24, None, 1.), (196.43, 160, .8), (196.77, 10, .9), (197.10, None, 1.7)]
HT = np.array([h[0] for h in HIT]); END6 = 197.44
def lasth(t): j = int(np.searchsorted(HT, t + 1e-6, 'right')) - 1; return j, (t - HT[j] if j >= 0 else 9.)
_CR = None
WHOS = [('kid', i) for i in range(16)] + [('man', i) for i in (0, 1, 2, 3, 5, 6, 8, 9, 10, 12, 13, 15)] + [('big', w) for w in ('robot', 'car', 'till', 'bear', 'frog', 'tiger', 'clock', 'bag', 'school', 'horn', 'peacock', 'sun')]; WHOS = [WHOS[(k * 17 + 3) % len(WHOS)] for k in range(len(WHOS))]
def crowd():
    """一圈人往里挤，他朝哪边吼，哪边的人就飞出去。先算好，每秒 120 格"""
    global _CR
    if _CR is None:
        r_ = np.random.default_rng(21); N = len(WHOS); dt = 1 / 120; T_ = np.arange(BOOM, END6 + .1, dt); a = 6.283 * np.arange(N) / N * 1. + r_.uniform(-.05, .05, N); r = r_.uniform(2.6, 9.5, N); vr = np.zeros(N); va = np.zeros(N); sp = np.zeros(N); th = np.zeros(N); sc = np.full(N, 9.); O = []; hk = list(HIT); hit_ = np.full(N, -9.)
        rt = 3.3 + 1.5 * ((np.arange(N) * .618) % 1) + 1.5 * (np.arange(N) % 2)
        for t in T_:
            while hk and hk[0][0] <= t + dt / 2:
                _, d, p = hk.pop(0); w = np.ones(N) if d is None else np.exp(-((((a - math.radians(d)) + math.pi) % (2 * math.pi) - math.pi) / .85) ** 2); f = p * w * (26 / (1 + .10 * np.maximum(r - 2.5, 0))); vr += f; k = w > .35; va += w * r_.normal(size=N) * 1.1; sp += w * r_.normal(size=N) * 13; hit_[k] = t
            pull = np.where(t < 195.70, 1., 0.); e = t - hit_; q = np.clip((e - .16) / .12, 0, 1); vr += (-pull * q * (r - rt) * 34 - vr * (3.2 + 7.5 * q * pull)) * dt; va += -va * 4 * dt; r = np.maximum(r + vr * dt, 2.45); a = a + (va + .22) * dt; sp += (-sp * (2.2 + 6 * q) - np.sin(th) * 90 * q * pull) * dt; th = th + sp * dt; O.append(np.stack([r, a, th, e], 1))
        _CR = (T_[0], np.array(O, np.float32), N)
    return _CR
ZH = [(193.70, .92), (194.9, 1.0), (195.66, 1.12), (195.80, .80), (196.10, .84), (196.24, 1.75), (196.45, 1.95), (196.95, 2.35), (197.10, 1.0), (197.25, .90), (197.44, .86)]
BG7 = [(193.60, BLUE, .4), (194.90, '#FF2F86', -.6), (195.74, '#0AA5FF', -.3)]
def hero(R, t, o, s, j, e, d, p, spin=0.):
    """他：两下鼓之间缩起来攒劲，鼓一到整个人炸开，朝人堆里吼"""
    nxt = HT[j + 1] if j + 1 < len(HT) else 198.; b = math.exp(-max(e - .05, 0) / .20) * min((e + .02) / .04, 1); b = b if t < 197.10 else max(b, .25); c = 1 - b; ang_ = math.radians(d) if d is not None else math.pi / 2; dx, dy = (math.cos(ang_), math.sin(ang_)) if d is not None else (0, 0); al = 1 if j % 2 else -1
    A = STAND.copy(); A[HEAD] = (0, 1.62); A[CHEST] = (0, .88); A[HIP] = (0, .12); A[[EL, ER]] = [(-.80, .72), (.80, .72)]; A[[HL, HR]] = [(-.42, 1.16), (.42, 1.16)]; A[[KL, KR]] = [(-.52, -.12), (.52, -.12)]; A[[FL, FR]] = [(-.34, -.68), (.34, -.68)]
    B = STAND.copy(); B[HEAD] = (.42 * dx, 2.16 + .10 * dy); B[CHEST] = (.12 * dx, 1.24); B[HIP] = (-.10 * dx, .42); B[[KL, KR]] = [(-.50, -.05), (.50, -.05)]; B[[FL, FR]] = [(-.72, -.68), (.72, -.68)]
    if d is None: B[[EL, ER]] = [(-.92, 1.55), (.92, 1.55)]; B[[HL, HR]] = [(-1.42, 2.15), (1.42, 2.15)]; B[[FL, FR]] = [(-.95, -.55), (.95, -.55)]
    elif dx < 0: B[[EL, ER]] = [(-.75, 1.0), (.95, 1.50)]; B[[HL, HR]] = [(-1.10, .55), (1.45, 1.95)]
    else: B[[EL, ER]] = [(-.95, 1.50), (.75, 1.0)]; B[[HL, HR]] = [(-1.45, 1.95), (1.10, .55)]
    r = A * c + B * b; r[:, 1] += .20 * p * b * (1 if d is None else .4) * (1 - ss(196., 196.2, t) * (1 - ss(197.0, 197.1, t))); tr = np.random.default_rng(int(t * 60)).normal(size=2) * .02 * b; P = pose2(o + tr * s + [0, -.95 * s], (math.sin(.16 * dx * b + .03 * math.sin(t * 9) + spin), math.cos(spin)), s, r)[0]; V = np.zeros((12, 2)); V[HEAD] = np.array([dx, dy if d is not None else 1.]) * 15 * math.exp(-e / .05) * min(s, 1.2)
    kid(R, P, V, HSTY, s, 'scream', (.8 * dx, .4 * dy + .1), .30 + .85 * b, .55 * c * (e > .1) * (nxt - t < .2), 1.15 + .35 * b, stool=False, hs=1.12, sq=-.45 * b + .35 * c, fist='LR' if c > .5 else '', blink=0.); return P
def shards(R, t):
    """那张脸：碎成二十来块，从镜头旁边飞过去"""
    e = t - BOOM; n0 = len(R.S); c3, op, o, z = face6(R, t, BOOM - .015, maw_=False); A = np.concatenate(R.S[n0:]).copy(); del R.S[n0:]; r_ = np.random.default_rng(12); C = np.array([o + P2(6.283 * (k + r_.uniform(-.3, .3)) / m + .3 * i) * rr * r_.uniform(.9, 1.1) for i, (m, rr) in enumerate(((7, 3.3), (10, 5.2), (13, 7.6), (14, 10.5))) for k in range(m)]); mid = (A[:, 0:2] + A[:, 2:4]) / 2; q = ((mid[:, None] - C[None]) ** 2).sum(2).argmin(1)
    w = r_.normal(size=len(C)) * 3.2; v = r_.uniform(.8, 1.4, len(C)); x = e * v; ex = np.maximum(x, 0); g = (1 + 2.6 * ex + 3 * ex ** 2)[q][:, None]; co, si = np.cos(w * ex)[q], np.sin(w * ex)[q]; D_ = C - o; D_ = D_ / np.linalg.norm(D_, axis=1, keepdims=True); pc = (C + D_ * (13 * ex + 26 * ex ** 2)[:, None] + [0, -1] * (4 * ex ** 2)[:, None])[q]
    for k in (0, 2): p = A[:, k:k + 2] - C[q]; A[:, k:k + 2] = pc + np.stack([p[:, 0] * co - p[:, 1] * si, p[:, 0] * si + p[:, 1] * co], 1) * g
    A[:, 4:8] *= g; R.S.append(A[np.argsort(q, kind='stable')].astype(np.float32)); return c3, op, o, z
def yell(R, t, m, s, zc):
    """他嘴里冲出去的声音：朝哪边吼就往哪边喷"""
    for j, (a, d, p) in enumerate(HIT):
        e = t - a
        if not 0 <= e < .55: continue
        r_ = np.random.default_rng(300 + j); n = 64 if d is None else 30
        for i in range(n):
            q = 6.283 * (i + r_.uniform(-.4, .4)) / n if d is None else math.radians(d) + r_.normal() * .42; r0 = (.9 + 26 * e * r_.uniform(.6, 1.3)) * max(zc, 1); l = r_.uniform(1.2, 5.) * min(e / .05, 1) * (1 + 2 * e) * max(zc, 1) ** .5; w = r_.uniform(.10, .60) * p * (1 - e / .6); x = np.linspace(0, 1, 9); q_ = q + .06 * np.sin(x * 8 + i); R.line(m + np.stack([np.cos(q_), np.sin(q_)], 1) * (r0 + l * x)[:, None], w * (.35 + x), ('#FFFFFF', '#FFE100', '#FFFFFF', '#E3122D')[i % 4], 1.05, taper=.12, seed=i * .13)
def headT(R, w, op, bk):
    op = round(op * 4) / 4; return cap(R, ('hd', w, op, bk % 3), lambda: getattr(MO_, w)(R, op, .5, .31 * (bk % 3) + 1.7))
CL6 = [(-5.3, 2.7, 5.0, 1), (5.6, 2.9, 5.6, 3), (-6.2, -.6, 4.0, 4), (6.3, -.7, 3.8, 5), (-4.4, -3.5, 5.4, 6), (4.3, -3.6, 5.0, 7), (.9, 3.9, 3.4, 2)]
def puffs(R, t, o, zc):
    """人吼没了，天开了。他吼一口，云就往外散一散"""
    if t < 195.74: return
    import open5; u = ss(195.74, 196.02, t); g = 1 + .12 * (zc - 1)
    for x, y, w, sd in CL6:
        q = np.array([x, y]); d = q / np.linalg.norm(q); im = sum(p * .95 * (1 - math.exp(-(t - a) / .07)) * math.exp(-(t - a) / .40) for a, _, p in HIT if 195.8 < a < t); c = o * .3 + (q * (2.2 - 1.2 * u) + d * im) * g + [.35 * (t - 196.4), 0]; n0 = len(R.S); open5.cloud(R, w * .62, sd); xf(R, n0, (.95 + .06 * im) * g, .05 * math.sin(t * 9 + sd), c, (0, 0))
def burst6(R, t):
    j, e = lasth(t); a, d, p = HIT[max(j, 0)]; bg = sky(R, t, BG7); zc = sm6(ZH, t) * (1 + .09 * p * math.exp(-e / .10)); sh = shk(t, .12) + np.random.default_rng(int(t * 60) + 5).normal(size=2) * .07 * math.exp(-e / .1); o = np.array([0., -.35 - .9 * max(zc - 1, 0)]) + sh; s = 1.62 * zc; bk = ANG(t); t0, O, N = crowd(); K_ = O[min(max(int((t - t0) * 120), 0), len(O) - 1)]
    puffs(R, t, o, zc); yell(R, t, o + [0, 1.05 * s], s, zc); L = []; bk = ANG(t); od = np.argsort(K_[:, 0])
    for i in od:
        r, an, th, eh = K_[i]; far = (.58 + .11 * max(r - 2.5, 0)) * zc; q = o + np.array([math.cos(an) * r * 1.28, math.sin(an) * r * .95 + .25]) * zc
        if abs(q[0]) > 9 + 2 * far or abs(q[1]) > 5.5 + 2 * far: continue
        inw = -np.array([math.cos(an), math.sin(an)]); b = math.atan2(inw[1], inw[0]) + th; hit = eh < .30; kd, w_ = WHOS[i]
        if kd == 'big': b = math.pi / 2 + th + .12 * math.sin(t * 7 + i); R.S.append(put(headT(R, w_, 1.05 if hit else .35 + .5 * abs(math.sin(t * 9 + i)), bk), q, (math.cos(b), math.sin(b)), .30 * far)); continue
        T_ = person(R, w_, 35 if kd == 'man' else 10, 'scream' if hit else ('grin', 'ha')[i % 2] if kd == 'kid' else 'grin', .9 if hit else (0, .7)[i % 2] * (kd == 'kid'), 3 if hit else (1, 2, 1)[i % 3], bk); f = 1.15 if kd == 'man' else 1.35
        R.S.append(put(T_, q - np.array([math.cos(b), math.sin(b)]) * 1.4 * far * f, (math.cos(b), math.sin(b)), far * f))
    yk = np.clip((t - 197.31) / .13, 0, 1) ** 1.7; o = o * (1 - yk) + np.array([1.72, 1.05]) * yk + [0, -1.5 * math.sin(math.pi * yk) * .5]; s = s * (1 - yk) + .52 * yk; P = hero(R, t, o + [0, .95 * s * (1 - math.cos(math.pi * yk)) * .5], s, j, e, d, p, math.pi * yk)
    if t > 197.20: lasso(R, t, P, s)
    if t < BOOM + .62: c3, op, o_, z = shards(R, t); wrd(R, t, np.asarray(c3.p(np.array([*mouthc(op), .25]))[0]), 9., 9., len(SG) - 1)
    return (0, 0, 1, 0), bg
def lasso(R, t, P, s):
    """人都没了。那根红线甩回来，缠上他的手腕"""
    x = ss(197.20, 197.33, t); h = P[HL]; w = h + (np.array([-9.5, -3.4]) - h) * np.linspace(1, 0, 40)[:, None]; k = np.linspace(0, 1, 40); w[:, 1] += (np.sin(k * 11 - t * 38) * 1.0 * (1 - ss(197.29, 197.40, t)) + 0.) * np.sin(np.pi * k); m = max(int(40 * x), 2); R.line(w[:m], .13, RED, 1.25)
    if x >= 1: ring(R, ell(h, .20 * s, .13 * s, n=16), .10, RED, 2, .01)
def climax6(R, t): return roar6(R, t) if t < BOOM else burst6(R, t)
