# -*- coding: utf-8 -*-
"""35.62 - 43.94: he swells with every word until he sees nothing else; there is no end to the noughts, until they all come back to him; and what was in that head was one bare bulb"""
from stage import *
from moves import *
import sk_C as VC      # who comes before: the fish
import sk_E as VE      # who comes after: the god. what is left of this head is going to be his
from puffer import pupil, skin
S = begin(); T4 = [at_(4, i) for i in range(7)]; T5 = [at_(5, i) for i in range(7)]; SN = [h for h in C_.snare if 35.6 < h < 43.95]; POP = [43.32, 43.59, 43.86]
FLESH = rgb('#120006', '#5a0320', '#c8184e', '#ff5f86', '#ffb8b8', '#fff0ea')
def steps(t, T, V, w=20., z=.38, breath=.05):
    """grows by V at every T, and draws breath just before"""
    return sum(v * spring(t - x, w, z) for x, v in zip(T, V)) - breath * sum(ss(x - .16, x - .02, t) * (t < x) for x in T[1:])
@hold
def mug(n, C, k=3000):
    """a face with deep shadows, for being blown up"""
    A = statue(n, C, light=(-.5, .6, .75), seed=3, ao=.95, cav=.65, k=1.08, streak=.22, jit=.08); lo, sc = CUT.get(n, (-9, 1.)); A = turn(pick(A, mid(A)[:, 1] > lo), None, (0, -(max(lo, -.5) + .5) / 2 * sc, 0), sc); return fit(turn(A, rot(LOOKS.get(n, (0, 0.))[1])[0]), k)
RB = np.array([.52, .60, .52], F)
def swell_pt(P, b): P = np.asarray(P, F); return P * (1 - b + b / np.linalg.norm(P / RB))
PUMP = [h for h in C_.beats if 35.4 < h < 39.55]; WAY = .34      # the air comes in gulps, one to a beat, and takes so long to get through a letter
def gulp(c, puff, seed, t, side):
    """a letter is a hose: one sees the air go through it, towards the face"""
    A = tube(c, puff, seed); B = tube(c, puff + .050, seed); x = A['P'][..., 0] * side; l = np.zeros_like(x)
    for h in PUMP:
        q = (t - h) / WAY
        if -.3 < q < 1.4: l = l + np.exp(-((x - (-.80 + 1.7 * q)) / .15) ** 2)
    l = np.minimum(l, 1.2); return new(A, P=(A['P'] + (B['P'] - A['P']) * l[..., None]).astype(F), w=(A['w'] + (B['w'] - A['w']) * (l if A['w'].shape == l.shape else l.mean(1, keepdims=True))).astype(F))
def taken(t, tau=.13): return max([math.exp(-(t - h - WAY) / tau) if t >= h + WAY else 0. for h in PUMP])      # a gulp has got there
def mole(t):
    """the air does not know where to go: a lump runs about under his skin"""
    a, e = 2.1 * math.sin(t * 2.3) + .9 * math.sin(t * 5.1 + 1), .75 * math.sin(t * 3.1 + .5) - .1; return np.array([math.sin(a * .55) * math.cos(e), math.sin(e), math.cos(a * .55) * math.cos(e)], F)
def lumpy(K, t, k):
    c = mole(t) * RB; return warp(K, lambda P: P * (1 + k * np.exp(-(((P / (np.sqrt(((P / RB) ** 2).sum(-1, keepdims=True)) + 1e-6) - c) / (RB * .42)) ** 2).sum(-1, keepdims=True))), 2e-3)
EYES = rgb('#fffaf0', '#fff0e4', '#ffd8d0', '#f6b0a8')
@hold
def kin(): d = skin()[0]; return (nz(mid(mug('goethe', FLESH, 3600)) / RB) @ d.T).argmax(1)      # which dab of the fish becomes which dab of the face
def from_fish(t, u, K):
    """u 0 to 1: the fish lets its breath out, its thorns lie down, and it was a man all the time. K: face, eye, pupil, eye, pupil, as they are now"""
    A = VC.puffy(t, np.array([0, 0, 4.6]), s=1.09 * (1 - .44 * ss(0, 1, u)), at=(0, .02, .1), sp_=1 - ss(0, .75, u)); n = len(K[0]['P']); x = np.clip(u * 1.5 - .5 * rng(3).random(n), 0, 1); x = x * x * (3 - 2 * x); O = [dict(lerp(pick(A[0], kin()), K[0], x), i=K[0]['i'])]; e = ss(0, 1, u)
    for a, b in ((2, 1), (3, 2), (5, 3), (6, 4)): O.append(dict(lerp(A[a], K[b], e), i=K[b]['i']))
    return O + ([each(A[a], s=max(1 - 1.2 * u, .01)) for a in [1, 4, 7] + list(range(8, len(A)))] if u < .8 else [])
def on_eye(K, at, R_, l, size, lift=1.13):
    """laid round a ball that looks along l. K lies in the plane z = 0, in a box from -.5 to .5"""
    l = nz(np.asarray(l, F)); x = nz(np.cross(np.array([0, 1., 0], F), l) + np.array([1e-5, 0, 0], F)); y = np.cross(l, x); k = F(size / (R_ * lift)); at = np.asarray(at, F)
    def f(P): a, b = P[..., 0] * k, P[..., 1] * k; q = np.sqrt(a * a + b * b) + F(1e-6); g = np.minimum(q, F(1.5)); m = np.sin(g) / q; return at + (x * (a * m)[..., None] + y * (b * m)[..., None] + l * np.cos(g)[..., None]) * (F(R_ * lift) + P[..., 2:] * F(size))
    return warp(K, f, 2e-3)
@hold
def seen(i): return finer(glyph(word(4, i), 440 + i, wild=.42, fat=1.16, h=.30, a=K0, b=rgb('#26242a')), 9)      # what stands in his eyes
def state(t): return steps(t, T4, [.10, .13, .15, .13, .06, .17, .22]), max(math.exp(-(t - x) / .09) if t >= x else 0 for x in T4)
def hoses(t):
    """the words are the bellows. the second pair comes out of a knot where there was no room, and shoves the first one against the edge of the picture"""
    b, f = state(t); pl = steps(t, [T4[0], T4[2], T4[5]], [.004, .026, .042], 22., .35, .006); pr = steps(t, [T4[1], T4[3], T4[6]], [.004, .026, .042], 22., .35, .006); xo = 1.72 + .98 * b; O = []
    u2, u3 = [spring(t - T4[j] + .03, 15., .40) if t > T4[j] - .03 else 0. for j in (2, 3)]
    for i, (x, y, tt, k) in enumerate(((-xo, .10 + .80 * u2, T4[0], u2), (xo, -.06 - .88 * u3, T4[1], u3), (-xo - .04, -.92, T4[2], 1.), (xo + .04, .86, T4[3], 1.))):
        if t <= tt - .05: continue
        sg = 1 if x < 0 else -1; u = spring(t - tt + .05, 24. if i else 17., .45 if i else .50); w0 = 0. if i else (1 - clamp((t - tt + .05) / .24)) ** 2.2; G = gulp(word(4, i), max(pl if x < 0 else pr, .0), 5 + i, t, sg); pr_ = 1.1 * max(k - 1., 0) if i < 2 else 0.      # pr_: pressed flat against the edge
        G['P'] = (G['P'] * np.array([(1 - .24 * b) * (1 + .5 * pr_), (1 + .1 * b) * (1 - pr_), 1], F)).astype(F); tilt = (-.07 if x < 0 else .07) * (1 if i < 2 else -1.2) + .05 * f * (-1) ** i + .035 * swing(t, 2, .5 * i); O.append(turn(G, rot(.0, 0, tilt)[0], (x * (1 - w0) + .06 * w0, y * (1 - w0) - .30 * w0, .75 + .95 * w0), (1.75 + .85 * b) * (1 - .235 * k) * u))      # the first word is the breath the fish lets go
    if t > T4[4] - .05: u = spring(t - T4[4] + .05, 24., .45); O.append(turn(tube(word(4, 4), .010 + .03 * ss(T4[5], T4[6] + .2, t), 9, C=rgb('#2a0004', '#8c0510', '#e3120b', '#ff5a3a')), rot(0, .25)[0], (0, .66 + .34 * b, 1.15 + 1.0 * b), .80 * u))
    return O
@scene(T4[0], T5[0], wet=False)
class swell_:
    def frame(t, c, p):
        b, f = state(t); s = 1.75 + 2.15 * b; bb = min(.04 + .96 * b, 1.); wob = .06 * math.sin(t * 26) * f; Rh, at = rot(.10 * math.sin(t * 1.9), -.05 + .08 * math.sin(t * 2.7), .06 * math.sin(t * 2.2))[0], (0, .02, 0); sq = np.array([1 + wob, 1 - wob, 1], F); g_ = taken(t); bb = min(bb + .05 * g_, 1.); s *= 1 + .045 * g_; lk = (.15 + .10 * g_) * ss(35.7, 36.0, t); K = [lumpy(round_(mug('goethe', FLESH, 3600), bb, RB), t, lk)]; sq = sq * np.array([1 + .05 * math.sin(t * 19) * g_, 1 - .05 * math.sin(t * 19) * g_, 1], F)
        for sg in (-1, 1):
            j = 5 if sg < 0 else 6; g = spring(t - T4[j] + .04, 17., .40) if t > T4[j] - .04 else 0.; e = swell_pt((.165 * sg, -.035, .30), bb); e = e * (1 + lk * math.exp(-float((((e / (np.linalg.norm(e / RB) + 1e-6) - mole(t) * RB) / (RB * .42)) ** 2).sum()))); R_ = (.030 + .115 * max(b - .16, 0)) * (1 + .40 * g); jx = .3 * math.sin(t * 9 + sg) * f + .35 * math.sin(t * 2.9 + sg * .8); ce = e + nz(e) * R_ * (.1 + .75 * b); K.append(ball(ce, R_, EYES, 130, 5 + sg)); st = 1 - .82 * min(g, 1.)
            if g < .55: K.append(pupil(ce.astype(F), R_, nz(np.array([jx * st + .12 * sg, (.05 + .2 * math.sin(t * 3)) * st, 1], F)), (.54 - .16 * b) * (1 - 1.5 * g), 51 + sg))
            else: K.append(on_eye(seen(j), ce, R_, nz(Rh.T @ (np.array([0, 0, 5.0 + .45 * b], F) - Rh @ ce * F(s))) + np.array([jx * st * .5, .2 * math.sin(t * 3) * st, 0], F), 1.80 * R_ * min(g, 1.12)))      # in the end it is all he sees, and he looks at us
        K = [turn(new(q, P=(q['P'] * sq).astype(F)), Rh, at, s) for q in K]; u0 = (t - VC.a1 + .03) / .30; K = from_fish(t, u0, K) if u0 < 1.4 else K; q0 = t - VC.a1 + .02; K += [turn(k, None, (0, 0, 0), 1.09) for k in VC.boxes(t, np.array([0, 0, 4.6]), rest=False, blow=36 * q0 * q0)] if q0 < .45 else []      # and everything that was in the air is swept away
        K += hoses(t); E = np.array([0, .0, 5.0 + .45 * b - .5 * f]); return dict(cam=shook(rolled(look(E, (0, .10, 0), fov=45., ap=.012, fd=float(E[2] - 1. - 1.5 * ss(38.75, 39.25, t))), 1.6 * math.sin(t * 2.3)), shake(t, T4, a=.05)), lamps=[key((-4.2, 5., 7.), (0, 0, 0), 300 * (1 + .6 * f), .5), lamp((4.5, -1., 3.5), to=(0, 0, 0), w=.8, h=2.5, e=np.array([1., .25, .5]) * 4, mir=0), bar((0, 5.5, 4.5), (0, 0, 0), 3., .35, 8.), bar((-5., 0, 5.), (0, 0, 0), .3, 3., 8.), bar((5., 1., 5.), (0, 0, 0), .2, 3., 6.)], ink=K, bg=(.86, .84, .80, .55), far=(60., 14.), vig=.12)
# ---- a coin with his head on it, and no end to the noughts
GREEN = rgb('#0a8f4c'); W0 = rgb('#8f8a80', '#d8d2c4', '#f6f1e6', '#ffffff'); P0, P1, P2 = POP; IN0, IN1 = 42.56, 43.27      # the head goes; the ground goes; the light comes. IN0 to IN1: all the noughts come back
RW, SW = 2.50, 1.20      # the words: how far out, how big
def turned(t, dirn): return dirn * sum((.20 if j else 0) * spring(t - h, 16., .42) for j, h in enumerate([0.] + [x for x in SN if x > T5[0]])) + dirn * .16 * (t - T5[0])
RINGS = [(3.75, 28, 1), (4.59, 35, 0), (5.43, 42, 1), (6.27, 49, 0), (7.11, 56, 1), (7.95, 63, 0), (8.79, 70, 1)]; ALL = sum(m for _, m, _ in RINGS)
@hold
def scroll(i): r = rng(i + 900); n = 7; a0 = math.radians(172 - i * 27.33); a = a0 - math.radians(14.2) * np.linspace(-1, 1, 13)[None] * (1 + .10 * r.random((n, 1))); R = np.linspace(1.86, 3.14, n)[:, None] + .02 * r.normal(size=(n, 1)); return ink(np.stack([np.cos(a) * R, np.sin(a) * R, .06 + .05 * r.random((n, 1)) + 0 * a], -1).astype(F), (0, 0, 1), np.full(n, .145), h=.30, a=any_of(rgb('#f6f1e6', '#ffffff', '#fff6e0'), n, r), b=any_of(rgb('#ddd6c6', '#f6f1e6'), n, r), seed=i + 900, g=.15)
FLIP = [h for h in SN if T5[3] - .1 < h < P1 - .1]
def rolls(t, R): return 6.28318 * sum(ss(0, 1, ((t - h) * 7. - (R - 2.4)) / 2.2) for h in FLIP)      # and with every crack of the drum all the noughts turn over, ring after ring
def ripple(t, R): return sum(math.exp(-(((t - h) * 7. - (R - 2.4)) / .7) ** 2) for h in C_.beats if -.5 < t - h < 1.6)
def reel(t): return 6.28318 * sum(ss(h - .03, h + .30, t) for h in [T5[3]] + FLIP)      # his eyes are the wheels of a machine
@hold
def field():
    """what it is printed on: green paint, laid round and round"""
    r = rng(77); P, w, C, R_ = [], [], [], []; G = rgb('#045a2e', '#077a3f', '#0a8f4c', '#0a8f4c', '#13a45a')
    for j in range(25): R = .22 + .40 * j; n = max(5, int(6.283 * R / 1.45)); a = (np.arange(n)[:, None] + r.random((n, 1)) * .5 + np.linspace(-.66, .66, 9)[None]) / n * 6.2832 + j; q = R + .05 * r.normal(size=(n, 1)); P.append(np.stack([np.cos(a) * q, np.sin(a) * q, -.98 + .07 * r.random((n, 1)) + 0 * a], -1)); C.append(any_of(G, n, r)); w.append(r.uniform(.24, .30, n))
    P = np.concatenate(P).astype(F); return ink(P, (0, 0, 1), np.concatenate(w), h=.22, a=np.concatenate(C), b=np.concatenate(C) * F(.72), seed=77, g=.20)
def swept(K, q, seed, v=60., life=.18, up=(1., 5.), out=(1., 4.)):
    """the shock runs outward, and what it gets to goes"""
    if K is None or q <= 0: return K
    c0 = mid(K); rr = np.sqrt((c0[:, :2] ** 2).sum(1)); e = np.clip((q - rr / v) / life, 0, 1); k = e < .97
    if not k.any(): return None
    m = len(rr); r = rng([seed, 17]); x = 1 - (1 - e) ** 2; return pick(each(K, v=r.normal(size=(m, 3)) * x[:, None] * 3, t=(c0 * [1, 1, 0] / (rr[:, None] + 1e-3) * r.uniform(*out, m)[:, None] + np.array([0, 0, 1.]) * r.uniform(*up, m)[:, None]) * x[:, None], s=np.maximum(1 - e, .02)), k)
def herd(G, M, T, z, base):
    """the same thing many times, each turned, carried and sized in its own way"""
    n, m = len(T), len(G['P']); z = np.asarray(z, F); P = np.einsum('nij,skj->nski', M.astype(F), G['P']) * z[:, None, None, None] + T.astype(F)[:, None, None]; N = np.einsum('nij,skj->nski', M.astype(F), G['N']); o = {q: np.repeat(v[None], n, 0).reshape((n * m,) + v.shape[1:]) for q, v in G.items() if q not in ('P', 'N', 'w', 'i')}; o.update(P=P.reshape((n * m,) + G['P'].shape[1:]), N=N.reshape((n * m,) + G['P'].shape[1:]), w=(G['w'][None] * z[:, None, None]).reshape(n * m, -1), i=np.int64(base) * 1000003 + np.arange(n * m)); return pick(o, np.repeat(z > .01, m))
def noughts(t, Rh, s, E):
    """they come with the counting, ring after ring. then they come back: from the rim of his face to the middle, three layers, until there is only the eyes"""
    O = []; j0 = 0; x0 = t - T5[3]; cnt = 7 * (x0 * 11 + 6.5 * x0 * x0) if x0 > 0 else 0.; EY = nz(np.array([.165, -.035, .30]) / RB); q = t - P0
    if cnt <= 0 or q > .45: return O
    for l, (R, m, wh) in enumerate(RINGS):
        d = (-1) ** l; i = np.arange(m); r = rng([l, 5]); e = (cnt - j0 - i) / 7.; u = 1 - (1 - np.clip(e / 1.2, 0, 1)) ** 3; rp = ripple(t, R) if q < 0 else 0.; a = -2.6 + d * i / m * 6.2832 + turned(t, d); R_ = R + .10 * rp; ca, sa = np.cos(a), np.sin(a); fl = rolls(t, R); cf, sf = math.cos(fl), math.sin(fl); o0 = 0 * a; rad = np.stack([ca, sa, o0], -1)
        T0 = np.stack([ca * R_, sa * R_, .1 + .22 * np.sin(a * 3 + t * 3 + l) + .55 * rp], -1); X0 = np.stack([sa, -ca, o0], -1); Y0 = rad * cf + np.array([0, 0, sf]); Z0 = np.cross(X0, Y0)
        p_ = (j0 + i) / ALL; x = np.clip((t - (IN0 + (IN1 - IN0 - .30) * p_)) / .30, 0, 1); x = x ** 2.3; h_ = np.modf(p_ * 3)[0]; lay = np.floor(p_ * 3); ct = -.20 + 1.18 * h_; st = np.sqrt(np.clip(1 - ct * ct, 0, 1)); g_ = (j0 + i) * 2.39996; D = np.stack([np.cos(g_) * st, np.sin(g_) * st, ct], -1)      # evenly, wherever there is room
        for sg in (-1, 1): ey = EY * [sg, 1, 1]; k = D @ ey; far = nz(D - ey * k[:, None]); D = np.where((k > math.cos(.33))[:, None], ey * math.cos(.33) + far * math.sin(.33), D)      # nobody sits on his eyes
        n_ = nz(D / RB) @ Rh.T; T1 = (D * RB * s) @ Rh.T + np.array([0, 0, .35]) + n_ * (.07 + .15 * lay + .05 * r.random(m))[:, None]; o_ = np.stack([np.cos(g_ + r.normal(size=m) * .5), np.sin(g_ + r.normal(size=m) * .5), o0], -1); Y1 = nz(o_ - n_ * (o_ * n_).sum(1)[:, None] + 1e-4); sz = (.80 + .10 * rp) * u * (1 - .16 * x)
        T = T0 + (T1 - T0) * x[:, None] + np.array([0, 0, 1.]) * (1.1 * np.sin(np.pi * x))[:, None]; Z = nz(Z0 + (n_ - Z0) * x[:, None]); Y = Y0 + (Y1 - Y0) * x[:, None]; Y = nz(Y - Z * (Y * Z).sum(1)[:, None]); M = np.stack([np.cross(Y, Z), Y, Z], -1)
        if q > 0:      # out of there
            v = r.uniform(9., 25., m); T = T1 + nz(n_ + r.normal(size=(m, 3)) * .25) * (v * q)[:, None] + np.array([0, -6. * q * q, 0]); M = np.einsum('nij,njk->nik', axis(r.normal(size=(m, 3)) * 9. * q), M); sz = sz * np.clip((np.linalg.norm(T - E, axis=1) - .9) / 1.3, 0, 1) * clamp((.45 - q) / .12)
        O.append(herd(digit('0', .026 if l % 2 else .034, W0 if wh else JET, 7 if l < 3 else 5), M, T, sz, 71 + l)); j0 += m
    return O
def cam_e(t): return np.array([.8 * math.sin((t - 44.) * .7), -.75 + .30 * (t - 44), 5.6]), np.array([0, .10, 0.]), 40., 1.2 * math.sin(t * 2)      # where one stands when he sits there
BULB = np.array([0, 1.42, .10])      # and where his head is
@hold
def bulb(): B = statue('lightbulb_01', rgb('#ffb020', '#ffd860', '#fff2b0', '#ffffff'), t=BULB.astype(F), s=1.28, k=1.3, seed=3); y = mid(B)[:, 1] < 1.05; B['a'][y] = rgb('#2a2a2e'); B['b'][y] = rgb('#8a8a90'); return B
def left_over(t):
    """so that was in it. it rattles, the next blow throws it up, and something comes from below and catches it"""
    q = t - P0; x = ease(t - P1 + .06, .32); u = 1.56 + (1 - 1.56) * x; at = np.array([0, 0, .35]) * (1 - x) + BULB * x + np.array([0, .42 * math.sin(math.pi * x), 0]); O = [turn(bulb(), rot(.25 * math.exp(-q / .20) * math.sin(q * 21), 0, .55 * math.exp(-q / .16) * math.sin(q * 27) * (1 - x))[0], tuple(at - BULB), u, at=BULB)]; y = clamp((t - P1 - .07) / .25)
    if y > 0: O.append(turn(VE.body_(), None, (0, -4.0 * (1 - y) ** 2.2, 0)))
    if t > P1: H = VE.halo_(t); r_ = np.sqrt((mid(H)[:, :2] ** 2).sum(1)); k = r_ < .6 + 26 * (t - P1); H['e'] = H['e'] * 0; O.append(turn(pick(H, k), rot(0, 0, t * .22)[0], (0, .62, -1.6), .9)) if k.any() else None
    return O
@scene(T5[0], at_(6, 0), wet=False)
class number:
    def frame(t, c, p):
        k = int(np.searchsorted(T5, t + 1e-6)) - 1; f = max(math.exp(-(t - x) / .09) if t >= x else 0 for x in T5 + POP); q0, q1, q2 = [t - x for x in POP]; K = []; b = 1. + .10 * spring(t - T5[0], 12., .3) + .16 * ease(t - T5[6] - .2, 1.35) + .05 * math.sin(t * 23) * ss(42.6, 43.3, t); pb = pump(t, 3.); sk = ss(42.80, 43.28, t) ** 1.5; back = (1 - math.exp(-q0 / .05)) if q0 > 0 else 0.; sk = sk * (1 - back) - .10 * back * math.exp(-max(q0, 0) / .3); qk = .05 * math.sin(t * 61) * ss(42.85, 43.25, t); s = 2.05 * (1 + .03 * f + .06 * pb) * (1 + .16 * ss(42.2, 43.3, t)); Rh = rot(.26 * swing(t, 4), .10 * pb - .03 + qk, .17 * swing(t, 4, .25) - qk)[0]; lk = .16 + .10 * pb; H = [lumpy(round_(mug('goethe', FLESH, 3600), min(b, 1.), RB), t, lk)]
        for sg in (-1, 1):
            j = 5 if sg < 0 else 6; lt = 1 - ss(39.64, 39.82, t); z0 = t > T5[3] + .13; e = swell_pt((.165 * sg, -.035, .30), 1.); R_ = .128 * b * (1 + .32 * lt + .22 * ss(42.6, 43.3, t)); sp = t * 5. * sg; st = 1. if not z0 else .22; l = nz(np.array([.45 * math.cos(sp) * st, .45 * math.sin(sp) * st, 1])); th = reel(t); l = np.array([l[0], l[1] * math.cos(th) + l[2] * math.sin(th), l[2] * math.cos(th) - l[1] * math.sin(th)], F); ce = (e + nz(e) * R_ * .85).astype(F); H.append(finer(ball(ce, R_, EYES, 130, 5 + sg), 9))
            if lt > .03: H.append(on_eye(seen(j), ce, R_, nz(Rh.T @ (np.array([0, 0, 3.6], F) - Rh @ ce * F(s))), 1.80 * R_ * lt))      # what he saw shrinks to a point
            if not z0: H.append(finer(pupil(ce, R_, l, .38 * (1 - lt) + .01, 51 + sg), 9))
            else: H.append(on_eye(digit('0', .045, JET, 8), ce, R_, l, 1.9 * R_))      # ... and then he sees nought
        for i, h_ in enumerate(H):
            h_ = turn(h_, Rh, (0, 0, .35), s)
            if q0 > 0:
                if q0 > .58: continue
                m = len(h_['P']); r = rng(i); c0 = mid(h_); e = 1 - math.exp(-q0 / .16); h_ = each(h_, v=r.normal(size=(m, 3)) * e * 6, t=(nz(c0 + r.normal(size=(m, 3)) * .4) * r.uniform(1., 10., m)[:, None] + np.array([0, .5, 2.])) * F(e) + np.array([0, -5 * q0 * q0, 0], F), s=max(1 - q0 / .58, .05))
            K.append(h_)
        for i in range(7):      # the words run round the top, on the scroll that every banknote has; each of them unrolls its own piece
            if t < T5[i] - .14: continue
            a = math.radians(172 - i * 27.33); hp = .17 * max(math.sin(math.pi * 2 * (bt(t) / 2 - i / 7.)), 0) ** 3; z_ = 1 - .15 * sk; K.append(swept(turn(writes(scroll(i), t, T5[i] - .12, .17), None, (math.cos(a) * hp * .8, math.sin(a) * hp * .8, 1.2 * hp), z_), q1, i + 40))
            if t < T5[i] - .05: continue
            u = spring(t - T5[i] + .05, 24., .45); K.append(swept(turn(tube(word(5, i), .004, 60 + i, wild=.22, na=8, fat=.88), rot(0, 0, (a - math.pi / 2) * .48 + .05 * swing(t, 2, i * .14))[0], (math.cos(a) * (RW + hp) * z_, math.sin(a) * (RW + hp) * z_, .30 + 1.6 * hp), SW * u * z_), q1, i))
        n = min([1, 2, 4, 6, 7, 8, 9][k] + 0, 9)
        for i in range(n):      # the number round the bottom
            a = math.radians(200 + i * 17.5); hp = .20 * max(math.sin(math.pi * 2 * (bt(t) / 2 + i / 9.)), 0) ** 3; z_ = 1 - .30 * sk; at = (math.cos(a) * (2.38 + hp) * z_, math.sin(a) * (2.38 + hp) * z_, .25 + hp + .5 * max(sk, 0)); u = spring(t - T5[min(int(np.searchsorted([1, 2, 4, 6, 7, 8, 9], i + 1)), 6)] + .05, 24., .45); K.append(swept(turn(digit('1' if i == 0 else '0', .024), rot(0, 0, a + math.pi / 2)[0], at, .90 * u), q0 - .02, i + 9, v=30.))
        d = 3.6 + (6.3 - 3.6) * spring(t - T5[0], 9., .8) + 1.2 * ease(t - T5[3], 1.9) - .35 * f - 1.5 * ss(42.6, 43.3, t) ** 1.6 * (1 - back) + 0. * back; lo = ease(t - T5[3], 1.9); E = np.array([.35 * math.sin(t * 1.2), .2 * math.sin(t * 1.7) + .25 * (1 - lo), d]); A = np.array([0, (.78 - .48 * lo) * (1 - ss(42.6, 43.3, t)) * ss(39.6, 39.9, t), 0]); fov = 50.; ro = 3 * math.sin(t * 1.6); kk = ss(P0 + .06, P1 + .30, t)
        if kk > 0: E1, A1, f1, r1 = cam_e(t); E = E + (E1 - E) * kk; A = A + (A1 - A) * kk; fov += (f1 - fov) * kk; ro += (r1 - ro) * kk
        K += noughts(t, Rh, s, E); w_ = t - T5[0]; G = field(); gs = 1 - .13 * sk
        if w_ < .30: r_ = np.sqrt((mid(G)[:, :2] ** 2).sum(1)); G = grow(G, np.clip((w_ + .05 - r_ / 42.) / .09, 0, 1))      # the money is painted out from behind his head, over the white
        K.append(swept(turn(G, rot(0, 0, -.10 * (t - 39.6) - .5 * turned(t, 1))[0], (0, 0, 0), gs), q1, 2, life=.20)) if len(G['P']) else None
        if w_ < .24:      # and the bellows fly to pieces
            for i, h_ in enumerate(hoses(39.6)): m = len(h_['P']); r = rng([i, 3]); c0 = mid(h_); e = 1 - math.exp(-max(w_ + .02, 0) / .10); K.append(turn(each(h_, v=r.normal(size=(m, 3)) * e * 5, t=(nz(c0 * [1, 1, 0]) * r.uniform(3., 9., m)[:, None] + r.normal(size=(m, 3)) * .8) * F(e), s=max(1 - w_ / .24, .03)), None, (0, 0, 0), .683))
        rs = 1 - .22 * sk; K += [swept(turn(rosette(1.15, 2.45 + .22 * pb, 13, 15, rgb('#ffd0dc', '#ff7fb0', '#f6f1e6'), .014, z=-.35, tw=t * 1.5 + .5 * turned(t, 1), seed=1), None, (0, 0, 0), rs), q1, 3), swept(turn(rosette(2.3, 4.3, 24, 9, rgb('#04502a', '#0f6b3a', '#b8f0a0'), .018, z=-.5, tw=-t * 1.6 - turned(t, 1), seed=2), None, (0, 0, 0), rs), q1, 4), swept(turn(rosette(4.1, 8.4, 36, 7, rgb('#04502a', '#0f6b3a'), .026, z=-.6, tw=t * 1.2 + turned(t, 1), seed=3), None, (0, 0, 0), rs), q1, 5)] if w_ > .03 else []
        if q0 > 0: K += left_over(t)
        dk = ss(P1 - .02, P1 + .30, t); wh = 1 - ss(0, .12, w_); G_ = GREEN * 1.05 * (1 - ss(P0 - .02, P0 + .14, t)) + np.array([.010, .003, .002]); bg = G_ * (1 - wh) + np.array([.86, .84, .80]) * wh; kl = 420 * (1 + .6 * f) * (1 - .32 * max(sk, 0)) * (1 - dk)
        L = [key((-4.2, 5., 8.), (0, 0, 0), max(kl, .01), .5), bar((0, 6.5 - .5 * dk, 5. - dk), (0, 0, 0), 4. + dk, .35 - .05 * dk, 8. - 4. * dk), bar((-6.5, 0, 5.), (0, 0, 0), .3, 4., 8. * (1 - dk) + .01), bar((6.5, 1., 5.), (0, 0, 0), .2, 4., 6. * (1 - dk) + .01)]
        if dk > 0: L += [lamp((sx * 7., 2.5, -4.5), to=(0, .5, 0), w=.5, h=2.5, e=np.array([1., .08, .04]) * 34 * dk, mir=0, hard=1) for sx in (-1, 1)] + [key((0, 6., 7.), (0, 0, 0), 30 * dk, .4), lamp((0, 3.0, 5.5), to=(0, 0, 0), w=1.2, h=.6, e=np.array([1., .8, .5]) * 1.3 * dk, mir=0)]
        return dict(cam=shook(rolled(look(E, A, fov=fov, ap=.012 + .008 * kk, fd=float(np.linalg.norm(E - A)) - .6 * (1 - kk)), ro), shake(t, T5 + POP[:2], a=.05)), lamps=L, ink=[x for x in K if x is not None and len(x['P'])], bg=(*bg, .55 + .45 * dk), far=(80., 14.), vig=.15 + .10 * dk)
