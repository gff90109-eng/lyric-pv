# -*- coding: utf-8 -*-
"""bodies that put their weight into it. a captured pose is only where they start: the spine gives way joint by joint, feet stay where they were put down, hands stay on what they hold"""
from stage import *
def bow_(J, v, share=(.30, .36, .34)):
    """v: axis times angle (world). hips stay, everything above goes along, each joint its share"""
    J = np.array(J, F); v = np.asarray(v, F)
    for a, up, s in ((HIPS, slice(1, 14), share[0]), (SPINE, slice(2, 14), share[1]), (CHEST, slice(3, 14), share[2])): R = axis(v * F(s))[0]; J[up] = (J[up] - J[a]) @ R.T + J[a]
    return J
def twist_(J, a, share=(.25, .35, .40)): return bow_(J, nz(J[NECK] - J[HIPS]) * F(a), share)
def limb(J, ids, H, pole, size, end=None):
    """two bones to where it has to be; end: which way the hand or the foot points"""
    a, b, c, d = ids; J = np.array(J, F); lu, lf, lh = [float(np.linalg.norm(REST[q] - REST[p])) * size for p, q in ((a, b), (b, c), (c, d))]; S0, H, pole = J[a], np.asarray(H, F), np.asarray(pole, F); v = H - S0; D = float(np.linalg.norm(v)); u = v / (D + 1e-9); D = min(max(D, abs(lu - lf) * 1.02), (lu + lf) * .998); x = (D * D + lu * lu - lf * lf) / (2 * D + 1e-9); y = math.sqrt(max(lu * lu - x * x, 0)); q = pole - u * dot(pole, u); q = q / (np.linalg.norm(q) + 1e-9); J[b] = S0 + u * x + q * y; J[c] = S0 + u * D; J[d] = J[c] + nz(J[c] - J[b] if end is None else np.asarray(end, F)) * lh; return J
ARM = {1: (LSH, LEL, LWR, LHA), 0: (RSH, REL, RWR, RHA)}; LEG = {1: (LHI, LKN, LAN, LTO), 0: (RHI, RKN, RAN, RTO)}
def keys(t, K):
    """[(time, value, how it gets there)]; how: a power > 1 speeds up all the way, < 0 slows down all the way, 0 soft at both ends"""
    v = np.asarray(K[0][1], float)
    for (t0, a, *_), (t1, b, p) in zip(K[:-1], K[1:]):
        if t < t0: break
        x = min((t - t0) / (t1 - t0), 1.); x = x * x * (3 - 2 * x) if p == 0 else x ** p if p > 0 else 1 - (1 - x) ** -p; v = np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * x
    return v if v.ndim else float(v)
def walked(t, S):
    """where a foot is. S: [(put down, lifted, place)]; in between it swings over"""
    for i, (a, b, p) in enumerate(S):
        if t <= b or i == len(S) - 1: return np.asarray(p, float), 0.
        a2, _, p2 = S[i + 1]
        if t < a2: x = (t - b) / (a2 - b); return np.asarray(p, float) + (np.asarray(p2, float) - np.asarray(p, float)) * (x * x * (3 - 2 * x)), math.sin(math.pi * x)
    return np.asarray(S[-1][2], float), 0.
def tail_(t, neck, back, L=2.2, n=9, lag=.24, w=.20, two=2, sag=.35, eye=(0, 5, 9), C=(RD, None), e=.16, seed=4, flut=1., spread=.18):
    """something long round his neck: every bit of it is where the neck was a moment ago. neck(t): place, back(t): which way is behind him"""
    s = np.linspace(0, 1, n); O = []
    for j in range(two):
        P = np.stack([np.asarray(neck(t - x * lag)) + np.asarray(back(t - x * lag)) * (.10 + x) * L for x in s]); a = s ** 1.3 * L; P[:, 1] += -sag * a * s + flut * .10 * a * np.sin(s * 7 - t * 13 + j * 1.9); P += np.stack([np.sin(s * 5 - t * 9 + j * 2.4), 0 * s, np.cos(s * 6 - t * 10.5 + j * 1.3)], 1) * (.09 * flut * a)[:, None]; P[:, 1] -= j * spread * s * L * .5; O.append(P)
    P = np.stack(O).astype(F); return ink(P, facing(P, eye), np.full(two, w)[:, None] * np.linspace(1.15, .55, n)[None], h=.3, a=C[0], b=rgb('#ff4a1a') if C[1] is None else C[1], seed=seed, e=e)
def mane(t, at, n=110, L=1.5, lag=.034, m=7, w=.040, C=rgb('#1a0010', '#3a0020', '#d8006e', '#0a0004'), eye=(0, 5, 9), seed=6, sag=.55, flut=1., blow=None):
    """a horse's mane, late for everything the head does. at(t): (top of the head, foot of the neck, forward, left); blow: where the wind takes it (0 .. 1 long)"""
    r = rng([seed, 88]); k = r.random(n) ** .8; sd = r.normal(size=n) * .5; ln = L * r.uniform(.55, 1.15, n) * (.65 + .5 * np.sin(k * 3.0)); ph = r.random(n) * 6.28; P = np.zeros((n, m, 3))
    for j in range(m):
        q = j / (m - 1); a, b, f, l = (np.asarray(x, float) for x in at(t - lag * j)); up = nz(a - b); o = a + (b - a) * k[:, None] - f * (np.linalg.norm(a - b) * (.10 + .22 * k[:, None])) + l * (sd * .10 * np.linalg.norm(a - b))[:, None]; d = -f * .9 + up * ((.75 - 1.1 * k)[:, None]) + l * (sd * .55)[:, None]
        if blow is not None: b_ = np.asarray(blow, float); s_ = min(float(np.linalg.norm(b_)), 1.) * (.35 + .65 * q); d = nz(d) * (1 - s_) + nz(nz(b_) + np.stack([sd, .6 * np.sin(ph), 0 * sd], 1) * .22) * s_
        P[:, j] = o + nz(d) * (ln * q)[:, None] + np.stack([np.sin(ph + t * 8 - q * 4), 0 * ph, np.cos(ph * 1.7 + t * 7 - q * 4)], 1) * (.07 * flut * ln * q)[:, None]; P[:, j, 1] -= sag * ln * q * q
    A = any_of(C, n, r); return ink(P.astype(F), facing(P, eye), (w * L * r.uniform(.6, 1.5, n))[:, None] * np.linspace(1.1, .45, m)[None], h=.4, a=A, b=any_of(C, n, r), seed=seed, i=np.arange(n))
