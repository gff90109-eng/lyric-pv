# -*- coding: utf-8 -*-
"""73.69–90.06 秒：一根线。
妈妈是一笔画成的，所以别人拿她做成的每样东西也还是这一笔：绳子、皮筋（两头有人攥着，把他当弹弓的子弹）、她自己、老师打的 0、领带、一整圈大人、线团、圆桌。
线是真的线：2400 个点，每个点被下一个样子拽着走，会甩、会抖、会过头。画面里除了它只有他"""
from grown import *; from numba import njit
from p1 import hermite
from o4 import AGES
N1 = 2400; UU = np.linspace(0, 1, N1); YE, BL, WH = '#FFD400', '#0AA5FF', '#FFFDF6'; T0L, T1L, DT = 73.55, 89.40, 1 / 480
def rs(P, n=N1): P = np.asarray(P, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); q = np.linspace(0, L[-1], n); return np.stack([np.interp(q, L, P[:, 0]), np.interp(q, L, P[:, 1])], 1)
el1 = lambda x, k, d: 0. if x <= 0 else 1 - math.exp(-d * x) * math.cos(k * x)
# ---------- 时刻 ----------
from act import *
JP = [73.70, 74.37, 75.06]; LV = [(75.06, -3.40), (75.40, -2.50), (75.74, -1.45), (76.08, .80)]; GRAB = 76.27; SHOT = 77.79; SNAP = 79.15; RID = 79.83; TIE = 82.16; YANK = 83.04; ROW = 83.74; WHEEL = 84.60; TRIPW = 87.33; BURST = 89.37
# ---------- 各种样子 ----------
# 两个攥着线的小孩。GY 地面；KX 他们站哪
GY, KX, KS = -4.0, 6.25, .98
DEP = [(GRAB, 0, .80), (76.42, -.95, .42), (76.595, 0, .30), (76.77, .55, -.48), (76.935, 0, .20), (77.10, -2.3, .30), (77.27, 0, .1), (77.46, .735, -1.02), (77.62, .755, -1.06), (SHOT, .765, -1.05)]    # 他被弹弓拉到哪：深（1 就是镜头）、高
def dep(t): q = hermite(DEP, min(max(t, GRAB), SHOT)); return float(q[0]), float(q[1])
def ease(L, t, y0, d=.10):
    y = y0
    for q, h in L: y += (h - y) * (el1(t - q, 20, 16) if t < q + .5 else 1)
    return y
def tens(t): return min(abs(dep(t)[0]) * (1 if dep(t)[0] < 0 else 1.6), 1.6) if t > GRAB else 0.
ent = lambda t: 1 - out(73.60, 73.86, t, 3)                              # 从拔河接过来：地落下去，两个人拽着线冲进来
def holder(t, sd):
    """sd −1 左边那个，1 右边那个。→ 胯在哪、身子往哪歪、手在哪、凳子摞多高"""
    up = 0 if t < 76.0 else 2.95 * el1(t - 76.04, 14, 15); g = tens(t); S = np.array([sd * (KX - .06 * g + 5.5 * ent(t)), GY + .68 * KS + up]); lean = sd * (.08 + .17 * g)
    if t < JP[2] - .02: th = _th(t); h = np.array([sd * (KX - .95 + 5.5 * ent(t)), -2.05 - .42 * math.cos(th)])
    else: y = ease(LV[:3], t, -2.5) if t < 76.04 else S[1] + 1.18 * KS; h = np.array([sd * (KX - .80 - .42 * g), y - .12 * g + .05 * g * math.sin(t * 71 + sd)])
    return S, lean, h, up
def _th(t): th = 2 * math.pi * ((t - JP[0]) / (2 * BEAT)); return th - .32 * math.sin(th)
def rope1(t): th = _th(t); bow = np.sin(np.pi * UU) ** .8; lag = th - .7 * (bow - 1); a, b = holder(t, -1)[2], holder(t, 1)[2]; y0 = a[1]; return np.stack([a[0] + (b[0] - a[0]) * UU, y0 + bow * np.where(np.cos(lag) > 0, -np.cos(lag) * (y0 - GY - .05), -np.cos(lag) * (3.95 - y0))], 1), np.sin(lag) * bow
def sling(t):
    """皮筋从左手到他肚子到右手，真的有远近。→ 屏幕上的点, 每个点放大多少, 他肚子在哪, 他放大多少"""
    a, b = holder(t, -1)[2], holder(t, 1)[2]; d, y = dep(t); x = .10 * math.sin(t * 9); w = .40; g = tens(t); W3 = np.array([[a[0], a[1], 0], [x - w, y + .02, d], [x - .22, y - .07, d], [x, y - .10, d], [x + .22, y - .07, d], [x + w, y + .02, d], [b[0], b[1], 0]]); q = np.interp(UU, [0, .42, .46, .5, .54, .58, 1], np.arange(7)); i = np.minimum(q.astype(int), 5); f = (q - i)[:, None]; P = W3[i] * (1 - f) + W3[i + 1] * f; v = np.clip(np.minimum(UU, 1 - UU) / .42, 0, 1); P[:, 1] += np.sin(v * np.pi) * .05 * g * math.sin(t * 173) * np.sign(UU - .5); z = 1 / (1 - P[:, 2]); return P[:, :2] * z[:, None], z, np.array([x, y]) / (1 - d), 1 / (1 - d)
def holders(R, t):
    """画那两个人，和他们脚底下摞的凳子"""
    e = t - SHOT
    for sd in (-1, 1):
        S, ln, h, up = holder(min(t, SHOT), sd); i = 0 if sd < 0 else 3; fl = max(e, 0); g = tens(min(t, SHOT)); off = np.array([sd * 34 * fl, 9 * fl - 40 * fl * fl]); lnx = ln + sd * 9 * fl
        if up > .05:
            n = 4; H = up / n
            for k in range(n): c = np.array([S[0] * (1 - k / n) + sd * KX * k / n - sd * .10 * g * math.sin(k * 1.3) + sd * fl * 9 * k, GY + H * (n - k) - .02]); seat(R, c, (.12 * math.sin(k * 2.1 + sd) + .10 * g * math.sin(t * 33 + k) + fl * 9 * (k - 1.5), 1.), KS * 1.02, .085)
        r = STAND.copy(); r[[FL, FR]] = [(-.38 + .1 * sd * g, -.68), (.38 + .1 * sd * g, -.68)]; r[[KL, KR]] = [(-.36, -.14), (.36, -.14)]; P = pose2(S + off, (lnx, 1), KS, r)[0]; hop = 0
        if t < JP[2]: P[HR if sd < 0 else HL] = h; o_, oe = (HL, EL) if sd < 0 else (HR, ER); P[o_] = S + [sd * .75, .75]; P[oe] = S + [sd * .85, 1.15 * KS]; P[ER if sd < 0 else EL] = (P[CHEST] + h) / 2 + [0, -.16]
        else: P[HL], P[HR] = h + off + [-.14, .03], h + off + [.14, -.03]; P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [-.10, -.22], (P[CHEST] + P[HR]) / 2 + [.10, -.24]
        V = np.zeros((12, 2)); V[HEAD, 0] = sd * 14 * g; kid(R, P, V, STY[i], KS, 'grin', (-sd, .1 + .3 * (t > 75.6)), .75 * snare(t, .16) + .5 * (g > .8) + (e > 0) * .6, 0, 1.15, stool=False, hs=1.08, who=(0, 3)[sd > 0])
        if e < 0: q = P[HR if sd < 0 else HL] if t < JP[2] else h; R.line(ell(q, .10, .13, n=9), .10, RED, 1.2, jit=.01)      # 线在手上绕了一圈
# 她。一笔：手指 → 胳膊 → 下巴、笑、鼻子、闭着的眼 → 头发 → 裙子 → 回到手腕。全片只有这一回她有脸
def mumface(c, s, a):
    F=[(-.15,-.55),(-.27,-.60),(-.385,-.545),(-.41,-.44),(-.375,-.33),(-.30,-.265),(-.17,-.20),(-.29,-.245),(-.385,-.265),(-.425,-.20),(-.405,-.115),(-.53,-.065),(-.50,.01),(-.375,.10),(-.375,.22),(-.33,.38),(-.18,.53)]
    ca,sa=math.cos(a),math.sin(a); return [(c[0]+s*(x*ca-y*sa), c[1]+s*(x*sa+y*ca)) for x,y in F]
def mum():
    H=np.array([-4.3,-.55]); C=(2.15,2.72); f=mumface(C,2.35,.40)
    fing=[(-3.30,-.74),(-3.42,-1.32),(-3.66,-1.36),(-3.74,-.95),(-3.84,-1.70),(-4.12,-1.74),(-4.18,-1.0),(-4.32,-1.78),(-4.62,-1.74),(-4.60,-.98),(-4.80,-1.52),(-5.07,-1.42),(-4.95,-.80)]
    arm_top=[(-4.40,-.34),(-3.6,-.06),(-2.6,.02),(-1.4,.20),(-.2,.48),(.8,.76),(1.5,.78),(2.05,.66),(2.34,.92)]
    neck=[]
    hair=[(2.55,4.05),(3.5,3.95),(4.9,3.35),(6.6,3.55),(7.5,3.25),(6.4,3.05),(4.8,2.85),(3.7,3.25),(3.0,3.35),(3.7,2.75),(5.2,2.25),(6.9,2.55),(7.7,2.15),(6.5,1.95),(4.9,1.75),(3.7,2.35),(3.05,2.75),(3.55,1.95),(4.8,1.25),(6.3,1.35),(7.0,.95),(5.8,.85),(4.5,.75),(3.5,1.45),(3.15,1.9),(3.0,1.35)]
    back=[(3.25,.75),(3.75,.1),(3.65,-.9),(3.9,-1.7),(5.2,-2.5),(7.2,-2.9),(7.6,-3.35),(6.6,-3.6),(5.9,-3.15),(5.1,-3.95),(4.4,-3.35),(3.5,-4.1),(2.9,-3.4),(2.0,-3.95),(1.55,-3.3)]
    front=[(1.95,-2.0),(2.05,-1.05),(1.75,-.45),(1.50,.02),(1.0,.22),(.1,-.08),(-1.4,-.42),(-2.6,-.60),(-3.3,-.66)]
    # 眼睛：闭着，从鼻梁拐进去画一下再出来
    ca,sa=math.cos(.40),math.sin(.40); g=lambda x,y:(C[0]+2.35*(x*ca-y*sa),C[1]+2.35*(x*sa+y*ca))
    i=13; eye=[g(-.30,.045),g(-.24,-.005),g(-.14,-.02),g(-.05,.03),g(-.13,-.005),g(-.23,.015),g(-.31,.075)]
    P=fing+arm_top+neck+f[:i]+eye+f[i:]+hair+back+front
    return smooth(np.array(P),8)
MM = rs(mum())
def mother1(t):
    q = MM.copy(); x, y = MM[:, 0], MM[:, 1]; h = np.clip((x - 3.0) / 4.5, 0, 1) * (y > .7); k = np.clip((x - 1.2) / 6, 0, 1) * (y < -1.2); a = np.clip((x + .5) / -4., 0, 1); q[:, 1] += h * (.55 * np.sin(x * 1.25 - t * 10.5) + .22 * np.sin(x * 2.7 - t * 17)) + k * .55 * np.sin(x * 1.5 - t * 9.5) + a * .22 * math.sin(t * 5.2); q[:, 0] += k * .20 * np.sin(y * 2 + t * 8) + h * .25 * math.sin(t * 6); return q + np.array([.16 * math.sin(t * 3.1), .14 * math.sin(t * 5.2)])
C0 = np.array([0., -18.]); A0, B0 = 3.0, 4.0; GR = C0[1] - 5.55
def zero1():
    a = np.radians(np.linspace(100, 628, 150)); r = 1 + .035 * np.sin(np.linspace(0, 1, 150) * 7.5) + np.linspace(.03, -.03, 150); O_ = C0 + np.stack([np.cos(a) * A0 * r, np.sin(a) * B0 * r], 1); e = O_[-1]
    top = smooth(np.array([(8.6, -8.4), (7.2, -11.2), (4.4, -13.0), (1.6, -13.85), O_[0]]), 12)[:-1]; tail = smooth(np.array([e, e + [1.6, .1], (3.6, C0[1] - 4.35), (4.75, C0[1] - 4.95), (3.9, GR + .03), (1.5, GR), (-2.0, GR - .02), (-4.4, GR + .02), (-4.75, GR - .28), (-3.8, GR - .62), (0, GR - .70), (4.6, GR - .60)]), 14)[1:]; return np.vstack([top, O_, tail]), len(top), len(top) + 149
_Z, _zi, _zj = zero1(); ZERO = rs(_Z); _zl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(_Z, axis=0), axis=1))]); ZA = lambda deg: (_zl[_zi] + (_zl[_zj] - _zl[_zi]) * (deg - 100) / 528) / _zl[-1]                # 0 上某个角度，是整条线的几分之几
def _uend(x): q = np.where((ZERO[:, 1] < GR + .15) & (ZERO[:, 1] > GR - .15) & (ZERO[:, 0] > -4))[0]; return UU[q[np.argmin(np.abs(ZERO[q, 0] - x))]]
RIDE = [(79.66, 0.02), (RID, ZA(100)), (80.31, ZA(262)), (80.52, ZA(345)), (80.86, ZA(452)), (81.19, ZA(612)), (81.50, _uend(3.8)), (81.86, _uend(.35)), (82.0, _uend(.15))]
def ride(t): return float(np.interp(t, [r[0] for r in RIDE], [r[1] for r in RIDE])) if t > RIDE[-1][0] or t < RIDE[0][0] else float(hermite(RIDE, t)[0])
# 他站在哪（脚）：打 0 以后都在这条地平线上
def footx(t): return .15 + .55 * el1(t - YANK, 13, 8) + .75 * el1(t - 83.25, 13, 8) + 5.2 * ss(ROW - .1, WHEEL, t)
COL_ = np.array([0., 1.9])                                               # 领口离地多高
_tie = np.array([(-.12, .10), (.12, .10), (.07, -.12), (.19, -.95), (0, -1.18), (-.19, -.95), (-.07, -.12), (-.12, .10), (.0, -.05), (0, -1.18)], float)
def tie1(t):
    """领带拖到地上，就是他脚底下那条线"""
    o = np.array([footx(t), GR]) + COL_ * .80; return rs(smooth(np.array([o + [0, -.1], o + [.03, -.7], (o[0] + .10, GR + .30), (o[0] + .7, GR + .02), (o[0] + 3, GR), (o[0] + 24, GR)]), 40))
def rs2(a, b, na=520): return np.vstack([rs(a, na), rs(b, N1 - na)])
def taut1(t): o = np.array([footx(t), GR]) + COL_ * .80; return np.stack([np.linspace(o[0] + .1, o[0] + 24, N1), np.full(N1, o[1] - .06)], 1)
# 一个大人，一笔：左手 → 肩 → 头 → 眯着的右眼 → 鼻子 → 眯着的左眼 → 笑 → 领带 → 右腿 → 左腿 → 右肩 → 右手，手里攥着的就是下一个人
NP_ = 12; _arc = lambda cx, cy, rx, ry, a0, a1, n: [(cx + rx * math.sin(a), cy + ry * math.cos(a)) for a in np.linspace(math.radians(a0), math.radians(a1), n)]
_PP = [(-1.12, 1.30), (-.86, 1.36), (-.58, 1.74), (-.30, 2.06), (-.17, 2.24)] + _arc(0, 2.94, .70, .72, 200, 508, 20) + [(.40, 2.44), (.49, 2.62), (.47, 2.84)] + _arc(.27, 2.90, .155, .17, 80, -80, 7) + [(.08, 2.78), (.05, 2.70), (-.01, 2.67), (-.07, 2.70), (-.09, 2.80)] + _arc(-.27, 2.90, .155, .17, 80, -80, 7) + [(-.46, 2.76)] + _arc(0, 2.66, .43, .27, 268, 92, 11) + [(.34, 2.52), (.17, 2.30), (.02, 2.10), (-.05, 1.96), (.04, 1.88), (.15, 1.30), (0, 1.12), (-.15, 1.30), (-.04, 1.88), (.06, 2.0), (.30, 1.98), (.42, 1.72), (.42, 1.05), (.38, .14), (.48, .03), (.70, .02), (.62, -.03), (.20, .02), (.13, .30), (.0, .92), (-.13, .30), (-.20, .02), (-.62, -.03), (-.70, .02), (-.48, .03), (-.38, .14), (-.42, 1.05), (-.42, 1.72), (-.28, 2.0), (.0, 2.06), (.34, 2.02), (.60, 1.74), (.86, 1.36), (1.12, 1.30)]
PER = rs(smooth(np.array(_PP), 8), N1 // NP_); PW = 2.24
def row1(t):
    """领带一扯，扯出一长串"""
    x0 = footx(t) + 2.2; g = GR; k = np.arange(NP_)[:, None]; P = np.repeat(PER[None], NP_, 0).copy(); P[..., 0] += x0 + PW * k; P[..., 1] += g; m = ss(ROW + .1, ROW + .5, t); P[..., 1] += .16 * np.abs(np.sin(t * 9.2 + k)) * m; return P.reshape(-1, 2)
WC = lambda t: np.array([footx(WHEEL), GR + 3.35]); WR, WS = 2.42, .66
def om(t):
    """轮子转了多少"""
    K_ = [(WHEEL, .0), (84.95, 1.4), (85.97, 2.1), (87.33, 3.4), (88.0, 6.5), (89.4, 13.)]; a = 0.
    for (a0, v0), (a1, v1) in zip(K_, K_[1:]):
        if t <= a0: break
        x = min(t, a1) - a0; a += v0 * x + (v1 - v0) * x * x / (2 * (a1 - a0))
    return a
def wheel1(t, sq=1., rr=1.):
    """一圈人，脚朝里：一个轮子"""
    R0 = WR * rr * (1 + .02 * kick(t, .08)); k = np.arange(NP_)[:, None]; x, y = PER[None, :, 0], PER[None, :, 1]; a = -math.pi / 2 - .9 - 2 * math.pi * (k + x / PW) / NP_ + om(t); r = R0 + y * WS * sq * (1 + .06 * np.sin(k * 2.4 + t * 9)); return (WC(t)[None, None] + np.stack([np.cos(a) * r, np.sin(a) * r], -1)).reshape(-1, 2)
_bs = np.linspace(0, 1, N1) * 2 * math.pi * 30
def ball1(t, r):
    a = _bs * .137 + t * 1.7; b = _bs * .083 + 1.; x, y, z = np.cos(_bs), np.sin(_bs) * np.cos(b), np.sin(_bs) * np.sin(b); return WC(t) + np.stack([x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a)], 1) * r[:, None] if np.ndim(r) else WC(t) + np.stack([x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a)], 1) * r
WINDT = [(87.65, 0), (88.35, .22), (88.70, .42), (89.03, .68), (89.24, .9), (89.36, 1.)]
def wind1(t):
    """轮子越缩越小，一圈圈缠到他身上"""
    w = np.interp(t, [q[0] for q in WINDT], [q[1] for q in WINDT]); f = np.clip((w * 1.08 - UU) / .05, 0, 1)[:, None]; R_ = ball1(t, .75 + 2.35 * w ** .7 * (.55 + .45 * UU)); q = ss(TRIPW, 88.9, t); return wheel1(t, 1 - .72 * q, 1 - .10 * q) * (1 - f) + R_ * f
# ---------- 谁在拽它 ----------
def target(t):
    """→ 目标, 频率(Hz), 阻尼, 是否直接跟上, 重力"""
    if t < JP[2] - .02: return rope1(t)[0], 9., .8, True, 0.
    if t < GRAB:
        a, b = holder(t, -1)[2], holder(t, 1)[2]; e = min([t - q for q, _ in LV if t >= q - .03]); return a + (b - a) * UU[:, None] + np.stack([0 * UU, .42 * math.exp(-max(e, 0) / .09) * np.sin(UU * 34 - t * 90) * np.sin(np.pi * UU)], 1), 11., .34, False, 0.
    if t < SHOT: return sling(t)[0], 9., .8, True, 0.
    if t < SNAP: return mother1(t), 5.2 + 9 * (1 - ss(SHOT + .12, SHOT + .30, t)), .50 + .3 * (t < SHOT + .2), False, 0.
    if t < 79.50: return None, 0., .02, False, -46.
    if t < TIE: return ZERO, 5.5 if t < RID else 9., .75, False, 0.
    if t < YANK: return tie1(t), 5., .55, False, 0.
    if t < ROW: return taut1(t), 8., .30, False, 0.
    if t < WHEEL: return row1(t), 6.0, .42, False, 0.
    if t < 85.35: return wheel1(t), 6.5, .7, False, 0.
    return (wheel1(t) if t < TRIPW else wind1(t)), 9., .8, True, 0.
SWITCH = [(JP[2] - .02, 0), (SHOT, .26), (79.50, .12), (TIE, .25), (YANK, .06), (ROW, .55), (WHEEL, .15)]                       # 换样子时，从线头往线尾传过去要多久
@njit(cache=True)
def _st(P, V, T, on, k, c, g, lap, dt):
    n = len(P)
    for d in range(2):
        for i in range(n):
            a = max(i - 1, 0); b = min(i + 1, n - 1); f = lap * (P[a, d] + P[b, d] - 2 * P[i, d] - ((T[a, d] + T[b, d] - 2 * T[i, d]) if on[i] else 0.)) - c * V[i, d] + (g if d == 1 else 0.)
            if on[i]: f += k * (T[i, d] - P[i, d])
            V[i, d] += f * dt
    for i in range(n):
        for d in range(2): P[i, d] += V[i, d] * dt
_L = None
def simline():
    global _L
    if _L is not None: return _L
    p = os.path.join(HERE, '..', '..', '.cache', 'oneline.npz'); src = open(os.path.join(HERE, 'one.py'), encoding='utf-8').read().split('# ---------- 镜头')[0]; key = float(hash_(src))
    if os.path.exists(p):
        d = np.load(p)
        if float(d['key']) == key: _L = d['P']; return _L
    T = target(T0L)[0]; P = T.copy(); V = np.zeros_like(P); O = []; nf = int((T1L - T0L) * 60) + 2; hold = T.copy(); hs = (100., 5.)
    for f in range(nf):
        O.append(P.astype(np.float32).copy())
        for s in range(8):
            t = T0L + f / 60 + s * DT; T, fr, z, kin, g = target(t); on = np.ones(N1, bool)
            if kin: V = (T - P) / DT * .5 + V * .5 if t > T0L + .02 else V * 0; V = np.clip(V, -60, 60); P = T.copy(); hold = T.copy(); hs = ((2 * math.pi * fr) ** 2, 4 * math.pi * fr * z); continue
            sw = [(q, d) for q, d in SWITCH if q <= t]
            if T is None: on[:] = False; _st(P, V, hold, on, 0., .8, g, 9000., DT); continue
            k, c = (2 * math.pi * fr) ** 2, 4 * math.pi * fr * z
            if SHOT <= t < 78.2: e_ = t - SHOT; u_ = out(0, .20, e_, 2.2); c0_ = sling(SHOT)[2]; hold = c0_ + (np.array([-4.1, -1.6]) - c0_) * u_ + (sling(SHOT)[0] - c0_) * (1 - .93 * u_)    # 皮筋跟着他一起飞
            if sw and t < sw[-1][0] + sw[-1][1] + .07: w_ = np.clip((t - sw[-1][0] - UU * sw[-1][1]) / .07, 0, 1)[:, None]; w_ = w_ * w_ * (3 - 2 * w_); TT = hold * (1 - w_) + T * w_
            else: TT = T; hold = T.copy()
            _st(P, V, TT, on, k, c, 0., 14000., DT)
    _L = np.array(O); np.savez(p, P=_L, key=key); return _L
def line1(t): L = simline(); f = min(max((t - T0L) * 60, 0), len(L) - 1.001); i = int(f); return L[i] * (1 - f + i) + L[i + 1] * (f - i)
# ---------- 镜头：x y 放大 转角 ----------
CMV = [(73.55, 0, 0, 1.0, 0), (75.0, 0, 0, 1.02, .0), (76.05, 0, .0, 1.02, .0), (76.42, 0, 0, 1.06, .02), (76.77, 0, 0, 1.0, -.03), (77.10, 0, 0, 1.08, .03), (77.46, 0, 0, .98, .0), (77.76, 0, 0, 1.03, .015), (77.95, -.8, -.2, 1.12, -.05), (78.5, .15, .05, .97, .02), (79.15, .25, .0, .93, .04)]
CMR = [(81.15, 0, -20.2, 1.02, 0), (81.75, 0, C0[1] + .32, .595, 0), (82.18, 0, C0[1] + .30, .60, 0), (82.60, .15, GR + 1.85, 1.45, 0), (82.95, .15, GR + 1.80, 1.55, 0), (83.30, 1.8, GR + 1.85, 1.30, 0), (83.74, 2.8, GR + 1.9, 1.16, 0), (84.10, 9.6, GR + 2.2, .96, 0), (84.55, 11.2, GR + 2.6, .86, 0), (85.05, 6.65, GR + 3.25, .96, 0), (85.90, 6.65, GR + 2.75, 1.22, .03), (86.35, 6.55, GR + 2.45, 1.42, -.10), (87.20, 6.95, GR + 2.55, 1.46, .16), (87.62, 6.65, GR + 3.35, .92, 0), (89.37, 6.65, GR + 3.35, 1.14, 0)]
def camr(t):
    if t < SNAP: return hermite(CMV, t)
    if t < 81.19:
        h = him(t)[0]; u = min(max((t - SNAP) / .3, 0), 1); a = np.array([h[0] * .55, h[1] * 1.0 + .2, 1.02 - .10 * math.sin(math.pi * np.clip((t - 79.8) / 1.4, 0, 1)), .10 * math.sin((t - SNAP) * 4) * (t < 81)]); a = a * u + hermite(CMV, SNAP) * (1 - u); q = ss(80.95, 81.19, t); return a * (1 - q) + hermite(CMR, 81.19) * q
    return hermite(CMR, t)
def ag1(t): return 7 if t < 80.31 else 10 if t < 80.86 else 14 if t < 81.19 else 18 if t < TIE else 25 if t < 84.6 else 27 if t < 85.97 else 30 if t < 87.33 else 33 if t < 88.7 else 35
def him(t):
    """他：中心、朝向、大小"""
    if t < 76.06:
        x = -1.6 + 1.6 * ss(73.8, 75.0, t); y = GY + .70
        for q, h in ([(74.215, 1.5)] + [(q - .06, h) for (q, _), h in zip(LV[:3], (.95, 1.95, 3.0))]): e = (t - q) / .33; y = y + h * max(1 - (2 * e - 1) ** 2, 0) * (0 < e < 1)
        return np.array([x, y]) + np.array([3.6, 1.9]) * ent(t), .9 * ent(t), .95
    if t < GRAB: q = out(76.06, GRAB, t, 2); return np.array([0, GY + .70]) * (1 - q) + (sling(GRAB)[2] - [0, .45 * .95]) * q, .0, .95
    if t < SHOT: _, _, c, z = sling(t); d = dep(t)[0]; return c - np.array([0, .45 * .95]) * z, .10 * math.sin(t * 11) * (d < .5), .95 * z
    if t < SNAP:
        e = t - SHOT; u = out(0, .24, e, 2.2); sw = .55 * math.sin(e * 6.2) * math.exp(-e * .5); h = line1(t)[int(N1 * .045)]; s1 = .55; s0 = .95 / (1 - DEP[-1][1]); s = 1 / (1 / s0 * (1 - u) + 1 / s1 * u); p = h + np.array([-math.sin(sw), -math.cos(sw)]) * 2.32 * s1; p0 = sling(SHOT)[2] - np.array([0, .43 / (1 - DEP[-1][1])]); k = (s - s1) / (s0 - s1)
        return p0 * k + p * (1 - k) + np.array([1.2, 2.6]) * math.sin(math.pi * min(e / .30, 1)) * (1 - k), sw + 6.283 * (1 - ss(.02, .30, e)) * (e > .02), s
    e = t - SNAP; a0 = him(SNAP - .001) if t < RID + .1 else None
    if t < RID: q = np.array([(1 - e / .68) * a0[0][0] + e / .68 * (ZERO[int(ride(RID) * (N1 - 1))][0] + .2), a0[0][1] + (ZERO[int(ride(RID) * (N1 - 1))][1] + .75 - a0[0][1]) * (e / .68) ** 2]); return q, 5.6 * ss(0, .66, e) ** 1 - .1, .62 + .2 * ss(0, .6, e)
    if t < TIE:
        u = ride(t); i = min(int(u * (N1 - 1)), N1 - 9); L = ZERO; p = L[i]; d = L[min(i + 6, N1 - 1)] - L[max(i - 6, 0)]; d = d / (np.linalg.norm(d) + 1e-9); n = np.array([d[1], -d[0]]) if False else np.array([-d[1], d[0]]); n = n if t < 81.50 else n * 0 + [0, 1]; q = ss(81.42, 81.56, t); n = np.array([-d[1], d[0]]) * (1 - q) + np.array([0, 1.]) * q; n = n / (np.linalg.norm(n) + 1e-9); s = .82; return p + n * .62 * s, math.atan2(n[0], n[1]), s
    return np.array([footx(t), GR]), 0., 1.
TIP = np.zeros(2)
def draw_him(R, t):
    S, a, s = him(t); ag = ag1(t); V = np.zeros((12, 2)); d = np.array([math.sin(a), math.cos(a)]); md, gp, lk, ey = 'flat', 0, (0, 0), 1.25; r = STAND.copy(); w = t * 21
    if t < 75.02: run = 1 - ss(74.9, 75.02, t); r[[FL, FR]] = [(-.45 * math.sin(w), -.68 + .3 * max(math.cos(w), 0)), (.45 * math.sin(w), -.68 + .3 * max(-math.cos(w), 0))]; r[[HL, HR]] = [(-.60, 2.5), (.62, 2.6)]; r[[EL, ER]] = [(-.75, 1.7), (.75, 1.7)]; Lp = line1(t); lk = (.15, 1) if Lp[N1 // 2, 1] > -1 else (.3, -1); md = 'grin' if t < 74.5 else 'flat'
    elif t < 76.06: w3 = .18 * math.sin(t * 27); r[[HL, HR]] = [(-1.12, 1.75 + w3), (1.12, 1.80 - w3)]; r[[EL, ER]] = [(-.68, 1.22), (.68, 1.22)]; air = min((S[1] - GY - .70) / .8, 1); r[[KL, KR]] = [(-.34, -.12 + .34 * air), (.34, -.12 + .34 * air)]; r[[FL, FR]] = [(-.22 - .15 * air, -.68 + .52 * air), (.22 + .15 * air, -.68 + .52 * air)]; lk = (0, -1) if t < 75.7 else (0, 1); md = 'grin' if t < 75.6 else 'flat'; gp = .5 * air * (t > 75.6)
    elif t < GRAB: r[[HL, HR]] = [(-.45, 2.15), (.45, 2.2)]; r[[EL, ER]] = [(-.7, 1.6), (.7, 1.6)]; r[[FL, FR]] = [(-.30, -.78), (.16, -.62)]; md, gp, lk = 'scream', .5, (0, 1)
    elif t < SHOT:
        dz = dep(t)[0]; q = .06 * math.sin(t * 47); nr = float(np.clip(dz / .5, 0, 1)); fr = float(np.clip(-dz / .6, 0, 1)); fl_ = 1 - max(nr, fr)
        r[[HL, HR]] = np.array([(-1.15, 1.9 + q), (1.15, 1.9 - q)]) * fl_ + np.array([(-.78, .47), (.78, .47)]) * nr + np.array([(-.95, 2.1 + q), (.95, 2.1 - q)]) * fr; r[[EL, ER]] = np.array([(-.8, 1.4), (.8, 1.4)]) * fl_ + np.array([(-.72, .92), (.72, .92)]) * nr + np.array([(-.8, 1.5), (.8, 1.5)]) * fr; r[[KL, KR]] = [(-.42, -.02), (.42, -.02)]; r[[FL, FR]] = [(-.60 - q, -.42 + .25 * nr), (.60, -.42 - q + .25 * nr)]
        cl_ = float(np.clip((dz - .5) / .2, 0, 1)); r[HEAD] = [0, 2.0 - .50 * cl_]; r[CHEST, 1] = 1.14 - .52 * cl_; r[[EL, ER], 1] -= .30 * cl_; r[[HL, HR]] += np.array([(-.08, .10), (.08, .10)]) * cl_; md, gp, lk = 'scream', .55 + .4 * nr, (.9 * math.sin(t * 31) * (dz > .7), .15) if nr > .5 else (0, 0); ey = 1.35 + .20 * nr; V[HEAD, 1] = -10 * nr
    elif t < SHOT + .26: r[[HL, HR]] = [(-.95, 2.0), (.95, 2.1)]; r[[EL, ER]] = [(-.8, 1.4), (.8, 1.4)]; r[[FL, FR]] = [(-.7, -.5), (.6, -.6)]; md, gp, ey = 'scream', .9, 1.5
    elif t < SNAP: r[[HL, HR]] = [(-.06, 2.95), (.08, 2.98)]; r[[EL, ER]] = [(-.42, 2.1), (.45, 2.1)]; q = .22 * math.sin(t * 9); r[[KL, KR]] = [(-.24 + q * .5, -.12), (.22 + q * .5, -.14)]; r[[FL, FR]] = [(-.30 + q * 1.6, -.66), (.26 + q * 1.8, -.70)]; md, lk = 'grin', (.75, .75); ey = 1.15
    elif t < RID + .02: r[[HL, HR]] = [(-1.1, 1.9 + .3 * math.sin(w)), (1.1, 1.9 + .3 * math.cos(w))]; r[[EL, ER]] = [(-.8, 1.4), (.8, 1.4)]; r[[FL, FR]] += [(-.5, .2), (.5, .3)]; md, gp, lk, ey = 'scream', .8, (0, -1), 1.5; V[HEAD, 1] = -14
    elif t < TIE: g = body1(ag); r = sit(0.).copy() * (1 - g) + sit(1.) * g; sl = 1 - ss(81.5, 81.86, t); r[[HL, HR]] = [(-1.0, 1.75 + .25 * math.sin(w)), (1.0, 1.75 + .25 * math.cos(w))] if sl > .1 else [(-.6, .2), (.6, .2)]; r[[EL, ER]] = [(-.75, 1.35), (.75, 1.35)] if sl > .1 else [(-.62, .8), (.62, .8)]; r[[FL, FR]] = [(-.62, -.30), (-.40, -.42)] if sl > .1 else [(-.35, -.55), (.35, -.55)]; r[[KL, KR]] = [(-.35, -.02), (-.18, -.05)] if sl > .1 else [(-.35, .15), (.35, .15)]; md, gp, lk = ('scream', .55 + .3 * kick(t, .15), (-.6, -.3)) if sl > .1 else ('flat', 0, (.0, .9)); S = S - d * .28 * s
    else: return grown_him(R, t)
    P = pose2(S, d, s, r)[0]; kid(R, P, V, HSTY, s, md, lk, gp, 0, ey, stool=False, hs=1.10); dress(R, P, 0, ag, s, hero=True) if ag > 20 else None; sleeves(R, P, s); return P
def body1(ag): return float(np.clip((ag - 7) / 16, 0, 1)) ** .8
WHA = [(84.6, 0.), (85.2, .05), (85.75, -.20), (86.3, .10), (86.75, .42), (87.05, .62), (87.33, .80)]          # 他在轮子上哪儿：往前冲一点，又被带回来
def wha(t): return float(hermite(WHA, t)[0])
def wheelrun(t):
    """轮子里跑：脚踩得住，越跑越快，越跑越往回滑。→ 姿势、脚踩着的角度"""
    s2 = .92; a = wha(t); d = (om(t) - (a - wha(WHEEL))) * WR; hs_ = ss(85.6, 86.9, t); kw = dict(A=.52 + .16 * hs_, lift=.42 + .34 * hs_, st=.46 - .10 * hs_, bob=.12, lean=.22 + .26 * hs_, arm=.95 + .3 * hs_, bend=1.2 + .5 * hs_, head=-.12); return d / (stride(.60, .41) * s2), kw, a, s2
def grown_him(R, t):
    x = footx(t); r = tall(1.).copy(); d = np.array([0., 1.]); sc = .80; md, gp, lk, ey = 'flat', 0, (0, 0), 1.2; sq = 0; c = np.array([x, GR + 1.05 * sc]); w = t * 22; V = np.zeros((12, 2))
    if t < YANK: q = el1(t - TIE, 15, 7); sq = .8 * (1 - q); c[1] -= .3 * (1 - min(q, 1)); fx = ss(82.42, 82.56, t); r[[HL, HR]] = [(-.62 + .46 * fx, .55 + 1.0 * fx), (.62 - .50 * fx, .55 + .78 * fx)]; r[[EL, ER]] = [(-.74, 1.05), (.74, 1.05)]; md = 'grin' if t > 82.56 else 'flat'; lk = (0, -.9) if t < 82.50 else (0, 0)
    elif t < WHEEL + .35:
        jk = math.exp(-(t - YANK) / .13) + (math.exp(-(t - 83.25) / .13) if t > 83.25 else 0); m = ss(ROW - .1, ROW + .1, t); d = np.array([.10 + .75 * jk + .22 * m, 1.]); r[[HL, HR]] = [(.10, 1.62), (.52, 1.60)]; r[[EL, ER]] = [(-.5, 1.1), (.75, 1.05)]; r[FL] += [-.35 * jk, 0]; r[FR] += [.35 * jk, 0]; g_ = gait(footx(t) / (stride(.62, .42) * sc), A=.62, lift=.5, st=.42, bob=.12, lean=.25, g=1.); g_[[EL, HL, ER, HR]] = r[[EL, HL, ER, HR]] + (g_[CHEST] - r[CHEST]); r = r * (1 - m) + g_ * m; md, gp, lk, ey = 'scream', .4 + .4 * jk, (1, 0), 1.45; V[HEAD, 0] = -20 * jk
    if t >= WHEEL:                                                       # 轮子里，跑
        C = WC(t); q = ss(WHEEL, 85.0, t); run = t < TRIPW; s2 = .92
        if run:
            def at_(u):
                ph, kw, a_, _ = wheelrun(u); an = -math.pi / 2 + a_; up = -P2(an); G = gait(ph, g=1., **kw); return put(G, C + P2(an) * (WR + .02) + up * 1.05 * s2, up, s2, -1)
            P, V = moving(at_, t); V *= .3; P0 = pose2(c, d, sc, r)[0]; P = P0 * (1 - q) + P * q; tn = -.75 * q + .5 * (1 - q); hs_ = ss(85.6, 86.9, t); kid(R, P, V, HSTY, sc * (1 - q) + s2 * q, 'flat' if t < 85.7 else 'scream', (-.9, 0) if (t * 1.3) % 1 < .72 or t > 86.6 else (.9, -.1), (.12 + .55 * hs_) * (.7 + .5 * kick(t, .12)), 0, 1.25 + .25 * hs_, stool=False, hs=1.10, turn=tn if (t * 1.3) % 1 < .72 or t > 86.6 else .7, toe=-1 if q > .4 else 1); sleeves(R, P, s2); sc = s2
            for j in range(7):                                          # 汗
                e = (t * 1.7 + j / 7) % 1; up = -P2(-math.pi / 2 + wha(t)); sd = np.array([up[1], -up[0]]); p_ = P[HEAD] + up * (.35 + .8 * e - 1.6 * e * e) + sd * (.35 + 1.5 * e + .1 * (j % 3)); R.line([p_, p_ + sd * .16 + up * (.10 - .2 * e)], .10 * (1 - e) * hs_ + .001, '#0A5BFF', 1.2) if hs_ > .1 else None
        else:
            th = om(t) - om(TRIPW); u = ss(TRIPW, 87.55, t); rad_ = (WR - .02) * (1 - ss(87.7, 88.35, t)); an = -math.pi / 2 + wha(TRIPW) + (min(th, 5.2) if t < 88.35 else 5.2); up = -P2(an); w3 = t * 17; r = tall(1.).copy(); r[[HL, HR]] = [(-1.15 + .2 * math.sin(w3), 2.0 + .5 * math.cos(w3)), (1.15 + .2 * math.cos(w3), 1.9 - .5 * math.sin(w3))]; r[[EL, ER]] = [(-.80, 1.45 + .2 * math.sin(w3 + .8)), (.80, 1.4 - .2 * math.sin(w3 + .8))]; r[[FL, FR]] = [(-.62 + .3 * math.sin(w3 + 1), -.72), (.70 + .3 * math.cos(w3 + 1), -.6)]; r[[KL, KR]] = [(-.40, .05), (.42, .10)]; r[HEAD] += [.22 * math.sin(w3 - 1), 0]; g_ = gait(wheelrun(TRIPW)[0], g=1., **wheelrun(TRIPW)[1]) * [-1, 1]; r = g_ * (1 - u) + r * u; wq = ss(87.45, 88.0, t); fa = u * (1.5 + th * .5); dd = up * math.cos(fa * .55) + np.array([up[1], -up[0]]) * math.sin(fa * .55); p2 = C + P2(an) * (rad_ + .02) + up * (1.05 * s2) + up * .55 * u; p2 = p2 * (1 - wq) + (C - dd * 1.7 * s2) * wq; P = pose2(p2, dd, s2, r)[0]; V[HEAD] = 0; kid(R, P, V, HSTY, s2, 'scream', (math.sin(t * 9), math.cos(t * 9)), .85, 0, 1.55, stool=False, hs=1.10); sleeves(R, P, s2); sc = s2
        dress(R, P, 0, ag1(t), sc, 1.10, hero=True); ch = P[CHEST]; u = P[CHEST] - P[HIP]; u = u / np.linalg.norm(u); n = np.array([u[1], -u[0]]); k_ = 6; x_ = np.linspace(0, 1, 9)[:, None]; ba = n * (1. if run else math.sin(t * 13)) * (.55 + .4 * q) - u * .35; ba = ba / np.linalg.norm(ba); m = np.array([-ba[1], ba[0]]); ax_ = ch + ba * x_ * 1.25 * sc + m * np.sin(x_ * 5.5 - t * 26) * .16 * x_ * sc; wd = np.array([.11, .10, .08, .10, .13, .16, .19, .16, .03])[:, None] * sc; R.fill(np.vstack([ax_ + m * wd, (ax_ - m * wd)[::-1]]), RED, w=.12 * sc, gap=.45, pr=1.3, ov=0); return P
    P = pose2(c, d, sc, r)[0]; kid(R, P, V, HSTY, sc, md, lk, gp, 0, ey, stool=False, hs=1.10, sq=sq, toe=1 if t > ROW else 0); dress(R, P, 0, ag1(t), sc, 1.10, hero=True); sleeves(R, P, sc)
    if t > TIE + .12: ch = P[CHEST]; u = P[CHEST] - P[HIP]; u = u / np.linalg.norm(u); n = np.array([u[1], -u[0]]); fl = (.0 if t < YANK else 1.); D_ = -u * (1 - fl) + np.array([1., -.08]) * fl if t < WHEEL else -u + n * .6 * math.sin(w); D_ = D_ / np.linalg.norm(D_); m = np.array([-D_[1], D_[0]]); TIP[:] = ch + D_ * 1.16 * sc; T_ = np.array([ch + (m * a_ + D_ * b_) * sc for a_, b_ in ((-.11, -.1), (.11, -.1), (.07, .12), (.20, .95), (0, 1.2), (-.20, .95), (-.07, .12))]); R.fill(T_, RED, w=.12 * sc, gap=.45, pr=1.3, ov=0)
    return P
FIELD = [(73.55, YE), (SHOT, BL), (81.0, WH), (WHEEL, YE)]
def field(R, t, cam):
    x, y, z, r = cam; f = (x, y, z * .92, 0); fl = lambda c, p=1., a=.3, s=5: flood(R, c, p, a, seed=s, cam=f, pr=1.12, w=1.5)
    if t < SHOT: fl(YE, 1 if t > 73.9 else min((t - 73.60) / .14, 1), .12, 5); fl(YE, 1 if t > 73.9 else min(max(t - 73.68, 0) / .14, 1), 1.7, 6); R.bg = YE; return YE
    if t < 81.0 - 0:
        if t < SHOT + .3: fl(YE)
        e = t - SHOT; fl(BL, min(e / .13, 1), 1.45, 7); fl(BL, min(max(e - .05, 0) / .15, 1), .2, 8); R.bg = BL
        top = -9.4                                                       # 往下掉，掉进一张白纸
        if y - 5.2 / z < top: e_ = np.linspace(x - 11 / z, x + 11 / z, 24); r_ = np.random.default_rng(3); E = np.stack([e_, top + r_.uniform(-.12, .12, 24)], 1); lo = y - 5.6 / z; Q = np.vstack([E, [(e_[-1], lo), (e_[0], lo)]]); R.fill(Q, WH, w=1.1 / z, gap=.45, pr=1.25, ang=.08, ov=0, seed=.3); R.fill(Q, WH, w=1.1 / z, gap=.5, pr=1.2, ang=1.5, ov=0, seed=.6); R.bg = WH if y < top - 2 else BL
        return BL
    if t < WHEEL: fl(WH, 1, .1, 9); fl(WH, 1, 1.6, 10); R.bg = WH; return WH
    e = t - WHEEL; fl(WH) if e < .3 else None; fl(YE, min(e / .16, 1), -.35, 11); fl(YE, min(max(e - .08, 0) / .2, 1), 1.1, 12); R.bg = YE; return YE
def ground1(R, t):
    """脚底下的地，还有各人的影子"""
    up = 2.72 * ent(t) if t < 74 else 0.; Q = np.array([(-10.5, GY - .10), (-5, GY - .04), (0, GY - .12), (5, GY - .03), (10.5, GY - .10), (10.5, -6.2), (-10.5, -6.2)]); Q[:5, 1] += up; R.fill(Q, '#FF9A00' if up > .3 else '#FF8A00', w=.55, gap=.45, pr=1.15, ang=.06, ov=0, seed=.3); R.fill(Q, '#FF8A00', w=.5, gap=.6, pr=1.0, ang=.5, ov=0, seed=.7); R.line([(-10.5, GY - .06), (-4, GY - .02), (3, GY - .09), (10.5, GY - .04)], .13, '#E3182D', 1.0, seed=.2) if up < .3 else None
def oneline(R, t):
    if t >= BURST: return splat(R, t)
    c = camr(t); z = c[2] * (1 + .03 * kick(t, .07)); s_ = np.random.default_rng(int(t * 60) + 3).normal(size=2) * .045 * (kick(t, .07) + .8 * snare(t, .06)) / z; cam = (c[0] + s_[0], c[1] + s_[1], z, c[3]); bg = field(R, t, cam); P = line1(t); W = (.185 if t < ROW else .185 - .085 * ss(ROW, ROW + .3, t) + .10 * ss(88.0, 88.8, t)) / max(z, .62) ** .75; over = GRAB < t < SHOT + .04 and dep(t)[0] > 0 or t > 87.7
    if 79.7 < t < 82.6:                                                  # 题目
        n0 = len(R.S); [han(R, ch, -2.55 + 1.7 * j, C0[1] + 6.15, 1.75, 1, INK, rot=.05 * math.sin(j * 3), seed=5, wt=.105) for j, ch in enumerate('我的妈妈')]; [R.line(smooth(np.array(q) * [1, .85] + [0, C0[1] + 6.15], 4), .17, INK, 1.15) for q in ([(-3.75, .75), (-4.1, 0), (-3.75, -.75)], [(-4.1, .75), (-4.45, 0), (-4.1, -.75)], [(3.75, .75), (4.1, 0), (3.75, -.75)], [(4.1, .75), (4.45, 0), (4.1, -.75)])]
    wid = W
    if t < JP[2] - .02: dp = rope1(t)[1]; wid = W * np.where(dp < 0, 1 + 6.5 * np.clip(-dp, 0, 1) ** 1.6, 1 - .55 * np.clip(dp, 0, 1)); over = dp[N1 // 2] < 0
    if t < GRAB:                                                         # 两头钉在手里
        a_, b_ = holder(t, -1)[2], holder(t, 1)[2]; q = np.exp(-UU * 14)[:, None]; P = P + (a_ - P[0]) * q + (b_ - P[-1]) * q[::-1]
    if GRAB <= t < SHOT: wid = W * np.clip(sling(t)[1], .45, 9) ** .92
    if SHOT <= t < SHOT + .22: q = (t - SHOT) / .22; wid = W * (1 + (np.clip(sling(SHOT)[1], .45, 9) ** .92 - 1) * (1 - q) ** 2)
    if t < SHOT + .16: ground1(R, t)
    if t < 74.02: import tug5; tug5.after5(R, t)
    if t < SHOT + .28: holders(R, t)
    if t > TRIPW: wid = W * (1 + .35 * ss(88, 89.3, t))
    def ln(): R.line(P, wid, RED, 1.25, seed=.31, h=1.35, jit=.004)
    tied = TIE + .12 < t < WHEEL
    if not over and not tied: ln()
    if t < 89.05: draw_him(R, t)
    if tied: q = np.clip(1 - np.arange(N1) / (420 if t < YANK else 150 if t < ROW + .04 else 42), 0, 1)[:, None]; q = q * q * (3 - 2 * q); P = P * (1 - q) + (TIP + (P - P[0]) * .25) * q; ln()
    if over: ln()
    if t > 88.2: eyes(R, t)
    return cam, bg
def eyes(R, t):
    """缠到只剩两只眼睛"""
    q = ss(88.2, 88.5, t); C = WC(t); r_ = .06 * np.array([math.sin(t * 61), math.cos(t * 53)])
    for x, k in ((-.52, .40), (.50, .56)): c = C + [x, .25] + r_; E = ell(c, k * q, k * 1.08 * q, n=20); R.fill(E, '#FFFFFF', w=.16, gap=.42, pr=1.35, ov=0); ring(R, E, .10, '#C80F26', 2, .01); p = c + .14 * np.array([math.sin(t * 17), math.cos(t * 13)]); R.line([p, p + [.01, .01]], .30 * q, RED, 1.4)
def splat(R, t):
    """线团绷开，啪地摊平：一张红圆桌"""
    e = t - BURST; C = WC(BURST); c0 = hermite(CMR, BURST); q = 1 - math.exp(-e * 9) * math.cos(e * 15); u = min(e / .60, 1); sh = np.random.default_rng(int(t * 60)).normal(size=2) * .25 * math.exp(-e / .08); cam = (sh[0], sh[1] - 1.55 * ss(.15, .62, e), 1.08 - .24 * ss(.05, .6, e), 0); flood(R, YE, 1, .3, seed=11, cam=(0, 0, .8, 0), pr=1.12, w=1.5); flood(R, YE, 1, 1.7, seed=12, cam=(0, 0, .8, 0), pr=1.1, w=1.5); R.bg = YE; E_ = ell((0, -.05), 3.1 + 2.05 * q, 3.1 - .68 * q, n=60); f = min(e / .10, 1); R.fill(E_, '#E3182D', w=.5, gap=.5, pr=1.15, ang=.3, ov=0, seed=.3, b=f); R.fill(E_, '#E3182D', w=.42, gap=.55, pr=1.05, ang=1.6, ov=0, seed=.6, b=f)
    P = (line1(BURST - .01) - C) * [(3.1 + 2.05 * q) / 3.2, (3.1 - .68 * q) / 3.2] + [0, -.05]; R.line(P, .20 * (1 - .5 * u), '#C00F26', 1.1, seed=.31, h=1.3) if e < .42 else None; ring(R, E_, .22, '#A80C22', 2, .015)
    if e > .28: R.fill(ell((0, -.05), 3.75, 1.72, n=40), '#FF8FA8', w=.4, gap=.5, pr=1., ang=.8, ov=0, b=min((e - .28) / .25, 1))
    for j in range(20): a = j * .314 + .1; l = 3.2 + 30 * e; R.line([P2(a) * l, P2(a) * (l + 2.6 * math.exp(-e / .15))], .18, RED if j % 2 else W_, 1.2) if e < .28 else None
    h = 4 * (e / .69) * (1 - e / .69); r = tall(1.).copy(); r[[HL, HR]] = [(-1.1, 1.9), (1.1, 1.9)]; r[[EL, ER]] = [(-.85, 1.4), (.85, 1.4)]; r[[FL, FR]] += [(-.4, .2), (.4, .2)]; a_ = 6.283 * ss(0, .66, e); sc = .66 + .80 * h; P = pose2((0, .22 + .15 * h), (math.sin(a_), math.cos(a_)), sc, r)[0]; kid(R, P, np.zeros((12, 2)), HSTY, sc, 'scream', (0, -.8), .8 * (1 - ss(.5, .68, e)) + .06, 0, 1.4, stool=False, hs=1.12); dress(R, P, 0, 35, sc, 1.12, hero=True); sleeves(R, P, sc); return cam, YE
