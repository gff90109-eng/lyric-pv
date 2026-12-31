# -*- coding: utf-8 -*-
"""演员。姿势都是十二个点（同 kid.REST），x 往前，y 往上，原点在屁股底下。
walk / run：脚落地不滑，屁股先沉后起，胳膊跟腿反着甩，手和头慢半拍。
lagged：同一个动作，头、手肘、手依次晚一点到——动作就有了拖尾。
keyed：一个姿势猛地换到下一个，先往回缩一点，冲过头，再收回来。"""
import math, numpy as np
from kid import HEAD, CHEST, HIP, EL, HL, ER, HR, KL, FL, KR, FR, ST
LAGS = np.zeros(12); LAGS[[HEAD]] = .045; LAGS[[EL, ER]] = .030; LAGS[[HL, HR]] = .065; LAGS[CHEST] = .015
def ik(a, b, l1, l2, side=1):
    """两节的腿或胳膊：肩 a 手 b，中间的弯往哪边"""
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = np.linalg.norm(d) + 1e-9; q = min(L, (l1 + l2) * .999); x = (q * q + l1 * l1 - l2 * l2) / (2 * q); h = math.sqrt(max(l1 * l1 - x * x, 0)); u = d / L; return a + u * x + np.array([-u[1], u[0]]) * h * side
def _foot(ph, A, lift, st):
    """一只脚：踩在地上往后退，再抬起来甩到前面"""
    ph %= 1
    if ph < st: return A * (1 - 2 * ph / st), 0., 0.
    q = (ph - st) / (1 - st); e = q * q * (3 - 2 * q); return -A + 2 * A * e, lift * math.sin(math.pi * min(q * 1.12, 1)) ** .85, 1.
def gait(ph, A=.62, lift=.42, st=.60, bob=.10, lean=.10, arm=.85, bend=.5, g=1., head=.0, low=0.):
    """走。ph 走了几圈（一圈两步）；一圈走的路 = stride(A, st)。g 0 小孩 1 大人"""
    hy, cy, dy, gy = .36 + .24 * g, 1.14 + .58 * g, 2.0 + .62 * g, -.68 - .37 * g; l1 = (hy - gy) * .54; l2 = (hy - gy) * .54; P = np.zeros((12, 2)); w = 4 * math.pi; b = -bob * math.cos(w * (ph - .10)); hip = np.array([.03 * math.sin(w * ph), hy + b - low - .04]); P[HIP] = hip
    for k, f, o in ((KL, FL, 0.), (KR, FR, .5)): x, y, _ = _foot(ph + o, A, lift, st); P[f] = (x - .02, gy + y); P[k] = ik(hip, P[f], l1, l2, 1)
    b2 = -bob * math.cos(w * (ph - .17)); P[CHEST] = hip + np.array([math.sin(lean) * (cy - hy), math.cos(lean) * (cy - hy) + (b2 - b) * .5]); b3 = -bob * math.cos(w * (ph - .24)); P[HEAD] = P[CHEST] + np.array([math.sin(lean * .5 + head) * (dy - cy), math.cos(lean * .5 + head) * (dy - cy) + (b3 - b2) * .8])
    for e, h, o in ((EL, HL, .5), (ER, HR, 0.)):                         # 胳膊跟同边的腿反着
        q = math.cos(2 * math.pi * (ph + o - .02)); s = -arm * q; f = s + bend * (.55 + .45 * -q) ; ua, fa = .62 + .06 * g, .60 + .06 * g; P[e] = P[CHEST] + ua * np.array([math.sin(s), -math.cos(s)]) + [0, -.05]; P[h] = P[e] + fa * np.array([math.sin(f + .15), -math.cos(f + .15)])
    P[ST] = 0; return P
def stride(A=.62, st=.60): return 2 * A / st
RUN = dict(A=.80, lift=.70, st=.36, bob=.16, lean=.34, arm=1.15, bend=1.55, head=-.18)
SNEAK = dict(A=.62, lift=.75, st=.62, bob=.07, lean=.30, arm=.35, bend=1.9, head=.10, low=.14)
TRUDGE = dict(A=.46, lift=.16, st=.68, bob=.07, lean=.30, arm=.22, bend=.12, head=.42)
def flip(P, sg): return P * [sg, 1] if sg > 0 else (P * [-1, 1])
def lagged(fn, t, lag=LAGS, k=1., pin=()):
    """fn(t) → 世界里的十二个点。头和手晚一点到。pin：这些点不许晚（抓着东西）"""
    L = np.array(lag) * k; L[list(pin)] = 0; P = np.array(fn(t), float)
    for q in np.unique(L):
        if q > 0: i = np.where(L == q)[0]; P[i] = np.asarray(fn(t - q))[i]
    return P
def moving(fn, t, lag=LAGS, k=1., pin=()): P = lagged(fn, t, lag, k, pin); return P, np.clip((P - lagged(fn, t - 1 / 60, lag, k, pin)) * 60, -40, 40)
def snap(e, f=4.2, z=.42):
    """0→1，冲过头再收回来"""
    if e <= 0: return 0.
    w = 2 * math.pi * f; return 1 - math.exp(-z * w * e) * math.cos(w * math.sqrt(1 - z * z) * e)
def keyed(t, K, f=4.2, z=.42, anti=.10, ta=.07):
    """K：[(时刻, 姿势)…]。换之前先往反方向缩一下"""
    P = np.asarray(K[0][1], float)
    for (t0, q0), (t1, q1) in zip(K, K[1:]):
        q0, q1 = np.asarray(q0, float), np.asarray(q1, float)
        if t < t1 - ta: break
        P = P - (q1 - P) * anti * math.sin(math.pi / 2 * (t - t1 + ta) / ta) if t < t1 else P + (q1 - P) * (snap(t - t1, f, z) * (1 + anti) - anti)
    return P
def idle(t, i=0, g=1.):
    """站着也不是死的：换重心、喘气。加到姿势上"""
    a, b = math.sin(t * 1.7 + i * 2.1), math.sin(t * 3.1 + i); D = np.zeros((12, 2)); D[HIP] = [.07 * a, -.02 * abs(a)]; D[CHEST] = [.02 * a, .025 * b]; D[HEAD] = [-.05 * a, .035 * b]; D[[EL, ER]] = [.03 * a, .02 * b]; D[[HL, HR]] = [.05 * a, .01 * b]; D[[KL, KR]] = [.05 * a, 0]; return D
def put(P, at, d=(0, 1), s=1., sg=1):
    """放到页面上：at 原点，d 头朝哪，s 大小，sg 朝右 1 朝左 -1"""
    d = np.asarray(d, float); d = d / np.linalg.norm(d); e = np.array([d[1], -d[0]]); return np.asarray(at, float) + (P[:, :1] * sg * e + P[:, 1:] * d) * s
