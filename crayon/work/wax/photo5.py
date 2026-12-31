# -*- coding: utf-8 -*-
"""47.95–65.8 秒。合影。
47.95 他把手上的玩具一个一个抛出去，抛一个，来一个“朋友”，每人举一个字，站成一排合影，他站正中，两条胳膊搭着两边的人，笑得最开心。
52.22 咔嚓。照片落在白纸上。往后每两拍又压上来一张，每张少一个人、少一个字；他每张都是同一个姿势、同一个笑。最后一张只剩他，两条胳膊架在空气上。
57.34 一群彩色的脑袋凑过来看这张照片，手指头戳他。他先把线藏到背后，又老老实实举出来。
61.36 镜头钻进他的手，沿着线，越过照片的白边，到没画过的白纸上，一直走到妈妈。"""
from lib import *; from act import *; from o2 import TOYS, TH_, TB, arm; from p1 import hermite
from open5 import PAP, behind
C7, C8, C9 = ([c[1] for c in CH(i)] for i in (7, 8, 9))
XM, YM, SM = -.95, -4.0, 1.40; TS5 = .72
PAL5 = [(0, -6.85, -3.95, 1.24), (1, -4.95, -4.05, 1.13), (2, -3.02, -3.95, 1.25), (4, 1.12, -4.0, 1.19), (3, 3.02, -4.08, 1.12), (5, 4.88, -3.96, 1.24), (13, 6.78, -4.04, 1.17)]      # 谁、站哪、多大：三个字、主角、四个字
W7 = [char for char, _, _ in CH(7)]; HD7 = 'LRLRLRR'
# ---------- 一批笔画：裁、转、挪 ----------
def pull(R, n0): A = R.S[n0:]; del R.S[n0:]; return np.concatenate(A) if A else np.zeros((0, 16), np.float32)
def clip(A, x0=-8., x1=8., y0=-4.5, y1=4.5):
    """线段裁进方框"""
    p, d = A[:, 0:2].astype(float), (A[:, 2:4] - A[:, 0:2]).astype(float); a, b = np.zeros(len(A)), np.ones(len(A))
    for i, (lo, hi) in enumerate(((x0, x1), (y0, y1))):
        fl = np.abs(d[:, i]) < 1e-9; q = np.where(fl, 1., d[:, i]); u, v = (lo - p[:, i]) / q, (hi - p[:, i]) / q; ins = (p[:, i] >= lo) & (p[:, i] <= hi); a = np.maximum(a, np.where(fl, np.where(ins, 0., 2.), np.minimum(u, v))); b = np.minimum(b, np.where(fl, 1., np.maximum(u, v)))
    k = a < b; B = A[k].copy(); p, d, a, b = p[k], d[k], a[k][:, None], b[k][:, None]; B[:, 0:2], B[:, 2:4] = p + d * a, p + d * b
    for m in (4, 6): u, v = A[k, m:m + 1], A[k, m + 1:m + 2]; B[:, m:m + 1], B[:, m + 1:m + 2] = u + (v - u) * a, u + (v - u) * b
    return B
def xf(A, s=1., r=0., x=0., y=0.):
    B = A.copy(); c, n = math.cos(r) * s, math.sin(r) * s; M = np.array([[c, n], [-n, c]], np.float32); B[:, 0:2] = A[:, 0:2] @ M + np.array([x, y], np.float32); B[:, 2:4] = A[:, 2:4] @ M + np.array([x, y], np.float32); B[:, 4:8] = A[:, 4:8] * s; return B
def T5(p, T): s, r, x, y = T; c, n = math.cos(r) * s, math.sin(r) * s; return np.asarray(p, float) @ np.array([[c, n], [-n, c]]) + [x, y]
# ---------- 人 ----------
def sign(R, c, a, s, ch, seed=1, back=False):
    """举着的一张纸，纸上一个字"""
    u = np.array([-math.sin(a), math.cos(a)]); v = np.array([u[1], -u[0]]); at = lambda x, y: np.asarray(c, float) + (v * x + u * y) * s; h = .56; q = np.array([at(-h, -h), at(h, -h * 1.04), at(h * 1.02, h), at(-h, h * 1.02)]); R.fill(q, '#FFFFFF', w=.16 * s, gap=.45, pr=1.25, ov=0, ang=.6 + a); R.fill(q, '#FFFFFF', w=.15 * s, gap=.5, pr=1.2, ov=0, ang=-.7 + a); ring(R, np.vstack([np.linspace(q[i], q[(i + 1) % 4], 5)[:-1] for i in range(4)]), .075 * s, INK, 2, .012 * s)
    if not back: han(R, ch, *at(0, -.01), .88 * s, 1, INK, rot=a, seed=seed, wild=.8, wt=.125, keep=True)
def hat(R, P, s, T, k, t=0., lift=0.):
    """玩具顶在头上"""
    u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-6); b = P[HEAD] + u * (.60 * 1.06 * T['hd'][1] * s + TB[k] * TS5 * .92 + lift); toy(R, TOYS[k], b[0], b[1], math.atan2(u[1], u[0]) - math.pi / 2 + .06 * math.sin(k * 2.4), TS5, t)
def stub5(R, p, d, s, n=1.):
    """手里攥着的一截红线头"""
    p, d = np.asarray(p, float), np.asarray(d, float); d = d / np.linalg.norm(d); v = np.array([-d[1], d[0]]); x = np.linspace(0, 1, 14)[:, None]; R.line(p + d * x * .62 * s * n + v * np.sin(x * 7) * .10 * s + np.array([0, -1.]) * x * x * .34 * s, .115 * s, RED, 1.25, seed=.31)
def pal(R, j, t, x, y, s, r=None, mood='grin', lk=(0, 0), gp=0., toyk=None, back=False, card=1., ca=0., turn=None, sq=0., V=None, extra=None):
    """合影里的一个人：一只手把字举在胸前，一只手背在身后"""
    i = PAL5[j][0]; hd = HD7[j]; r = behind(STAND, hd) if r is None else r; ho, eo, g = (HR, ER, 1) if hd == 'L' else (HL, EL, -1); cc = np.array([.02 * g, .66])
    if not back: r[ho] = cc + [g * .56, -.18]; r[eo] = [g * .86, .62]
    P = put(r, (x, y + .68 * s), (0, 1), s); kid(R, P, np.zeros((12, 2)) if V is None else V, STY[i], s, mood, lk, gp, 0, 1.12, stool=False, hs=1.08, hide='' if back else hd, back=back, turn=turn, blink=False, sq=sq)
    if back:                                                               # 转身走了：从背后看得见那只手里攥着什么
        h = P[HL if hd == 'L' else HR]; e = np.array([-g * .5, 1.]); stub5(R, h, (-g * .5, -.9), s); knuck(R, h, e, s, .085 * s, STY[i][2], INK); sign(R, P[ho] + [0, .04], ca, s * .92, W7[j], j + 1, back=True)
    elif card > 0: o = np.array([x, y + .68 * s]) + cc * s; sign(R, o, ca, s * 1.12 * card, W7[j], j + 1); knuck(R, o + np.array([g * .56 * card, -.20]) * s, (-g, .25), s, .085 * s, STY[i][2], INK, .9)
    if toyk is not None: hat(R, P, s, who_(STY[i]), toyk, t)
    return P
HUG = STAND.copy(); HUG[[HL, HR]] = [(-1.74, 1.02), (1.72, .98)]; HUG[[EL, ER]] = [(-.98, 1.36), (.98, 1.34)]; HUG[HEAD] = [0, 1.98]
def me5(R, r, x=XM, y=YM, s=SM, mood='grin', lk=(0, 0), gp=0., drum=True, t=0., fist='L', blink=False, eye=1.3, hide='', V=None, hands=True, sq=0.):
    P = put(r, (x, y + .68 * s), (0, 1), s); kid(R, P, np.zeros((12, 2)) if V is None else V, HSTY, s, mood, lk, gp, 0, eye, stool=False, hs=1.1, fist=fist, blink=blink, hide=hide, sq=sq); hat(R, P, s, ME_, 0, t) if drum else None; return P
def paws(R, P, s, L=True, R_=True):
    """搭在别人肩膀上的手，画在人前头"""
    for on, h, e, f in ((L, HL, EL, 1), (R_, HR, ER, 0)):
        if on: d = np.array([(-.25 if h == HL else .25), -1.]); knuck(R, P[h], d, s, .085 * s, HSTY[2], HSTY[5]) if f else fingers(R, P[h], d, s, .085 * s, HSTY[2], ink=HSTY[5])
def cordL(R, h, t=0., wob=0.):
    """照片里头的那截线：从他手里垂下来，贴着地出左边"""
    q = smooth(np.array([h, h + [-.12, -1.3], h + [-.75, -2.55], [-5.4, -4.12], [-6.9, -4.0], [-8.3, -4.15]]), 9); R.line(q, .155, RED, 1.25, seed=.31, h=1.2, jit=.006); return q[-1]
# ---------- 47.95–52.2 抛一个玩具，来一个朋友 ----------
def toss(j, t):
    """第 j 个玩具（从最上头抛起）：0 还在他手上 … 1 到了那人头上"""
    return min(max((t - C7[j] + .34) / .38, 0), 1)
def cam_a(t):
    q = ss(48.3, 50.9, t); k = kick(t, .08) + .6 * snare(t, .06); z = (.70 + .30 * q) * (1 + .018 * k); s = shake(R_, t, .03, z) if R_ else np.zeros(2); return (XM * (1 - q) + s[0], 1.25 * (1 - q) + s[1], z, 0.)
R_ = None
def crowd(R, t, stillt=False):
    """一排人。最后一格就是第一张照片"""
    cheese = snap(t - 51.90, 3.6, .5) if t > 51.9 else 0.; W = [toss(j, t) for j in range(7)]; n = sum(w > 0 for w in W); last = max([q for q in C7 if q < t - .02] or [0]); nudge = lambda x: .16 * math.exp(-(t - last) / .10) * math.sin((t - last) * 26) * np.sign(x - XM) if last else 0.
    order = [0, 1, 6, 5, 4, 2, 3]
    def one(j):
        i, x, y, s = PAL5[j]; q = C7[j]; e = t - q; sd = -1 if j < 3 else 1
        if e < -.46: return
        u = out(q - .46, q - .02, t, 2.0); xx = x + sd * 10.5 * (1 - u) + nudge(x) * (e > .1) + sd * (-.35) * math.exp(-max(e, 0) / .10) * math.sin(max(e, 0) * 24) * (e > 0); hd = HD7[j]
        if e < -.03: r = gait((1 - u) * -3.1 + j * .3, g=0., **RUN) * [-sd, 1]; r = behind(r, hd); mood, gp, lk, tn = 'grin', .55, (-sd * .9, .2), -.7 * sd
        else:
            b = math.exp(-max(e, 0) / .09) * math.cos(max(e, 0) * 26); r = behind(STAND + idle(t, j) * .7, hd); r[HEAD, 1] -= .34 * max(b, 0) * (e < .3); r[CHEST, 1] -= .18 * max(b, 0) * (e < .3); r[HEAD, 0] += .10 * math.sin(t * 8.5 + j * 1.7) * (t < 51.9) - (.12 * sd * (abs(x) > 4)); mood, gp = 'grin', .5 * snare(t, .16) * ((j + int(t / BEAT)) % 2) * (t < 51.8); lk = ((XM - x) / 7, .3) if t < 51.85 else (0, 0); tn = None if t < 51.85 else -.12 * sd
        r[HEAD, 1] += .07 * cheese; pal(R, j, t, xx, y + (.10 * abs(math.sin(t * 9 + j)) if e < -.03 else 0), s, r, mood, lk, gp, 7 - j if W[j] >= 1 else None, card=1 + .75 * math.exp(-max(e + .02, 0) / .09) if e > -.1 else 1.2, ca=(.06, -.05, .04, -.06, .05, -.04, .07)[j] + .25 * math.exp(-max(e, 0) / .10) * math.sin(max(e, 0) * 24), turn=tn)
    m_ = len(R.S); R.S.append(np.zeros((0, 16), np.float32))
    for j in order[:5]: one(j)
    # 他：先是双手托着一摞，抛一个，往那边歪一下
    a = next((j for j in range(7) if 0 < W[j] < 1), None); hold = STAND.copy(); hold[[HL, HR]] = [(-.55, 2.78), (.55, 2.78)]; hold[[EL, ER]] = [(-1.0, 1.85), (1.0, 1.85)]; tl = 0.
    for j in range(7): e = t - C7[j] + .34; sd = -1 if j < 3 else 1; tl += sd * (-.5 * ss(-.14, 0, e) + 1.5 * ss(0, .07, e)) * (1 - ss(.10, .34, e)) if -.14 < e < .5 else 0
    hold[[HL, HR, HEAD, EL, ER], 0] += np.array([.34, .34, .16, .22, .22]) * tl; hold[CHEST, 0] += .08 * tl; dp = sum(.22 * math.exp(-(t - C7[j] + .26) / .07) for j in range(7) if t > C7[j] - .26); hold[[HL, HR, HEAD, EL, ER, CHEST], 1] -= np.array([1, 1, .7, .8, .8, .4]) * min(dp, .4)
    h2 = keyed(t, [(47.9, hold), (51.62, HUG)], 4.0, .5) + idle(t) * .4 * (t < 52); h2[HEAD, 1] += .06 * cheese; look = (0, .8) if a is None else ((-1 if a < 3 else 1) * .9, .5); look = look if t < 51.62 else ((-.8, 0) if t < 51.75 else (.8, 0)) if t < 51.88 else (0, 0); drop = 1 - snap(t - 51.66, 4.2, .45) if t > 51.66 else 1.; P = me5(R, h2, lk=look, gp=.5 * (dp > .05) if t < 51.6 else 0., drum=False, t=t)
    n1 = len(R.S)                                                           # 线在所有人后头
    if t < 51.62: q = P[HL]; R.line(smooth([q, q + [-.55, -1.5], q + [-1.0, -3.6], [XM - 2.6, -4.02], [XM - 5., -4.2], [-14, -3.9]], 9), .155, RED, 1.25, seed=.31, h=1.2, jit=.006)
    else: cordL(R, P[HL])
    R.S[m_] = np.concatenate(R.S[n1:]); del R.S[n1:]
    for j in order[5:]: one(j)
    if t > 51.62: paws(R, P, SM)
    hb = (P[HL] + P[HR]) / 2 if t < 51.62 else None; hy = YM + (.68 + 2.78) * SM - .22 * SM * min(dp, .4); hx = XM + .34 * SM * tl; b = 0.
    if t > 51.66: base0, top0 = np.array([XM, YM + (.68 + 2.78) * SM]), None; hat(R, P, SM, ME_, 0, t, lift=1.15 * max(drop, 0))
    for m in range(8):
        w = W[7 - m] if m > 0 else 0.; y0 = hy + b + TB[m] * TS5; b += TH_[m] * TS5 * .98; q = (y0 - hy) / 7; xx = hx + tl * .55 * q * 1.6 + (.05 + .03 * abs(tl)) * math.sin(t * 9 - m * .8) * q * 3
        if m == 0 and t > 51.66: continue
        if w <= 0: toy(R, TOYS[m], xx, y0 + .06, .12 * math.sin(m * 2.4) + .03 * math.sin(t * 13 + m) - tl * .1 * q, TS5, t)
        elif w < 1:                                                        # 飞过去
            j = 7 - m; i, x, y, s = PAL5[j]; to = np.array([x, y + (.68 + 2.0 + .66) * s + TB[m] * TS5 * .9]); f = w; p = np.array([xx, y0]) * (1 - f) + to * f + np.array([0, 1.7 * 4 * f * (1 - f)]); toy(R, TOYS[m], *p, (-1 if j < 3 else 1) * -6.28 * f, TS5, t)
    for j in range(7): e = t - C7[j]; crumbs(R, np.array([PAL5[j][1], PAL5[j][2] + .2]), e, 1.7, '#FFFFFF', j) if 0 < e < .4 else None
# ---------- 照片 ----------
COL8 = ['#FFD400', '#00C2B8', '#FF5FA8', '#FF8A1F', '#8EE000', '#22A8FF', '#B08CFF', '#FFD400']; SHOT = [52.216 + BEAT * 2 * k for k in range(8)]; LEAVE = [6, 5, 4, 3, 2, 1, 0]
TP5 = [(0., -.02, 0., 0.), (1., .070, .45, -.25), (1., -.085, -.55, .30), (1., .050, .40, .35), (1., -.055, -.45, -.30), (1., .090, .60, .10), (1., -.065, -.30, .25), (1., .020, 0., 0.)]; TP5[0] = (1., -.022, 0., 0.)
BX5 = (8.62, 5.10, 6.05)                                                    # 白边：左右、上、下
def frame5(R):
    """白边"""
    x, y1, y0 = BX5; g = .08
    for a, b, c, d in ((-x, -8, -y0, y1), (8, x, -y0, y1), (-x, x, 4.5, y1), (-x, x, -y0, -4.5)): q = np.array([(a, c), (b, c), (b, d), (a, d)]); R.fill(q, '#FFFFFF', w=.34, gap=.45, pr=1.25, ov=0, ang=.05 if d - c < 3 else 1.55, seed=.4); R.fill(q, '#FFFFFF', w=.30, gap=.5, pr=1.2, ov=0, ang=.7, seed=.6)
    for q, w in (([(-x, -y0), (x, -y0), (x, y1), (-x, y1), (-x, -y0)], .085), ([(-8, -4.5), (8, -4.5), (8, 4.5), (-8, 4.5), (-8, -4.5)], .06)): R.line(np.vstack([np.linspace(q[i], q[i + 1], 12)[:-1] for i in range(4)] + [np.array(q[-1:])]), w, INK, 1.1, jit=.012, seed=.2)
def ground5(R, c): q = [(-8.1, -4.6), (8.1, -4.6), (8.1, 4.6), (-8.1, 4.6)]; R.fill(q, c, w=1.0, gap=.5, pr=1.1, ang=.5, seed=.3); R.fill(q, c, w=.9, gap=.55, pr=1.1, ang=-.8, seed=.7)
def scene_p(R, p):
    """第 p 张：谁还在，谁正走出去"""
    if p == 0: crowd(R, 52.20); return
    gone = LEAVE[:p - 1]; lv = LEAVE[p - 1]; rs = np.random.default_rng(p * 7 + 2); stay = [j for j in range(7) if j not in gone and j != lv]; order = [j for j in (0, 1, 6, 5, 4) if j in stay]; P = None
    def st(j):
        i, x, y, s = PAL5[j]; r = behind(STAND, HD7[j]); a = rs.uniform(-1, 1); aw = min(p / 5, 1.); r[HEAD] += [.10 * a + .10 * aw, -.05 * aw]; r[CHEST, 0] += .05 * a; pal(R, j, 0, x + .10 * a, y, s, r, 'grin' if p < 3 or rs.random() < .4 else 'flat', (.95 * aw, .1) if p >= 2 else (0, 0), .35 * (rs.random() < .3) * (p < 4), 7 - j, card=1, ca=.10 * a - .10 * aw, turn=.5 * aw)
    cordL(R, put(HUG, (XM, YM + .68 * SM), (0, 1), SM)[HL])
    for j in order: st(j)
    P = me5(R, HUG, drum=p < 7); [st(j) for j in (2, 3) if j in stay]; paws(R, P, SM); leave5(R, lv, 7.35 if p < 7 else 6.9, p)
def leave5(R, j, x, p, ph=.12):
    i, _, y, s = PAL5[j]; hd = HD7[j]; r = gait(ph + p * .13, g=0., A=.5, lift=.3); r = behind(r, hd); g = -1 if hd == 'L' else 1; ho, eo = (HR, ER) if hd == 'L' else (HL, EL); r[ho] = [-g * .72, .05]; r[eo] = [-g * .74, .62]; r[HL if hd == 'L' else HR] = [-g * .02, .52]; pal(R, j, 0, x, y, s, r, toyk=7 - j, back=True, ca=.5 * g)
_PC = {}
def print5(R, p):
    """第 p 张照片（印好的，不再抖）"""
    if p not in _PC: n0 = len(R.S); q, R.rng, now, bg = R.rng, np.random.default_rng(90 + p), getattr(R, 'now', None), getattr(R, 'bg', None); R.now = None; R.bg = COL8[p]; ground5(R, COL8[p]); scene_p(R, p); A = clip(pull(R, n0)); frame5(R); B = pull(R, n0); _PC[p] = np.concatenate([A, B]); R.rng, R.now, R.bg = q, now, bg
    return _PC[p]
def shade5(R, T, k=1.):
    x, y1, y0 = BX5; q = T5(np.array([(-x, -y0), (x, -y0), (x, y1), (-x, y1)]), T) + np.array([.28, -.34]) * k; R.fill(q, '#D5DAEA', w=.7, gap=.5, pr=1., ov=.05, ang=.4, seed=.5)
def flash5(R, T, a, k=1.):
    """闪光：照片先是白的，再显出来。只在照片里，慢慢退，不刺眼"""
    if a <= .02: return
    q = T5(np.array([(-8.1, -4.6), (8.1, -4.6), (8.1, 4.6), (-8.1, 4.6)]), T); R.fill(q, '#FFFFFF', w=1.1 * T[0], gap=.42, pr=1.2, ov=0, ang=.9, seed=.4, op=a)
# ---------- 桌上的线 ----------
EX5 = np.array([-8.3, -4.15]); WAY = np.array([[-11.6, -5.6], [-14.6, -8.6], [-12.6, -12.6], [-6.6, -13.6], [-.6, -11.4], [4.6, -10.6], [9.4, -13.4], [15.4, -14.8], [21.0, -12.2], [26.2, -12.6], [30.8, -15.2], [35.6, -14.4], [38.6, -15.0]]); MOMP5 = WAY[-1]; MOMS5 = .84
def table_line(R, a, t):
    q = smooth(np.vstack([[a], [a + (WAY[0] - a) * .45 + [0, .25]], WAY]), 12); R.line(q, .155, RED, 1.25, seed=.31, h=1.2, jit=.005); return q
# ---------- 57.3 以后：最后这张活过来 ----------
def me7(t):
    """他：→ 姿势、表情、看哪、嘴、哪只手在背后"""
    drop = STAND.copy(); drop[[HL, HR]] = [(-.66, .02), (.66, .02)]; drop[HEAD] = [0, 1.95]
    look = drop.copy(); look[HL] = [-.80, 1.05]; look[EL] = [-.92, .55]; look[HEAD] = [-.06, 1.90]
    hid = STAND.copy(); hid[HL] = [.02, .56]; hid[EL] = [-.74, .72]; hid[HR] = [.10, .50]; hid[ER] = [.76, .70]; hid[HEAD] = [0, 1.86]; hid[CHEST] = [0, 1.08]
    show = STAND.copy(); show[HL] = [-.52, 2.95]; show[EL] = [-.86, 1.95]; show[HEAD] = [.14, 1.93]; show[HR] = [.62, .06]; show[HIP] += [-.05, .05]
    r = keyed(t, [(57.0, HUG), (57.72, drop), (58.28, look), (58.66, hid), (60.64, show)], 3.6, .5) + idle(t) * .5 * ss(57.6, 58, t); f = sum(math.exp(-(t - q) / .10) * (t > q) for q in C8[3:]); r[HEAD, 1] -= .20 * min(f, 1); r[CHEST, 1] -= .10 * min(f, 1); r += np.random.default_rng(int(t * 20)).normal(size=(12, 2)) * .018 * ss(58.9, 59.6, t) * (1 - ss(60.5, 60.62, t))
    if t < 57.40: return r, 'grin', (0, 0), 0., ''
    if t < 58.62: return r, 'flat', (-.95, .15) if t < 58.0 else (.95, .15) if t < 58.36 else (-.6, -.5), .32 * math.exp(-(t - 57.4) / .16), ''
    if t < 60.62: g = 58.95 < t; return r, 'grin' if g else 'flat', (.9 * math.sin((t - 58.7) * 5.2), .25), 0., 'LR'
    return r, 'flat', (-.55, .95), 0., ''
def alive5(R, t):
    """那张照片里头。→ 他的手在哪"""
    n0 = len(R.S); ground5(R, COL8[7]); R.bg = COL8[7]; r, md, lk, gp, hd = me7(t); leave5(R, 0, 6.9 + 3.2 * ss(57.02, 57.62, t), 7, (t - 56.99) * 1.5) if t < 57.62 else None; behind_ = 58.66 < t < 60.66
    P0 = put(r, (XM, YM + .68 * SM), (0, 1), SM); h = P0[HL].copy()
    if behind_: q = smooth(np.array([[XM - .35, YM + 1.62], [XM - 1.0, YM + .75], [XM - 2.1, -4.05], [-5.4, -4.18], [-6.9, -4.05], [-8.3, -4.15]]), 9); R.line(q, .155, RED, 1.25, seed=.31, h=1.2, jit=.006)
    P = me5(R, r, mood=md, lk=lk, gp=gp, drum=False, t=t, hide=hd, eye=1.35, fist='L', blink=58.04 < t < 58.10 or 59.30 < t < 59.36)
    if t < 57.6: paws(R, P, SM)
    if not behind_: q = smooth(np.array([h, h + [-.25 - .5 * ss(60.6, 60.9, t), -1.3], h * [1, 0] + [-1.5 - .4 * ss(60.6, 60.9, t), (h[1] - 4.1) / 2 - .6], [-5.6, -4.0], [-6.9, -4.05], [-8.3, -4.15]]), 9); R.line(q, .155, RED, 1.25, seed=.31, h=1.2, jit=.006); knuck(R, h, h - P[EL], SM, .085 * SM, HSTY[2], HSTY[5])
    A = clip(pull(R, n0)); frame5(R); return np.concatenate([A, pull(R, n0)]), h
HEADS5 = [(57.34, 0, (-7.35, 1.35), (.24, 1), 2.12), (57.40, 13, (7.10, -1.70), (-.20, 1), 2.05), (58.26, 7, (7.05, 1.95), (-.22, 1), 1.95), (58.30, 6, (-7.10, -1.85), (.20, 1), 2.02), (58.62, 9, (-3.4, -4.35), (.10, 1), 2.1), (58.66, 10, (3.4, -4.40), (-.12, 1), 2.15)]
def heads5(R, t, cam):
    from who4 import bigface; x, y, z, _ = cam; off = ss(61.20, 61.50, t)
    for m, (q, i, p, d, s) in sorted(enumerate(HEADS5), key=lambda z: -z[1][2][1]):
        e = t - q
        if e <= 0 or off >= 1: continue
        p = np.array(p); u = p / np.linalg.norm(p); k = snap(e, 3.4, .5); w = p + u * (5.6 * (1 - k) + 6 * off - .30 * ss(59.4, 60.6, t) + 1.0 * ss(60.75, 61.15, t)) + [0, .07 * math.sin(t * 5.5 + m * 2)]; g = max([math.exp(-(t - c) / .20) for c in C8 if t > c] or [0]); bigface(R, t, i, w / z + [x, y], np.array(d) + [.04 * math.sin(t * 4 + m), 0], s / z, 'grin' if m % 3 != 1 else 'flat', (-np.sign(p[0]) * .85, -.35 if p[1] > 0 else .25), .75 * g * ((m + (g > .6)) % 2), 1, turn=-.4 * np.sign(p[0]))
def pokes5(R, t, cam, to):
    x, y, z, _ = cam
    for m, (q, i, a, L) in enumerate(((C8[3], 13, .165, 10.5), (C8[4], 0, math.pi - .165, 10.5), (C8[5], 8, -math.pi / 2 + .06, 6.0))):
        e = t - q + .06
        if e <= 0 or t > 60.95: continue
        d = P2(a); f = out(0, .10, e, 2.4) - 1.25 * ss(60.60, 60.85, t); w = .36 / z; tip = np.asarray(to) + d * (1.95 + .16 * math.sin(t * 9 + m) + .55 * math.exp(-max(e - .10, 0) / .07) * math.cos(max(e - .1, 0) * 26) * (e > .1)) + d * (1 - f) * L / z; arm(R, tip + d * L / z, tip, STY[i][0], STY[i][2], w, True, t, k=1.5 / z)
# ---------- 镜头 ----------
def ways(h): return smooth(np.vstack([np.array([h, h + [-.75, -1.3], [h[0] - 1.9, (h[1] - 4.1) / 2 - .6], [-5.6, -4.0], [-6.9, -4.05], [-8.3, -4.15]]) @ np.array([[math.cos(.02), math.sin(.02)], [-math.sin(.02), math.cos(.02)]]), WAY]), 12)
_h5 = np.array([XM - .52 * SM, YM + (.68 + 2.95) * SM]); PATH5 = ways(_h5); _p5 = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(PATH5, axis=0), axis=1))]); at5 = lambda s: np.array([np.interp(s, _p5, PATH5[:, i]) for i in (0, 1)]); LEN5 = _p5[-1]
CU5 = [(61.30, 0.), (61.66, 1.0), (61.95, 6.4), (62.18, 9.6), (62.42, 16.4), (62.85, 25.6), (63.40, 34.), (64.0, 43.), (64.7, 53.), (65.35, LEN5), (65.8, LEN5)]
def prog(t): return float(np.clip(hermite([(a, b) for a, b in CU5], t)[0], 0, LEN5))
WP5 = [(CH(9)[3][0], 62.24, 1, 2.35), (CH(9)[4][0], 62.58, 1, 2.7), (CH(9)[5][0], 63.05, 1, 2.8), (CH(9)[6][0], 63.80, -1, 3.4)]      # 字挂在线边上：镜头到的时候正好在那儿
def cam_b(t):
    """照片落在桌上以后"""
    k = kick(t, .07) + .6 * snare(t, .05); z = 1 + (.605 - 1) * out(52.216, 52.62, t, 3) + .075 * ss(53, 57, t) + .07 * ss(58.8, 60.5, t); hit = sum(math.exp(-(t - q) / .06) for q in SHOT[1:] if q <= t < q + .4); s = np.random.default_rng(int(t * 60)).normal(size=2) * (.05 * hit + .012 * k) / z; c = np.array([0., -.35]) * out(52.216, 52.62, t, 3) + np.array([-.5, -.25]) * ss(58.8, 60.5, t); ro = .035 * math.sin((t - 52.2) * .9) * ss(52.3, 53., t) * (1 - ss(56.6, 57.3, t))
    q = ss(60.72, 61.50, t); h = T5(_h5, TP5[7]); z = z * (1 - q) + 1.62 * q; c = c * (1 - q) + (h + [1.1, .15]) * q
    if t > 61.30: f = ss(61.50, 61.92, t); p = at5(min(prog(t) + 1.3 * f, LEN5)); z = z * (1 - f) + 1.12 * f; c = c * (1 - f) + p * f; e = ss(64.85, 65.55, t); z = z * (1 - e) + Z_T * e; c = c * (1 - e) + (MOMP5 + C_T) * e
    return (c[0] + s[0], c[1] + s[1], z, ro)
Z_T, C_T = .80, np.array([-4.0, 1.85])                                       # 到妈妈那儿停在哪（拔河从这个画面接）
def photo5(R, t):
    global R_
    if t < 52.216:
        R_ = R; cam = cam_a(t); bg = page(R, [(47.95, '#FFD400', -.3)], t, cam, '#FF2F86'); crowd(R, t); return cam, '#FFD400' if t > 48.74 else bg
    cam = cam_b(t); R.bg = PAP; page(R, [], t, cam, PAP); n = max(sum(t >= q for q in SHOT) - 1, 0); far = t > 62.2
    if not far:
        for p in range(max(n - 4, 0), n + 1):
            e = t - SHOT[p]; T = TP5[p]
            if p == 0: q = out(52.216, 52.55, t, 3); T = (1., T[1] * q, T[2], T[3])
            else: k = 1 + .55 * max(1 - e / .085, 0) ** 1.5 + .035 * math.exp(-max(e - .085, 0) / .05) * math.sin(max(e - .085, 0) * 60); T = (k, T[1] + .16 * max(1 - e / .085, 0) * (1 if p % 2 else -1), T[2], T[3] + 1.6 * max(1 - e / .085, 0))
            shade5(R, T, 1 + 5 * max(1 - e / .085, 0) * (p > 0))
            if p == 7 and t > 57.0: A, hh = alive5(R, t); R.S.append(xf(A, *T).astype(np.float32))
            else: R.S.append(xf(print5(R, p), *T).astype(np.float32))
            if p == n: flash5(R, T, (.95 if p == 0 else .72) * max(1 - e / (.24 if p == 0 else .13), 0) ** 1.4)
    a = T5(EX5, TP5[n]) if n or t > 52.5 else T5(EX5, (1., TP5[0][1] * out(52.216, 52.55, t, 3), 0, 0)); a = a + [0, .5 * math.exp(-(t - SHOT[n]) / .06) * math.cos((t - SHOT[n]) * 40)] if t < 57.3 else a; table_line(R, a, t)
    # 围观 被围观：直接写在照片的天上
    if C8[0] - .05 < t < 60.75:
        up = 9 * ss(60.42, 60.74, t) ** 2; X = (-4.75, -3.0, -1.25, 1.45, 3.2, 4.95)
        for j, (ch, q, b) in enumerate(CH(8)):
            if t < q - .02: continue
            k = t - q; p = T5((X[j], 2.80 + .12 * math.sin(j * 2.1) + up), TP5[7]); han(R, ch, *p, 2.15 * (1 + .30 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), INK, rot=.09 * math.sin(j * 2.6 + 1), seed=3, wild=.8, wt=.115, keep=True)
    if C9[0] - .05 < t < 62.3:
        for j in range(3):
            ch, q, b = CH(9)[j]
            if t < q - .02: continue
            k = t - q; p = T5((-.35 + 1.62 * j, 2.10 + .1 * math.sin(j * 2.)), TP5[7]); han(R, ch, *p, 1.68 * (1 + .30 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), INK, rot=.07 * math.sin(j * 2.6), seed=3, wild=.8, wt=.115, keep=True)
    if t > 57.34 and t < 61.5: pokes5(R, t, cam, T5((XM, YM + 1.75), TP5[7])) if t > C8[3] - .06 else None; heads5(R, t, cam)
    if t > 61.8:
        for j, (ch, q, sd, sz) in enumerate(WP5):
            q0 = CH(9)[3 + j][1]
            if t < q0 - .02: continue
            s = prog(q) + 1.3; p, d = at5(s), at5(s + .3) - at5(s - .3); d = d / np.linalg.norm(d); nn = np.array([-d[1], d[0]]); nn = nn if nn[1] * sd > 0 else -nn; k = t - q0; p = p + nn * (1.75 if sd > 0 else 2.1); han(R, ch, *p, sz * (1 + .30 * math.exp(-max(k - .1, 0) / .055) * (k > .1)), min((k + .02) / .13, 1), INK, rot=.5 * math.atan2(d[1], abs(d[0])), seed=3, wild=.65, wt=.108, keep=True)
        if t > 63.6: mom(R, MOMP5, MOMS5, w=.155, jit=.010)
    return cam, PAP
