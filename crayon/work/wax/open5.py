# -*- coding: utf-8 -*-
"""0–18.47 秒，第五遍。
0     一根红线不抬笔，画出一只大人的手，和手里牵着的他。他和她是同一条轮廓。
2.79  鼓一响，风来了。他被吹起来，那只手攥着的线一直放、一直放。风拿他当笔尖，在天上写自己的名字：大、风、吹。
10.97 风停。他往下掉，穿过一朵云，云那头是白纸，纸上一圈凳子。鼓响一下坐下一个，他够着最后一把的时候，有人坐上去了。
15.02 一圈人吹他。前四个字，从两边挤过来，“末字”砸在他头上。"""
from lib import *; from act import *; from deep import *; from p1 import Z3, hermite
SKY5, PAP, YEL5 = '#0AA5FF', '#FFFDF6', '#FFD400'
T1, T2, T3, T4 = 2.786, 5.51, 8.244, 10.97
# ================= 一笔：她的手，和他 =================
S0, O0 = 1.55, np.array([1.95, -2.85])                                     # 他多大、站哪
_W, _d, _n = np.array([-1.42, 2.12]), np.array([.62, -.785]), np.array([.785, .62])      # 她的手腕；手臂往哪走；往哪边是右
_a = lambda u, v: tuple(_W + _d * u + _n * v)                               # 沿着手臂 u、往旁边 v
ARM_IN = [_a(-60, -2.6), _a(-30, -1.5), _a(-12, -.90), _a(-5.6, -.66), _a(-4., -.60), _a(-2.4, -.52), _a(-1.0, -.44), _a(-.15, -.42), _a(.45, -.56), _a(1.05, -.66), _a(1.62, -.54), _a(1.98, -.18)]
_dx = O0[0] - 1.35; _c = lambda L: [(x + _dx, y) for x, y in L]
CHILD = _c([(-.02, -.58), (.28, -.98), (.56, -1.27), (.82, -1.44), (.76, -1.95), (.68, -2.56), (1.0, -2.64), (1.03, -3.1), (.99, -3.70), (.62, -3.84), (.64, -4.03), (1.16, -4.03), (1.23, -3.7), (1.27, -3.05), (1.35, -2.72), (1.45, -3.05), (1.49, -3.7), (1.52, -4.03), (2.04, -4.03), (2.06, -3.84), (1.74, -3.70), (1.73, -3.1), (1.72, -2.64), (2.04, -2.56), (1.96, -1.95), (1.91, -1.48), (2.05, -1.9), (2.09, -2.42), (2.00, -2.78), (2.20, -3.0), (2.42, -2.80), (2.36, -2.35), (2.33, -1.75), (2.10, -1.22), (1.74, -1.0), (1.50, -.90), (1.52, -.74), (2.05, -.48), (2.38, .05), (2.36, .55)])
HAIR = _c([(2.42, 1.45), (2.09, .98), (1.99, 1.84), (1.67, 1.12), (1.47, 2.02), (1.18, 1.12), (.95, 1.93), (.71, 1.02), (.44, 1.66), (.34, .60)])
BACK = _c([(.30, .05), (.64, -.48), (1.17, -.74), (1.20, -.90), (.96, -1.0), (.66, -.96), (.36, -.66), (.12, -.34)])
FING = [_a(1.98, .22)] + [q for u in (1.80, 1.40, 1.00, .60) for q in (_a(u + .15, .56), _a(u - .02, .70), _a(u - .19, .58), _a(u - .22, .20))]      # 四根指头，从那边包过来
ARM_OUT = [_a(.22, .46), _a(-.15, .42), _a(-1.0, .44), _a(-2.4, .52), _a(-4., .60), _a(-5.6, .66), _a(-12, .90), _a(-30, 1.5), _a(-60, 2.6)]
def _line():
    sharp = lambda A: np.vstack([np.linspace(a, b, 7)[:-1] for a, b in zip(A[:-1], A[1:])] + [np.array(A[-1:])])
    A, B, C, D = smooth(ARM_IN[3:] + CHILD, 7), sharp([CHILD[-1]] + HAIR + BACK[:1]), smooth(BACK + FING[:1], 7), smooth(FING + ARM_OUT[:-3], 7); return A, B, C, D
LA, LB, LC, LD = _line(); ONE = np.vstack([LA, LB, LC, LD]); _l1 = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(ONE, axis=0), axis=1))]); ONEL = _l1[-1]
ARMF = smooth(FING + ARM_OUT, 7); ARMP = np.vstack([smooth(ARM_IN + [_a(2.12, .04)] + FING[:1], 7), ARMF])               # 只有她的手（他被吹走以后）
def one_p(t):
    """画到哪了：跟着八拍走，一拍一段"""
    q = [0, .115, .20, .36, .50, .64, .80, .90, 1.0]; b = np.clip((t - .06) / (BEAT * .82), 0, 8); i = min(int(b), 7); f = b - i; return q[i] + (q[i + 1] - q[i]) * (f * f * (3 - 2 * f) * .75 + f * .25)
def face1(R, t, blink=False):
    """两个点，一道弯"""
    c, r = O0 + np.array([0, 2.0]) * S0, .62 * S0 * 1.1; at = lambda x, y: c + np.array([x, y]) * r
    for k, (q, x) in enumerate(((2.10, -.36), (2.23, .36))):
        if t > q: e = t - q; w = .30 * (1 + .9 * math.exp(-e / .05)); R.line([at(x, .10), at(x, .13)], w, RED, 1.3) if not blink else R.line([at(x - .16, .10), at(x + .16, .10)], .12, RED, 1.2)
    if t > 2.36: R.line(smooth([at(-.34, -.34), at(-.10, -.52), at(.18, -.50), at(.40, -.30)], 6), .15, RED, 1.2, b=ss(2.36, 2.52, t))
def oneline5(R, t, fill=False):
    p = one_p(t); R.bg = PAP
    if fill: R.fill(ONE, PAP, w=.5, gap=.5, pr=1.2, ov=0, ang=.7, seed=.3)
    R.line(ONE, .20, RED, 1.2, b=p, jit=.012, seed=.31, h=1.25); face1(R, t, 2.62 < t < 2.70)
def intro(R, t):
    page(R, [], t, (0, 0, 1, 0), PAP); oneline5(R, t); z = 1.10 - .10 * ss(0, 2.7, t); return (0.0, .0, z, 0), PAP
# ================= 风拿他当笔 =================
H0 = np.array(_a(1.25, .25))                                                 # 他的手在她手里的位置
CX, CZ, CS5 = (11.4, 22.9, 34.6), 7.6, 10.6                                   # 三个字在天上哪儿、多大
def _glyph(ch, k, seed): return [m * CS5 * 1.04 + [CX[k], CZ] for m in strokes(MED[ch], ch, seed, .55)]
#  每一笔什么时候写（起、止）
WR = {'大': [(3.62, 3.94), (4.16, 4.49), (4.62, 4.90)], '风': [(5.80, 6.10), (6.24, 6.86), (6.98, 7.22), (7.36, 7.60)], '吹': [(8.50, 8.64), (8.72, 8.92), (9.00, 9.12), (9.24, 9.41), (9.47, 9.62), (9.72, 9.95), (10.03, 10.28)]}
def _bez(a, da, b, db, n, bump, L=None, g=1.):
    """连笔：写完一笔，在空中兜一圈再写下一笔。bump 往镜头这边（负）还是那边兜多远"""
    x = np.linspace(0, 1, n)[:, None]; D_ = np.linalg.norm(b - a); L = L or (.55 * D_ + 1.6); p1, p2 = a + da * L, b - db * L; q = (1 - x) ** 3 * a + 3 * (1 - x) ** 2 * x * p1 + 3 * (1 - x) * x * x * p2 + x ** 3 * b; return np.column_stack([q[:, 0], bump * np.sin(np.pi * x[:, 0] ** g) ** 1.2, q[:, 1]])
def _path():
    u_ = lambda v: v / (np.linalg.norm(v) + 1e-9); SG = []; last, ld, lt = np.array(H0), u_(np.array([1., .1])), 3.36; bs = [-3.4, 2.6, -2.2, 3.0, -2.4, 2.2, -2.6]; k = 0
    for c, ch in enumerate('大风吹'):
        for j, (m, (a, b)) in enumerate(zip(_glyph(ch, c, (4, 6, 5)[c]), WR[ch])):
            m = smooth(m, 4); d0 = u_(m[min(3, len(m) - 1)] - m[0]); d1 = u_(m[-1] - m[-min(4, len(m))])
            if j == 0 and c:                                                 # 字和字之间：冲到镜头跟前，脸糊满画面，再掉头扎回去
                W = np.array([CX[c - 1] + 1.7, -12.2, CZ + 1.75]); w0, tw = np.array([last[0] + ld[0] * 3.2, -5.2, last[1] + ld[1] * 3.2 + .8]), (5.51, 8.244)[c - 1]; K_ = [(lt, last[0], 0, last[1]), (lt + (tw - lt) * .55, *w0), (tw - .05, *(W + [0, .3, 0])), (tw + .07, *(W + [.05, .2, .1])), (tw + (a - tw) * .62, (W[0] + m[0][0]) / 2 + 1.2, -5.0, m[0][1] + 1.6), (a, m[0][0], 0, m[0][1])]; q = np.array([hermite(K_, z) for z in np.linspace(lt, a, 110)]); RELAX.append(_bez(last, ld, m[0], d0, 200, -1.2, 6.)); SG.append(('t', lt, a, q))
            else: SG.append(('c', lt, a, _bez(last, ld, m[0], d0, 70, bs[k % 7], 7.5 if j == 0 else (.42 * np.linalg.norm(m[0] - last) + 1.0 if c == 2 else None))))
            SG.append(('w', a, b, np.column_stack([m[:, 0], np.zeros(len(m)), m[:, 1]]))); last, ld, lt = m[-1], d1, b; k += 1
    e = np.array([40.9, 9.2]); SG.append(('c', lt, 10.97, _bez(last, ld, e, u_(np.array([.3, 1.])), 40, -1.5, 4.))); return SG
from kid import strokes, MED
RELAX = []; SEG = _path()
def _resample():
    P, W, T, B = [], [], [], []; k = 0
    for kind, a, b, q in SEG:
        L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); n = max(int(L[-1] / .22), 6); x = np.linspace(0, L[-1], n); r = np.stack([np.interp(x, L, q[:, i]) for i in range(3)], 1); f = x / L[-1] if kind != 't' else np.interp(x, L, np.linspace(0, 1, len(L))); e = np.clip(np.minimum(x, L[-1] - x) / .5, 0, 1); w = .80 * (.55 + .45 * e) if kind == 'w' else np.full(n, .145); P.append(r); W.append(w); T.append(a + (b - a) * ((f * .6 + .4 * f * f * (3 - 2 * f)) if kind == 'w' else f)); c = r
        if kind == 't': z = RELAX[k]; k += 1; l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(z, axis=0), axis=1))]); c = np.stack([np.interp(x / L[-1] * l[-1], l, z[:, i]) for i in range(3)], 1)
        B.append(c)
    return np.vstack(P), np.concatenate(W), np.concatenate(T), np.vstack(B)
PP5, PW5, PT5, PB5 = _resample()
def trail(t, n):
    """飞过以后，兜到镜头跟前的那截线自己落回天上，松成一道弧"""
    k = 1 - np.exp(-np.maximum(t - PT5[:n], 0) / .10); return PP5[:n] + (PB5[:n] - PP5[:n]) * k[:, None]
def tip(t):
    """他（笔尖）在哪。风一停就往下掉"""
    p = np.array([np.interp(t, PT5, PP5[:, i]) for i in range(3)])
    if t > 10.97: e = max(t - 11.12, 0); p = p + np.array([0, 0, .25 * math.exp(-(t - 10.97) / .05) - 62 * e * e])
    return p
# 盯哪（x、y、z）、多远、俯仰、绕、焦距；fol 有几成是盯着他
CK = [(2.786, 0, 0, 0, 12, 1.5708, 0, 12, 0), (3.36, .2, 0, .2, 12.5, 1.5708, 0, 12, .10), (3.62, 1, 0, 1, 11, 1.50, .30, 11, .8), (4.05, CX[0] - 1, 0, CZ, 12.5, 1.52, .42, 11, .55), (4.62, CX[0], 0, CZ, 16.5, 1.56, .12, 12, .15), (5.0, CX[0] + .9, 0, CZ - .5, 20.2, 1.5708, 0, 12, 0), (5.46, CX[0] + 2.0, 0, CZ + .2, 20.6, 1.5708, 0, 12, 0), (5.60, CX[0] + 3.0, 0, CZ + .5, 20.0, 1.5708, 0, 12, 0), (5.90, CX[0] + 8, 0, CZ + 1, 12.5, 1.50, -.44, 10.5, .55), (6.35, CX[1], 0, CZ, 12.5, 1.53, -.40, 11, .55), (7.0, CX[1], 0, CZ, 16.6, 1.56, -.12, 12, .2), (7.45, CX[1] + .3, 0, CZ - .5, 20.0, 1.5708, 0, 12, 0), (8.19, CX[1] + 1.6, 0, CZ, 18.2, 1.5708, 0, 12, 0), (8.34, CX[1] + 2.6, 0, CZ, 17.4, 1.5708, 0, 12, 0), (8.62, CX[2] - 4, 0, CZ + 1, 12.5, 1.49, .46, 10.5, .55), (9.1, CX[2] - 1, 0, CZ, 13.0, 1.52, .34, 11, .5), (9.7, CX[2] - 1, 0, CZ, 17, 1.56, .10, 12, .2), (10.24, 22.2, 0, 7.0, 36.0, 1.5708, 0, 12, 0), (10.94, 21.4, 0, 7.2, 36.6, 1.5708, 0, 12, 0), (11.12, 31, 0, 6.8, 17, 1.5708, 0, 12, .8), (11.28, 40.9, 0, 6, 11, 1.5708, 0, 12, 1), (11.7, 40.9, 0, 6, 11, 1.5708, 0, 12, 1)]
def cam5(t):
    v = hermite(CK, t); tp = tip(t); f = float(np.clip(v[7], 0, 1)); T = v[:3] * (1 - f) + (tp + np.array([0, 0, -1.4 * ss(11.0, 11.2, t)])) * f; k = kick(t, .07) + .6 * snare(t, .05); sh = np.random.default_rng(int(t * 60)).normal(size=3) * .05 * k * v[3] / 14; return Cam3(T + sh, v[3] * (1 - .028 * k), min(v[4], 1.5708), v[5], .05 * math.sin(t * 2.1) * f, v[6])
def cloud(R, w, seed):
    """一朵云：一个鼓包挨一个鼓包，底下一道蓝影"""
    r = np.random.default_rng(seed); n = 4 + seed % 3; x = np.linspace(-1, 1, n) * w * .36; rr = (1 - .55 * np.abs(np.linspace(-1, 1, n)) ** 1.6) * w * r.uniform(.20, .27, n)
    for a, b in zip(x, rr): R.fill(ell((a, b * .55), b * 1.18, b, n=16), '#FFFFFF', w=w * .085, gap=.52, pr=1.0, ov=0, ang=.6 + a * .1, seed=.1 + a)
    R.line(smooth([(-w * .46, 0), (-w * .15, -.05 * w), (w * .2, .0), (w * .47, .01 * w)], 6), w * .07, '#FFFFFF', 1.05); R.line(smooth([(-w * .34, .06 * w), (0, .0), (w * .34, .05 * w)], 6), w * .030, '#8FD6FF', .9)
CLD = [(-7, 9, 12.5, 7, 1), (4.5, 14, 14.0, 9, 2), (15, 7, 1.0, 6, 3), (17, 20, 17., 12, 4), (27.5, 10, 13.5, 7, 5), (30, 24, 1.0, 14, 6), (40, 12, 4., 8, 7), (44, 22, 16., 12, 8), (6, -5.5, 2.4, 2.6, 9), (27, -5.0, 11.5, 2.4, 10), (-14, 20, 3., 12, 11), (16.6, -4.0, 11.0, 1.8, 12)]
def flypose(t, amp=1.):
    """攥着线，整个人在风里抖：手在上头，身子一节一节甩过去"""
    r = STAND.copy(); y = np.array([.10, .22, .5, .05, 0, .05, 0, .8, 1.2, .8, 1.2, .5]); w = amp * np.array([math.sin(t * 17 - q * 3.0) for q in y]) * (.04 + .30 * y); r[[HL, HR]] = [(-.13, 3.30), (.13, 3.30)]; r[[EL, ER]] = [(-1.05, 2.05), (1.05, 2.05)]; r[HEAD] = [0, 1.92]; r[[FL, FR]] = [(-.34, -.78), (.30, -.72)]; r[[KL, KR]] = [(-.30, -.10), (.30, -.06)]; r[:, 0] += w; r[[FL, KL], 0] -= .16 * abs(math.sin(t * 23)) * amp; r[[FR, KR], 0] += .16 * abs(math.cos(t * 21)) * amp; return r
def him5(R, D, c, t):
    """他：站着 → 被吹横了 → 满天飞"""
    if t < 3.40:                                                             # 手还在她手里，身子先飘起来
        a = -1.02 + 1.12 * snap(t - 2.80, 2.2, .42) + .16 * math.sin(t * 19) * ss(2.9, 3.1, t); hv = np.array([-math.cos(a), -math.sin(a)]); q = ss(2.79, 2.90, t); r = flypose(t, q); st = STAND.copy(); st[HL], st[EL] = [(-1.16, 1.95), (-.66, 1.45)]; r = st * (1 - q) + r * q; g = r[HL] * [1, 1]; e = np.array([hv[1], -hv[0]]); o = H0 - (g[0] * e + g[1] * hv) * S0; P = put(r, o, hv, S0); s = S0; p3 = lambda n0: D.card(n0, (0, 0), (0, 0, 0), Z3(1, 0, 0), Z3(0, 0, 1), dz=-.1)
    else:
        p, q = tip(t), tip(t + .03); m, z0 = c.p(p); m2, _ = c.p(q); v = m2 - m; v = v / (np.linalg.norm(v) + 1e-6); vo = tip(t - .05); mo, _ = c.p(vo); v2 = m - mo; v2 = v2 / (np.linalg.norm(v2) + 1e-6); hv = -(v * .5 + v2 * .5); hv = hv / (np.linalg.norm(hv) + 1e-6); kn = float(np.clip((c.f / z0 - .95) / .6, 0, 1)) if t < 10.9 else ss(10.93, 11.02, t); hv = hv * (1 - kn) + np.array([.16 * math.sin(t * 9), 1.]) * kn; hv = hv / (np.linalg.norm(hv) + 1e-6); s = 1.30 + .30 * (1 - ss(3.4, 3.8, t)); r = flypose(t, 1 - .5 * kn); r = r if t < 11.0 else hang(t) * ss(11.12, 11.2, t) + r * (1 - ss(11.12, 11.2, t)); e = np.array([hv[1], -hv[0]]); g = (r[HL] + r[HR]) / 2 if t < 11.0 else r[HL]; o = -(g[0] * e + g[1] * hv) * s; P = put(r, o, hv, s); p3 = lambda n0: D.card(n0, (0, 0), p, c.X, c.Y, dz=-2.6)
    hap = ss(7.4, 8.4, t); n0 = len(R.S); V = np.zeros((12, 2)); V[HEAD] = -hv * 9; lk = hv * [1, 1]; e = np.array([hv[1], -hv[0]]); kid(R, P, V, HSTY, s, 'scream' if t < 7.9 or t > 11.14 else 'grin' if t < 10.99 else 'flat', (float(lk @ [1, 0]), float(lk @ [0, 1])) if t < 10.99 else (0, 0) if t < 11.06 else (0, -.9), .95 * (.8 + .2 * math.sin(t * 30)) if t < 7.9 or t > 11.14 else .0, 0, 1.35, stool=False, hs=1.1, fist='LR' if 2.9 < t < 11.12 else 'L', turn=0., blink=False); p3(n0)
def gust(R, D, c, t, g, n=46):
    """风：白道道从左往右刮，有远有近，镜头是从风里穿过去的"""
    r = np.random.default_rng(3); T = c.T;
    for j in range(n):
        y, sp, z, L, ph, a, w = r.uniform(-5, 16), r.uniform(18, 30), r.uniform(-1, 1), r.uniform(2.5, 7.5), r.uniform(0, 1), r.uniform(.05, .35), r.uniform(.03, .09); W_ = 15 + max(y, 0) * .9; x = T[0] + ((ph * 2 * W_ + sp * t - T[0]) % (2 * W_)) - W_; zz = T[2] + ((z * W_ * .6 + 7.3 * j - T[2]) % (W_ * 1.25)) - W_ * .62; u = np.linspace(0, 1, 12); D.line3(np.stack([x + L * u, np.full(12, y), zz + a * np.sin(u * 5 + t * 3 + j)], 1), w * g, '#FFFFFF', pr=.95, taper=.3, seed=j * .13, chunk=0)
def palm5(R, D, t):
    """她的手：一直在那儿，线从她手心里放出去"""
    n0 = len(R.S); R.fill(ARMP, PAP, w=.42, gap=.5, pr=1.25, ov=0, ang=.8, seed=.3); R.line(smooth(ARM_IN + [_a(2.12, .04)] + FING[:1], 7), .20, RED, 1.2, seed=.31, h=1.25, jit=.01); R.line(ARMF, .20, RED, 1.2, seed=.33, h=1.25, jit=.01); D.card(n0, (0, 0), (0, 0, 0), Z3(1, 0, 0), Z3(0, 0, 1), dz=-.2)
def fly5(R, t, c=None, tg=None):
    """c 换一个镜头，tg 风自己的时间（结尾倒着放的时候用）"""
    c = c or cam5(t); R.bg = SKY5; D = Deep(R, c, None); e = t - T1; ang = .12
    if e < .30: flood(R, PAP, 1, .3, seed=9, cam=(0, 0, .98, 0))
    flood(R, SKY5, min((e + .03) / .24, 1), 1.45, seed=11, cam=(0, 0, .98, 0)); D.add(3e6, D.take(0))
    for x, y, z, w, sd in CLD:
        g = ss(2.95, 3.4, t); b = np.array([x + (t - 6) * (.35 + .2 * (sd % 3)), y, z]); d = c.d(b)
        if d < 1.2 or g <= 0: continue
        n0 = len(R.S); cloud(R, w, sd); D.card(n0, (0, 0), b, c.X * g, c.Y * g)
    # 线
    k = PT5 <= t; n = int(k.sum()); wob = np.sin(np.arange(n) * .35 - t * 16) * .05
    if n > 2 and t > 3.40:
        Q = np.vstack([trail(t, n), tip(t)]); W = np.concatenate([PW5[:n], PW5[n - 1:n]]); age = np.clip((t - np.append(PT5[:n], t)) / .5, 0, 1); Q = Q + np.stack([np.zeros(n + 1), np.zeros(n + 1), np.append(wob, 0) * (W < .3)], 1); m_ = int(np.searchsorted(PT5, WR['吹'][-1][1] + .02)); f_ = ss(11.02, 11.20, t); Q[m_:] = Q[m_:] * (1 - f_) + (Q[m_] + (tip(t) - Q[m_]) * np.linspace(0, 1, len(Q) - m_)[:, None]) * f_ if t > 11.0 else Q[m_:]; D.line3(Q, W, RED, chunk=4, pr=1.25, seed=.31, h=1.3); D.line3(Q + [.03, -.01, .05], W * .62, RED, chunk=4, pr=1.3, seed=.77, h=1.2, dz=-.02)
    gust(R, D, c, t if tg is None else tg, ss(2.80, 2.95, t) * (1 - ss(10.80, 10.97, t))); palm5(R, D, t); him5(R, D, c, t); D.flush()
    if t > 11.16:                                                            # 一头扎进云里
        q = ss(11.16, 11.50, t)
        flood(R, '#FFFFFF', ss(11.36, 11.49, t), .1, seed=5, cam=(0, 0, 1, 0), pr=1.) if t > 11.36 else None
        for j in range(24): w_ = 6.6 + 1.6 * (j % 3); x, y = -8.6 + 3.4 * (j % 6) + (j // 6) * 1.1, -9.0 - 3.0 * (j // 6) + 1.0 * math.sin(j * 2.1) + 15.5 * q ** 1.15; n0 = len(R.S); cloud(R, w_, j + 3); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.array([x, y, x, y], np.float32)) for A in R.S[n0:]]
    return (0, 0, 1, 0), SKY5
# ================= 掉下来：一圈凳子，鼓响一下坐下一个 =================
RA, RB = 7.0, 3.72
def ringR(a=RA, b=RB):
    """→ 脑袋在哪、朝外的方向"""
    H = EH * [a / 7.45, b / 3.12]; n = H / [a * a, b * b]; n = n / np.linalg.norm(n, axis=1, keepdims=True); d = n * .6 + H / np.linalg.norm(H, axis=1, keepdims=True) * .4; return H, d / np.linalg.norm(d, axis=1, keepdims=True)
RH, RD = ringR(); RS = RH + RD * 1.84                                        # 脑袋、朝外、凳子
def disc(R, seed=.2, c=YEL5, k=1.):
    """黄的一块：玩的地方。外头是没画过的白纸"""
    a = np.linspace(0, 2 * np.pi, 49)[:-1]; E = np.stack([np.cos(a) * (RA + 2.35), np.sin(a) * (RB + 2.35)], 1) * k * (1 + .018 * np.sin(a * 7 + 1) + .012 * np.sin(a * 13))[:, None]; R.fill(E, c, w=1.15, gap=.5, pr=1.02, ang=.42, seed=seed, ov=.25); R.fill(E, c, w=1.0, gap=.55, pr=1., ang=-.75, seed=seed + .3, ov=.2); return E
def behind(r, sd):
    """一只手背在身后。从头到尾，圈里每个人都是这样坐的"""
    r = r.copy(); h, e, g = (HL, EL, -1) if sd == 'L' else (HR, ER, 1); r[h] = (g * .04, .60); r[e] = (g * .70, .70); return r
HIDE = ['LR'[(i * 7 // 3) % 2] for i in range(16)]
HIT5 = [(11.65, 2), (11.99, 2), (12.20, 1), (12.33, 1), (12.51, 1), (12.84, 2), (13.01, 2), (13.19, 2), (13.37, 2), (13.47, 1)]; ORD5 = [1, 12, 4, 9, 14, 7, 2, 11, 5, 15, 0, 8, 3, 10, 13, 6]      # 谁先坐下。6 号坐的是他够着的那一把
def seated(H5=HIT5, O5=ORD5):
    T = np.full(16, 99.); k = 0
    for q, n in H5:
        for _ in range(n):
            if k < 16: T[O5[k]] = q + .02 * _; k += 1
    return T
ST5 = seated()
def ringkids(R, t, T, look=(0, 0), only=None, mood='grin', gape=None, blow=None, sty=None, lean=None, V0=None, shut=False, push=None):
    """一圈人。T 每个人哪一刻坐下；没坐的只有凳子"""
    for i in range(16):
        if only is not None and i not in only: continue
        d, S = RD[i], RS[i] + (0 if push is None else push(i)); e = t - T[i]; u = -d; v = np.array([-u[1], u[0]])
        if e < -.17: seat(R, S, u, .92, .075); continue
        r = behind(REST + idle(t * 1.3, i) * .5, HIDE[i]); f = min(max((e + .17) / .17, 0), 1); off = d * 5.5 * (1 - f) ** 1.1; sq = .55 * math.exp(-max(e, 0) / .07) * math.cos(max(e, 0) * 30) if e > 0 else -.25
        r[HEAD, 1] -= .55 * max(sq, 0); r[CHEST, 1] -= .3 * max(sq, 0); b = 0. if blow is None else blow(i); ln = 0. if lean is None else lean(i); r[HEAD, 1] += .30 * ln; r[HEAD, 0] += .10 * math.sin(t * 7 + i * 1.9) * (1 if T[i] < 90 else 0); r[CHEST, 1] += .12 * ln
        if f < 1: seat(R, S, u, .92, .075); r[[FL, FR]] = [(-.5, -.2), (.4, -.75)]
        P = put(r, S + off, u, .92); lk = np.asarray(look(i) if callable(look) else look, float) - P[HEAD]; lk = lk / (np.linalg.norm(lk) + 1e-6); V = np.zeros((12, 2)); V[HEAD] = (u * 16 if e < 0 else v * 3 * math.cos(t * 9 + i * 1.9)); g = 0. if gape is None else gape(i)
        if b > 0: V[HEAD] = u * 5 * b
        kid(R, P, V, STY[i] if sty is None else sty(i), .92 * 1.05, mood if not callable(mood) else mood(i), lk, g, b, 1.12, stool=f >= 1, hs=1.07, sq=max(sq, 0) * .6, hide=HIDE[i])
def slackline(R, a, t, k, w=.155, end=(-13.5, 8.6), z=1.):
    """他手里的线，一直通到圈外头去。k 0 绷直 1 松在地上"""
    a, e = np.asarray(a, float), np.asarray(end, float); x = np.linspace(0, 1, 60)[:, None]; d = e - a; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); q = a + d * x + n * (np.sin(x * 7.5 + .6) * 1.15 + np.sin(x * 17) * .30) * k * np.sin(np.pi * np.minimum(x * 1.6, 1)) ** .8; R.line(q, w, RED, 1.25, seed=.31, h=1.25, jit=.006); return q
def zoom5(t):
    """离地多远"""
    z = .60 * math.exp(-.80 * max(13.47 - t, 0)); z += .22 * ss(14.10, 14.62, t); return z
def hang(t):
    """掉的时候：手举着线，手脚乱蹬"""
    r = STAND.copy(); w = t * 21; r[[HL, HR]] = [(-.20, 3.15), (1.15, 1.95 + .3 * math.sin(w))]; r[[EL, ER]] = [(-.92, 1.95), (.90, 1.20)]; r[[FL, FR]] = [(-.62 + .22 * math.sin(w), -.50 + .22 * math.cos(w)), (.58 + .22 * math.cos(w), -.52 + .2 * math.sin(w))]; r[[KL, KR]] = [(-.52, .02), (.52, .04)]; return r
SEAT6 = RS[6] - RD[6] * .10                                                 # 他够着的那把凳子
def fall_scr(t):
    """他在画面里：屁股底下那个点、多大、歪多少"""
    K_ = [(11.40, .6, -1.9, 3.0, .35), (11.75, .3, -1.7, 2.15, .10), (12.33, -.45, -.85, 1.42, -.28), (12.90, .15, -.40, 1.02, .22), (13.22, .62, -1.0, .74, .05), (13.42, .60 * SEAT6[0], .60 * SEAT6[1] + .05, .60, 0.)]
    if t < 13.45: return hermite(K_, t)
    a = K_[-1][1:]; b = (0., -.86, .70, 0.); u = min((t - 13.45) / .25, 1); return np.array([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 1.5 * 4 * u * (1 - u), a[2] + (b[2] - a[2]) * u, 2 * math.pi * u * (u < 1)])
def fall5(R, t):
    z = zoom5(t); k = kick(t, .07) + .6 * snare(t, .05); bang = math.exp(-max(t - 13.70, 0) / .09) * (t > 13.70); s = shake(R, t, .03, z) + R.rng.normal(size=2) * .10 * bang / z; cam = (s[0], s[1], z * (1 + .015 * k), 0.); R.bg = PAP; page(R, [], t, cam, PAP); disc(R); R.bg = YEL5
    p = fall_scr(t); pos, sc, tl = p[:2] / z, p[2] / z, p[3]; land_ = t > 13.70; gone = ss(13.47, 13.56, t)
    look = pos + np.array([0, 1.8 * sc]); ringkids(R, t, ST5, look, gape=lambda i: .55 * snare(t, .16) if (i + int(t / BEAT)) % 3 == 0 and t < 13.7 else (.75 * bang if i % 2 else 0) if land_ else 0., lean=lambda i: .7 * bang + 1.0 * snap(t - 14.37, 4., .5) * (t > 14.37))
    for i in range(16):
        if ST5[i] < 90: crumbs(R, RS[i], t - ST5[i], 1.1, '#FFFFFF', i)
    if not land_: r = hang(t); mood, gp, lk = 'scream', .7 + .2 * math.sin(t * 25), (0, -.6) if t < 13.2 else (.2, -1.)
    else:                                                                   # 一屁股坐在正当中
        e = t - 13.70; sit = STAND.copy(); sit[HIP] = [0, -.38]; sit[CHEST] = [0, .42]; sit[HEAD] = [0, 1.30]; sit[[KL, KR]] = [(-.55, -.02), (.55, -.02)]; sit[[FL, FR]] = [(-.98, -.56), (.98, -.56)]; sit[[HL, HR]] = [(-.92, .62), (.80, -.42)]; sit[[EL, ER]] = [(-.72, .15), (.68, .08)]; up = STAND.copy(); up[[HL, HR]] = [(-.78, .55), (.62, .05)]; up[[EL, ER]] = [(-.66, .92), (.62, .80)]; q = .5 * math.exp(-e / .08) * math.cos(e * 28); sit[HEAD, 1] -= q * .7; sit[CHEST, 1] -= q * .4; r = keyed(t, [(13.7, sit), (14.24, up)], 4., .5) + idle(t) * .5 * (t > 14.4); x = math.sin((t - 13.8) * 6.3); mood, gp, lk = 'flat', .5 * math.exp(-e / .12), (x * .95 if t > 13.95 else 0, .1)
    P = put(r, pos, (math.sin(tl), math.cos(tl)), sc); slackline(R, P[HL], t, ss(13.50, 13.95, t), .155 * (sc if t < 13.6 else 1.) ** .5 * (1 + .5 * (1 - ss(11.6, 13., t))), end=np.array([-8.6, 5.6]) / z if t < 13.45 else np.array([-8.6, 5.6]) / .60); V = np.zeros((12, 2)); V[HEAD] = [0, -9] if not land_ else [0, 0]; crumbs(R, pos + [0, -.4], t - 13.70, 2.6, '#FFFFFF', 3); kid(R, P, V, HSTY, sc, mood, lk, gp, 0, 1.3, stool=False, hs=1.1, fist='L', blink=14.10 < t < 14.16); crumbs(R, SEAT6 + [0, .9], t - 13.47, 1.8, '#FFFFFF', 5)
    if t < 11.78:                                                           # 从云里钻出来
        q = ss(11.50, 11.78, t)
        for j in range(14): a = j * 2.399; rr = (1.5 + 10.5 * q ** 1.3 + .5 * (j % 4)) / z; w_ = (7.5 - 3.5 * q) / z; n0 = len(R.S); cloud(R, w_, j + 3); D_ = np.array([math.cos(a) * rr * 1.2, math.sin(a) * rr * .8 - w_ * .2], np.float32); [A.__setitem__((slice(None), slice(0, 4)), A[:, 0:4] + np.tile(D_, 2)) for A in R.S[n0:]]
    return cam, PAP
# ================= 开场五字 =================
C0 = [c[1] for c in CH(0)]
ZB = 1.16                                                                    # 离多近
WORDS5 = [(CH(0)[i][0], x, side) for i, (x, side) in enumerate([(-5.75, 1), (-2.72, 1), (2.72, -1), (5.75, -1)])]      # 字、最后停在哪（画面）、从哪边来（1 左 -1 右）
def side5(i, w):
    """第 i 个人这一口吹不吹"""
    x = RH[i][0]; return (x < -2.6) if w in (0, 1) else (x > 2.6) if w in (2, 3) else True
def breath(i, t):
    """鼓多少腮帮子：先憋足，字出来的时候一口吹掉"""
    b = 0.
    for w, q in enumerate(C0):
        if side5(i, w): e = t - q; b = max(b, ss(-.30, -.05, e) if e < 0 else math.exp(-max(e - .16, 0) / .16) if e < .55 else 0.)
    return b
def lean5(i, t): return sum((-.55 * ss(-.34, -.06, t - q) * (t < q) + 1.15 * math.exp(-max(t - q, 0) / .20) * (t >= q)) for w, q in enumerate(C0) if side5(i, w) and -.4 < t - q < .9)
def him_x(t):
    """他被字挤着走（画面坐标）"""
    e = lambda q: snap(t - q - .05, 2.9, .5) if t > q + .05 else 0.; return 1.9 * e(C0[0]) + 1.1 * e(C0[1]) - 3.0 * e(C0[2]) + .0 * e(C0[3])
def shove5(i, t):
    """字砸下来，两边的人被顶出去"""
    if abs(RH[i][1]) > 2.2: return 0
    a = snap(t - C0[0] + .02, 2.6, .5) if RH[i][0] < 0 else snap(t - C0[3] + .02, 2.6, .5) if RH[i][0] > 0 else 0.; return np.array([np.sign(RH[i][0]) * 1.55 * a, 0.])
def blow5(R, t):
    e4 = t - C0[4]; pz_ = snap(e4, 2.6, .7) if e4 > 0 else 0.; z = ZB + (1.42 - ZB) * pz_; k = kick(t, .07) + .6 * snare(t, .05); sl = math.exp(-max(e4, 0) / .10) * (e4 > 0); s = shake(R, t, .03, z) + R.rng.normal(size=2) * .10 * sl; cam = (s[0], s[1], z * (1 + .012 * k), 0.); R.bg = PAP; page(R, [], t, cam, PAP); disc(R); R.bg = YEL5
    x = him_x(t); ph = [t - q for q in C0]; mv = max([math.exp(-max(e - .02, 0) / .22) * (e > .02) for e in ph[:4]] + [0]); dr = 0 if ph[0] < 0 else (1 if ph[2] < 0 else -1); sq_ = snap(ph[3] - .05, 3.4, .4) if ph[3] > .05 else 0.                        # 被两边的字夹扁
    look = np.array([x / z, .3]); ringkids(R, t, ST5, look, blow=lambda i: breath(i, t), lean=lambda i: lean5(i, t), gape=lambda i: 0., push=lambda i: shove5(i, t))
    # 一口口气
    for w, q in enumerate(C0):
        e = t - q
        if not -.02 < e < .50: continue
        for i in range(16):
            if not side5(i, w): continue
            o = RH[i] - RD[i] * .80; to = np.array([x / z, -.1]); d = to - o; L = np.linalg.norm(d); d = d / L; n = np.array([-d[1], d[0]])
            for j in range(4): f = ((e * 4.2 + j * .27 + i * .11) % 1); a, b = max(f - .30, 0) * L * .95, f * L * .95; u = np.linspace(a, b, 9)[:, None]; g = min(e / .05, 1) * (1 - ss(.30, .50, e)); R.line(o + d * u + n * ((j - 1.5) * .16 * (1 + u * .10) + .10 * np.sin(u * 2.2 - t * 30 + j)), (.07 + .05 * (j % 2)) * g + .001, '#FFFFFF', 1.1, taper=.3)
    # 四个字，两边往中间挤
    nw = len(R.S)
    for w, (ch, x1, sd) in enumerate(WORDS5):
        e = t - C0[w]
        if e < -.02: continue
        a = snap(e + .02, 2.8, .52); xx = x1 - sd * 4.5 * (1 - a) + sum(sd * .55 * math.exp(-max(t - C0[q], 0) / .12) * (t > C0[q]) for q in range(w + 1, 4) if WORDS5[q][2] == sd); sz = 3.05 * (1 + .18 * math.exp(-max(e, 0) / .08)); gone = pz_ * 9.; han(R, ch, (xx + np.sign(x1) * gone) / z, (.02 + .06 * math.sin(t * 6 + w)) / z, sz / z, min((e + .04) / .10, 1), INK, rot=-sd * .30 * math.exp(-max(e, 0) / .10) + .03 * math.sin(t * 5 + w), seed=w + 2, wild=.9, keep=True)
    # 他
    r = STAND + idle(t) * .5; w_ = t * 27; q = min(mv * 1.4, 1) * (e4 < 0); fly = r.copy(); fly[[HL, HR]] = [(-1.05, 1.75 + .25 * math.sin(w_)), (1.0, 1.95 + .25 * math.cos(w_))]; fly[[EL, ER]] = [(-.80, 1.15), (.80, 1.20)]; fly[[FL, FR]] = [(-.55 - .25 * dr, -.45 + .12 * math.sin(w_)), (.45 - .25 * dr, -.35 + .12 * math.cos(w_))]; fly[[KL, KR]] = [(-.40, -.02), (.42, .02)]; r = r * (1 - q) + fly * q; tl = .42 * dr * mv * (e4 < 0); sc_, y0 = ZB, -1.244 * ZB
    if sq_: th = 1 - .30 * sq_ * (1 - ss(0, .06, e4)); r = r * [th, 1 + .22 * sq_ * (1 - ss(0, .06, e4))]; r[[HL, HR]] = r[[HL, HR]] * (1 - sq_) + np.array([(-.20, 2.95), (.20, 2.95)]) * sq_; r[[EL, ER]] = r[[EL, ER]] * (1 - sq_) + np.array([(-.72, 2.0), (.72, 2.0)]) * sq_
    mood, gp = 'scream', .25 + .55 * mv; cr = 0.
    if e4 > -.02: cr = ss(-.02, .05, e4) * (.62 + .10 * math.sin(e4 * 22) * math.exp(-e4 * 5)); r = STAND * [1 + .55 * cr, 1 - .62 * cr]; r[[HL, HR]] = [(-1.35, .25), (1.35, .25)]; r[[EL, ER]] = [(-.9, .35), (.9, .35)]; r[[FL, FR]] = [(-.8, -.66), (.8, -.66)]; r[[KL, KR]] = [(-.6, -.35), (.6, -.35)]; gp = .55 * cr; q = ss(0, .30, e4); sc_ = ZB + (1.058 - ZB) * q; y0 = -1.244 * ZB * (1 - q) + (-2.55 + .68 * 1.058) * q
    if t < C0[0]: mood, gp = 'flat', 0.
    P = put(r, np.array([x * (1 - ss(0, .2, e4)) + .1 * ss(0, .2, e4), y0]) / z, (math.sin(tl), math.cos(tl)), sc_ / z); V = np.zeros((12, 2)); V[HEAD, 0] = 13 * mv * dr * (e4 < 0); n1 = len(R.S); slackline(R, P[HL], t, 1 - .85 * mv, .155 * (1 + .2 * pz_), end=np.array([-8.6, 5.6]) / .60); R.S[nw:nw] = [R.S.pop() for _ in range(len(R.S) - n1)][::-1]          # 线在字底下
    if e4 > -.16: y = 1.42 + 12 * max(-e4 / .14, 0) + (.10 * math.sin(e4 * 24) * math.exp(-e4 * 6) if e4 > 0 else 0); han(R, CH(0)[4][0], .1 / z, (y + .75) / z, 5.04 / z, 1, INK, rot=.07 * math.exp(-max(e4, 0) * 4) * math.sin(e4 * 24), seed=4, wild=1.2, wt=.122, keep=True); crumbs(R, np.array([.1, -1.55 - .6 * ss(0, .3, e4)]) / z, e4, 2.0 / z, '#FFFFFF', 3) if e4 > 0 else None
    kid(R, P, V, HSTY, sc_ / z, mood, (-.9 * dr, 0) if e4 < 0 and dr else (math.sin(t * 7), .1), gp, 0, 1.3 + .2 * mv, stool=False, hs=1.1, fist='L', sq=(-.45 * sq_ if e4 < 0 else 0) + .9 * cr, blink=False)
    return cam, PAP
def open5(R, t): return intro(R, t) if t < T1 else fly5(R, t) if t < 11.50 else fall5(R, t) if t < 14.62 else blow5(R, t)
