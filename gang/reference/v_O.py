# -*- coding: utf-8 -*-
"""167.28 - 186.56: further still. the sea has an edge, and the edge is the lip of a vat, and the vat swims in another sea with another edge. the last one stands in the dark with four of them on it, and that is where the film begins"""
import functools, v_A as VA, v_N as N_, splash as SP
from rig import keys
from moves import *
from gang import *
import props      # screens, dials, candles
S = begin(); R0, H0 = VA.R0, VA.H0; T0 = N_.T21[9] + 1.18; END = 186.56; ACC = [171.45, 175.60, 178.89, 181.29]; GO = 181.29
RIM = [92., 92. * 8, 92. * 64, 92. * 512]; HRP, LIONC = N_.HRP, N_.LIONC
SEAS = [N_.BLUE, rgb('#0a0104', '#3a0410', '#960812', '#e81c0c', '#ff6a14', '#ffc24a', '#fff0d0'), rgb('#1a0212', '#7a0a48', '#e8207a', '#ff6aa8', '#ffb4d0', '#ffe6ee', '#ffffff'), rgb('#030304', '#0a0a0c', '#1a191d', '#4a484e', '#a19d98', '#e6e1d6', '#ffffff')]; FO = [N_.FOAM, rgb('#ffe9b0', '#ffc24a', '#fff6dc'), rgb('#ffffff', '#fff0d0', '#9affd0'), rgb('#ffffff', '#f4efe4', '#dcd8ce')]
# every chord throws us further back; on the big ones we go over an edge
SNAP_ = [(168.82, .62), (170.43, .75), (171.44, .62), (172.03, .22), (173.04, .22), (173.53, .22), (174.45, .45), (175.59, .62), (176.17, .25), (176.71, .25), (177.20, .25), (178.27, .30), (178.88, .45)]; HITS_ = [h for h, _ in SNAP_] + [179.95, 181.28]; HARD = dict(SNAP_ + [(179.95, .5), (181.28, .7)])
NODE = [(T0, math.log(N_.view(T0)))] + [(h - .03, math.log(RIM[k] * .80)) for k, h in enumerate((168.82, 171.44, 175.59, 178.88))] + [(187., math.log(RIM[3] * .80) + .45 + .06)]
@functools.lru_cache(512)
def V_(t):
    if t <= T0: return N_.view(t)
    k = min(int(np.searchsorted([a for a, _ in NODE], t, side='right')) - 1, len(NODE) - 2); (a, la), (b, lb) = NODE[k], NODE[k + 1]; I = [(h, m) for h, m in SNAP_ if a - 1e-6 <= h - .03 < b - 1e-6]; return math.exp(la + (lb - la - sum(m for _, m in I)) * clamp((t - a) / (b - a)) + sum(m * snap(t - h + .03, .34, 3.) for h, m in I))
def kick_(t):
    """how hard the last chord hit, and how long ago"""
    q, i = last(HITS_, t); return (q, HARD[HITS_[i]] / .62) if i >= 0 else (9., 0.)
SPIN = [N_.DRIFT, -.21, .25, -.28]      # one sea turns this way, the next the other
# ---- what swims there. every sea has its own
CAST_ = [[], [('skull2', BONE), ('lion_head', FIRE), ('bull_head', BLOOD), ('Television_01', LEMON), ('bottle1', WINE), ('horsehead', HRP), ('david', LOOKS['david'][0]), ('goat', INKY), ('goblet', GOLD), ('old_gas_mask', LOOKS['old_gas_mask'][0]), ('horned', GOLD), ('eagle', FIRE)], [('rubber_duck_toy', rgb('#7a4a00', '#ffb000', '#ffe000', '#fffde0')), ('Ukulele_01', LEMON), ('strawberry_chocolate_cake', rgb('#3a0a14', '#c8406a', '#ffd0dc', '#ffffff')), ('alarm_clock_01', rgb('#04110c', '#0b6a4a', '#5af0b0', '#ffffff')), ('croissant', GOLD), ('boombox', LOOKS['grotesque'][0]), ('food_apple_01', rgb('#0a3a10', '#2a9a2a', '#9ae04a', '#f0ffc0')), ('Megaphone_01', rgb('#2a0004', '#c8101c', '#ff6a5a', '#ffffff')), ('horse_statue_01', rgb('#5b1a8c', '#c07aff', '#ffffff')), ('dutch_ship_large_01', rgb('#04110c', '#0b6a4a', '#5af0b0', '#ffffff')), ('Camera_01', INKY)], [('skull2', BONE), ('sledgehammer_01', BONE), ('CashRegister_01', GREY), ('Television_01', GREY), ('lightbulb_01', BONE), ('pocket_watch', BONE), ('wheelchair_01', GREY), ('service_pistol', GREY), ('lion_head', GREY), ('bull_head', INKY)]]
@hold
def bit(k, j):
    n, C = CAST_[k][j % len(CAST_[k])]; K = statue(part(n) if n in PIECE else n, C, light=(-.5, .8, -.3), seed=j, streak=.3, k=1.3, lvl=1); r = rng([k, j]); return turn(K, rot(r.random() * 6.28, r.uniform(.3, 1.5), r.normal() * .5)[0])
@hold
def lay(k, n):
    r = rng([k, 601]); q = np.arange(n) + r.random(n); l = math.log(1.55 / 8) + (math.log(.86) - math.log(1.55 / 8)) * ((q * .618) % 1.); a = q * 2.39996; return l, a, r.uniform(.8, 1.35, n)
def crowd(t, k, V, n=44):
    """things that turn with the water of sea k, and hop when it is hit"""
    O = []; l, a, s = lay(k, n); q, hd = kick_(t); hop = max(0., 2.3 * q - 5.2 * q * q) * min(hd, 1.2)
    for j in range(n):
        r = RIM[k] * math.exp(l[j])
        if r > V * 2.2 or r < V * .06: continue
        sz = r * .20 * s[j]; aa = a[j] + SPIN[k] * .8 * (t - 171.) + .03 * math.sin(t * 1.3 + j); own = (.5 + .6 * s[j]) * (-1) ** j; O.append(turn(bit(k, j), rot(own * t, .20 * math.sin(t * 2.3 + j) + 2.6 * hop * (-1) ** j, .22 * math.sin(t * 1.9 + j * 1.7) + 1.8 * hop)[0], (math.cos(aa) * r, sz * (.10 + .09 * math.sin(t * 2.6 + j) + 1.7 * hop * (.6 + .5 * s[j])), math.sin(aa) * r), sz))
    if k == 1:
        for j in range(16): r = RIM[1] * (.70 + .10 * math.sin(j * 2.1)); a_ = j / 16 * 6.283 + .30 * t; O.append(fig(['swim_free_1', 'swim_fly_1', 'swim_free_2'][j % 3], t * 1.3 + j * .37, (math.cos(a_) * r, .0, math.sin(a_) * r), RIM[1] * .17, HRP if j == 3 else [BONE, FIRE, INKY][j % 3], ['horsehead', 'lion_head', 'skull2', 'bull_head', 'horned'][j % 5] if j != 3 else 'horsehead', yaw=math.atan2(-math.sin(a_), math.cos(a_)), seed=j, hs=1.7, lvl=1)) if V < RIM[1] * 6 else None
    return O
@hold
def lipk(k): return cat(lip(R0, .66, [MILK, rgb('#e8e2d6', '#f4efe4', '#fffdf6'), MILK, rgb('#e8e2d6', '#f4efe4', '#d6d0c4')][k], 0., k=15, seed=3 + k, C2=rgb('#a9a398', '#cfc9bc', '#f4efe4')), coil(R0 * .965, 1.4, 2, rgb('#d8d2c6', '#efe9de'), -1, 12, 5 + k, C2=rgb('#8a8680', '#f6f2e8'), h=.4, y0=-1.3, prof=lambda v: 1 + 0 * v, dprof=lambda v: 0 * v))
@hold
def belly(k): return turn(cat(VA.body_(), runs(R0, H0, [VIVID, VIVID, VIVID, rgb('#e8e2d6', '#cfc9bc')][k], 80 if k < 3 else 64, 14 if k < 3 else 4, l=(.10, .85) if k < 3 else (.03, .30), w=(.012, .034) if k < 3 else (.012, .03), off_=.045, C2=VIVID if k < 3 else None)), None, (0, -H0, 0))
@hold
def under(k):
    """the dark that shows between the strokes of sea k"""
    z = np.linspace(-.97, .97, 17); l = np.sqrt(1 - z * z) * 1.0; C = SEAS[k]; return pull_(np.stack([-l, 0 * z, z], 1), np.stack([l, 0 * z, z], 1), 1 / 17 * 1.6, seed=k, m=5, face=(0, 1, 0), col=C[1] * F(.6) + C[0] * F(.4), col2=C[0], h=.05, wob=.003)
PH4 = [math.pi / 2 + x for x in (.72, .24, -.24, -.72)]
def kept(t):
    """what did not wash off: his scarf. the wind drops with the last chord, and it is the last thing one sees"""
    m = 19; s = np.linspace(0, 1, m); o = stands(R0, PH4[0], .62) + np.array([-.10, 2.52, .10]); wd, ot = np.array([-1., 0, .10]), np.array([math.cos(PH4[0]), 0, math.sin(PH4[0])]); O = []
    for j in range(2):      # it falls from the neck down, the end of it comes last, and swings
        L = 4.5 - .9 * j; g = np.clip((t - 181.75 - .95 * s - .18 * j) / 1.45, 0, 1); g = g * g * (3 - 2 * g); q = max(t - 183.3 - .1 * j, 0.); th = (-.10 + .60 * s ** .5 * np.sin(8. * s - t * 8.5 + j * 1.9)) * (1 - g) + (-(1.00 + .57 * np.clip((s - .40) / .22, 0, 1)) + .30 * s * math.exp(-q / 1.1) * math.sin(q * 5.6)) * g; h = nz(wd[None] * (1 - g[:, None]) + ot[None] * g[:, None]); sd = np.cross(h, np.array([0, 1., 0])); st = np.cos(th)[:, None] * h + np.sin(th)[:, None] * np.array([0, 1., 0]) + sd * (.42 * np.sin(7. * s - t * 7.4 + j) * (1 - g) + (.13 * math.exp(-q / 1.6) * np.sin(4. * s - t * 4.6 + j) + .10 * np.sin(9. * s + j * 2)) * g)[:, None]; O.append(o + np.concatenate([np.zeros((1, 3)), np.cumsum(nz(st)[:-1], 0)]) * L / (m - 1) + ot * .05 * j)
    P = np.stack(O).astype(F); K = ink(P, facing(P, (0, 0, 50)), np.array([.27, .21])[:, None] * np.linspace(1.15, .7, m)[None], h=.22, a=rgb('#6e0003'), b=rgb('#940a04'), seed=4, e=.12 + 2.6 * ss(182.6, 185.0, t)); a_ = np.linspace(-.2, 6.4, m); C = np.stack([np.cos(a_) * .40, .10 * np.sin(a_ * 2), np.sin(a_) * .36], 1) + o + np.array([.10, 0, -.05]); C = C[None].astype(F); return cat(K, ink(C, nz(C - (o + np.array([.10, 0, -.05]))).astype(F), np.full((1, m), .24), h=.25, a=rgb('#6e0003'), b=rgb('#940a04'), seed=5, e=.12 + 2.6 * ss(182.6, 185.0, t)))
def over(j, t, ph):
    """at last they look round at the one who did not crouch"""
    q = ss(0, .42, t - 182.75 - .42 * (j - 1)); return None if q <= 0 else tuple(nz(np.array([math.cos(ph), -.25, math.sin(ph)]) * (1 - q) + np.array([-1., .10 + .03 * j, .30]) * q))
def surf(t, k, V):
    """the water slaps against the edge, and when it is hit it goes over"""
    R = RIM[k]
    if not .10 < R / V < 2.6: return []
    r = rng([k, 88]); n = 210; a = (np.arange(n) + r.random(n)) / n * 6.2832 + SPIN[k] * t; q, hd = kick_(t); f = hd * math.exp(-q / .22) * min(1., (q + .02) / .05); A = np.clip(.42 + .30 * np.sin(3 * a - 3.4 * t + k) + .28 * np.sin(8 * a + 5.3 * t), .05, 1.) * (.7 + .6 * r.random(n)) * (1 + .5 * pump(t)) + 1.5 * f * r.random(n) ** 1.5; s = np.linspace(0, 1, 7)[None]; rad_ = R * (.925 + (.02 + .15 * A[:, None]) * s); aa = a[:, None] + math.copysign(.055, SPIN[k]) * s; y = R * (.012 + .13 * A[:, None] * np.sin(np.pi * np.minimum(s * .82, 1))); P = np.stack([np.cos(aa) * rad_, y, np.sin(aa) * rad_], -1).astype(F); N = nz(np.stack([-.5 * np.cos(aa), 1 + 0 * aa, -.5 * np.sin(aa)], -1)).astype(F); C = FO[k]; return [ink(P, N, (R * .0085 * r.uniform(.6, 1.7, n))[:, None] * F([.5, .95, 1.1, 1., .85, .6, .3])[None], h=.6, a=any_of(C, n, r), b=any_of(C, n, r) * F(.8), seed=k, g=.2)]
def spill():
    """what went over the edge runs down the outside"""
    return turn(runs(R0, H0, rgb('#f4efe4', '#ffffff', '#a9a398'), 46, 37, l=(.04, .62), w=(.008, .022), off_=.07), None, (0, -H0, 0))
def people(t, k, sc):
    """who stands on the edge of vat k (in its own measure, R0 = 9)"""
    O = []
    if k in (0, 3):
        for j in range(4):
            ph = PH4[j] if k == 3 else math.pi * .5 + j * math.pi / 2 + .5; crouch = ss(181.0, 181.5, t) if k == 3 else 0.; me = k == 3 and j == 0; O.append(fig('ready_low_1', 1.0 - .9 * ss(181.15, 182.0, t) if me else 1.0 + 1.45 * crouch + (.05 * math.sin(t * 1.5 + j) if crouch < 1 else 0), stands(R0, ph, .62), 3.1 if k == 3 else 3.6, [HRP, LIONC, BONE, BLOOD][j] if k == 0 else VA.PLAST, VA.CAST[j], yaw=faces(ph, 1 if k == 3 else -1), seed=j, hs=1.65 + .15 * me, light=(-.5, .7, .5), lvl=1, chin=(-1., .06, .55) if me else over(j, t, ph) if k == 3 else None))
        if k == 3: O.append(kept(t))
    elif k == 1:
        for j in range(18):
            ph = -.10 * t + j / 18 * 6.283; at = stands(R0, ph, .62); O.append(fig('walk_tired_1', t * 1.1 + j * .41, at, 3.5, INKY if j % 6 else HRP, ['skull2', 'bull_head', 'goat', 'lion_head', 'horned', 'horsehead'][(j + 5) % 6], yaw=-ph + math.pi, seed=j, hs=1.6, lvl=1))
    else:
        for j in range(26): ph = j / 26 * 6.283 + .04 * t; O.append(fig(['dance_headbang_1', 'dance_jump_1', 'dance_charleston_1', 'dance_kick_1'][j % 4], t * 1.0 + j * .2, stands(R0, ph, .62), 2.5, [FIRE, ACID, MOSS, GOLD, INKY, BLOOD][j % 6], ['lion_head', 'Television_01', 'david', 'skull2', 'horned', 'bull_head'][j % 6], yaw=faces(ph, -1), seed=j, hs=1.6, lvl=1))
    return [turn(q, None, (0, 0, 0), sc) for q in O]
# ---- every sea has something in it that is bigger than what one comes from
WHALE = rgb('#030408', '#0a1020', '#141e36', '#26365c', '#5a74a8'); LEAP = 170.43
@hold
def whale_(): return statue('bronze_whale_statue', WHALE, light=(-.4, .8, -.3), seed=3, streak=.3, k=1.25)
def whale(t):
    """it is too big for the little blue sea, and has no room to turn; so it jumps out: over the edge, and into the next one"""
    if not 168.6 < t < 171.7: return []
    q = t - LEAP; up = np.array([0, 1., 0]); a = 2.2 + 1.35 * (t - 168.6) + .25 * math.sin((t - 168.6) * 3.); ro0 = 40.; c = np.array([math.cos(a), 0, math.sin(a)]) * ro0; f = np.array([-math.sin(a), 0, math.cos(a)]); y = 54. + 4. * math.sin(t * 3.1); pit = .10 * math.sin(t * 3.1 + 1.); L = 150.; aq = 2.2 + 1.35 * (LEAP - 168.6) + .25 * math.sin((LEAP - 168.6) * 3.); p1 = np.array([-300., 0, 150.]); T_ = .86
    if q > -.10:
        x = clamp((q + .02) / T_); p0 = np.array([math.cos(aq), 0, math.sin(aq)]) * ro0; k = ss(-.10, .04, q); g = nz(p1 - p0); c = c * (1 - k) + (p0 + (p1 - p0) * x) * k; f = nz(f * (1 - k) + g * k); y = y * (1 - k) + (50. * (1 - x) + 1600. * x * (1 - x) - 70. * ss(.88, 1., x)) * k; L += 200. * ss(.0, .8, x); pit = pit * (1 - k) + 1.25 * (.5 - x) * 1.7 * k
    sd = nz(np.cross(up, f)); fw = f * math.cos(pit) + up * math.sin(pit); u2 = np.cross(fw, sd); ro = .9 * math.sin(min(max(q, 0) / T_, 1.) * math.pi); sd2, u3 = sd * math.cos(ro) + u2 * math.sin(ro), u2 * math.cos(ro) - sd * math.sin(ro); R = np.stack([sd2, u3, fw], 1); s_ = ss(168.6, 169.1, t) * (1 - ss(LEAP + T_ + .02, LEAP + T_ + .22, t)); K = whale_(); w = .10 * np.sin(K['P'][..., 2] * 3.2 - t * 9.) * np.clip(.35 - K['P'][..., 2], 0, 1.); K = new(K, P=(K['P'] + np.stack([0 * w, w, 0 * w], -1)).astype(F)); O = [turn(K, R, tuple(c + up * y), L * max(s_, 1e-3))]
    for t0, p, C, R_, H_ in ((LEAP, np.array([math.cos(aq), .0, math.sin(aq)]) * ro0 + up * 48., np.concatenate([N_.FOAM, N_.BLUE[3:6]]), 40., 170.), (LEAP + T_, p1, np.concatenate([FO[1], SEAS[1][3:6]]), 120., 300.)):
        e = t - t0
        if 0 < e < 1.1: O.append(SP.crowned(e, p, R_, H_, 46, C, (0, 900, 1), seed=int(t0 * 10), w=5., life=1.0)); O.append(ripple(tuple(p + up * 3), R_ + (40. if t0 == LEAP else 440.) * e, (7. if t0 == LEAP else 26.) * (1 - e / 1.1) + 1e-3, C[:3], 11, seed=2, g=.14)); r = rng(int(t0)); n = 160; b_ = r.random(n) * 6.283; v = R_ * (1. + 5. * r.random(n) ** 1.5); O.append(streak(thrown(p + np.stack([np.cos(b_), 0 * b_, np.sin(b_)], 1) * R_ * .8, np.stack([np.cos(b_) * v, H_ * (1. + 3.6 * r.random(n) ** 1.5), np.sin(b_) * v], 1), 900., .5), e, .05 + .06 * r.random(n), (0, 900, 1), (1.4 + 4.2 * r.random(n) ** 2) * max(1 - e / 1.1, 0) ** .5 + 1e-3, a=any_of(C, n, r), h=.4, seed=9))
    return [o for o in O if o is not None]
# the one who stirs. his hand has every colour on it he ever used; with three blows he paints a ring round the vat
SWEEP = [(172.03, -1.9), (173.04, 2.15), (173.53, 2.10), (174.05, .35)]; RB = 1240.; TIP0 = .55
def brushed(t):
    """how far round he has got"""
    a = TIP0 + SWEEP[0][1] * 0.; o = a
    for h, d in ((172.03, 2.15), (173.04, 2.10), (173.53, 2.05)): o += d * snap(t - h + .02, .42, 2.4) if t > h - .02 else 0.
    return o + .10 * max(t - 172.03, 0) * (t < 173.9)
BRC = rgb('#050406', '#120810', '#1c0c1a', '#0a0608', '#f4efe4')
def enso(t, n=1000):
    """what the brush leaves"""
    if t < 172.03: return []
    r = rng(911); u = r.random(n); th0, th1 = TIP0, TIP0 + 6.75; a = th0 + (th1 - th0) * u; on_ = brushed(t); k = a < on_; rr = RB + 190. * r.normal(size=n).clip(-1.5, 1.5) * (1 - .30 * u) * .72; ln = r.uniform(.10, .30, n); s = np.linspace(-.5, .5, 7)[None]; aa = np.minimum(a[:, None] + s * ln[:, None], on_) + SPIN[2] * (t - 172.03) * .5; R_ = rr[:, None] * (1 + .015 * np.sin(aa * 7 + r.random((n, 1)) * 6)); dry = np.clip((u - .72) / .28, 0, 1); w = (30. + 62. * r.random(n) ** 1.5) * (1 - .55 * dry) * np.where(r.random(n) < dry * .7, 0., 1.) * (1 - ss(175.6, 176.4, t)); k &= w > 0
    if not k.any(): return []
    return [ink(np.stack([np.cos(aa) * R_, 34. + 0 * aa + 34. * r.random((n, 1)), np.sin(aa) * R_], -1).astype(F)[k], (0, 1, 0), (w[:, None] * np.array([.5, .95, 1.1, 1.1, 1.05, .9, .5]))[k], h=.6, a=any_of(BRC[:4], n, r)[k], b=np.where(r.random((n, 1)) < .16, BRC[4], any_of(BRC[:4], n, r))[k], seed=912, g=.10, i=np.nonzero(k)[0])]
def stirrer(t):
    if not 171.70 < t < 174.62: return [], np.zeros(3)
    a = brushed(t) + SPIN[2] * (t - 172.03) * .5 * (t > 172.03); dn = keys(t, [(171.70, 1., 0), (172.03, 0., 1.8), (173.86, 0., 0), (174.35, 1., 1.4), (174.62, 1.5, 0)]); up = np.array([0, 1., 0]); o = np.array([math.cos(a), 0, math.sin(a)]); tan = np.array([-math.sin(a), 0, math.cos(a)]); tip = o * RB + up * (10. + 1500. * dn) + np.array([2300., 0, 1500.]) * dn; lift = .12 * math.sin(t * 2.2); sp = sum(math.exp(-(t - h) / .25) for h in (172.03, 173.04, 173.53) if t > h); d = nz(np.array([.52, 1.0, .40]) + o * .22 - tan * (.42 * sp) + lift * tan); to_ = nz(np.array([3900., 1700., 3000.]) - tip); SZ = 11200.; hold_ = tip + d * 1750.; kw = dict(pole=(.3, -.2, 1.), fdir=nz(np.cross(d, nz(np.cross(-to_, d))) * 1. + d * -.35), palm=nz(np.cross(d, -to_)), hand='grip', size=SZ, C=rgb('#1a0a14', '#6a2a48', '#d88aa4', '#ffd8dc', '#fffaf4'), light=(-.5, .8, -.2), seed=9, k=1.2, spice=VIVID, much=.13, lvl=1)
    H_ = hold_ - (arm(hold_ + to_ * 3300., hold_, **kw)[1][0] - hold_); A, (at, Rh) = arm(H_ + to_ * 3300., H_, **kw); g = at;      # first where the fist comes to lie, then so that it lies on the handle
    O = [A]; th = np.arange(9) / 9 * 6.283; e1 = nz(np.cross(d, [0, 0, 1.])); e2 = np.cross(d, e1); c_ = tip + d * 330.; sh = np.dot(g - c_, d); off_ = (g - c_) - d * sh; q = np.linspace(0, 1, 7)[None, :, None]; ax_ = lambda x: c_ + d * x + off_ * min(max(x / max(sh, 1.), 0), 1.6)
    P = np.stack([np.stack([ax_(x) + (e1 * math.cos(v) + e2 * math.sin(v)) * (88. - .012 * x) for x in np.linspace(0, 3000., 7)]) for v in th]); N = np.stack([np.tile(e1 * math.cos(v) + e2 * math.sin(v), (7, 1)) for v in th]); O.append(ink(P.astype(F), N.astype(F), 46., h=.4, a=any_of(rgb('#f2b200', '#ffc82a', '#e09000'), 9, rng(1)), b=rgb('#fff0a0'), seed=71, g=.10)); P = np.stack([np.stack([c_ + d * x + (e1 * math.cos(v) + e2 * math.sin(v)) * 100. for x in np.linspace(-30., 150., 7)]) for v in th]); O.append(ink(P.astype(F), N.astype(F), 48., h=.5, a=rgb('#c8c8d4'), b=rgb('#ffffff'), seed=72, g=.06))
    m = 90; r = rng(73); v = r.random(m) * 6.283; rad_ = np.sqrt(r.random(m)); x = np.linspace(0, 1, 7)[None]; bend = -tan * (120. + 330. * sp) * (1 - dn if dn < 1 else 0.); B = c_[None, None] - d * (x[..., None] * 420.) + (e1 * np.cos(v)[:, None] + e2 * np.sin(v)[:, None])[:, None] * (rad_[:, None] * (92. + 70. * np.sin(x * 2.4) * (1 - .4 * x)))[..., None] + bend * (x ** 2)[..., None]; B[..., 1] = np.maximum(B[..., 1], 22. + 1500. * dn * 0); O.append(ink(B.astype(F), facing(B, (0, 9e3, 0)), (15. + 12. * r.random(m))[:, None] * np.linspace(1.1, .5, 7)[None], h=.4, a=any_of(BRC[:4], m, r), b=any_of(np.concatenate([BRC[:4], VIVID]), m, r), seed=74, g=.08))
    push = -o * 95. * sp * (1 - min(dn, 1.)); return O, push
# three drops: the three colours one has come through. the last sea takes them, and is as black as before
DROPS = [(176.17, 2.5, 8200., 0), (176.71, .35, 10400., 1), (177.20, 4.5, 11200., 2)]
def dropped(t, B):
    """what a drop does to the sea B, and the drop itself"""
    O = []; c = mid(B); a, b = B['a'].copy(), B['b'].copy()
    for j, (h, an, R, k) in enumerate(DROPS):
        q = t - h; an = an + SPIN[3] * (t - h) * (q > 0); p = np.array([math.cos(an) * R, 0, math.sin(an) * R])
        if -.42 < q < 0: y = -q * 52000. * (.55 + -q); r_ = 760.; G = ball((0, 0, 0), 1., SEAS[k][2:6], 90, j); d_ = G['P'].copy(); d_[..., 1] *= 1.7; O.append(turn(new(G, P=d_), None, tuple(p + np.array([0, y, 0])), r_))
        if q <= 0 or q > 2.2: continue
        dd = np.hypot(c[:, 0] - p[0], c[:, 2] - p[2]); wv = .16 * np.sin(np.arctan2(c[:, 2] - p[2], c[:, 0] - p[0]) * 5 + 3. * q + j) + .09 * np.sin(np.arctan2(c[:, 2] - p[2], c[:, 0] - p[0]) * 11 - 2 * q); ro = 900. + 7600. * (1 - math.exp(-q / .42)); eat = 9800. * max(q - .42, 0) ** 1.25; x = np.clip((ro * (1 + wv) - dd) / 700., 0, 1) * np.clip((dd - eat * (1 - wv)) / 900. + (eat <= 0) * 9, 0, 1); lum_ = (B['a'] @ np.array([.3, .6, .1], F)); C = ramp(SEAS[k][1:6], np.clip(.25 + lum_ * .8, 0, 1)); x = x[:, None].astype(F); a = a * (1 - x) + C * x; b = b * (1 - x) + ramp(SEAS[k][2:7], np.clip(.35 + lum_ * .7, 0, 1)) * x
        O.append(SP.crowned(q, p, 1500., 3000., 46, SEAS[k][2:6], (0, 4e4, 1), seed=60 + j, w=130., life=1.0)); e = q / 1.5; e < 1 and O.append(ripple(tuple(p + np.array([0, 60., 0])), 1400. + 7000. * snap(q, 1.4, 2.), 620. * (1 - e) ** 1.2 + 1e-3, np.concatenate([FO[3], SEAS[k][3:6]]), 11, seed=60 + j, g=.14))
    return new(B, a=a.astype(F), b=b.astype(F)), [o for o in O if o is not None]
# ---- the white that went over the edge runs down, and writes
NCOL = 72
@hold
def cols_():
    r = rng(641); an = math.pi / 2 + np.linspace(-.78, .78, NCOL) + r.normal(size=NCOL) * .010; late = .16 * r.random(NCOL) + .10 * np.sin(np.arange(NCOL) * .61 + 1.); return an, np.clip(late, 0, .3), r.random((NCOL, 4))
def fall_to(q): return H0 * 1.02 * np.clip(q / .92, 0, 1) ** 1.55      # how far down it has come
@hold
def topfirst():
    G = name(); P, N, w = G['P'].copy(), G['N'].copy(), G['w'].copy(); f = P[:, 0, 1] < P[:, -1, 1]; P[f], N[f], w[f] = P[f, ::-1], N[f, ::-1], w[f, ::-1]; an, late, _ = cols_(); c = P.mean(1); a_ = np.arctan2(c[:, 2], c[:, 0]); return new(G, P=P, N=N, w=w), -P[..., 1].max(1), np.interp(a_, an, late)
def poured(t):
    q = t - GO
    if q <= 0: return []
    G, top, late = topfirst(); hit = .92 * np.clip(top / (H0 * 1.02), 0, 1) ** (1 / 1.55) + late; u = np.clip((q - hit) / .24, 0, 1); O = []; k = u > 0
    if k.any(): Z = pick(G, k); uk = u[k]; g_ = np.clip((q - hit[k]) / .30, 0, 1); g_ = g_ * g_ * (3 - 2 * g_); Z = new(Z, w=(Z['w'] * (.30 + .70 * g_ + .22 * np.exp(-(q - hit[k] - .32) ** 2 / .006))[:, None]).astype(F)); O.append(grow(Z, 1 - (1 - uk) ** 2) if uk.min() < 1 else Z)
    an, lt, U = cols_(); low = np.array([(-G['P'][..., 1])[np.abs(np.arctan2(G['P'][..., 2], G['P'][..., 0]) - a) < .035].max(initial=0.) for a in an]) if q < 3. else None
    if low is not None:
        end = np.where(low > 0, low, H0 * (.10 + .32 * U[:, 0])); y1 = np.minimum(fall_to(np.maximum(q - lt, 0)), end); dr = np.clip((q - lt - .62 - .35 * U[:, 1]) / 1.1, 0, 1); y0 = end * dr ** 1.8 * .96; k = (y1 > .05) & (y1 > y0 + .05)
        if k.any(): x = np.linspace(0, 1, 13)[None]; y = -(y0[k, None] * (1 - x) + y1[k, None] * x); v = 1 + y / H0; aa = an[k, None] + .012 * np.sin(y * 1.1 + U[k, 2:3] * 6.3); rr = R0 * (N_rad(v) + .042); P = np.stack([np.cos(aa) * rr, y, np.sin(aa) * rr], -1); N = nz(np.stack([np.cos(aa), -R0 / H0 * N_drad(v), np.sin(aa)], -1)); w = (.07 + .14 * U[k, 3] ** 1.5) * (1 - .66 * dr[k]); O.append(ink(P.astype(F), N.astype(F), (w[:, None] * (.7 + .15 * x + 1.1 * np.exp(-((1 - x) / .10) ** 2) * (1 - dr[k, None]))).astype(F), h=.7, a=rgb('#f4efe4'), b=rgb('#ffffff'), seed=642, g=.08, i=np.nonzero(k)[0]))
    return O
from gang import rad as N_rad, drad as N_drad
@hold
def name(): f = lambda o, e, **k: new(on(glyph('缸', 620, h=.16, wild=.6, **k), R0, H0, math.pi / 2, 7.5, 10.6, o), e=None); g = on(glyph('缸', 620, h=.22, wild=.6, fat=1.16, a=rgb('#f4efe4'), b=rgb('#b8b2a4')), R0, H0, math.pi / 2, 7.4, 10.4, .12); return turn(g, None, (0, -H0, 0))
@scene(T0, 187.0, wet=False)
class rings:
    def frame(t, c, p):
        V = V_(t); m = 40. / V; K = []; down = .56 * ss(178.95, 180.35, t) + .44 * ss(179.90, 181.10, t); aq, ah = kick_(t); f = ah * math.exp(-aq / .35); near = ss(183.0, 186.2, t) ** 1.3; y = 0.; HAND_, push = stirrer(t)
        for k in range(4):      # from the innermost sea outwards
            R = RIM[k]; r0 = None if k == 0 else RIM[k - 1] * 1.10
            if R > V * .035 and (k == 0 or RIM[k - 1] < V * 3.2): B = N_.brine(t, V, SEAS[k], seed=520 + k, foam=FO[k], r0=r0, r1=R * 1.0, dens=1750, amp=.022 + .012 * (k > 0) * math.exp(-aq / .4), turn_=SPIN[k]); B, DR = dropped(t, B) if k == 3 and 175.7 < t < 179.4 else (B, []); K += [turn(q, None, (0, y, 0)) for q in DR]; K.append(turn(B, None, (0, y, 0))); K.append(turn(under(k), None, (0, y - .035 * min(R, V * 3), 0), R * 1.01 if R < V * 6 else V * 6))
            K += [turn(q, None, (0, y, 0)) for q in surf(t, k, V)]
            if k and R > V * .05 and RIM[k - 1] < V * 2.: K += [turn(q, None, (0, y, 0)) for q in crowd(t, k, V)]
            if R < V * 3.2 and R > V * .03:
                sc = R / R0; ly = y + .55 * sc; K.append(turn(lipk(k), None, (0, ly, 0), sc)); K += [turn(q, None, (0, ly, 0)) for q in people(t, k, sc)] if R > V * .06 else []
                if k == 3 or down > 0 or R > V * .2: K.append(turn(belly(k), None, (0, ly, 0), sc))
            if k == 1: K += [turn(q, None, (0, y, 0)) for q in whale(t)]
            if k == 2: K += [turn(q, None, (0, y, 0)) for q in enso(t) + HAND_]
            y -= .50 * R
            if k == 1 and np.any(push): K = [turn(q, None, tuple(push)) for q in K if q is not None]
        if V < 1500: K += [q for j in range(10) for q in N_.lying(t, j, V)]
        K += N_.arm(t)
        if V < 150: K += N_.us(t, (0, .28 + .12 * math.sin(t * 1.4), .5), yaw=.10 + .08 * math.sin(t * .8), tilt=.06 * math.sin(t * 1.3), roll=.07 * math.sin(t * 1.1 + 1))
        y4 = -.50 * (RIM[0] + RIM[1] + RIM[2]) + .55 * RIM[3] / R0; sc = RIM[3] / R0
        K += [turn(q, None, (0, y4, 0), sc) for q in poured(t)]
        if t > GO: W_ = spill(); r = rng(5); K.append(turn(grow(W_, np.clip((t - GO - 1.3 * r.random(len(W_['P']))) / r.uniform(1.2, 4.2, len(W_['P'])), .004, 1) ** 1.3), None, (0, y4, 0), sc))
        el = N_.tilt_(t) + (90. - 89.9) if t < 167.6 else 90. - .1; E, A, d = N_.eye_(t, V); el0 = math.radians(N_.tilt_(t)); el1 = math.radians(5.5); e = el0 + (el1 - el0) * down; Ad = np.array([0, y4 - (H0 - 9.7) * sc, 0]) * down + A * (1 - down); dd = d * (1 - down) + 4.45 * RIM[3] * down * (1 - .035 * ss(181., 186., t)); Ad = Ad + np.array([-3.5, 6.9, 6.6]) * sc * near; dd = dd * (1 - .645 * near); E = Ad + dd * np.array([0, math.sin(e), math.cos(e)]); up = (0, math.sin(down * math.pi / 2), -math.cos(down * math.pi / 2) - 1e-6); K = [turn(k, None, (0, 0, 0), m) for k in K if k is not None and len(k['P'])]; W = V * m; dim = 1 - ss(182.4, 185.3, t); rim_ = 1 - ss(183.2, 185.6, t); g = 1 - down
        L = [key((-1.9 * W, 3.0 * W, -1.4 * W), (0, 0, 0), 1150 * (1 + .25 * f) * g, .108 * W), lamp((1.6 * W, 2.4 * W, 1.4 * W), to=(0, 0, 0), w=.5 * W, h=.5 * W, e=np.array([.8, .92, 1.]) * 2.0 * g, mir=0), bar((0, 2.2 * W, -2.4 * W), (0, 0, 0), 1.6 * W, .06 * W, 7. * g), bar((-2.0 * W, 1.0 * W, .3 * W), (0, 0, 0), .05 * W, 1.2 * W, 6. * g)] if g > .02 else []
        if down > .02:
            z = sc * m; o = np.array([0, y4 - H0 * sc, 0]) * m; pt = lambda x: tuple(o + np.array(x, float) * z); L += [key(pt((-24., 30., 27.)), pt((0, 8, 0)), 6800 * down * dim * (1 + .5 * f), 1.0 * z), lamp(pt((23., 15., -20.)), to=pt((0, 9, 0)), w=1. * z, h=5. * z, e=np.array([1., .98, .95]) * 330 * down * rim_, mir=0, hard=1), lamp(pt((-24., 12., -18.)), to=pt((0, 9, 0)), w=1. * z, h=5. * z, e=np.array([1., .98, .95]) * 160 * down * rim_, mir=0, hard=1), bar(pt((-17., 9., 22.)), pt((0, 8, 0)), .45 * z, 10. * z, 9. * down * dim), bar(pt((0, 34., 12.)), pt((0, 10, 0)), 12. * z, .8 * z, 7. * down * dim)]
        L = L[:8]; am = .5 * (1 - ss(math.log(RIM[2]), math.log(RIM[3]), math.log(V))) + .02; bg = np.array([.80, .90, 1.0]) * (1 - ss(5.0, 6.2, math.log(V))) + np.array([.004, .004, .005]); return dict(cam=shook(rolled(look(E * m, Ad * m, up=up, fov=40., ap=.012 * W / 8.4 * .4, fd=dd * m), 5 * math.sin((t - 161.) * .5) * g), shake(t, HITS_, a=.006 * W, tau=.16)), lamps=L, ink=K, bg=(*bg, am), far=(1500., 14.), ex=1., vig=.18 + .07 * down, fade=1 - ss(185.6, 186.2, t))
