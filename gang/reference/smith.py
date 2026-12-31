# -*- coding: utf-8 -*-
"""he goes along the wall with a hammer that is too big for him, and lets it carry him round: a turn for every character, and over the top for the last.
the second time he goes on where he stopped, faster, and for the last one he jumps: the only time in the whole song that anybody jumps because he wants to. the hammer stays in the wall and he on it, and when the wall goes he goes with it"""
from rig import *
RW, FLOOR = 15., -.75; T19 = [at_(19, i) for i in range(10)]; SZ = 6.4; LN_ = .92 * SZ
from crack_yuan import HIT
import burst_yuan as BU
BL = [(T19[0], 0), (T19[2], 2), (T19[3], 3), (T19[4], 4), (T19[5], 5), (151.22, (8.3, 6.3)), (151.75, (11.6, 8.8)), (152.02, (9.6, 5.6)), (152.55, (12.9, 9.7)), (153.06, (13.6, 6.0)), (T19[6], 6), (T19[7], 7), (T19[8], 8), (T19[9], (49.55, 9.5))]      # when, and where on the wall
TB_ = [b[0] for b in BL]; PT = [HIT[b[1]] if not isinstance(b[1], tuple) else b[1] for b in BL]
def wallp(u, y, off=0.): a = u / RW; return np.array([math.sin(a) * (RW - off), y, -math.cos(a) * (RW - off)])
def axes(u): a = u / RW; return np.array([math.sin(a), 0, -math.cos(a)]), np.array([math.cos(a), 0, math.sin(a)])      # towards the wall, along it to the right
HITT = T19[9]; OUT9, CUTB, LAND = HITT + .10, 155.44, 156.22      # it strikes; the character comes out of the wall; everything goes; what is left of the wall comes down on the water
A0, HANG = T19[8] + .15, 154.915      # the hammer points at the middle of the vat; he hangs in the air with it behind him
FX = np.zeros((3, len(TB_)))      # what every blow needs to land where it should: steeper by so much, he further along by so much, further off by so much
def swing(t): az, om = swing0(t); return az, om + float(np.interp(t, TB_, FX[0]))
def swing0(t):
    """(az, om) in degrees"""
    a, b, c, d, e = TB_[:5]; b2, c2, d2 = TB_[10:13]
    if t >= b2:
        if t < c2: q = t - b2; az = keys(t, [(b2, 4., 0), (c2, -330., 1.55)]); return az, 20. + (25. * math.cos(math.radians(az)) - 20.) * min(q / .06, 1.) + 34. * (q / .09) * math.exp(1 - q / .09) * (1 - ss(.0, .5, q))
        if t < d2: q = t - c2; az = keys(t, [(c2, 30., 0), (d2, -330., 1.35)]); return az, 23. * math.cos(math.radians(az)) + 14. * (q / .06) * math.exp(1 - q / .06)
        if t < A0: q = t - d2; az = keys(t, [(d2, 30., 0), (A0, -180., 1.15)]); return az, 23. * math.cos(math.radians(az)) + 14. * (q / .05) * math.exp(1 - q / .05) * (1 - ss(.06, .14, q))
        return -4., keys(t, [(A0, 203., 0), (154.80, 221., -1.8), (HANG, 227., 0), (HITT, 40., 2.4)])
    if t < a: q = a - t; return -8., 34. + 60. * min(q / .12, 1.) ** 1.6
    if t < b: q = t - a; return keys(t, [(a, -8., 0), (b, 8., 0)]), keys(t, [(a, 34., 0), (a + .05, 46., -2.), (b - .15, 158., 0), (b, 17., 2.3)])
    if t < c: q = t - b; az = keys(t, [(b, 8., 0), (c, -330., 1.55)]); return az, 25. * math.cos(math.radians(az)) + 34. * (q / .09) * math.exp(1 - q / .09) * (1 - ss(.0, .5, q))
    if t < d: q = t - c; az = keys(t, [(c, 30., 0), (d, -330., 1.35)]); return az, 23. * math.cos(math.radians(az)) + 14. * (q / .06) * math.exp(1 - q / .06)
    if t < e:
        m = d + (e - d) * .46
        if t < m: az = keys(t, [(d, 30., 0), (m, -180., 1.2)]); return az, 24. * math.cos(math.radians(az))
        return keys(t, [(m, -8., 0), (e, 3., 0)]), keys(t, [(m, 204., 0), (e, 20., 1.55)])
    i = max(k for k, x in enumerate(TB_) if x <= t + 1e-9); q = t - TB_[i]
    T = TB_[i + 1] - TB_[i]; s = (-1) ** i; top = min(48. + 190. * T, 146.); az0, az1 = 4. * s, -4. * s; m = TB_[i] + T * .56; return keys(t, [(TB_[i], az0, 0), (m, 34. * s, 0), (TB_[i + 1], az1, 1.8)]), keys(t, [(TB_[i], 20., 0), (TB_[i] + min(.05, T * .2), 31., -2.), (m, top, 0), (TB_[i + 1], 20., 2.1)])
def way(t, u):
    az, om = (math.radians(x) for x in swing(t)); n, e = axes(u); h = n * math.cos(az) + e * math.sin(az); return h * math.cos(om) + np.array([0, math.sin(om), 0]), az, om
# ---- where he is
UM = [(148.4, -9.3, 0), (T19[0], -9.0, 0), (T19[2], -6.5, 1.6), (T19[2] + .10, -6.4, -2.), (T19[3], -3.6, 1.4), (T19[4], 1.6, 1.0), (T19[4] + .10, 2.6, 1.), (T19[5], 9.4, 0), (151.75, 9.9, 0), (152.02, 9.2, 0), (152.55, 11.4, 0), (153.06, 12.3, 0), (T19[6], 17.7, 1.5), (T19[6] + .10, 18.0, -2.), (T19[7], 22.2, 1.4), (T19[8], 28.8, 1.0)]
DM = [(148.4, 5.6, 0), (T19[0], 5.6, 0), (T19[0] + .28, 6.9, 0), (T19[2], 6.4, 2.), (T19[3], 5.8, 0), (T19[4], 5.8, 0), (T19[4] + .28, 7.2, 0), (T19[5], 6.3, 1.6), (151.0, 6.5, 0), (153.06, 6.1, 0), (T19[6], 6.1, 0), (T19[6] + .28, 7.2, 0), (T19[7], 6.2, 0), (T19[8], 6.1, 0)]
JUMP = [(T19[8] - .02, (28.3, 6.1, 0.)), (T19[8], (28.8, 6.1, 0.)), (T19[8] + .07, (30.4, 6.8, .10)), (154.70, (34.8, 8.1, 1.7)), (154.80, (39.9, 8.7, 3.5)), (HANG, (44.6, 8.6, 4.3)), (HITT, (49.95, 6.65, 1.4)), (HITT + .05, (51.4, 6.1, .2))]      # across the vat in one leap: along the wall, away from it, off the floor
def leap(t):
    if t > T19[8]: return max(float(path(min(t, HITT), JUMP)[2]), 0.)
    a, b = T19[4] + .13, T19[5] + .09; x = clamp((t - a) / (b - a)); return 2.1 * 4 * x * (1 - x)
@hold
def base_(): return act('ready_low_1', 1.9, size=SZ)[0][0]
def blow_(t):
    """how much of the last blow is still in him"""
    q, i = last(TB_, t); return (math.exp(-q / .07) if i >= 0 else 0.), q, i
def ahead(t): return min([b - t for b in TB_ if b > t] or [9.])
def spot(t):
    if t > T19[8]: u, dist, _ = path(min(t, HITT), JUMP); return float(u) + float(np.interp(t, TB_, FX[1])), float(dist) + float(np.interp(t, TB_, FX[2]))
    return keys(t, UM) + float(np.interp(t, TB_, FX[1])), keys(t, DM) + float(np.interp(t, TB_, FX[2]))
def body(t):
    """-> joints (22, 3), the hammer's foot, its direction, where its head is"""
    u, dist = spot(t); d, az, om = way(t, u); nx = ahead(t); lead = min(.055, nx * .5); d2, az2, om2 = way(t + lead, u); k, q, i = blow_(t); n, e = axes(u); up = np.array([0, 1., 0]); over = ss(40., 100., math.degrees(om)); spin = T19[2] + .02 < t < T19[4] + (T19[5] - T19[4]) * .5 or T19[6] + .02 < t <= A0
    if t > HITT: return hang(t)
    # he looks where the hammer goes, a little ahead of it; when it goes over the top he stays square to the wall
    th = az2 - math.radians(14. if spin else 0.)
    if not spin: th = math.radians(keys(t, [(148., 14., 0), (T19[2], 10., 0), (T19[2] + .02, 6., 0), (T19[4], 0., 0), (T19[4] + (T19[5] - T19[4]) * .5, -190., 0), (T19[5] - .10, -352., 0), (T19[5], -356., 0), (T19[5] + .02, 4., 0), (151.75, -12., 0), (152.02, 10., 0), (152.55, -14., 0), (153.06, 8., 0), (T19[6], 4., 0)]))
    if t > A0: th = math.radians(keys(t, [(A0, -194., 0), (A0 + .12, -346., -1.6), (HANG, -352., 0), (HITT, -366., 2.)]))
    elif spin and t < T19[6] + .3 and t > T19[6]: th += math.radians(18.) * math.exp(-(t - T19[6]) / .05)
    f = n * math.cos(th) + e * math.sin(th); lf = np.cross(up, f); R = np.stack([lf, up, f], 1); J = base_().copy(); J = J - J[HIPS]; J = J @ R.T.astype(F); w_ = clamp((math.degrees(om) - 30.) / 100.) if not spin else 0.; hit_ = math.exp(-abs(q) / .10) if i >= 0 else 0.
    high = (.485 - .030 * w_ - .030 * hit_ - (.020 if spin else 0)) * SZ; at = wallp(u, FLOOR + leap(t) + high, dist); J = J + at.astype(F)
    # the weight: back and open before, thrown forward with it, away from the hammer while it goes round
    pit = -.58 * w_ + .26 * hit_ + (.12 if not spin else 0.) if t <= A0 else keys(t, [(A0, -.10, 0), (154.80, -.86, -1.6), (HANG, -1.06, 0), (HITT, .66, 2.3)]); J = bow_(J, lf * pit)
    if spin: h = nz(np.array([d[0], 0, d[2]])); J = bow_(J, np.cross(h, up) * F(.34) * (1 - hit_), (.5, .25, .25)); J = twist_(J, .35 * (1 - hit_) * ss(.03, .2, q))
    else: J = twist_(J, .45 * math.sin(az2 - th) * w_)
    c = (J[LSH] + J[RSH]) / 2; kick = math.exp(-max(q, 0) / .05) * (i >= 0) * (q > .012); dh = nz(d2 * F(.7) + d * F(.3)); lo = c + dh * (.225 - .07 * w_ - .05 * kick) * SZ + up * (.06 * SZ * over); hi = lo + d * (.065 + .11 * w_) * SZ; foot = lo - d * .05 * SZ; head = foot + d * LN_
    return dict(J=J, foot=foot, d=d, head=head, lo=lo, hi=hi, u=u, dist=dist, f=f, lf=lf, th=th, k=k, q=q, i=i, w=w_, spin=spin)
# ---- the piece of the wall with the last character in it. u, y, off the wall: places on it, as it still stood
U9 = 48.4; N9 = axes(U9)[0]; E9 = axes(U9)[1]; UPW = np.array([0, 1., 0]); C9 = wallp(U9, 10.3, .4); O9 = wallp(U9, 0.); TIP = np.cross(UPW, N9)
def stood_(p): return O9 + E9 * p[0] + UPW * p[1] - N9 * p[2]      # (along it, up it, off it towards the middle) -> where that was
FLY = BU.tempo([(CUTB, 1.), (155.53, 1.), (155.585, .20), (155.84, .20), (155.94, 1.25), (156.22, 1.1), (156.40, .36), (156.98, .34), (157.2, .9), (157.9, 1.2)])      # how time runs once it has gone: everything at once; a long look; and up
SEA = -3.0; OFF9 = 25.5
def swell9(t):
    """how far it has given way before it goes"""
    x = clamp((t - OUT9 - .06) / (CUTB - OUT9 - .06)); return .10 * ss(0, .03, t - HITT) + .95 * x ** 2.1
def slab_(t):
    """how the piece that carries him has turned, about which place, where that place is now"""
    if t <= CUTB: return np.eye(3), C9, C9 + N9 * swell9(t)
    S, SL = FLY(t), FLY(LAND); x0 = swell9(CUTB); q = t - LAND
    if q < 0: k = S / SL; X = x0 + (OFF9 - x0) * (1 - math.exp(-2.2 * k)) / (1 - math.exp(-2.2)); Y = C9[1] + 13. * k - (13. + C9[1] - (SEA + 1.0)) * k * k; th = 82. * (.35 * k + .65 * k * k * (3 - 2 * k)); ro_ = 5. * math.sin(3.1 * k)
    else: X = OFF9 + 1.4 * (1 - math.exp(-q / .5)); Y = SEA + .45 + .55 * math.exp(-q / .16) * math.cos(q * 11.) + .16 * math.sin(q * 2.6) * ss(.1, .6, q); th = 90. - 8. * math.exp(-q / .07) + 4.5 * math.exp(-q / .55) * math.sin(q * 7.5) + 1.6 * math.sin(q * 2.1); ro_ = 5. * math.sin(3.1) * math.exp(-q / .1) + 2.6 * math.sin(q * 3.1) * ss(0., .5, q)
    R = axis(N9 * math.radians(ro_))[0].astype(float) @ axis(TIP * math.radians(th))[0].astype(float); return R, C9, np.array([C9[0] + N9[0] * X, Y, C9[2] + N9[2] * X])
def onto(t, p): R, c0, c1 = slab_(t); return R @ (stood_(p) - c0) + c1
def held():
    """at the moment it strikes: his hips, the hammer's foot and direction"""
    b = was(HITT); return b['J'][HIPS].astype(float), b['foot'].astype(float), b['d'].astype(float)
FEET = {1: [(155.235, (-.85, 4.85, .32)), (156.50, (-.85, 4.85, .32)), (156.62, (.10, 5.9, .32))], 0: [(155.265, (2.95, 5.55, .32)), (156.68, (2.95, 5.55, .32)), (156.80, (1.95, 6.6, .32))]}      # wide apart: seen from behind he has to be a man, not a lump
HIPQ = [(HITT, None), (HITT + .08, None), (155.20, (1.0, 6.7, 3.3)), (155.27, (1.05, 6.15, 1.60)), (155.36, (1.05, 5.80, 2.20)), (CUTB, (1.05, 5.65, 2.35)), (155.56, (1.05, 5.9, 2.0)), (155.85, (1.05, 6.05, 2.3)), (LAND, (1.05, 6.0, 2.2)), (LAND + .07, (1.05, 5.95, 1.30)), (156.45, (1.05, 5.95, 1.75)), (156.85, (1.05, 6.3, 3.02)), (157.12, (1.05, 6.3, 3.02)), (157.34, (1.05, 6.6, 2.1)), (158.2, (1.05, 6.7, 1.9))]      # his hips, on that piece
GRIP = [(HITT, .32, 0), (HITT + .08, .32, 0), (155.28, 2.55, -1.6), (LAND, 2.2, 0), (156.4, 2.0, 0), (158., 2.0, 0)]      # how far up the shaft he holds it
def hang(t):
    """the hammer has gone in and stays there. for three pictures nothing moves; then he swings in under it, both feet against the wall, and pulls; and rides on it when it goes"""
    q = t - HITT; up = UPW; Hc, F0, d0 = held(); R, c0, c1 = slab_(t); u, dist = spot(HITT); f = nz(N9); lf = np.cross(up, f); th = -.10 * math.exp(-max(q - .08, 0) / .08); f = f * math.cos(th) + E9 * math.sin(th); lf = np.cross(up, f); Q = np.stack([lf, up, f], 1); J = base_().copy(); J = (J - J[HIPS]) @ Q.T.astype(F)
    K = [(a, onto(t, p) if p is not None else R @ (Hc - c0) + c1 + (N9 * .35 if a > HITT else 0)) for a, p in HIPQ]; H = path(t, K); J = J + H.astype(F)
    lean = keys(t, [(HITT, .66, 0), (HITT + .08, .74, 0), (155.27, -.10, 0), (155.38, -.50, 0), (CUTB, -.62, 0), (155.52, .20, -2.), (155.85, .05, 0), (LAND, .22, 0), (LAND + .07, .95, -2.), (156.45, .55, 0), (156.88, -.26, 0), (157.10, -.24, 0), (157.34, .62, 0), (158., .5, 0)]); J = bow_(J, lf * lean); J = twist_(J, .10 * math.sin(t * 3.1) * ss(155.5, 155.8, t))
    d = R @ d0; foot = R @ (F0 + d0 * (.30 * ss(0, .012, q)) - c0) + c1; s_ = keys(t, GRIP); k = math.exp(-max(q, 0) / .05); tr = .045 * np.array([math.sin(t * 171), math.cos(t * 157), math.sin(t * 143)]) * (q < .10) + .03 * np.array([math.sin(t * 131), math.cos(t * 147), 0]) * clamp((t - 155.28) / .16) * (t < CUTB); J = J + tr.astype(F); op = ss(156.56, 156.90, t) * (1 - ss(157.10, 157.26, t))
    return dict(J=J, foot=foot, d=d, head=foot + d * LN_, lo=foot + d * s_, hi=foot + d * (s_ + .42 + .5 * ss(HITT + .08, 155.28, t)), u=u, dist=dist, f=f, lf=lf, th=th, k=k, q=q, i=len(TB_) - 1, w=0., spin=False, ride=q, open=op, wild=ss(CUTB + .01, 155.54, t) * (1 - ss(156.02, 156.16, t)))
def learn(n=12):
    """tries every blow until the head comes down exactly where it has to"""
    for _ in range(n):
        D_ = np.zeros_like(FX)
        for j, (t, p) in enumerate(zip(TB_, PT)): b = body(t - 1e-6 * (j == len(TB_) - 1)); m = wallp(*p, .30) - b['head']; n_, e = axes(b['u']); hz = math.hypot(*(b['head'] - b['foot'])[[0, 2]]); D_[:, j] = math.degrees(m[1] / max(hz, 1.)), m @ e, -(m @ n_)
        FX[:] += D_ * [[.8], [.8], [.8]]
    return D_
learn()
@hold
def steps_():
    """where his feet are put down: whenever his hips have turned far enough past them"""
    O = {0: [], 1: []}; T = np.arange(148.30, 154.66, .02); B = [body(float(t)) for t in T]
    def place(b, s): h = b['J'][HIPS]; wide = (.13 if not b['spin'] else .14) * SZ; return np.array([h[0], FLOOR, h[2]]) + b['lf'] * wide * (1 if s else -1) + b['f'] * SZ * (.24 if s else -.20) * (.25 if b['spin'] else 1)
    for s in (0, 1):
        i0 = 0; p = place(B[0], s); cur = T[0]
        for i, t in enumerate(T):
            b = B[i]; q = place(b, s); far_ = np.linalg.norm(q - p); air_ = leap(float(t)) > .15
            if (far_ > .20 * SZ and (i - i0) * .02 > (.12 if s else .15)) or (air_ and cur is not None):
                a = min(len(T) - 1, i + (5 if not air_ else 1))
                while a < len(T) - 1 and leap(float(T[a])) > .05: a += 1
                ah = min(len(T) - 1, a + 4); O[s].append((cur, float(t), p)); p = place(B[ah], s); cur = float(T[a]); i0 = a
        O[s].append((cur, 999., p))
    return O
# in the air: where his feet are from his hips (to his left, up, ahead of him; in his size)
AIR = {1: [(T19[8], (.10, -.44, -.06), 0), (154.70, (.11, -.40, -.12), 0), (154.80, (.12, -.24, -.33), 0), (HANG, (.13, -.16, -.37), 0), (HITT, (.12, -.40, .17), 2.)], 0: [(T19[8], (-.10, -.46, -.10), 0), (154.70, (-.10, -.43, -.20), 0), (154.80, (-.12, -.30, -.30), 0), (HANG, (-.13, -.26, -.36), 0), (HITT, (-.11, -.33, .27), 2.)]}
def airy(t, b, s, J): r = keys(t, AIR[s]); return J[HIPS] + (b['lf'] * r[0] + UPW * r[1] + b['f'] * r[2]) * SZ
def legged(J, s, an, pole, toe): hip = J[LEG[s][0]]; v = an - hip; mx = .505 * SZ; ln = np.linalg.norm(v); return limb(J, LEG[s], hip + v * min(1., mx / ln), pole, SZ, end=toe)
def stood(t, b, J):
    up = np.array([0, 1., 0])
    if 'ride' in b:
        R, _, _ = slab_(t); yy = R @ UPW
        for s in (0, 1):
            L_ = FEET[s]; b0 = was(HITT); a0 = airy(HITT, b0, s, b0['J']) - b0['J'][HIPS] + J[HIPS]
            if t < L_[0][0]: x = clamp((t - HITT - .08) / (L_[0][0] - HITT - .08)); an = a0 + (onto(t, L_[0][1]) - a0) * x ** 1.5; toe = nz(b['f'] * .7 + yy * .7)
            else:
                k = max(i for i, x in enumerate(L_) if x[0] <= t); p = np.array(L_[k][1], float); l = 0.
                if k + 1 < len(L_) and t > L_[k + 1][0] - .10: x = (t - L_[k + 1][0] + .10) / .10; p = p + (np.array(L_[k + 1][1]) - p) * x * x * (3 - 2 * x); l = math.sin(math.pi * x)
                an = onto(t, p + [0, 0, .5 * l]); toe = nz(yy + E9 * (-.55 if s else .55))
            J = legged(J, s, an, yy * .7 + E9 * (-.9 if s else .9), toe)
        return J
    S0 = steps_(); hop = leap(t); fl = ss(T19[8] + .05, T19[8] + .14, t)
    for s in (0, 1):
        p, l = walked(min(t, T19[8] + .10), S0[s]); an = p + up * (.045 * SZ + l * .07 * SZ + hop * (1.15 if s else .75) * (1 - fl)); an = an + (airy(t, b, s, J) - an) * fl if fl > 0 else an; toe = nz(b['f'] * (1 if s else .8) + b['lf'] * (.25 if s else -.45) + up * (-.10 - .5 * l - .9 * fl * (t < HANG + .05) - .5 * (hop > .1) * (fl == 0))); bw = fl * (1 - ss(HANG + .02, HITT, t)); J = legged(J, s, an, (b['f'] + b['lf'] * (.35 if s else -.35)) * (1 - bw) + (b['f'] * .30 - UPW * .95 + b['lf'] * (.25 if s else -.25)) * bw, toe)
    return J
def reached(J, sh, p, k=.985):
    """as near to p as that arm gets"""
    a = ARM[1 if sh == LSH else 0]; mx = (float(np.linalg.norm(REST[a[1]] - REST[a[0]])) + float(np.linalg.norm(REST[a[2]] - REST[a[1]]))) * SZ * k; v = p - J[sh]; n = np.linalg.norm(v); return J[sh] + v * min(1., mx / n)
def smith(t):
    b = body(t); J = b['J']; d, foot, head, lo, hi, out = (b[k] for k in ('d', 'foot', 'head', 'lo', 'hi', 'lf')); up = np.array([0, 1., 0])
    if 'ride' in b:
        J = stood(t, b, J); L_, R_ = reached(J, LSH, lo), reached(J, RSH, hi); o = b['open']
        if o > 0: r = .505 * SZ * .64; w = .05 * math.sin(t * 5.); L_ = L_ + (J[LSH] + nz(out * .90 + up * (.42 + w) + b['f'] * .10) * r - L_) * o; R_ = R_ + (J[RSH] + nz(-out * .90 + up * (.42 - w) + b['f'] * .10) * r - R_) * o
        if b['wild'] > 0: r = .505 * SZ * .64; L_ = L_ + (J[LSH] + nz(out * (.80 + .10 * math.sin(t * 9.)) + up * (.72 + .16 * math.sin(t * 11. + 1.)) - b['f'] * .15) * r - L_) * b['wild']; o = max(o, b['wild'])      # one hand on the hammer, the other in the air
        J = limb(J, ARM[1], L_, -up * .8 + out * .6 - b['f'] * .4, SZ, end=nz(d * (1 - o) + out * o)); o = b['open']
        J = limb(J, ARM[0], R_, -up * .8 - out * .6 - b['f'] * .4, SZ, end=nz(d * (1 - o) - out * o)); return dict(b, J=J[None], look=looks(t))
    J = limb(J, ARM[1], lo, -up * .8 + out * .8, SZ, end=d); S_ = J[RSH]; mx = (float(np.linalg.norm(REST[REL] - REST[RSH])) + float(np.linalg.norm(REST[RWR] - REST[REL]))) * SZ * .985; g = [lo + d * x * SZ for x in np.linspace(float(np.linalg.norm(hi - lo)) / SZ, .03, 9)]; hi = next((x for x in g if np.linalg.norm(x - S_) < mx), g[-1]); J = limb(J, ARM[0], hi, -up * .8 - out * .8, SZ, end=d)
    J = stood(t, b, J)
    aim = nz(head - J[NECK]) if ahead(t) < .3 or b['q'] < .15 else nz(b['f'] + up * .1); lk = nz(b['f'] * .6 + aim * .6); return dict(b, J=J[None], look=lk, foot=foot, head=head, d=d)
_bd = {}
def was(t):
    """body(), remembered: what hangs on him asks for the same moments again and again"""
    k = round(t * 1200)
    if k not in _bd: len(_bd) > 4000 and _bd.clear(); _bd[k] = body(k / 1200.)
    return _bd[k]
HITP = wallp(*PT[-1], .2)
def sky_(t): return float(ss(156.58, 156.82, t) * (1 - ss(157.16, 157.34, t)))      # he is out: arms open, head thrown back, as in the very first leap. until he sees what is coming
def looks(t):
    b = was(t); J = b['J']
    if t > A0:      # at what he is going to hit; then out, to where there is no wall any more; then up, at what comes down
        a = nz(HITP - J[NECK]); k = keys(t, [(A0, .25, 0), (154.82, 1., 0), (CUTB, 1., 0), (155.60, 0., 0)]); hi = keys(t, [(CUTB, .25, 0), (155.75, .30, 0), (LAND, -.18, 0), (LAND + .10, -.45, -2.), (156.60, .10, 0), (157.02, .16, 0), (157.22, .85, 0), (158., .6, 0)]); sd = keys(t, [(CUTB, 0., 0), (155.58, 1., 0), (155.86, 1., 0), (156.05, 0., 0)]) + .55 * sky_(t); return nz(nz(b['f'] * .35 + a) * k + nz(b['f'] - b['lf'] * 1.5 * sd + UPW * hi) * (1 - k))
    aim = nz(b['head'] - J[NECK]) if ahead(t) < .3 or b['q'] < .15 else b['f']; return nz((b['f'] * .7 + aim * .5) * [1, .30, 1])
def turned_(t):
    """which way the head of the hammer lies across the shaft: with the swing, always (0: over the top, 90: round)"""
    return 90. * (ss(T19[2], T19[2] + .10, t) * (1 - ss(150.50, 150.64, t)) + ss(T19[6], T19[6] + .10, t) * (1 - ss(A0, A0 + .12, t)))
def crest(t):
    b = was(t); J = chin_up(b['J'][None], looks(t), SZ)[0]; f = looks(t); return J[CROWN] + np.array([0, .15 * SZ, 0]) + f * .02 * SZ, J[NECK] - np.array([0, .03 * SZ, 0]), f, nz(np.cross([0, 1., 0], f))

# ---- who watches him
NEAR = [(151.22, (1.3, 5.3, 8.5), (2.2, 5.8, -13.6), 2.4), (151.75, (2.5, 4.9, 6.2), (4.0, 6.0, -13.0), -3.0), (152.02, (3.3, 4.5, 4.4), (5.2, 6.2, -12.4), 3.4), (152.55, (4.5, 3.8, 2.3), (7.0, 6.4, -11.4), -4.4), (153.06, (5.2, 3.1, .5), (8.4, 6.4, -10.4), 5.)]
def nearer(t):
    """the whole sentence; and then with every further blow one step closer to the hole"""
    E, A, ro = np.array([.2 + .5 * math.sin((t - 151) * .8), 5.6, 10.6]), np.array([.6, 5.7, -14.]), 0.; E0, A0_ = E.copy(), A.copy(); r0 = 0.
    for h, e, a, r in NEAR:
        w = snap(t - h + .01, .20, 3.) if t > h - .01 else 0.; e, a = np.array(e), np.array(a); E, A, ro = E + (e - E0) * w, A + (a - A0_) * w, ro + (r - r0) * w; E0, A0_, r0 = e, a, r
    d = nz(E - A); return E + d * .35 * math.sin((t - 151.) * 2.2), A, ro
def eye9(t):
    """the last one. from the side, so that the whole swing is seen against what he has already knocked out; in with the hammer; not a breath while it stands still; and then away from what runs along the wall"""
    v = lambda *a: np.array(a, float); W1, W2 = v(-7.6, 2.5, 3.9), v(-1.2, 1.6, -9.9)
    E = path(t, [(154.40, (-4.6, 1.7, -.4)), (154.60, (-6.4, 2.0, 1.9)), (154.72, (-8.5, 2.1, 4.3)), (154.82, (-9.2, 2.0, 5.3)), (HANG, (-9.6, 1.9, 5.8)), (HANG + .1, (-9.7, 1.9, 5.9))]) if t < HANG else keys(t, [(HANG, v(-9.6, 1.9, 5.8), 0), (HITT, W1, 2.4), (OUT9, W1, 0), (155.38, W2 + [0, 0, .6], -2.6), (CUTB, W2, 1.)])
    A = path(t, [(154.40, (7.5, 5.0, 4.5)), (154.60, (6.8, 5.0, 5.2)), (154.72, (5.6, 5.4, 6.0)), (154.82, (3.6, 5.9, 6.9)), (HANG, (2.4, 6.3, 7.4)), (HANG + .1, (1.6, 6.5, 7.8))]) if t < HANG else keys(t, [(HANG, v(2.4, 6.3, 7.4), 0), (HITT, v(-1.2, 7.4, 12.6), 1.8), (OUT9, v(-1.2, 7.4, 12.6), 0), (155.30, v(-1.4, 8.6, 15.), -2.), (CUTB, v(-1.4, 8.4, 15.), 0)])
    k = clamp((t - 155.2) / (CUTB - 155.2)) ** 2; return E + np.array([math.sin(t * 151.), math.sin(t * 173. + 1.), 0.]) * .06 * k, A, keys(t, [(154.40, 52., 0), (154.76, 60., 0), (HANG, 55., 0), (HITT, 68., 2.), (OUT9, 68., 0), (155.30, 64., -2.), (CUTB, 60., 0)]), keys(t, [(154.40, 0., 0), (HANG, 5., 0), (HITT, -5., 2.), (OUT9, -5., 0), (155.34, 1., -2.), (CUTB, 0., 0)])
def eye(t):
    """(where from, what at, how wide, how it leans): low behind him along the wall; up and back for the whole sentence; down again and round with him; and right back against the wall for the last one"""
    b = was(t); u = b['u']; n, e = axes(u); up = np.array([0, 1., 0]); m = wallp(u, 0, b['dist']); mix = lambda A, B, k: A + (B - A) * k
    lead = float(np.interp(t, [148., 150.3, 153.0, 153.4, 154.5], [1., 1., 1., 1., 1.])); E = m + e * (2.6 - 1.4 * ss(149.2, 150.4, t)) + up * (1.5 + 1.0 * ss(149.0, 150.3, t)) - n * (10.2 + 1.2 * ss(149.3, 150.3, t)); A = m + e * .4 + up * 4.9 + n * 4.; fov = 46.; roll = -5.
    E2 = m + e * (3.4 - 5.2 * ss(153.45, 154.0, t) + 3.4 * ss(154.1, 154.5, t)) + up * (1.0 + .5 * math.sin((t - 153.4) * 4)) - n * (12.2 + 1.3 * ss(153.4, 154.5, t)); A2 = m + e * (1.0 - .6 * ss(153.4, 154., t)) + up * 5.5 + n * 4.; g2 = ss(152.60, 153.34, t); g2 = g2 * g2 * (3 - 2 * g2)
    wE, wA, wR = nearer(t); o = ss(150.36, 150.91, t); a1 = t < 151.7
    if a1: k = o * o * (3 - 2 * o); E = mix(E, wE, k) + np.array([0, 1.6, 1.5]) * math.sin(math.pi * o) * .6; A = mix(A, wA, k); roll = -5 * (1 - k) + wR * k
    else: E = mix(wE, E2, g2) + np.array([-1.5, -1.2, 1.]) * math.sin(math.pi * g2); A = mix(wA, A2, g2 ** .8); fov = 46. + 8. * g2; roll = wR * (1 - g2) + 6. * g2 * math.cos((t - 153.39) * 4.4)
    if t > T19[8] - .06:
        x = ss(T19[8] - .06, 154.74, t); E9_, A9_, f9, r9 = eye9(t); return mix(E, E9_, x), mix(A, A9_, x), fov + (f9 - fov) * x, roll + (r9 - roll) * x
    return E, A, fov, roll
