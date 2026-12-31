# -*- coding: utf-8 -*-
"""155.44 - 167.28: everything goes at once. what he struck goes out with him on it and comes down flat on the water, and from there it is blue, for the first time. a wave, then nothing but sea. two of them on a piece of the vat, and what is sung lies on the water in a spiral that gets bigger and bigger"""
import sk_B as SB
from gang import *
from rig import keys, bow_, twist_, limb, walked, ARM as ARMS, LEG as LEGS
import burst_yuan as BU, crack_yuan as CR, smith as SM, splash as SP, v_M as VM
S = begin(); T20 = [at_(20, i) for i in range(7)]; T21 = [at_(21, i) for i in range(10)]; HRP = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4')
BLUE = rgb('#010410', '#03103a', '#0726a0', '#0b46e6', '#1f86ff', '#7cc8ff', '#eaf7ff'); FOAM = rgb('#ffffff', '#f4fbff', '#d6ecff'); INK_ = rgb('#04124a', '#0726a0', '#0b46e6'); LIONC = rgb('#1a0402', '#7a1206', '#e8420a', '#ffa01a', '#fff0b0')
OC = Sea(((40., 30., 1.15, .27, 3600), (150., 110., 4.0, .85, 2800), (760., 520., 17., 3.3, 2400)), seed=12); CALM = [(1.35, 17., .50, 4.4, 0.), (1.9, 9.1, .26, 3.4, 1.), (1.0, 5.3, .13, 2.6, 2.), (2.3, 2.9, .06, 1.9, 3.)]
@hold
def drops_(n, seed): return rng(seed).random((n, 9)).astype(F)
def burst_(t, t0, at, n, seed, col, v=(4., 14.), ax=(0, 1, .4), sp=.8, g=11., w=(.03, .16), life=1.1, eye=(0, 5, 16)):
    q = t - t0
    if q <= 0 or q > life: return None
    r = rng([seed, 504]); return streak(thrown(np.asarray(at, F) + r.normal(size=(n, 3)) * [1.4, .8, .3], cone(n, r, ax, sp, v), g, 1.1), q, r.uniform(.03, .09, n), eye, r.uniform(*w, n) * (1 - q / life) ** .6, a=any_of(col, n, r), b=any_of(col, n, r), seed=seed, h=.4)
@hold
def foamy(n, i, seed, fat=1.2): return glyph(word(n, i), seed, a=rgb('#ffffff'), b=rgb('#cfe6ff'), h=.30, wild=.55, fat=fat)
@hold
def under_(n, i, seed, fat=2.1, c='#03103a'): return glyph(word(n, i), seed, a=rgb(c), b=rgb('#010410'), h=.12, wild=.55, fat=fat)
# ---- the walls go. pieces of them fall into the sea all round, and the sea gets up from where they fell: for a moment it stands round him the way the vat did
CUTB, LAND, LV_ = SM.CUTB, SM.LAND, -3.0; RAFT = np.array([SM.C9[0] + SM.N9[0] * (SM.OFF9 + .9), 0., SM.C9[2] + SM.N9[2] * (SM.OFF9 + .9)]); GO = (.27, .963); UP = np.array([0, 1., 0]); AZ0 = 164.; T20_ = T20
_r = np.array([(3.4, -.8), (1.2, .3), (-.4, 3.4), (-1.1, 7.4), (-.6, 11.0), (1.2, 13.9), (3.9, 15.1), (6.5, 14.4), (7.9, 12.5)]); _rs = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(_r, axis=0), axis=1))]); LR = _rs[-1]
def curl_(s, C, S_):
    s = np.asarray(s, float); i = np.clip(np.searchsorted(S_, s) - 1, 0, len(S_) - 2); f = (s - S_[i]) / (S_[i + 1] - S_[i]); n = len(C) - 1; Q = lambda j: C[np.clip(j, 0, n)]; g = lambda j: (Q(j + 1) - Q(j - 1)) / (S_[np.clip(j + 1, 0, n)] - S_[np.clip(j - 1, 0, n)] + 1e-9)[..., None]; d = (S_[i + 1] - S_[i])[..., None]; f = f[..., None]; h = f * f; q = h * f; return (2 * q - 3 * h + 1) * Q(i) + (q - 2 * h + f) * g(i) * d + (3 * h - 2 * q) * Q(i + 1) + (q - h) * g(i + 1) * d
def ring_(az, s, off, up=1., lean=0., R=20.):
    """a place on the wall of water: az round the vat, s up along it, off towards the middle. up: how much of it has risen; lean: how far it has come in over him"""
    az = np.asarray(az, float); s = np.asarray(s, float); wv = (1 + .07 * np.sin(az * 5 + 1.) + .05 * np.sin(az * 11 + 2.)) * (1 - .90 * np.exp(-((np.remainder(az + .06 + math.pi, 2 * math.pi) - math.pi) / .95) ** 2))      # lower on our side: one can look in

    def prof(q): o = curl_(q, _r, _rs); y = o[..., 1]; a = lean * np.clip(y / 15.1, 0, 1) ** 1.4; return np.stack([(o[..., 0]) * (.3 + .7 * up) + (R * .80) * a + 2. * a * a, np.where(y > 0, y * up * wv, y) * (1 - .60 * a * a)], -1)
    e = .05; o = prof(s); d = prof(s + e) - prof(s - e); d = d / (np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9); n = np.stack([d[..., 1], -d[..., 0]], -1); o = o + n * np.asarray(off)[..., None]; r = R - o[..., 0]; sa, ca = np.sin(az), np.cos(az); return np.stack([sa * r + RAFT[0], LV_ + o[..., 1], -ca * r + RAFT[2]], -1), np.stack([-sa * n[..., 0], np.broadcast_to(n[..., 1], sa.shape if sa.ndim == n.ndim - 1 else n[..., 1].shape), ca * n[..., 0]], -1)
def risen(t): return keys(t, [(LAND, 0., 0), (LAND + .12, .40, -1.5), (156.62, .17, 0), (157.02, .12, 0), (157.27, 1.12, -1.5), (157.50, 1.55, 0), (157.8, 1.45, 0)])      # first a ring that runs away from where the piece came down and leaves him in the open; then, with the heaviest beat of all, what ran away comes back and gets up round him the way the vat did
def leans(t): return .12 * ss(157.06, 157.30, t) + .92 * ss(157.30, 157.78, t) ** 1.6
def wide_(t): return keys(t, [(LAND, 15.5, 0), (156.80, 29., -1.4), (157.02, 30., 0), (157.27, 20.5, 1.3), (157.8, 17.5, 0)])
def water(t, n=5200):
    up, le, R = risen(t), leans(t), wide_(t); U = drops_(n, 541); az = U[:, 0] * 6.2832; ph = (U[:, 1] + t * (.22 + .12 * U[:, 2])) % 1.; ln = 1.5 + 2.8 * U[:, 3]; s0 = ph * (LR + 2.4) - 1.2; q = np.linspace(-.5, .5, 7)[None]; s = np.clip(s0[:, None] + q * ln[:, None], 0, LR); a = az[:, None] + (.35 * np.sin(s * .7 + az[:, None] * 9 + t * 1.3) + .8 * np.sin(az[:, None] * 4 + s * .16)) / R; P, N = ring_(a, s, (.02 + .30 * U[:, 4])[:, None] + 0 * s, up, le, R); v = np.clip(s0 / LR, 0, 1); band = .5 + .5 * np.sin(az * 9. + s0 * .42 + 2.2 * np.sin(az * 3)); val = .20 + .46 * v ** 1.3 + .26 * band * (.3 + v) + (U[:, 5] - .5) * .26; A = ramp(BLUE, val); B = ramp(BLUE, val + (U[:, 6] - .5) * .5); fo = U[:, 7] < np.clip((v - .76) * 2.6 + .5 * (1 - min(up, 1.)), .03, .92); A[fo] = FOAM[(U[fo, 8] * 3).astype(int)]; B[fo] = BLUE[5]; ed = np.clip(np.minimum(s0 + 1.2, LR + 1.2 - s0) / 1., .02, 1); return ink(P.astype(F), N.astype(F), ((.20 + .42 * U[:, 8] ** 1.5) * ed)[:, None] * np.linspace(.7, 1.1, 7)[None], h=.30, a=A, b=B, seed=5, g=.12, i=np.arange(n))
def backing(t, n=900):
    up, le, R = risen(t), leans(t), wide_(t); U = drops_(n, 548); az = U[:, 0] * 6.2832; s0 = U[:, 1] * (LR + 1) - .5; s = np.clip(s0[:, None] + np.linspace(-.5, .5, 7)[None] * (2.6 + 3. * U[:, 2:3]), 0, LR); P, N = ring_(az[:, None] + .3 * np.sin(s * .5 + az[:, None] * 8) / R, s, -.14 - .3 * U[:, 3:4] + 0 * s, up, le, R); v = np.clip(s0 / LR, 0, 1); return ink(P.astype(F), N.astype(F), .85 + .5 * U[:, 5], h=.2, a=ramp(BLUE, .14 + .38 * v + (U[:, 4] - .5) * .2), b=ramp(BLUE, .24 + .45 * v + (U[:, 6] - .5) * .3), seed=11, g=.14, i=np.arange(n))
def fringe(t, n=900):
    """its edge, as white as the lip of the vat was: fingers that hook over"""
    up, le, R = risen(t), leans(t), wide_(t); U = drops_(n, 542); az = U[:, 0] * 6.2832; q = np.linspace(0, 1, 7)[None]; w = np.sin(t * 3 + U[:, 1] * 9); l = (.6 + 2.2 * U[:, 2] ** 1.8) * (1 + .2 * w) * (.4 + .6 * up); P0, _ = ring_(az, LR - .1 - 3.2 * U[:, 3] ** 1.6, .15 + .3 * U[:, 6], up, le, R); th = (1.9 - 1.6 * U[:, 5])[:, None] - q * (2.4 + 1.2 * U[:, 4:5]); x = np.concatenate([np.zeros((n, 1)), np.cumsum(np.cos(th[:, :-1]) / 6, 1)], 1); y = np.concatenate([np.zeros((n, 1)), np.cumsum(np.sin(th[:, :-1]) / 6, 1)], 1); inn = np.stack([-np.sin(az), 0 * az, np.cos(az)], 1); P = P0[:, None] + inn[:, None] * (x * l[:, None])[..., None] + UP * (y * l[:, None])[..., None]; E = RAFT + [0, 8., 0]; return ink(P.astype(F), facing(P, E), ((.13 + .30 * U[:, 8]) * min(1., up * 3 + .05))[:, None] * np.array([1.25, 1.3, 1.15, .95, .75, .5, .25])[None], h=.5, a=any_of(FOAM, n, rng(3)), b=any_of(rgb('#ffffff', '#ffffff', '#9fd4ff'), n, rng(4)), seed=6, i=np.arange(n))
FLY = SM.FLY      # time in there, once it goes
def flown(t):
    """(where from, what at, how wide, how it leans): it knocks whoever is watching back a step; a long look at where the wall was; then up through where the lid was, until there is nothing but sea; and down"""
    E0, A0, f0, r0 = SM.eye(CUTB - 1e-4); c = SM.slab_(max(t, CUTB))[2]
    E = path(t, [(CUTB - .1, tuple(E0 + [.1, 0, 1.4])), (CUTB, tuple(E0)), (155.53, (-1.3, 2.5, -11.7)), (155.60, (-1.4, 3.1, -12.2)), (155.84, (-1.9, 4.6, -12.7)), (155.94, (-2.6, 9.0, -12.4)), (156.08, (-4.0, 19.5, -10.4)), (156.22, (-5.2, 27.5, -7.0)), (156.38, (-5.7, 28.5, -3.6)), (156.60, (-5.5, 19.5, 6.0)), (156.82, (-4.9, 10.6, 12.2)), (157.02, (-4.5, 7.6, 13.6)), (157.30, (-4.1, 4.3, 14.6)), (157.55, (-3.8, 3.0, 16.4)), (157.80, (-3.4, 2.6, 18.6))])
    k = ss(155.50, 155.62, t); B = A0 * (1 - k) + (c + [0, .4, 0]) * k; Z = path(t, [(155.70, (-2., 11., 28.)), (155.90, (-2.4, 10.8, 32.)), (156.08, (-3.0, 8.6, 38.)), (156.24, (-3.2, 8.4, 42.)), (156.42, (-3.3, 8.8, 42.)), (156.62, (-3.4, 6.4, 41.)), (156.82, (-3.4, 4.4, 41.)), (157.02, (-3.4, 4.1, 41.)), (157.30, (-3.4, 5.4, 41.)), (157.55, (-3.4, 6.6, 41.)), (157.80, (-3.4, 6., 41.))]); x = ss(155.80, 156.02, t)
    return E, B * (1 - x) + Z * x, keys(t, [(CUTB, f0, 0), (155.53, 64., -2.), (155.62, 54., 0), (155.84, 52., 0), (156.06, 64., 0), (156.40, 55., 0), (156.82, 50., 0), (157.02, 50., 0), (157.30, 58., 0), (157.7, 66., 0)]), r0 * math.exp(-(t - CUTB) / .12) + 7. * math.sin((t - 155.9) * 3.4) * ss(155.86, 156.2, t) * (1 - ss(157.2, 157.7, t))
# what is written on the outside of the vat: whoever was in there could not know. (when it hits the water, where it hangs in the picture (x, y: 1 is the edge; how far away), how it has turned: about which axis, how much)
PLATE = [
    dict(hit=157.26, pos=[(CUTB, (-1.35, -.95, 13.), 0), (155.58, (-1.05, -.66, 14.), -1.6), (155.84, (-.92, -.42, 14.5), 1.), (156.03, (-.58, .02, 15.5), 0), (156.45, (-.62, .20, 18.5), 0), (157.00, (-.66, .12, 21.), 0), (157.26, (-.64, -.40, 30.), 1.7), (157.8, (-.7, -1.5, 36.), 0)], ax=(.45, 1., .25), turn=[(CUTB, -4.4, 0), (155.58, -3.3, -1.6), (155.84, -2.7, 1.), (156.02, -.28, 1.4), (156.98, .40, 1.), (157.28, 1.5, 1.6)], seed=31, size=7.0, R=4.9, st=(1.0, 1.04)),
    dict(hit=157.46, pos=[(CUTB, (1.7, -1.1, 12.), 0), (155.84, (1.35, -.80, 13.5), 0), (156.20, (1.12, -.40, 15.), 0), (156.50, (.46, .36, 19.), 0), (156.70, (.06, .50, 19.5), -1.), (157.12, (.01, .52, 21.5), 0), (157.46, (0., -.22, 42.), 1.7), (157.9, (0., -1.0, 48.), 0)], ax=(-.3, 1., -.35), turn=[(CUTB, 5.8, 0), (155.58, 4.7, -1.6), (155.84, 4.3, 1.), (156.44, 2.3, 0), (156.67, .24, 1.5), (157.12, -.22, 1.), (157.46, -1.5, 1.6)], seed=32, size=7.1, R=5.0, st=(.96, 1.08)),
    dict(hit=157.74, pos=[(CUTB, (.9, 2.6, 34.), 0), (155.90, (.9, 2.4, 34.), 0), (156.50, (.92, 1.75, 32.), 0), (157.02, (.80, .98, 14.), 1.), (157.225, (.63, -.02, 7.6), 0), (157.56, (.61, .06, 7.9), 1.), (157.80, (.55, -.10, 9.), 1.5)], ax=(1., .35, .1), turn=[(CUTB, -7.2, 0), (156.95, -2.6, 0), (157.21, -.22, 1.5), (157.62, .20, 1.), (157.8, .5, 0)], seed=35, size=6.9, R=5.2, st=(1.10, 1.0), k=.49)]      # (nearer than the water, or that takes the word away before it has been read)
def plates(t, cam):
    """each of them turns over when its word is sung, and shows it"""
    O = []; f, ro, cx, cy, cz = (np.asarray(cam[k], float) for k in ('fov', 'ro', 'cx', 'cy', 'cz')); B = np.stack([cx, cy, -cz], 1)
    for j, p in enumerate(PLATE):
        x, y, d = keys(t, p['pos']); at = ro + cz * d + cx * (x * d * f * 16 / 9) + cy * (y * d * f)
        if at[1] < LV_ - 4.: continue
        a = keys(t, p['turn']); M = B @ axis(nz(np.array(p['ax'])) * a)[0]; e = t - T20[j]; g = .05 + .10 * ss(-.02, .05, e) + .09 * max(e, 0) + 1.6 * ss(p['hit'] - .10, p['hit'] + .22, t); k = p.get('k', 1.); L_ = BU.placed(BU.plate(word(20, j), p['seed'], p['size'], p['R'], stretch=p['st']), M, at * (k == 1.), gap=g, seed=j); O += L_ if k == 1. else [turn(x, None, tuple(at), k) for x in L_]
    return O
def struck(j):
    """where it goes in"""
    p = PLATE[j]; E, A, fov, _ = flown(p['hit']); c = look(E, A, fov=fov); x, y, d = keys(p['hit'], p['pos']); f, ro, cx, cy, cz = (np.asarray(c[k], float) for k in ('fov', 'ro', 'cx', 'cy', 'cz')); return ro + cz * d + cx * (x * d * f * 16 / 9) + cy * (y * d * f)
def aside(K, E, t):
    """no drop falls right across his face"""
    if K is None or not 156.45 < t < 157.6: return K
    h = np.asarray(SM.was(t)['J'][HEAD], F) + F([0, .4, 0]); E = np.asarray(E, F); v = h - E; c = mid(K); s = (c - E) @ v / float(v @ v); d = np.linalg.norm(c - (E + v[None] * s[:, None]), axis=1); k = np.where((s < 1.02) & (s > .05), np.clip((d - 1.0 * s) / (.9 * s + 1e-3), 0, 1), 1.); return new(K, w=np.maximum(K['w'] * k[:, None], 1e-4).astype(F))
def fountains(t, E):
    """and what that throws up"""
    O = []
    for j, p in enumerate(PLATE[:2]):
        q = t - p['hit'] + .02
        if not 0 < q < 1.2: continue
        at = struck(j) * [1, 0, 1] + UP * LV_; r = rng([j, 57]); n = 520; O.append(SP.crowned(q, at, 5.4, 11., 46, np.concatenate([FOAM, BLUE[3:6]]), E, seed=70 + j, w=.42, life=1.3)); a = r.random(n) * 6.283; sp = 3. + 10. * r.random(n); O.append(streak(thrown(at + np.stack([np.cos(a), 0 * a, np.sin(a)], 1) * 3.6, np.stack([np.cos(a) * sp, 10. + 34. * r.random(n) ** 1.5, np.sin(a) * sp], 1), 34., .5), q, .05 + .06 * r.random(n), E, (.07 + .30 * r.random(n) ** 2) * max(1 - q / 1.2, 0) ** .5 + 1e-4, a=any_of(FOAM, n, rng(1)), b=any_of(BLUE[4:6], n, rng(2)), seed=95 + j, h=.4))
    return [k for k in O if k is not None]
@hold
def lands():
    """which of the bigger pieces hits the water when, and where"""
    W = CR.wall(); st = BU.slabs()[-1] | VM.nine(); tt = np.arange(CUTB + .05, 158.4, .02); Y = np.stack([BU.flight(x - CUTB, FLY(x))[0] for x in tt]) + W.c3; y = Y[..., 1]; i = np.nonzero(~st & (W.size > .9) & (W.owner < 0) & (y[0] > LV_) & (y[-1] < LV_))[0]; k = (y[:, i] < LV_).argmax(0); return tt[k], Y[k, i], W.size[i]
def splashes(t, E):
    T, X, z = lands(); q = t - T; k = np.nonzero((q > 0) & (q < 1.0) & (T > LAND - .02))[0]
    if not len(k): return []
    m = 15; r = rng(92); U = r.random((len(T), m, 6)); K_ = np.repeat(k, m); u = U[k].reshape(-1, 6); a = u[:, 0] * 6.283; g = np.minimum(z[K_], 3.4); sp = (2.2 + 4.5 * u[:, 1]) * g ** .6; V = np.stack([np.cos(a) * sp, (5. + 15. * u[:, 2]) * g ** .55, np.sin(a) * sp], 1); P0 = X[K_] * [1, 0, 1] + UP * LV_; O = [streak(thrown(P0, V, 24., .5), q[K_], .09 + .10 * u[:, 3], E, (.05 + .13 * u[:, 4] ** 2) * g ** .5 * (1 - q[K_]) ** .5 + 1e-4, a=any_of(FOAM, len(K_), rng(1)), b=any_of(BLUE[4:6], len(K_), rng(2)), seed=93, h=.4, i=np.repeat(k, m) * m + np.tile(np.arange(m), len(k)))]; return O
island = VM.island
CARGO = [('lion_head', FIRE, 4.6, 18.), ('skull2', BONE, 3.8, 62.), ('Television_01', LEMON, 4.4, 104.), ('bottle1', WINE, 5.6, 141.), ('rubber_duck_toy', rgb('#5a2a00', '#e8a400', '#ffe000', '#fffde0'), 3.4, 158.), ('goat', INKY, 4.8, 214.), ('Megaphone_01', rgb('#2a0004', '#c8101c', '#ff6a5a', '#ffffff'), 4.4, 243.), ('david', LOOKS['david'][0], 4.4, 281.), ('boombox', rgb('#0a0a10', '#5b1a8c', '#c07aff', '#ffffff'), 4.6, 318.), ('alarm_clock_01', rgb('#3a0014', '#e0107e', '#ff9ac0', '#ffffff'), 3.2, 346.)]
@hold
def cargo(i): n, C, s, a = CARGO[i]; return statue(part(n) if n in PIECE else n, C, light=(-.5, .6, .7), seed=i, streak=.3, s=s, k=1.3, lvl=1)
def freight(t):
    """everything that had been painted over in there"""
    S_ = FLY(t); q = t - CUTB; k = 1 - math.exp(-q / .05); O = []
    for j, (n, C, s, a) in enumerate(CARGO):
        r = rng([j, 33]); a = math.radians(a); o = np.array([math.sin(a), 0, -math.cos(a)]); y0 = 3. + 14. * r.random(); at = o * (15.6 + (5. + 5. * r.random()) * k + (20. + 16. * r.random()) * S_) + UP * (y0 + (9. + 8. * r.random()) * S_ - 13. * S_ * S_)
        if at[1] > LV_ - 2: O.append(turn(cargo(j), axis(r.normal(size=3) * (.8 + 1.0 * k + 2.4 * S_))[0], tuple(at), 1.))
    return O
@hold
def scraps(n=1500): r = rng(414); a = r.random(n) * 6.2832; o = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); y = r.uniform(-.5, 23., n); C = VIVID[[0, 1, 2, 3, 4, 5, 8, 9]] * F(.72); return o * 15.4 + UP * y[:, None], o * (14. + 60. * r.random(n) ** 1.4)[:, None] + UP * (2. + 16. * r.random(n) + .7 * (y - 6.))[:, None] + r.normal(size=(n, 3)) * 4., r.uniform(.03, .10, n), .05 + .24 * r.random(n) ** 2.2, any_of(C, n, r), any_of(C, n, r), 3. + 9. * r.random(n)
@hold
def free_(): P0 = scraps()[0]; a = np.degrees(np.arctan2(P0[:, 0], -P0[:, 2])); return np.abs((a + 7. + 180.) % 360. - 180.) > 46.
def blown(t, E):
    """the colours, set free"""
    k_ = free_(); P0, V, tl, w, ca, cb, j = (x[k_] for x in scraps()); S_ = FLY(t); q = t - CUTB; o = nz(V * F([1, .3, 1])); k = 1 - math.exp(-q / .045); return streak(thrown(P0 + o * (j * k)[:, None], V, 22., .8), max(S_, 1e-3), np.minimum(tl, .02 + S_), E, w * (1 - ss(.7, 1.5, S_)) + 1e-4, a=ca, b=cb, seed=41, h=.45)
GLARE = rgb('#aeb2ba', '#cfd2d7', '#e6e8eb', '#f4f5f6', '#ffffff', '#ffffff')
def front(p, t):
    """the blue: from where the piece comes down on the water, out to the horizon. 0..1 for every place"""
    q = max(t - LAND + .012, 0.); d = np.maximum(np.hypot(p[:, 0] - RAFT[0], p[:, 2] - RAFT[2]) - 9., 0.); w = 9. * np.sin(p[:, 0] * .11 + 1.) * np.sin(p[:, 2] * .13) + 5. * np.sin(p[:, 0] * .31 + p[:, 2] * .27); far_ = 900. * q * q + 26. * q; return np.clip((far_ - d + w * min(1., q * 6)) / (4. + .12 * d), 0, 1) * (q > 0)
def on9(t, u, y, off):
    """places on the piece that carries him, where it is now"""
    R, c0, c1 = SM.slab_(t); return (CR.bent(u, y, off) - c0) @ R.T + c1
@hold
def holes(n=900):
    """places inside the last character"""
    z = CR.wall().z; U0, Y0, q = z['dom']; j, i = np.nonzero((z['dis'] < -.10) & (z['who'] == 9)); r = rng(67); k = r.choice(len(i), n); return U0 + (i[k] + r.random(n)) * q, Y0 + (j[k] + r.random(n)) * q, r.random((n, 7)).astype(F)
def well(t):
    """the water comes up through the last character and stands in it: that is where one sees it first"""
    q = t - LAND + .02
    if q <= 0: return []
    u, y, U = holes(); d = np.hypot(u - VM.HIT9[0], y - VM.HIT9[1]); on = np.clip((q - d / 70.) / .06, 0, 1); a = U[:, 0] * 6.283 + 1.4 * np.sin(u * .7 + t * 2.) + 1.2 * np.sin(y * .8 - t * 1.6); ln = .28 + .55 * U[:, 1]; s_ = np.linspace(-.5, .5, 5)[None]; uu, yy = u[:, None] + np.cos(a)[:, None] * s_ * ln[:, None], y[:, None] + np.sin(a)[:, None] * s_ * ln[:, None]; hv = .10 * np.sin(u * 1.1 + t * 9.) + .08 * np.sin(y * 1.4 - t * 7.) + .9 * np.exp(-np.maximum(q - d / 70., 0) / .10) * U[:, 6] ** 2; P = on9(t, uu, yy, .45 + hv[:, None] - .5 * (1 - on[:, None])); n_ = SM.slab_(t)[0] @ -SM.N9; v = .5 + .24 * np.sin(u * .9 + y * .6 - t * 6.) + (U[:, 3] - .5) * .5; A = ramp(BLUE[2:7], v); fo = U[:, 4] < .16 + .5 * np.exp(-q / .16); A[fo] = FOAM[(U[fo, 5] * 3).astype(int)]; return [ink(P.astype(F), n_.astype(F), (.13 + .16 * U[:, 2]) * on + 1e-4, h=.35, a=A, b=ramp(BLUE[2:7], v + .2), seed=66, g=.12, e=.16, i=np.arange(len(u)))]
def slapped(t, E):
    """what goes up all round it when it comes down"""
    q = t - LAND + .01
    if not 0 < q < 1.3: return []
    r = rng(171); n = 1300; O = [SP.crowned(q, RAFT + UP * LV_, 11.4, 17., 90, np.concatenate([FOAM, FOAM, BLUE[4:6]]), E, seed=172, w=.55, life=.75)]; a = r.random(n) * 6.283; e = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); sp = 5. + 26. * r.random(n) ** 1.6; O.append(streak(thrown(RAFT + UP * LV_ + e * (9.6 + 2. * r.random(n))[:, None], e * sp[:, None] + UP * (8. + 40. * r.random(n) ** 1.5)[:, None], 38., .5), q, .05 + .08 * r.random(n), E, (.08 + .34 * r.random(n) ** 2.2) * max(1 - q / 1.3, 0) ** .5 + 1e-4, a=any_of(FOAM, n, rng(1)), b=any_of(BLUE[4:6], n, rng(2)), seed=173, h=.4))
    for m in range(3): rr = 11. + 95. * snap(q - .03 * m, .9, 2.2); rr > 11.5 and O.append(hoop(tuple(RAFT + UP * (LV_ + .25)), rr, (.75 - .15 * m) * (1 - q / 1.3) + 1e-3, FOAM, 60, seed=m, m=5))
    return [k for k in O if k is not None]
@scene(CUTB, T20[3], wet=False)
class open_:
    def frame(t, c, p):
        E, A, fov, roll = flown(t); q = t - CUTB; S_ = FLY(t); blue = ss(LAND, LAND + .30, t); T, Q = BU.flight(q, S_); W = CR.wall(); m9 = VM.nine(); T0, Q0 = VM.swelling(CUTB - 1e-3); w0 = math.exp(-q / .30); T = np.where(m9[:, None], 0., T + T0 * w0); Q = np.where(m9[:, None], 0., Q + Q0 * w0); keep = (W.c3[:, 1] + T[:, 1] > LV_ - 2.) | m9; K = W(t, VM.WHEN, VM.HITS, VM.drop_(), burst=(T, Q), keep=keep, late=VM.LATE, glow=1.1 * math.exp(-q / .07) * np.ones(len(W.cen)) if q < .4 else None, ride=(m9,) + SM.slab_(t)); K2, _ = VM.him(t, E); K += K2; K.append(island())
        if t < 156.22: b = VM.brow(); r = rng(84); n = len(b['P']); c0 = mid(b); o = nz(c0 - F([0, 12., 0])); kk = 1 - math.exp(-q / .045); K.append(each(b, v=r.normal(size=(n, 3)) * (.4 * kk + 2.6 * S_), t=o * (9. * kk + (26. + 24. * r.random(n)) * S_)[:, None] - UP * (13. * S_ * S_), s=1 - .97 * ss(155.98, 156.2, t)))
        K.append(aside(blown(t, E), E, t)); K += freight(t); K += [aside(k, E, t) for k in well(t) + slapped(t, E)]
        kw = dict(W=CALM, sun=(-.35, -.9), lum=.40, tilt=.40, high=.24, far_calm=.6); X0 = OC(t, E, GO, GLARE, **kw); X1 = OC(t, E, GO, BLUE[:6], glit=np.stack([rgb('#ffffff'), rgb('#eaf7ff'), rgb('#7cc8ff')]), gl_e=.35, foam=rgb('#ffffff', '#7cc8ff'), **kw)
        for a, b in zip(X0, X1): x = front(mid(b), t); f_ = x[:, None].astype(F); ed = (4 * x * (1 - x))[:, None].astype(F); K.append(turn(new(b, a=a['a'] * (1 - f_) + b['a'] * f_ + ed * F(.35), b=a['b'] * (1 - f_) + b['b'] * f_, e=(b['e'] * x + .22 * (1 - x)).astype(F)), None, (0, LV_, 0)))
        K.append(vault()); K += [aside(k, E, t) for k in splashes(t, E) + fountains(t, E)]
        if t > LAND: K += [backing(t), water(t), fringe(t)]
        ds = float(np.linalg.norm(SM.slab_(t)[2] - E)); cam0 = rolled(look(E, A, fov=fov, ap=.02, fd=ds * (1 - ss(155.92, 156.05, t)) + 18. * ss(155.92, 156.05, t)), roll); K += plates(t, cam0); cam = shook(cam0, shake(t, [CUTB], a=.7, tau=.08) * [1, 1, .3] + shake(t, [LAND], a=.42, tau=.14) + shake(t, [157.04, 157.26, 157.46], a=.16)); qq, i = last([CUTB, LAND, 157.04, 157.79], t); f = math.exp(-qq / .10); wt = ss(157.64, 157.75, t); K.append(SP.wash(cam, t, WASH_, t0=157.55, dur=.21, src=(0., -.35), open_=157.75, od=.24, n=150, seed=8, far_=9., since=157.55, away=(0., -1.2)))
        L = [key((-58., 62., -84.), (0, 4., 0), 3500 * (1 + .35 * f), 2.0), lamp((30., 40., 60.), to=(0, 5., 0), w=5., h=5., e=np.array([1., .98, .94]) * 40, mir=0, hard=1), bar((-20., 40., -70.), (0, 16, -30), 1., 14., 2.4), bar((24., 30., -60.), (0, 16, -30), 9., .6, 2.)] + ([SP.glow(cam, wt)] if wt > 0 else [])
        g0 = 1 - blue; return dict(cam=cam, lamps=L, ink=[k for k in K if k is not None and len(k['P'])], bg=(1.0 * g0 + .92 * blue, .985 * g0 + .96 * blue, .96 * g0 + 1.0 * blue, .62), far=(900., 14.), floor=(LV_ - 1.4, 1., 1., 0., RED), pal=dict(p3=tuple(np.array([.80, .81, .83]) * g0 + np.array([.004, .035, .30]) * blue)), halo=(.25, .4, .5), vig=.12, ex=1.0 * (1 + 1.1 * math.exp(-q / .045)))
WASH_ = rgb('#03103a', '#0726a0', '#0b46e6', '#1f86ff', '#d6ecff', '#ffffff')
@hold
def vault(): K = dome((0, 0, 0), GO, rgb('#ffffff', '#f6faff', '#e4effc', '#ffffff', '#d2e4f8'), seed=4, lum=lambda x, u: .05 + u * .9, slope=.10, bow=.05, wide=560., D=330., h0=-14., h1=260., ln=46., w=7.5, n=1200, jit=.20); K['e'][:] = .62; return K
# ---- nothing but sea. it throws the first one up itself; the wind takes the second out of the first, the third out of the second, thinner every time, until the last is hardly more than the air it hangs in
WIND = np.array([15., 2.2, -9.]); TS = T20[3:]
LOOK_ = 159.6      # the moment the four of them have to stand side by side
WORDS = [dict(px=-.645, d=44., h=.560, y=-.6, n=1300, w=.030, ln=.17, C=rgb('#0726a0', '#0a35c8', '#0b46e6', '#0838b8', '#1f6bff'), fat=1.16, thick=.10, wave=.7, foam=.17),
         dict(px=-.125, d=60., h=.455, y=.4, n=2000, w=.027, ln=.15, C=rgb('#0b46e6', '#1660f0', '#1f6bff', '#0a35c8', '#2f86ff'), fat=1.08, thick=.09, wave=.8, foam=.16),
         dict(px=.325, d=84., h=.395, y=1.2, n=2000, w=.026, ln=.15, C=rgb('#2f7fee', '#4a94f2', '#3b88ee', '#5ea4f6'), fat=1.06, thick=.10, wave=.9, foam=.14),
         dict(px=.715, d=118., h=.330, y=2.6, n=2000, w=.026, ln=.16, C=rgb('#6aa8f0', '#7db4f2', '#5c9eee', '#92c2f6'), fat=1.04, thick=.11, wave=1.0, foam=.10)]
def stand_():
    E, A = watch(LOOK_); c = look(E, A, fov=46.); f = c['fov']
    for d in WORDS: d['s'] = 2 * d['d'] * f * d['h']; p = E + np.asarray(c['cz']) * d['d'] + np.asarray(c['cx']) * (d['px'] * d['d'] * f * 16 / 9); d['at'] = (float(p[0]), d['s'] * .5 + d['y'], float(p[2]))
@hold
def flow_(j): d = WORDS[j]; return SP.Flow(word(20, 3 + j), d['n'], seed=520 + j, wild=.34, fat=d['fat'], ln=d['ln'], w=d['w'], thick=d['thick'], cols=d['C'], mix_=.10)
@hold
def white_(j):
    """which of its strokes are foam: more of them high up"""
    f = flow_(j); r = rng([j, 88]); P, _, _ = f.lay(0., wave=WORDS[j]['wave']); return r.random(f.n) < WORDS[j]['foam'] * (.45 + 1.5 * np.clip(P[:, 2, 1] + .5, 0, 1))
@hold
def from_(j):
    """what of the one before the wind takes for this one: rather its lee side"""
    r = rng([j, 89]); d = WORDS[j - 1]; P, _, f = flow_(j - 1).lay(1.); c = P[:, 2] * d['s'] + np.array(d['at']); p = f * np.exp(1.1 * P[:, 2, 0]); return c[r.choice(len(c), flow_(j).n, p=p / p.sum())]
FALL = [160.86, 160.93]
def sung(t, j, E):
    d = WORDS[j]; fl = flow_(j); T0, T1 = TS[j] + [-.04, -.20, -.30, -.30][j], TS[j] + [.16, .08, .05, .05][j]
    if t < T0: return []
    run = .55 * (t - T0) + j; kw = dict(run=run, wob=[1., .55, .4, .3][j], g=26., floor_=-1.); base = (d['at'][0], -1.2, d['at'][2]); P, f, un = SP.rising(fl, t, T0, T1, d['s'], d['at'], base, foot=6., tail=.16, late=.45, fall=FALL[j] if j < 2 else None, out=.28, **kw) if j == 0 else SP.rising(fl, t, T0, T1, d['s'], d['at'], base, tail=.13, late=.55, src=from_(j), arc=5., fall=FALL[j] if j < 2 else None, out=.35, **kw)
    if j > 1: q = np.maximum(t - ([0, 0, 160.42, 160.15][j] + .62 * fl.U[:, 6]), 0); P = P + (WIND * (.5 + fl.U[:, 7:8]) * (q * .8 + 1.7 * q * q)[:, None])[:, None].astype(F) + (np.sin(fl.U[:, 8:9] * 40 + q[:, None] * 5) * q[:, None] * 2.)[..., None].astype(F) * F([0, 1, 0]); f = f * np.clip(1 - q / .75, 0, 1)
    if t > T1: g_ = ss(T1, T1 + .9, t) * (1 - ss(160.80, 160.95, t)); ph_ = 4.0 * (t - 158.3) - (P[..., 0] - WORDS[0]['at'][0]) * .062; hh = np.clip(P[..., 1:2] / d['s'], 0, 1.2); P = P + (g_ * d['s'] * np.stack([.085 * hh[..., 0] ** 1.5 * np.sin(ph_ + .5), .062 * np.sin(ph_), 0 * ph_], -1)).astype(F)
    K = SP.as_ink(fl, P, f, d['s'], eye=E, face=.35, h=.45, g=.16, seed=60 + j); on = white_(j)[f > 1e-3]; K['a'] = np.where(on[:, None], F(.98), K['a']); K['b'] = np.where(on[:, None], F([.80, .90, 1.]), K['b']); return [K]
def torn_off(t, j, E):
    """what the wind takes from it all the time, and what runs off it back into the sea"""
    d = WORDS[j]; a, b = TS[j] + .04, [160.95, 161.0, 160.9, 160.7][j]
    if t < a: return []
    P, _, f = flow_(j).lay(1.); c = P[:, 2] * d['s'] + np.array(d['at']); r = rng([j, 91]); p = np.exp(2.2 * P[:, 2, 0] + 1.2 * P[:, 2, 1]) * f; c1 = c[r.choice(len(c), 797, p=p / p.sum())]; p = np.exp(-3. * P[:, 2, 1]) * f; c2 = c[r.choice(len(c), 797, p=p / p.sum())]; O = []
    def src(C, rate): return lambda tb: np.where(((tb > a) & (tb < b))[:, None], C[np.floor(tb * rate + .5).astype(int) % 797], np.array([0, 9e3, 0]))
    K = spray_(src(c1, 330.), t, E, rate=330, life=1.0, v=(.5, 3.), up=(-.5, 2.5), w=(.05, .24), col=np.concatenate([FOAM, d['C']]), seed=40 + j, g=3., back=tuple(WIND * .9), T=(.05, .16)); O.append(pick(K, K['P'][:, 0, 1] < 2e3))
    if j < 2: K = spray_(src(c2, 240.), t, E, rate=240, life=.95, v=(.1, 1.), up=(-1., .5), w=(.05, .20), col=np.concatenate([FOAM[1:], d['C'][1:]]), seed=50 + j, g=22., back=(1.2, 0, -.6), T=(.05, .13)); O.append(pick(K, (K['P'][:, 0, 1] < 2e3) & (K['P'][:, 0, 1] > -1.)))
    return O
def heave(t):
    """what the first one does to the sea when it comes out of it and when it falls back: (x, z) -> how much higher, how much of it foam"""
    x0, _, z0 = WORDS[0]['at']
    def f(x, z):
        r = np.hypot(x - x0, z - z0); h = 0 * r; w = 0 * r
        for T0, A in ((TS[0] + .0, 2.3), (TS[1] - .02, .8), (TS[3], .7), (161.0, 2.6)):
            q = t - T0
            if q > 0: c = 4. + 24. * q; g = np.exp(-((r - c) / (3.4 + 1.4 * q)) ** 2) * math.exp(-q / 1.5) * min(1., q / .12); h = h + A * g; w = w + .75 * np.clip(g * A - .35, 0, 1)
        n = np.exp(-(r / 9.) ** 2) * (.9 if t < 160.98 else .9 * math.exp(-(t - 160.98) / .5)); return h, np.clip(w + n, 0, .95)
    return f
def afloat(t):
    """where the piece of the vat is that carries them, and how it lies on the water"""
    o = np.array([[0., .9, 0.], [.5, .5, -.5]]).T; h = lambda x, z: float(swell(CALM, np.array([x]), np.array([z]), t)[0] + heave(t)(np.array([x]), np.array([z]))[0][0]) * 1.; y, yx, yz = h(0., .5), h(.9, .5), h(0., -.4); k = 1 - ss(160.9, 161.26, t); return np.array([0, .28 * (1 - k) + (y + .12) * k, .5]), (y - yz) / .9 * k, (yx - y) / .9 * k
@hold
def shard():
    """a piece of the vat, hollow side up"""
    K = cat(coil(9., 15.5, 26, BLK, 1, 20, 5, C2=rgb('#0a090c', '#1c1a20', '#3a383f', '#060507'), h=.55, g=.10), coil(9. * .94, 15.5, 22, rgb('#1e0616', '#3a0a24', '#14061e', '#0a1434', '#06241a', '#2a0a38', '#120810', '#4a0e2a'), -1, 20, 6, C2=rgb('#8a1050', '#0a6a40', '#4a1470', '#1a3a9a', '#100e14', '#c8480a'), h=.5), runs(9., 15.5, VIVID, 80, 14, l=(.10, .85), w=(.012, .036), off_=.045, C2=VIVID)); K = cat(*[new(K, P=K['P'][:, 2 * j:2 * j + 3], N=K['N'][:, 2 * j:2 * j + 3], w=K['w'][:, 2 * j:2 * j + 3], uv=np.stack([K['uv'][:, 0] + (K['uv'][:, 1] - K['uv'][:, 0]) * j / 4, K['uv'][:, 0] + (K['uv'][:, 1] - K['uv'][:, 0]) * (j + 1) / 4], 1)) for j in range(4)]); c = mid(K); a = np.arctan2(c[:, 2], c[:, 0]) - math.pi / 2; u, y = a * 9.4, c[:, 1] - 7.; r = np.hypot(u / 4.6, y / 3.4); k = (np.abs(a) < 1.2) & (r < 1 + .16 * np.sin(np.arctan2(y, u) * 5 + 1) + .10 * np.sin(np.arctan2(y, u) * 11)); K = pick(K, k); K = turn(K, None, (0, -7., -9.4)); R = rot(0, math.pi / 2)[0]; return turn(K, R, (0, 0, 0), .5)
def rotvec(R): R = np.asarray(R, float); a = math.acos(max(-1., min(1., (np.trace(R) - 1) / 2))); v = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]); return v / (np.linalg.norm(v) + 1e-9) * a
@hold
def mask(j): return statue(['horsehead', 'lion_head'][j], [HRP, LIONC][j], light=(-.5, .8, .3), seed=1 + j, streak=.3, k=1.3, s=1.)
BIG = 2.3; MAST = np.array([.06, .02, -.30]); MD = nz(np.array([.05, 1., .03])); LNH = SM.LN_ / SM.SZ * BIG
def sits(t):
    """the two of them once there is nothing left to do"""
    (J, L), B = act('stand_calm_1', .3 + t * .5, at=(-.72, .16, .20), size=BIG, yaw=.35 + math.pi), act('sit_floor_1', 1.0 + .1 * t % 2., at=(.78, .18, -.10), size=BIG, yaw=-.55 + math.pi); return [(held_(J[0], 0, MAST + MD * LNH * .60, (.3, -1., .4))[None], L), B]
def cap(j, J, L):
    """how the thing on his head sits: turned, and its middle"""
    Rb = bones(J, np.broadcast_to(np.asarray(L, F), (1, 3)))[0, 4]; return Rb @ HORSE if j == 0 else Rb, J[0, HEAD] + Rb[:, 1] * 1.7 * .24 * BIG * .10
GONE = [(np.array([-1.9, .10, 2.5]), 1.45), (np.array([3.2, .05, -.6]), 1.35)]; LIFT, THROW = (160.76, 160.92), 160.92      # they take them off themselves
def lifted(t): return .62 * ss(*LIFT, t) ** 1.4
def local_(clip, t):
    J = act(clip, t, size=BIG)[0][0].astype(float); return J - J[HIPS]
def yawed(J, a): c, s = math.cos(a), math.sin(a); return J @ np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]).T
def held_(J, j, p, pole, end=None):
    """a hand of his to a place, as near as the arm gets"""
    a = ARMS[j]; mx = (float(np.linalg.norm(REST[a[1]] - REST[a[0]])) + float(np.linalg.norm(REST[a[2]] - REST[a[1]]))) * BIG * .985; v = np.asarray(p, float) - J[a[0]]; n = np.linalg.norm(v); return limb(J, a, J[a[0]] + v * min(1., mx / n), pole, BIG, end=end)
OUT_ = (158.26, 158.74)      # he pulls the other one out of the water
SHAKE = (159.00, 159.50); OFFH = 160.90
def between(t):
    """where their hands hold each other"""
    return keys(t, [(157.7, (1.42, .72, .06), 0), (OUT_[0], (1.36, .60, .06), 0), (158.50, (.92, 1.30, .04), 1.6), (OUT_[1], (.42, 1.16, .0), -1.4), (158.95, (.40, .95, .0), 0)])
def aboard(t):
    """he has hold of somebody who is still in the water, leans back, has him in the boat and nearly goes over; then he stands at the hammer and looks at what gets up over there, and the other one shakes himself like a dog"""
    (J0, L0), (J1, L1) = sits(t); J0, L0, J1, L1 = J0[0].astype(float), L0[0].astype(float), J1[0].astype(float), L1[0].astype(float); up = np.array([0, 1., 0])
    if t < 160.2:
        # he
        ya = keys(t, [(157.7, 1.50, 0), (158.74, 1.50, 0), (159.06, 3.10, 0), (159.6, .35 + math.pi, 0)]); hx = keys(t, [(157.7, .46, 0), (OUT_[0], .50, 0), (158.52, .10, 1.5), (OUT_[1], -.46, 0), (158.92, -.86, -1.6), (159.16, -.72, 0)]); hy = .16 + BIG * keys(t, [(157.7, .30, 0), (OUT_[0], .26, 0), (158.50, .37, 1.5), (OUT_[1], .43, 0), (158.90, .38, 0), (159.2, .50, 0)]); hz = keys(t, [(157.7, .06, 0), (158.8, .06, 0), (159.2, .20, 0)]); lean = keys(t, [(157.7, 1.05, 0), (OUT_[0], 1.22, 0), (158.52, .10, 1.6), (OUT_[1], -.52, -1.5), (158.94, .22, 0), (159.2, 0., 0)]); k = 1 - ss(159.15, 159.6, t)
        J = yawed(local_('stand_calm_1', .3 + t * .5), ya) + np.array([hx, hy, hz]); f = np.array([math.sin(ya), 0, math.cos(ya)]); lf = np.cross(up, f); J = bow_(J, lf * lean).astype(float)
        S_ = {1: [(0., 158.60, (.62, .20, -.34)), (158.72, 158.80, (-.18, .20, -.30)), (158.93, 159.02, (-.62, .20, -.16)), (159.12, 999., (-.86, .20, .30))], 0: [(0., 158.46, (.40, .20, .44)), (158.60, 158.86, (-.66, .20, .42)), (158.98, 999., (-.56, .20, .10))]}
        for s in (0, 1): p, l = walked(t, S_[s]); J = limb(J, LEGS[s], p + up * (.045 * BIG + .16 * l), f + lf * (.35 if s else -.35), BIG, end=nz(f + lf * (.3 if s else -.3) - up * (.1 + .4 * l)))
        M = between(t); g = 1 - ss(158.76, 158.92, t); r_ = ss(158.80, 159.02, t)
        for s in (0, 1):
            free_h = J[ARMS[s][2]].copy(); h = M + lf * (.13 if s else -.13)
            if s == 0: ms = MAST + MD * LNH * .60; h = h * (1 - r_) + ms * r_; w_ = 1.
            else: w_ = g
            J = held_(J, s, free_h * (1 - w_) + h * w_, -up * .8 + lf * (.5 if s else -.5) - f * .2)
        J0 = J * k + J0 * (1 - k)
        # the other one
        hp = keys(t, [(157.7, (2.02, -.98, .04), 0), (157.98, (2.00, -.86, .04), 0), (OUT_[0], (1.98, -1.06, .04), 0), (158.46, (1.78, -.20, .03), 1.5), (158.62, (1.36, .88, .0), 0), (OUT_[1], (1.00, .92, -.05), 0), (158.90, (.80, .52, -.10), 1.8), (159.0, (.78, .50, -.10), 0)]); y1 = keys(t, [(157.7, -1.45, 0), (158.56, -1.45, 0), (158.92, -2.1, 0), (159.0, -2.6, 0), (159.5, -.55 - math.pi, 0)]); pit = keys(t, [(157.7, .25, 0), (158.40, .35, 0), (158.64, 1.15, 0), (158.80, .7, 0), (158.94, .55, 0), (159.1, .1, 0)]); x = ss(158.58, 158.90, t); A, B = local_('climb_ladder_1', .9), local_('sit_floor_1', 1.0 + .1 * t % 2.); J = yawed(A * (1 - x) + B * x, y1) + hp; f = np.array([math.sin(y1), 0, math.cos(y1)]); lf = np.cross(up, f); e_ = ss(SHAKE[0] - .06, SHAKE[0] + .06, t) * (1 - ss(SHAKE[1] - .14, SHAKE[1] + .04, t)); J = bow_(J, lf * (pit + .35 * e_)).astype(float); J = twist_(J, .55 * e_ * math.sin((t - SHAKE[0]) * 41.)).astype(float); kk = 1 - ss(159.55, 160.1, t)
        for s in (0, 1):
            free_h = J[ARMS[s][2]].copy(); J = held_(J, s, free_h * (1 - g) + (M + np.array([.05, .02, (-.13 if s else .13)])) * g, -up * .8 + lf * (.5 if s else -.5))
        J1 = J * kk + J1 * (1 - kk)
    # what he looks at: the one in the water; then every word as it gets up; then what the wind does to it
    WL = [np.array(d['at'], float) for d in WORDS]; look_ = lambda J, p: nz((np.asarray(p, float) - J[NECK]) * [1, .55, 1]); a = keys(t, [(157.7, 0., 0), (158.74, 0., 0), (158.98, 1., 0)]); tgt = path(t, [(158.7, tuple(WL[0])), (158.98, tuple(WL[2] * [1, 1.3, 1])), (159.36, tuple(WL[2])), (159.60, tuple(WL[3])), (160.0, tuple(WL[3])), (160.4, tuple(WL[0] * [1, 1.5, 1])), (160.8, tuple(WL[0]))]); L0 = nz(look_(J0, J1[NECK]) * (1 - a) + look_(J0, tgt) * a); b = keys(t, [(157.7, 0., 0), (158.9, 0., 0), (159.55, 0., 0), (159.80, 1., 0)]); L1b = look_(J1, tgt); f1 = nz(np.cross(J1[LSH] - J1[RSH], up)); L1 = nz((look_(J1, J0[NECK]) if t < 158.8 else f1) * (1 - b) + L1b * b)
    if t > 158.9 and t < 159.6: e_ = ss(SHAKE[0] - .06, SHAKE[0] + .06, t) * (1 - ss(SHAKE[1] - .14, SHAKE[1] + .04, t)); q = 1.05 * e_ * math.sin((t - SHAKE[0]) * 41. - .6); L1 = np.array([L1[0] * math.cos(q) + L1[2] * math.sin(q), L1[1] - .25 * e_, -L1[0] * math.sin(q) + L1[2] * math.cos(q)])
    O = [(J0[None].astype(F), L0.astype(F)), (J1[None].astype(F), nz(L1).astype(F))]
    if t > 160.42:
        for j in (0, 1):
            J, L = O[j]; J = J[0]; _, p0 = cap(j, O[j][0], L); f = nz(np.cross(J[LSH] - J[RSH], up)); lf = np.cross(up, f); w = ss(160.44 + .05 * j, 160.74 + .02 * j, t) * (1 - ss(THROW + .10, 161.23, t)); go = nz(GONE[j][0] - p0) * .75 * ss(THROW, THROW + .10, t); m = p0 + up * lifted(t) + go
            for s in (0, 1): free_h = J[ARMS[s][2]].copy(); J = held_(J, s, free_h * (1 - w) + (m + lf * (.36 if s else -.36) + up * .30 * math.sin(math.pi * min(w, 1.)) * (t < 160.8)) * w, lf * (1. if s else -1.) - up * .5 * (1 - w))
            O[j] = (J[None].astype(F), L)
    return O
def wet_(t, E):
    """what runs off somebody who is pulled out of the water, and what flies when he shakes himself"""
    O = [spray_(lambda tb: np.where(((tb > 158.30) & (tb < 159.05))[:, None], np.stack([np.stack([keys(float(x), [(158.26, (1.9, -.6, .04), 0), (158.62, (1.3, .9, .0), 0), (158.95, (.8, .7, -.1), 0)]) for x in tb])], 0)[0] + np.stack([np.sin(tb * 911.) * .3, np.sin(tb * 577.) * .5, np.cos(tb * 733.) * .25], 1), np.array([0, 9e3, 0])), t, E, rate=260, life=.6, v=(.1, .9), up=(-.8, .6), w=(.02, .06), col=np.concatenate([FOAM, BLUE[4:6]]), seed=71, g=11., T=(.03, .10))]; O = [pick(k, k['P'][:, 0, 1] < 2e3) for k in O]
    r = rng(733); n = 420; T0 = r.uniform(SHAKE[0], SHAKE[1] - .06, n); q = t - T0; k = (q > 0) & (q < .75)
    if k.any(): a = np.sin((T0 - SHAKE[0]) * 41.) * 1.2 + r.normal(size=n) * .35 + (r.random(n) < .5) * math.pi; v = 1.6 + 4.6 * r.random(n) ** 1.4; P0 = np.array([.78, 1.45, -.10]) + np.stack([np.cos(a) * .28, r.normal(size=n) * .16, np.sin(a) * .28], 1); V = np.stack([np.cos(a) * v, .8 + 2.8 * r.random(n), np.sin(a) * v], 1); O.append(streak(thrown(P0[k], V[k], 8.5, .7), q[k], .03 + .05 * r.random(n)[k], E, (.018 + .050 * r.random(n)[k] ** 2) * (1 - q[k] / .75) ** .5 + 1e-4, a=any_of(np.concatenate([FOAM, BLUE[4:7]]), n, rng(1))[k], b=any_of(BLUE[4:6], n, rng(2))[k], seed=734, h=.4, i=np.nonzero(k)[0]))
    return O
def us(t, at, yaw=0., s=1., tilt=0., roll=0., bare=True, big=2.3, off=None, crew=None):
    """the two of them, and the hammer, which stands between them like a mast. off: how far what they had on their heads has come off (0 on them, 1 swimming beside them); crew: how they are, if not just there"""
    off = (1. if bare else 0.) if off is None else off; R = rot(yaw, tilt, roll)[0]; O = [turn(shard(), None, (0, .02, 0))]; hx_ = nz(np.cross(MD, np.array([.35, 0, 1.]))); O.append(turn(VM.hammer(13), np.stack([hx_, MD, np.cross(hx_, MD)], 1), tuple(MAST + MD * LNH * .5), LNH))
    up_ = 0. if bare else lifted(t); own = off <= 0 and up_ <= 1e-3; CW = crew or sits(t)
    for j, C in enumerate((HRP, LIONC)):
        J, L = CW[j]; O.append(MAN(J, L, big, C, head=['horsehead', 'lion_head'][j] if own else None, hs=1.7, hR=HORSE if j == 0 else None, seed=j, lvl=1, light=(-.5, .75, .3)))
        if not own: R0, p0 = cap(j, J, L); p0 = p0 + np.array([0, up_, 0]); R1, p1, s1 = (rot(1.9 + .12 * math.sin(t), .55, 1.0)[0], np.array([-1.9, .10 + .10 * math.sin(t * 1.7), 2.5]), 1.45) if j == 0 else (rot(-.7, -.5, .5 + .1 * math.sin(t * 1.3))[0], np.array([3.2, .05 + .10 * math.sin(t * 1.5 + 1), -.6]), 1.35); x_ = 1 - (1 - off) ** 1.5; v = rotvec(R1 @ np.asarray(R0, float).T); O.append(turn(mask(j), axis(v * x_)[0] @ np.asarray(R0, F) if off < 1 else R1, tuple(p0 + (p1 - p0) * x_ + np.array([0, 3.4 * off * (1 - off), 0])), .24 * 1.7 * big * (1 - x_) + s1 * x_))
    s_ = np.linspace(0, 1, 9); nk = CW[0][0][0, NECK].astype(float); P = np.stack([np.stack([nk[0] + .05 + (1.65 - .3 * k) * s_, nk[1] - .02 + (.42 - .25 * k) * s_ + .26 * np.sin(s_ * 7 - t * 11 + k) * s_, nk[2] + .10 + (.35 + .3 * k) * s_ + .22 * np.sin(s_ * 6 - t * 9 + k * 2) * s_], 1) for k in (0., .8)]).astype(F); O.append(ink(P, np.broadcast_to(np.array([0, 1., .2], F), P.shape), np.array([.15, .11])[:, None] * np.linspace(1.1, .6, 9)[None], h=.2, a=RD, b=rgb('#ff4a1a'), seed=4, e=.14))
    return [turn(K, R, tuple(at), s) for K in O]
@hold
def heaven(k=0): K = dome((0, 0, 0), (0, -1), rgb('#ffffff', '#f6faff', '#e6f0fb', '#ffffff', '#d4e5f8'), seed=4 + k, lum=lambda x, u: .10 + u * .85, slope=.10, bow=.05, wide=420., D=330., h0=-10., h1=230., ln=46., w=7.5, n=900, jit=.22); K['e'][:] = .42; return K
def watch(t):
    """up out of the water beside them, further and further off, and at last right over them"""
    e1, a1, _ = eye_(T21[0], view(T21[0])); E = path(t, [(157.5, (-.1, .5, 7.4)), (157.9, (-.2, .9, 8.2)), (158.4, (-.5, 1.5, 9.4)), (158.85, (-1.5, 2.1, 11.4)), (159.6, (-3.4, 3.0, 14.6)), (160.3, (-2.6, 4.8, 15.4)), (160.85, (-1.1, 9.4, 14.8)), (161.262, tuple(e1)), (161.674, (-1.1, 9.4, 14.8))]); A = path(t, [(157.5, (-4.5, 6., -30.)), (158.0, (-6.6, 9.2, -36.)), (158.6, (-6.0, 9.6, -38.)), (159.6, (-4.4, 9.4, -40.)), (160.3, (-2.6, 6.8, -36.)), (160.85, (-.6, 1.0, -14.)), (161.262, tuple(a1)), (161.674, (-.6, 1.0, -14.))]); return E, A      # the last key mirrors the one before: they come to rest exactly where the next shot begins
@scene(TS[0], T21[0], wet=False)
class sea:
    def frame(t, c, p):
        u = t - TS[0]; cr = [157.79, 158.31, 159.38, 160.98]; q, i = last(TS, t); cq, ci = last(cr, t); f = math.exp(-q / .10) + (.7 * math.exp(-cq / .10) if ci >= 0 else 0); E, A = watch(t); V0 = view(T21[0]); x = ss(160.75, 161.24, t); K = OC(t, E, (0, -1), BLUE[:6], W=CALM, sun=(-.35, -1), glit=np.stack([rgb('#ffffff'), rgb('#eaf7ff'), rgb('#7cc8ff')]), lum=.40, tilt=.40, high=.24, gl_e=.35, far_calm=.6, foam=rgb('#ffffff', '#7cc8ff'), wake=heave(t))
        if x > 0: K = [new(k, w=k['w'] * F(1 - x) + F(1e-4)) for k in K]; b = brine(t, V0); K += [new(b, w=b['w'] * F(x) + F(1e-4))] + lying(t, 0, V0) + lying(t, 1, V0)      # the first two words are already on their way round before we are quite above them
        K.append(heaven())
        for j in range(4): K += sung(t, j, E) + torn_off(t, j, E)
        d = WORDS[0]; K += [burst_(t, TS[0] + .0, (d['at'][0], .0, d['at'][2] + 2), 420, 40, np.concatenate([FOAM, FOAM, BLUE[3:6]]), v=(10., 36.), ax=(0, 1, .1), sp=.55, g=26., w=(.08, .46), life=1.6, eye=E), burst_(t, 160.99, (d['at'][0], .0, d['at'][2] + 2), 420, 60, FOAM, v=(9., 34.), ax=(0, 1, 0), sp=.7, g=27., w=(.09, .5), life=1.5, eye=E)]
        at, ti, ro_ = afloat(t); q0 = t - 157.75; dr = math.exp(-q0 / .42); jolt = .10 * math.exp(-(t - 158.90) / .16) * math.sin((t - 158.90) * 17.) * (t > 158.90); at = at + np.array([0, 1.2 * dr * math.cos(q0 * 7.), 0]); YAW, TI, RO = .10 + .25 * (1 - ss(160.3, 161.2, t)) + .08 * math.sin(t * .8), .06 * math.sin(t * 1.3) + .7 * ti + .40 * dr * math.cos(q0 * 8.5), .07 * math.sin(t * 1.1 + 1) + .7 * ro_ + .26 * dr * math.sin(q0 * 7.5) + jolt; K += us(t, tuple(at), yaw=YAW, tilt=TI, roll=RO, off=clamp((t - THROW) / (T21[0] - THROW - .004)), bare=False, crew=aboard(t)); RB = rot(YAW, TI, RO)[0]; K += [turn(k, RB, tuple(at)) for k in wet_(t, RB.T @ (E - at))]
        up = nz(np.array([0, 1., 0]) * (1 - ss(160.6, 161.2, t)) + np.array([0, 0, -1.]) * ss(160.6, 161.2, t)); fd = 26. * (1 - ss(160.3, 160.9, t)) + 20.3 * ss(160.3, 160.9, t); cam = shook(rolled(look(E, A, up=tuple(up), fov=46. - 6. * ss(160.2, 161.2, t), ap=.02 - .0094 * ss(160.9, 161.22, t), fd=fd), 5 * math.sin((t - 161.) * .5) * ss(160.8, 161.25, t)), shake(t, TS, a=.05) + shake(t, cr, a=.06)); wt = 1 - ss(157.84, 157.96, t); K.append(SP.wash(cam, t, WASH_, t0=157.55, dur=.21, open_=157.75, od=.24, src=(0., -.35), n=150, seed=8, far_=9., since=157.55, away=(0., -1.2)))
        return dict(cam=cam, lamps=[key((-60., 90., 40.), (0, 5, -40), 5200 * (1 + .3 * f) * (1 - .46 * x), 2.4), lamp((-26., 34., -90.), to=(0, 0, -10), w=6., h=6., e=np.array([1., 1., 1.]) * 14, mir=0, hard=0), bar((-14., 14., 8.), (0, 2, -10), 1., 8., 5.)] + ([SP.glow(cam, wt)] if wt > 0 else []), ink=[k for k in K if k is not None and len(k['P'])], bg=(.88, .945, 1.0, .75 - .25 * x), far=(900., 14.), floor=(-1.4, 1., 1., 0., RED), pal=dict(p3=(.004, .035, .30)), ex=1., vig=.12)
# ---- further, and further
RH, GQ, DA, PH0 = 3.9, 1.285, math.radians(61.), math.radians(188.)
def spot(i): r = RH * GQ ** i; a = PH0 - DA * i; return r * math.cos(a), -r * math.sin(a), r * .90      # x, z, how big
STEPS = [162.02, 162.92, 164.12, 165.16]
def view(t):
    """half as high as what we see"""
    v = 7.4 * math.exp(.05 * (t - T21[0])); m = [1.78, 1.30, 1.42, 1.32]
    for h, k in zip(STEPS, m): v *= 1 + (k - 1) * snap(t - h + .02, .24, 3.)
    return v
@hold
def _pol(n, seed, lo, hi): r = rng(seed); return r.random(n) * 6.2832, lo + (hi - lo) * r.random(n), r.random((n, 6)).astype(F)
ARM = 4; KAP = 5.2
def psi_(a, l, t): return ARM * a + KAP * l - .9 * t + 1.1 * np.sin(l * 2.3 + a * 2) + .6 * np.sin(l * 5.1 - a * 3)
def brine(t, V, C=BLUE, lo=-1.2, hi=12.6, dens=1750, seed=520, foam=FOAM, turn_=.05, sc=1., r0=None, r1=None, amp=.035, lum=.0, out=4.6):
    """a sea that looks the same however far away one is: everything grows with the distance from the middle. V: how much we see"""
    n = int(dens * (hi - lo)); a, l, U = _pol(n, seed, lo, hi); k = (l > math.log(V * .012)) & (l < math.log(V * out))
    if r0 is not None: k &= l > math.log(r0)
    if r1 is not None: k &= l < math.log(r1)
    a, l, U, no = a[k], l[k], U[k], np.nonzero(k)[0]; a = a + turn_ * t; q = np.linspace(-.5, .5, 5)[None]; ln = .13 + .22 * U[:, :1]; sl = .22; aa = a[:, None] + q * ln; ll = l[:, None] + sl * q * ln; h = lambda a_, l_: np.sin(psi_(a_, l_, t)); r = np.exp(ll); H = h(aa, ll); Y = amp * r * H * (1. if amp else 0) + .004 * r * U[:, 1:2]; P = np.stack([np.cos(aa) * r, Y, np.sin(aa) * r], -1); e = .03; dr = (h(aa, ll + e) - H) / e; da = (h(aa + e, ll) - H) / e; ca, sa = np.cos(aa), np.sin(aa); N = nz(np.stack([-(dr * ca - da * sa) * amp * 2.2, np.ones_like(aa), -(dr * sa + da * ca) * amp * 2.2], -1)); f = h(a, l); val = .42 + lum + .25 * f + (U[:, 2] - .5) * .30; A = ramp(C, val); B = ramp(C, val + (U[:, 3] - .5) * .5); fo = U[:, 4] < np.clip((f - .72) * 1.5, .012, 1); A[fo] = foam[(U[fo, 5] * len(foam)).astype(int)]; B[fo] = C[-2]; return ink(P.astype(F), N.astype(F), (np.exp(l) * (.024 + .026 * U[:, 5]))[:, None] * np.array([.7, 1.05, 1.1, 1., .6])[None], h=.24, a=A, b=B, seed=7, g=.13, i=no)
@hold
def foam_(i): return SP.Flow(word(21, i), 760, seed=530 + i, wild=.36, fat=1.0, ln=.15, w=.023, thick=.035, cols=np.concatenate([FOAM, FOAM[:2]]), mix_=.0)
@hold
def deep_(i): return SP.Flow(word(21, i), 230, seed=530 + i, wild=.36, fat=2.0, ln=.26, w=.060, thick=.004, cols=rgb('#03103a', '#020a2a', '#04124a'), mix_=.0)
DRIFT = .05; RUN_ = np.asarray(rgb('#2fb4ff'), F).reshape(3)
def lying(t, i, V):
    """a character that the current makes out of its own foam: it comes down the arms from further up, closes, and goes on running and giving some of itself away as it is carried round"""
    e = t - T21[i]; x, z, s = spot(i); O = []
    if e < -.42: return []
    ph = DRIFT * (t - T21[9] - 1.18); cp, sp = math.cos(ph), math.sin(ph); amp = .035
    for f, lift, late, dk in ((deep_(i), .030, .05, 1), (foam_(i), .080, 0., 0)):
        G, along, ff = f.lay(.34 * e + i, wave=.45, spit=.10); U = f.U; n, m = G.shape[:2]; X, Z, H = G[..., 0] * s + x, -G[..., 1] * s + z, G[..., 2] * s; wt = np.ones((n, 1), F); u = np.clip((e + .40 - late - .20 * U[:, 6]) / (.30 + .10 * U[:, 7]), 0, 1); w = f.w * s * ff
        if u.min() < 1:
            r1, a1 = np.hypot(X[:, m // 2], Z[:, m // 2]), np.arctan2(Z[:, m // 2], X[:, m // 2]); a0 = a1 - (.9 + 1.5 * U[:, 8]); r0 = r1 * (1 + (U[:, 5] - .40) * .9); ut = np.clip(u[:, None] - .13 * np.linspace(1, 0, m)[None], 0, 1); k = 1 - (1 - ut) ** 2.; aa = a0[:, None] + (a1 - a0)[:, None] * k; rr = r0[:, None] + (r1 - r0)[:, None] * ut ** 1.4; b_ = SP.sm(u, .62, 1.)[:, None]; wt = (.20 + .80 * b_).astype(F); X = np.cos(aa) * rr * (1 - b_) + X * b_; Z = np.sin(aa) * rr * (1 - b_) + Z * b_; H = H * b_; w = w * np.where(u > 0, .35 + .65 * u, 0.)
        if not dk:      # what it gives away: single strokes that leave it downstream
            go = U[:, 5] > .86; q = np.clip((e * (.45 + .5 * U[:, 3]) + U[:, 4]) % 1., 0, 1) * go * (e > .15); a_ = np.arctan2(Z, X) + (.55 * q * q)[:, None]; r_ = np.hypot(X, Z) * (1 + (U[:, 2] - .5) * .25 * q)[:, None]; X, Z = np.where(go[:, None], np.cos(a_) * r_, X), np.where(go[:, None], np.sin(a_) * r_, Z); w = w * (1 - q * .85)
        R_ = np.hypot(X, Z) + 1e-6; Y = amp * R_ * np.sin(psi_(np.arctan2(Z, X) + ph, np.log(R_), t)) * .75 + (lift + .02 * dk) * s + H; P = np.stack([X * cp - Z * sp, Y, X * sp + Z * cp], -1).astype(F); k = w > 1e-4 * s
        if k.any(): ca, cb = (f.a, f.b) if dk else (f.a * wt + RUN_ * (1 - wt), f.b * wt + RUN_ * (1 - wt)); O.append(ink(P[k], (0, 1, 0), w[k][:, None] * np.linspace(.8, 1.12, m)[None], h=.4, a=ca[k], b=cb[k], seed=60 + i, g=.16, i=np.nonzero(k)[0] + dk * 5000, L=SP.fl_look(n)[k], e=0. if dk else (.24 * wt[k, 0])))      # still water while it runs, white only once it has closed: so the word before stays readable under it
    c_ = (x * cp - z * sp, .1, x * sp + z * cp); O.append(burst_(t, T21[i], c_, 110, 80 + i, FOAM, v=(s * .4, s * 1.5), ax=(0, 1, 0), sp=1.0, g=s * 2.2, w=(.004 * s, .018 * s), life=.8, eye=(0, V * 2, V))); rr = s * (.42 + .92 * (1 - math.exp(-max(e, 0) / .30)))
    if 0 < e < .75: O.append(ripple((c_[0], .05 * s, c_[2]), rr, s * .062 * (1 - e / .75) ** 1.2 + 1e-4, FOAM, 9, seed=40 + i, C2=BLUE[4:6], g=.14))
    return O
def rounds(t, V):
    """what every step sends out over the water"""
    O = []
    for j, h in enumerate(STEPS):
        q = t - h
        if 0 < q < 1.1:
            for m in range(2): r = V * (.10 + 1.5 * snap(q, 1.1, 2.) - .10 * m); O.append(ripple((0, .02 * V, 0), r, V * .040 * (1 - q / 1.1) ** 1.2 + 1e-3, np.concatenate([FOAM, BLUE[5:6]]), 13, seed=j * 2 + m, gap=.30, C2=BLUE[4:6], g=.14)) if r > .05 * V else None
    return O
def arm(t, n=560):
    """after the last word the foam runs on round, as if there were an answer to come; it finds nothing to write and breaks up at the edge"""
    q = t - T21[9] - .22
    if not 0 < q < 3.2: return []
    U = drops_(n, 77); hd = .50 + 2.05 * q - .16 * q * q; R0_ = 33. * math.exp(.31 * q); lag = 2.5 * U[:, 0] ** 1.25; wd = .10 + .17 * lag / 2.5; R_ = R0_ * np.exp(-.10 * lag + wd * (U[:, 1] - .5) * 2. * (.6 + .4 * U[:, 2])); s_ = np.linspace(-.5, .5, 7)[None]; ln = .16 + .34 * U[:, 3:4]; an = hd - lag[:, None] + s_ * ln + .05 * np.sin(t * 2.6 + U[:, 4:5] * 6.3); rr = R_[:, None] * (1 + .10 * s_ * ln + .012 * np.sin(5. * an + t * 3.1)); Y = .035 * rr * np.sin(psi_(an, np.log(rr), t)) * .75 + rr * (.006 + .012 * U[:, 5:6]); on_ = np.clip((q * 2.1 - lag) / .30, 0, 1) * (1 - np.clip((q - 1.5 - 1.1 * U[:, 6]) / .55, 0, 1)); w = R_ * (.0042 + .0085 * U[:, 7] ** 1.5) * (1 - .55 * lag / 2.5) * on_; k = w > 1e-4 * R_
    if not k.any(): return []
    return [ink(np.stack([np.cos(an) * rr, Y, np.sin(an) * rr], -1).astype(F)[k], (0, 1, 0), w[k][:, None] * np.array([.35, .85, 1.1, 1.15, 1., .7, .3])[None], h=.45, a=any_of(FOAM, n, rng(8))[k], b=any_of(BLUE[4:7], n, rng(9))[k], seed=640, g=.16, i=np.nonzero(k)[0], e=.22)]
def tilt_(t): return 47. + 13. * ss(162., 162.6, t) + 12. * ss(164.1, 165.4, t) + 17.9 * ss(165.2, 167.5, t)
def eye_(t, V, fov=40.):
    el = math.radians(tilt_(t)); d = V / math.tan(math.radians(fov / 2)); cx = V * keys(t, [(162.0, 0., 0), (162.5, .05, 0), (163.0, -.08, 0), (163.45, -.19, 0), (164.05, -.19, 0), (164.5, -.05, 0), (165.1, -.04, 0), (166.3, .20, 0), (166.9, .20, 0), (168.6, 0., 0)]); cz = V * keys(t, [(161.9, -.10, 0), (162.35, -.02, 0), (162.62, .10, 0), (163.0, .27, 0), (163.4, .22, 0), (164.05, .20, 0), (164.45, -.02, 0), (165.1, -.02, 0), (165.9, -.06, 0), (166.9, -.06, 0), (168.6, 0., 0)]); A = np.array([cx, 0, cz]); return A + d * np.array([0, math.sin(el), math.cos(el)]), A, d
@scene(T21[0], T21[9] + 1.18, wet=False)
class adrift:
    def frame(t, c, p):
        V = view(t); T = T21; q, i = last(T, t); sq, si = last(STEPS, t); f = .6 * math.exp(-q / .10) + (.8 * math.exp(-sq / .12) if si >= 0 else 0); n_ = ss(161.26, 162.4, t); K = [brine(t, V, out=8. - 3.4 * ss(161.6, 163.4, t))]; m = min(1., 40. / V)
        for j in range(10): K += lying(t, j, V)
        K += arm(t); K += rounds(t, V); K += us(t, (0, .28 + .12 * math.sin(t * 1.4), .5), yaw=.10 + .05 * t % 1. * 0 + .08 * math.sin(t * .8), tilt=.06 * math.sin(t * 1.3), roll=.07 * math.sin(t * 1.1 + 1)) if V < 60 else []
        E, A, d = eye_(t, V); K = [k for k in K if k is not None and len(k['P'])]; K = K if m == 1 else [turn(k, None, (0, 0, 0), m) for k in K]; V_ = V * m
        return dict(cam=shook(rolled(look(E * m, A * m, up=(0, 0, -1), fov=40., ap=.012 * V_ / 8.4, fd=d * m), 5 * math.sin((t - 161.) * .5)), (shake(t, STEPS, a=.10) + shake(t, T, a=.02)) * np.array([V_ / 8, V_ / 8, 1.])), lamps=[key((-1.9 * V_, 3.0 * V_, -1.4 * V_), (0, 0, 0), 1150 * (1 + .5 * f), .108 * V_), lamp((1.6 * V_, 2.4 * V_, 1.4 * V_), to=(0, 0, 0), w=.5 * V_, h=.5 * V_, e=np.array([.8, .92, 1.]) * 2.0, mir=0), bar((0, 2.2 * V_, -2.4 * V_), (0, 0, 0), 1.6 * V_, .06 * V_, 7.), bar((-2.0 * V_, 1.0 * V_, .3 * V_), (0, 0, 0), .05 * V_, 1.2 * V_, 6.)], ink=K, bg=(.80, .90, 1.0, .5), far=(1500., 14.), floor=(-.06 * V_, 1., 1., 0., RED), pal=dict(p3=tuple(np.array([.004, .035, .30]) * (1 - n_) + np.array([.0015, .004, .022]) * n_)), ex=1., vig=.12 + .06 * n_)
stand_()
