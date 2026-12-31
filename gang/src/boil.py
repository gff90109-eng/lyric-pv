# -*- coding: utf-8 -*-
"""wet paint is never quite still. every stroke creeps a little in its bed, and when the drum is hit all of them flinch"""
import math, numpy as np
F = np.float32
def beat(c, t):
    """how hard it has just been hit"""
    b = 0.
    for k, a, tau in (('kick', .55, .075), ('snare', 1., .085), ('tom', .7, .075), ('crash', .8, .20)):
        H = getattr(c, k); i = int(np.searchsorted(H, t + 1e-6)) - 1
        if i >= 0: b = max(b, a * math.exp(-(t - H[i]) / tau))
    return b
def _h(i, m): return ((i.astype(np.uint64) * np.uint64(m) & np.uint64(0xFFFFFFFF)).astype(np.float64) / 4294967296.).astype(F)
def room(P, N, T, l, w, eye):
    """how far it is from the eye to the nearest place on each stroke"""
    m = P.shape[1]; c = m // 2; S = np.cross(N[:, c], T); S = S / (np.sqrt((S * S).sum(1)) + 1e-9)[:, None]; r = np.asarray(eye, F) - P; g = l[:, None] / (2 * (m - 1)); a = np.maximum(np.abs(np.einsum('nmi,ni->nm', r, T)) - g, 0); s = np.maximum(np.abs(np.einsum('nmi,ni->nm', r, S)) - w, 0); u = np.einsum('nmi,ni->nm', r, np.cross(T, S)); return np.sqrt((a * a + s * s + u * u).min(1)).astype(F)
def boil(L, t, b=0., k=1., eye=None):
    """L: bundles of strokes; b: the blow; k: how much of all this. eye: what lies right before the lens may stir only as far as there is room, or a stroke as wide as a wall would flinch across the whole picture"""
    if k <= 0 or L is None: return L
    O = []
    for K in L:
        if K is None or not len(K['P']) or 'i' not in K: O.append(K); continue
        P, N, w, i = K['P'], K['N'], K['w'], K.get('j', K['i']); m = P.shape[1]; c = m // 2; T = P[:, -1] - P[:, 0]; l = np.sqrt((T * T).sum(1)) + 1e-9; T = T / l[:, None]; Nm = N[:, c]; S = np.cross(Nm, T); S = S / (np.sqrt((S * S).sum(1)) + 1e-9)[:, None]; wm = np.minimum(w[:, c], l * .6) * F(k); z = np.ones(len(P), F)
        if eye is not None: ro_ = F(.35) * room(P, N, T, l, w, eye); z = np.minimum(1., ro_ / (w[:, c] + F(1e-9))).astype(F); wm = np.minimum(wm, ro_)
        a, d, e, g = _h(i, 2654435769), _h(i, 3242174889), _h(i, 1597334677), _h(i, 3812015801); s = np.linspace(-1, 1, m, dtype=F)[None]
        side = wm[:, None] * (F(.24) * np.sin((F(5.6) + F(4.6) * d)[:, None] * F(t) + F(6.2832) * a[:, None] + F(1.2) * s) + (F(.42 * b) * (e - F(.5)) * 2)[:, None]); along = wm * F(.42) * np.sin((F(3.4) + F(3.4) * e) * F(t) + F(6.2832) * g); up = wm * F(.34 * b) * g
        O.append(dict(K, P=(P + S[:, None] * side[..., None] + T[:, None] * along[:, None, None] + Nm[:, None] * up[:, None, None]).astype(F), w=(w * (1 + F(k) * z[:, None] * (F(.07) * np.sin((F(3.1) + F(3.) * a) * F(t) + F(6.2832) * d) + F(.10 * b))[:, None])).astype(F)))
    return O
