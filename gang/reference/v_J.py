# -*- coding: utf-8 -*-
"""104.97 - 114.91: the god sits on the brim-full vat and loses his arms, but what the water shows still has them all. then a funeral walks round and round the edge, and the lid is nailed down"""
import sk_E as E_
from gang import *
from moves import bt, pump, swing, squash
import props      # screens, dials, candles
S = begin(); T13 = [at_(13, i) for i in range(11)]; T14 = [at_(14, i) for i in range(11)]; R0, H0 = 9., 15.5
# ---- what is sung stands on both sides of him
TORN = {4: 105.17, 3: 105.66, 2: 105.93, 1: 106.10, 0: 106.48}; GS, G0 = .66, 2.06; FALL = 107.71
def world(K): return turn(K, None, (0, G0 * GS, 0), GS)
def grey(K, u): g = (K['a'] @ F([.3, .6, .1]))[:, None]; h = (K['b'] @ F([.3, .6, .1]))[:, None]; return K if u <= 0 else new(K, a=K['a'] * (1 - u) + g * u * F([.62, .66, .60]), b=K['b'] * (1 - u) + h * u * F([.62, .66, .60]))
def below(K, t, k=1.):
    """what still water makes of it, when somebody has just moved"""
    P = K['P'] * F([1, -1, 1]); y = P[..., 1]; P = P.copy(); P[..., 0] += k * (.025 + .030 * -y) * np.sin(y * 5.2 + t * 6.); P[..., 1] *= F(.97); return new(K, P=P.astype(F), N=K['N'] * F([1, -1, 1]))
@hold
def bulb(): B = statue('lightbulb_01', rgb('#ffb020', '#ffd860', '#fff2b0', '#ffffff'), t=(0, 1.42, .10), s=1.28, k=1.3, seed=3); y = mid(B)[:, 1] < 1.05; B['a'][y] = rgb('#2a2a2e'); B['b'][y] = rgb('#8a8a90'); return B, np.where(y, 0., 1.).astype(F)
@hold
def strip_(m, h, seed): return pull_((0, h / 2, 0), (.04, -h / 2, 0), .86, seed=seed, m=9, col=RD, col2=rgb('#8a0008'), h=.10, wob=.004, L=np.array([[2, 5][seed % 2]]))
@hold
def gold_(n, i, s): return turn(finer(glyph(word(n, i), 180 + i, a=rgb('#fff4cc'), b=rgb('#ffd23a'), h=.24, wild=.45, fat=1.14), 9), None, (0, 0, 0), s)
def couplet(n, i0, m, x, y0, t, T, s=1.42, dy=1.42, z=1.6, end=None):
    """end: how big the last one is, if it has to be seen in less time than the others"""
    q = t - T[i0] + .14
    if q <= 0: return []
    x_ = (end - s) + .10 if end else 0.; h = m * dy + .5 + x_; K = [turn(grow(strip_(m, h, i0), snap(q, .26, 3.)), None, (x, y0 - ((m - 1) * dy + x_) / 2, z))]
    for i in range(m):
        tt = T[i0 + i]; big = x_ > 0 and i == m - 1
        if t > tt - (.09 if big else .05): u = spring(t - tt + .09, 30., .80) if big else spring(t - tt + .05, 26., .45); K.append(turn(gold_(n, i0 + i, end if big else s), rot(0, 0, .04 * (-1) ** i)[0], (x + .02, y0 - i * dy - (x_ / 2 if big else 0), z + .24 + 1.1 * (1 - u)), 1.7 - .7 * u))
    return K
@hold
def brim(): K = cat(lip(11.5, .42, rgb('#e8e2d6', '#f4efe4', '#fffdf6'), .05, k=17, seed=4, C2=rgb('#a9a398', '#f4efe4')), coil(11.4, 6., 5, rgb('#070608', '#141217', '#2c2a31'), -1, 9, 4, y0=.3, prof=lambda v: 1 + .10 * v, dprof=lambda v: .10 + 0 * v)); return pick(K, mid(K)[:, 2] < 2.)
def film(t, H):
    """what there is to see of the water itself: glints, and rings from everything that falls in"""
    r = rng(71); n = 170; x = r.uniform(-11, 11, n); z = r.uniform(-10.5, 8., n); k = x * x + z * z < 118; l = r.uniform(.15, 1.3, n); sl = .25 * np.sin(t * .8 + x); O = [pick(pull_(np.stack([x - l + sl, 0 * x + .01, z], 1), np.stack([x + l + sl, 0 * x + .01, z], 1), r.uniform(.006, .030, n), seed=71, m=5, face=(0, 1, 0), col=any_of(rgb('#5a0a10', '#ff8a10', '#ffe6a0', '#2a0408', '#8a1010'), n, r), h=.3), k)]
    for j, (h, xx, zz, a) in enumerate(H):
        q = t - h
        if 0 < q < 1.3:
            for m in range(3):
                R = (q * 4.6 - m * .42)
                if R > .1: O.append(hoop((xx, .015, zz), R, .045 * a * (1 - q / 1.3) + .003, rgb('#ffe6a0', '#ff8a10', '#c01810'), 14, seed=j + m, m=9))
    return O
# what hangs between two couplets at new year is a red square on its corner, upside down, with the word for luck on it. here it is another word, and for that one the whole world is turned round
LIE = T13[10]; TURN = LIE - .115
@hold
def sheet_():
    r = rng(77); n = 8; x = (np.arange(n) + .5) / n * 2 - 1; o = 0 * x; e = lambda: r.normal(size=n) * .022
    A = pull_(np.stack([x, o + 1.03 + e(), o], 1), np.stack([x + e() * .5, o - 1.03 + e(), o], 1), .235, seed=78, m=9, col=any_of(rgb('#e3120b', '#d40a0a', '#ee1c0c'), n, r), col2=rgb('#8a0008'), h=.14, wob=.004); O = [A]
    for d, w in ((.90, .034), (.82, .014)): c = np.array([[-d, -d, .05], [d, -d, .05], [d, d, .05], [-d, d, .05]]); O.append(pull_(c, np.roll(c, -1, 0), w, seed=int(d * 100), m=9, col=rgb('#ffd860'), col2=rgb('#c47a08'), h=.5, wob=.003))
    m = 90; q = r.uniform(-.98, .98, (m, 2)); a = r.random(m) * 6.283; d = np.stack([np.cos(a), np.sin(a), 0 * a], 1) * r.uniform(.008, .034, m)[:, None]; c = np.concatenate([q, np.full((m, 1), .055)], 1); O.append(pull_(c - d, c + d, r.uniform(.008, .026, m), seed=79, m=9, col=any_of(rgb('#ffe9a0', '#ffc832', '#d8900c'), m, r), h=.5))
    K = turn(finer(cat(*O), 9), rot(0, 0, math.pi / 4)[0]); K['e'][:] = .16; return K
@hold
def luck_(): g = lambda a, b, z, dx, f: turn(finer(glyph(word(13, 10), 190, a=a, b=b, h=.24, wild=.32, fat=f), 9), None, (dx, -dx * .9, z), 1.66); return cat(g(rgb('#2a0004'), rgb('#0a0002'), .09, .035, 1.22), g(rgb('#fff6d6'), rgb('#ffd94a'), .17, 0., 1.02))
FLOOD = T14[0] - .20      # the red of the sheet runs over everything: the sky of what comes next is made of it
def pasted(E, A, up, y, s=1.36, d=6.4, a=0., flood=0.):
    """right in front of whoever looks; up = -1: on its head"""
    c = look(E, A); R = np.stack([c['cx'] * up, c['cy'] * up, -c['cz']], 1) @ rot(0, 0, a)[0]; o = np.asarray(E) + c['cz'] * d + c['cy'] * y; fl = clamp((flood - FLOOD) / (T14[0] - FLOOD)); Q = sheet_(); m_ = F(ss(.25, 1., fl)); sky = F([.74, .018, .012]) * F(.45); rd = (Q['a'][:, 1] < .10)[:, None]; Q = new(Q, a=np.where(rd, Q['a'] * (1 - m_) + sky * m_, Q['a']).astype(F), b=np.where(rd, Q['b'] * (1 - m_) + sky * m_, Q['b']).astype(F), e=(Q['e'] + .95 * m_).astype(F), g=(Q['g'] * (1 - m_) + .85 * m_).astype(F)) if fl > 0 else Q; return cat(turn(Q, R, o - R[:, 2] * .3 * fl, s * (1 + 11. * fl ** 2.4)), turn(luck_(), R, o, s * (1 + .10 * fl)))
RIP = [(105.62, -3., 1.2, 1.), (105.70, 3.2, .4, 1.), (105.80, .4, 2.6, 1.), (106.12, -2., 2., 1.), (106.3, 2.3, 1.8, 1.), (106.5, -3.6, .3, 1.), (106.62, 3.4, 1.4, 1.), (106.95, 0, .8, 1.2), (107.95, 0, 0, 2.2), (108.13, .3, .5, 2.6)]
@scene(T13[0], T14[0], wet=False)
class idol:
    def frame(t, c, p):
        H = sorted(TORN.values()) + T13[5:]; q_, k = last(H, t); f = math.exp(-q_ / .10) if k >= 0 else math.exp(-(t - T13[0]) / .10); K = []; lost = sum(t > h for h in TORN.values()); dead = t - 106.48; on = [1., .82, .62, .42, .25, 0.][lost] * (.75 + .25 * math.sin(t * 70) * math.sin(t * 31) if lost else 1.); fall = t - FALL; gr = ss(105.2, 107.2, t); r0 = rng(12)
        def limbs(l, fl=1., op=1.):
            for i in range(E_.RG[l][1]):
                A, a = E_.limb(l, i); b = math.pi / 2 + (a - math.pi / 2) * op; ph = 3.14159 * bt(t) - abs(a - math.pi / 2) * 1.7 + l * .8; th = op * (.22 * max(math.sin(ph + .9), 0) ** 2 - .04); tw = .035 * math.sin(t * 2.98 + l * 1.3) * (-1) ** l + .05 * f * fl * (-1) ** l * math.sin(i * 2.) + .13 * op * math.sin(ph) * (1 if math.cos(a) > 0 else -1); yield i, a, turn(A, rot(0, 0, b - a + tw)[0], (math.cos(b + tw) * th, math.sin(b + tw) * th + .02 * math.sin(t * 6 + i), .10 * f * fl * math.sin(i * 1.7) + .4 * th), 1., at=E_.SH)
        # he himself
        up = []
        if fall < 1.0:
            bd = E_.body_()
            if fall > 0: n = len(bd['P']); r = rng(5); e = fall; dl = r.random(n) * .16; e_ = np.maximum(e - dl, 0); c0 = mid(bd); y = np.maximum(c0[:, 1] - 16. * e_ ** 2 - 1.2 * e_, -4.6); bd = each(grey(bd, 1.), v=r.normal(size=(n, 3)) * (e_ * 6)[:, None], t=np.stack([c0[:, 0] * e_ * 1.3 + r.normal(size=n) * e_ * 1.5, y - c0[:, 1], r.random(n) * e_ * 4], 1)); bd = pick(bd, mid(bd)[:, 1] > -G0 - .05)
            up.append(grey(bd, gr)); B, m_ = bulb()
            if dead < 0: up.append(new(B, e=m_ * F(2.6 * on)))
            elif dead < .9: n = len(B['P']); r = rng(5); e = 1 - math.exp(-dead / .14); up.append(each(new(B, a=B['a'] * F(.5)), v=r.normal(size=(n, 3)) * e * 6, t=(nz(mid(B) - F([0, 1.42, .1]) + r.normal(size=(n, 3)) * .2) * r.uniform(.8, 6., n)[:, None] + np.array([0, .3, 2.])) * F(e) + np.array([0, -5 * dead * dead, 0], F), s=max(1 - dead / .9, .05)))
            for l in range(5):
                q = t - TORN[l]
                if q > .95: continue
                for i, a, A in limbs(l):
                    if q > 0:
                        r = rng([l, i, 6]); u = np.array([math.cos(a), math.sin(a), 0]); V = u * r.uniform(4., 10.) + np.array([r.normal() * 1.5, r.uniform(1., 7.), r.uniform(2., 13.)]); o = E_.SH + u * E_.RG[l][0] * .6; d = V * q + np.array([0, -13. * q * q, 0]); A = grey(turn(A, axis(r.normal(size=3) * 7. * q)[0], d, 1., at=o), min(q * 2, .75))
                    up.append(A)
            for l in range(5):
                q = t - TORN[l]
                if 0 < q < .7: n = 90; r = rng([l, 4]); a = np.radians(-38 + 256. * r.random(n)); u = np.stack([np.cos(a), np.sin(a), 0 * a], 1); up.append(streak(thrown(E_.SH + u * (.9 + .35 * l), u * r.uniform(2, 13, n)[:, None] + np.stack([0 * a, 0 * a, r.uniform(0, 9, n)], 1), 12., 1.5), q, .05, (0, 1, 16), r.uniform(.02, .09, n) * (1 - q / .75), a=any_of(np.stack([RD, OR, YE, WH]), n, r), h=.4, e=.4))
            hr = E_.halo_(t); up.append(turn(new(hr, e=hr['e'] * F(.42 * on)), rot(0, 0, t * .10)[0], (0, .62, -1.6), .9 + .1 * f)) if on > .03 else None
        K += [pick(k_, mid(k_)[:, 1] > .0) for k_ in map(world, up)]
        # and what he sees there
        s_, i_ = last(T13[5:], t); fr_ = math.exp(-s_ / .12) if i_ >= 0 else 0.; glow = 1. + .9 * fr_ + .5 * ss(FALL, 108.2, t); dn = [E_.body_()]; B, m_ = bulb(); dn.append(new(B, e=m_ * F(2.9 * glow))); hr = E_.halo_(t); dn.append(turn(new(hr, e=hr['e'] * F(.55 * glow)), rot(0, 0, -t * .10)[0], (0, .62, -1.6), .95 + .12 * fr_ + .1 * ss(FALL, 108.2, t)))
        for l in range(5):
            for i, a, A in limbs(l, 1.5, 1. + .02 * fr_): dn.append(A)
        K += [below(world(k_), t, 1. + 2.2 * math.exp(-max(fall, 0) / .25) * (fall > 0)) for k_ in dn]
        K += [brim()] + film(t, RIP) + couplet(13, 0, 5, -4.95, 4.05, t, T13) + couplet(13, 5, 5, 4.95, 2.95, t, T13, end=1.94)
        u = ss(106.35, 107.05, t); E = np.array([.7 * math.sin((t - 105) * .8), 1.6 - .5 * u, 9.3 + 1.7 * u - .5 * f]); A = np.array([0, 2.05 - 2.45 * u, 0]); yb = 1.42 * GS + G0 * GS; rc = math.exp(-(t - T13[0]) / .10); E[2] -= 6.0 * rc; E[1] += (yb - E[1]) * .8 * rc; A[1] += (yb - A[1]) * rc; ql = t - LIE; wh = spring(t - TURN, 34., .60) if t > TURN else -.045 * ss(TURN - .16, TURN, t)
        if ql > -.09: u = clamp((ql + .09) / .09); K.append(pasted(E, A, -1, .80, 1.36 * (1 + 1.5 * (1 - u) ** 1.6 + .10 * max(ql, 0) / .36), a=.9 * (1 - u) ** 1.5 + (.05 * math.exp(-ql / .12) * math.sin(ql * 40) if ql > 0 else 0), flood=t))
        L = [lamp((0, yb, 1.1), to=(0, yb, 3.), w=.3, h=.3, e=np.array([1., .74, .36]) * 120 * on, mir=0, hard=0), lamp((0, -yb, 1.1), to=(0, -yb, 3.), w=.3, h=.3, e=np.array([1., .74, .36]) * 135 * glow, mir=0, hard=0), lamp((-6., 1., -4.), to=(0, 0, 0), w=.5, h=3., e=np.array([1., .08, .04]) * 26, mir=0, hard=1), lamp((6., 1., -4.), to=(0, 0, 0), w=.5, h=3., e=np.array([1., .08, .04]) * 26, mir=0, hard=1), key((0, 7., 9.), (0, 2., 0), 60 + 120 * ss(.12, .3, dead), .5), key((0, -6.5, 8.5), (0, -2., 0), 70 * glow, .5), bar((-7, 2., 6.), (0, 0, 0), .2, 4., 5.), bar((7, 2., 6.), (0, 0, 0), .2, 4., 5.)]
        return dict(cam=shook(rolled(look(E, A, fov=46., ap=.02, fd=float(E[2]) - .8 - 3.4 * ss(-.05, .05, ql)), 1.0 * math.sin(t * 2) * (1 - ss(-.1, 0, ql)) + 180 * wh), shake(t, sorted(TORN.values()) + [FALL], a=.07) + shake(t, T13[5:10], a=.04) + shake(t, [LIE], a=.16)), lamps=L, ink=[k_ for k_ in K if k_ is not None and len(k_['P'])], bg=(.010, .003, .002, 1.), far=(60., 12.), vig=.25)
# ---- the funeral. they have been walking for a long time
NP = 30; DP = 6.2832 / NP; PS = 1.95; OM = .115; TW = 110.90; HL = ['horsehead', 'lion_head', 'skull2', 'bull_head', 'horned', 'Television_01', 'goat', 'old_gas_mask', 'boar']
def lead(t): return math.pi / 2 + 8.6 * DP + OM * (t - TW)      # where the first of them is; at TW the bottle passes us
def phi_(i, t): return lead(t) - i * DP
CLOTH = rgb('#f4efe2')
@hold
def flag(i):
    """a pole and a crosspiece; a strip of white cloth; one word. its foot at the origin, it looks along +z"""
    r = rng([i, 21]); P = pull_((0, -.2, 0), (0, 3.35, 0), .045, seed=i, m=9, col=K0, col2=rgb('#4a474f'), h=.8); X = pull_((-.76, 3.30, .04), (.76, 3.27, .04), .055, seed=i + 9, m=9, col=K0, h=.8); C = pull_(np.stack([np.linspace(-.46, .46, 3), np.full(3, 3.27), .06 + .02 * np.arange(3)], 1), np.stack([np.linspace(-.46, .46, 3) + r.normal(size=3) * .04, 1.05 + r.normal(size=3) * .16, .06 + .02 * np.arange(3)], 1), .29, seed=i + 20, m=9, col=CLOTH, col2=rgb('#e2dccd'), h=.10, wob=.004); G = turn(finer(glyph(word(14, i), 210 + i, a=K0, b=rgb('#3a383e'), h=.24, wild=.35, fat=1.18), 9), None, (0, 2.22, .17), 1.42); R_ = finer(pull_((-.72, 3.12, .10), (.72, 3.10, .10), .15, seed=i + 30, m=9, col=CLOTH, col2=rgb('#cfc9bc'), h=.9), 9); return cat(P, X), C, G, R_
def flying(i, t, t0):
    q = t - t0; P, C, G, R_ = flag(i)
    if q < -.05: return cat(P, R_)
    u = 1 - (1 - clamp((q + .05) / .11)) ** 2; o = [P, grow(C, u)]; v = clamp((u - .35) / .5)
    if v > 0: y = mid(G)[:, 1]; o.append(pick(G, y > 2.95 - 1.75 * v))
    return cat(*o)
def wave_(K, t, i): return warp(K, lambda P: np.stack([P[..., 0] + .05 * np.sin(P[..., 1] * 2. + t * 5 + i) * np.clip((3.2 - P[..., 1]) / 2, 0, 1) * (P[..., 2] > .03), P[..., 1], P[..., 2] + .10 * np.sin(P[..., 1] * 2.4 + t * 4.4 + i * 1.7) * np.clip((3.3 - P[..., 1]) / 2, 0, 1) * (P[..., 2] > .03)], -1), 2e-3)
RIDE = rgb('#030304', '#08080a', '#141316', '#3a383e', '#9a968e'); HR2 = rgb('#0a0004', '#5b0030', '#d8006e', '#ff6aa8', '#fff0f4'); YT = H0 + .62
def base_(phi, r=R0): return np.array([math.cos(phi) * r, YT, math.sin(phi) * r])
CLIPS = ['march_high_1', 'walk_tired_1', 'march_soldier_1']
def walker(i, t, dr=0., far=False, hands=None, **k):
    f = phi_(i, t); return fig(CLIPS[i % 3], (t - 100.) * [1.0, .9, 1.05][i % 3] + i * .37, base_(f, R0 + dr), PS, HR2 if i == 0 else RIDE, HL[i % 9], yaw=-f, seed=i, hs=1.75, hC=HR2 if i == 0 else [BONE, INKY, BONE, INKY, BONE][i % 5] if i % 9 != 5 else INKY, hands=hands, lvl=0 if far else 1, light=(.0, .8, .5), **k)
def flags(t, far=False):
    O = []
    for i in range(8):
        f = phi_(i, t); q = t - T14[i]; kick = .30 * math.exp(-max(q, 0) / .22) * math.sin(q * 17.) if q > 0 else 0.; tg = np.array([-math.sin(f), 0, math.cos(f)]); ou = np.array([math.cos(f), 0, math.sin(f)]); ft = base_(f, R0 + .22) + tg * .42 + np.array([0, .42 * PS, 0]); bob = .05 * abs(math.sin(t * 5.96 + i)); Rf = np.stack([-tg * 1., np.array([0, 1., 0]), ou], 1); K = turn(wave_(flying(i, t, T14[i]), t, i), Rf @ rot(0, kick, .05 * math.sin(t * 3 + i))[0], ft + np.array([0, bob, 0])); O.append(K); h = ft + np.array([0, .22 * PS, 0]); O.append(walker(i, t, 0., far, {'l': (ft + np.array([0, .10 * PS, 0]), (0, -1, 0)), 'r': (h, (0, -1, 0))}))
    return O
@hold
def flask():
    """wine for the dead: shoulders, a long neck, a red cap, a white label"""
    H = np.array([-1.0, -.985, -.94, -.5, 0., .36, .50, .60, .68, .80, .95, 1.04, 1.055, 1.10]); W = np.array([.0, .24, .285, .29, .29, .288, .255, .185, .115, .092, .088, .088, .108, .104]); f = lambda y: np.interp(y, H, W); r = rng(61); O = []
    n = 230; a = (np.arange(n) * 2.39996) % 6.2832; y0 = r.uniform(-1.02, .9, n); l = r.uniform(.12, .42, n); y = np.clip(y0[:, None] + l[:, None] * np.linspace(0, 1, 9)[None], -.99, 1.0); th = a[:, None] + .12 * np.sin(y * 5 + a[:, None]); R_ = f(y); P = np.stack([np.cos(th) * R_, y, np.sin(th) * R_], -1); N = np.stack([np.cos(th), 0 * th, np.sin(th)], -1); v = .5 + .5 * np.cos(a * 2 + .6) * .7 + r.normal(size=n) * .16; A = ink(P, N, .052 * np.clip(R_ / .29, .32, 1.) * 1.15, h=.35, a=ramp(E_.GLASS, v), b=ramp(E_.GLASS, v + r.normal(size=n) * .2), seed=61, g=.06); A['e'] = (np.clip(v, 0, 1) ** 1.6 * 1.5 + .12).astype(F); O.append(A)
    for y1, y2, w, ca, cb, e in ((-.52, .12, .30, rgb('#fffaf0'), rgb('#e6dfd0'), .35), (.82, 1.08, .112, RD, rgb('#8a0308'), .10)):
        k = 9; ys = np.linspace(y1, y2, k); th = np.linspace(-.1, 6.4, 33)[None]; arcs = []
        for j in range(4): t_ = np.linspace(j * 1.5708 - .08, (j + 1) * 1.5708 + .08, 9)[None]; q = np.repeat(t_, k, 0); arcs.append(ink(np.stack([np.cos(q) * w * 1.03, np.repeat(ys[:, None], 9, 1), np.sin(q) * w * 1.03], -1), np.stack([np.cos(q), 0 * q, np.sin(q)], -1), np.full(k, (y2 - y1) / k * .66), h=.15, a=ca, b=cb, seed=j + 5, e=e))
        O += arcs
    for j in range(4): t_ = np.linspace(j * 1.5708 - .08, (j + 1) * 1.5708 + .08, 9)[None]; O.append(ink(np.stack([np.cos(t_) * .315, 0 * t_ - .20, np.sin(t_) * .315], -1), np.stack([np.cos(t_), 0 * t_, np.sin(t_)], -1), np.full(1, .055), h=.2, a=RD, b=rgb('#8a0308'), seed=j, e=.1))
    return cat(*O)
def coffin(t, far=False):
    """the bottle, as long as four of them, still lit from inside"""
    f = phi_(9.6, t); tg = np.array([-math.sin(f), 0, math.cos(f)]); ou = np.array([math.cos(f), 0, math.sin(f)]); up = np.array([0, 1., 0]); o = base_(f, R0 - .1) + up * (PS * .98 + .03 * math.sin(t * 11.9)); B = flask(); B = turn(B, np.stack([ou, tg, np.cross(ou, tg)], 1), o, 3.15); O = [B]
    for j, i in enumerate((8.3, 9.2, 10.1, 11.0)): O += [walker(i if False else i, t, dr, far, None) if False else bearer(i, t, dr, j * 2 + (dr > 0), far) for dr in (-.62, .62)]
    return O, o, f
def bearer(i, t, dr, j, far):
    f = phi_(i, t); tg = np.array([-math.sin(f), 0, math.cos(f)]); ou = np.array([math.cos(f), 0, math.sin(f)]) * (-1 if dr > 0 else 1); at = base_(f, R0 + dr); sh = at + np.array([0, .86 * PS, 0]); return fig('march_soldier_1', (t - 100.) * 1.05 + j * .13, at, PS, RIDE, HL[(j + 3) % 9], yaw=-f, seed=j + 40, hs=1.6, hC=BONE if j % 2 else INKY, hands={'l': (sh + ou * .30 + tg * .12, (0, -1, 0)), 'r': (sh + ou * .30 - tg * .05, (0, -1, 0))}, lvl=0 if far else 1, light=(0, .8, .5))
@hold
def vat_(): return cat(coil(R0, H0, 15, rgb('#070707', '#0b0b0b', '#111011', '#1a191a'), 1, 7, 1, C2=rgb('#0c0c0c', '#242324', '#3e3c3d', '#060606', '#8d8a87'), h=.6, g=.10), lip(R0, .66, rgb('#e8e2d6', '#f4efe4', '#d6d0c4'), H0, seed=3, C2=rgb('#a9a398', '#cfc9bc', '#f4efe4')), runs(R0, H0, rgb('#e8e2d6', '#cfc9bc'), 64, 4, l=(.03, .30)), runs(R0, H0, VIVID, 60, 14, l=(.10, .75), w=(.012, .030), off_=.045, C2=VIVID))
@hold
def wine():
    r = rng(91); n = 620; q = np.sqrt(r.random(n)) * 8.6; a = r.random(n) * 6.283; l = r.uniform(.05, .16, n) * (6. / (q + 1.5) + .8); s = np.linspace(-.5, .5, 9)[None] * l[:, None]; aa = a[:, None] + s; P = np.stack([np.cos(aa) * q[:, None], np.full((n, 9), H0 - .75) + r.random(n)[:, None] * .05, np.sin(aa) * q[:, None]], -1); zz = np.linspace(-8.2, 8.2, 13); hw = np.sqrt(8.7 ** 2 - zz ** 2); base = pull_(np.stack([-hw, 0 * zz + H0 - .98, zz], 1), np.stack([hw, 0 * zz + H0 - .98, zz], 1), .82, seed=92, m=9, face=(0, 1, 0), col=rgb('#2a0008'), col2=rgb('#5a0010'), h=.1, g=.05); return cat(base, ink(P, (0, 1, 0), r.uniform(.14, .40, n), h=.3, a=any_of(rgb('#1c0006', '#3a000c', '#5a0010', '#8a0014', '#0c0003'), n, r), b=any_of(rgb('#c00418', '#3a000c', '#1c0006', '#ff2a30'), n, r, [.2, .35, .4, .05]), seed=91, g=.05))
@hold
def cellar(): return coil(R0 * .955, H0, 15, rgb('#e9e4d8', '#c4beb2', '#8a0014', '#3a000c'), -1, 8, 5, C2=rgb('#8a8680', '#f6f2e8', '#5a0010'), h=.45)
def around(t, i0, i1, far=True): return [walker(i, t, .12 * (-1) ** i, far) for i in range(i0, i1)]
def pyre(o, f, k): u = np.array([math.cos(f), 0, math.sin(f)]); return lamp(o + u * 1.6 + np.array([0, .8, 0]), to=o + u * 4., w=.6, h=.6, e=np.array([.35, 1., .30]) * 60 * k, mir=0, hard=0)
HITS = 108.854      # the lie comes down on the edge among them, with the snare
def stood(t):
    """where one looks at them from"""
    s = path(t, [(108.45, (1.6,)), (109.4, (2.9,)), (110.14, (3.9,)), (110.5, (5.6,)), (110.95, (7.9,))])[0]; fv = lead(t) - s * DP; u = np.array([math.cos(fv), 0, math.sin(fv)]); f = math.exp(-last(T14[:8], t)[0] / .09); d = 11.6 - 1.2 * ss(110.3, 110.9, t) - .35 * f; return u, d, u * (R0 + d) + np.array([0, YT + 1.15 + .3 * math.sin(t), 0]), u * R0 + np.array([0, YT + 1.72, 0]), f
def hop(t, phi):
    """whoever stands near it is thrown up"""
    u = stood(HITS)[0]; far = abs((phi - math.atan2(u[2], u[0]) + math.pi) % 6.2832 - math.pi); q = t - HITS - .10 * far; return .85 * math.exp(-far / .55) * max(math.sin(math.pi * clamp(q / .24)), 0.) + .16 * math.exp(-far / .55) * max(math.sin(math.pi * clamp((q - .24) / .14)), 0.)
def dropped(t):
    """there is nothing left that it could hang on. it comes down on the edge between them and goes to pieces, and they walk on over it"""
    q = t - T14[0]; e = t - HITS
    if e > 1.3: return []
    _, _, E0, A0, _ = stood(T14[0]); c = look(E0, A0); R = np.stack([c['cx'], c['cy'], -c['cz']], 1); s = 1.496 * math.tan(math.radians(21.5)) / math.tan(math.radians(23.)); P0 = E0 + c['cz'] * 6.4 - c['cy'] * .80; ul = stood(HITS)[0]; P1 = ul * (R0 + .15) + np.array([0, YT + .22, 0]); x = clamp((q - .05) / (HITS - T14[0] - .05)); P = P0 + (P1 - P0) * np.array([x, x ** 2.3, x]) + np.array([0, .55 * math.sin(math.pi * min(x * 1.6, 1.)), 0]); K = turn(luck_(), R @ rot(0, -1.45 * x ** 1.5, .30 * math.sin(x * 2.4))[0], P, s); K = new(K, e=(K['e'] + .30 * (K['a'][:, 1] > .4)).astype(F))
    if e <= 0: return [K]
    n = len(K['P']); r = rng(311); w = np.array([-ul[2], 0, ul[0]]); m = mid(K); a_ = (m - P1) @ w; V = ul * r.uniform(1.0, 8.5, n)[:, None] + w * (a_ * 5.2 + r.normal(size=n) * 2.2)[:, None] + np.array([0, 1., 0]) * r.uniform(4.0, 13.5, n)[:, None]; T = V * e; T[:, 1] -= 17. * e * e; O = [each(K, v=r.normal(size=(n, 3)) * (9. * e), t=T)]
    if e < .7: k = 130; b = r.uniform(-1, 1, k); O.append(streak(thrown(P1 + w * b[:, None] * .8, ul * r.uniform(-2., 9., k)[:, None] + w * (b * 7.)[:, None] + np.array([0, 1., 0]) * r.uniform(2., 10., k)[:, None], 20., .8), e, r.uniform(.03, .07, k), P1 + ul * 12, .015 + .055 * r.random(k) ** 2, a=any_of(rgb('#ffe9a0', '#ffc832', '#fff6d6', '#e3120b'), k, r), h=.5, seed=312))
    return O
@scene(T14[0], T14[8], wet=False)
class walk:
    def frame(t, c, p):
        T = T14[:8]; q, k = last(T, t); wine = lambda: wine_(t); f = math.exp(-q / .09); u, d, E, A, _ = stood(t); FL = flags(t); FL = [turn(k_, None, (0, hop(t, phi_(j // 2, t)), 0)) for j, k_ in enumerate(FL)] if HITS < t < HITS + .9 else FL; K = [vat_(), wine(), cellar()] + FL + around(t, 12, 17, True); C, o, fb = coffin(t); K += C; w = np.array([-u[2], 0, u[0]]); L = [key(E + np.array([0, 9., 0]) - w * 7, A, 420 * (1 + .5 * f), .7), lamp(A - u * 16 + np.array([0, 11., 0]) + w * 8, to=A, w=1.6, h=1.6, e=np.array([1., .35, .2]) * 46, mir=0, hard=1), lamp(A - u * 14 + np.array([0, 10., 0]) - w * 10, to=A, w=1.4, h=1.4, e=np.array([1., .9, .8]) * 40, mir=0, hard=1), pyre(o, fb, 1.), bar(E + w * 6 + np.array([0, 3., 0]), A, .3, 4., 4.), bar(E - w * 6 + np.array([0, 1., 0]), A, .3, 4., 4.)]
        K += dropped(t)
        return dict(cam=shook(rolled(look(E, A, fov=43., ap=.03, fd=d), 2.2 * math.sin(t * 1.7)), shake(t, T, a=.06) + shake(t, [HITS], a=.14)), lamps=L, ink=[k_ for k_ in K if k_ is not None and len(k_['P'])], bg=(.74, .018, .012, .34), far=(150., 14.), vig=.3)
# ---- from above
BIG = [(8, (-3.05, -3.75), 4.2, .06), (9, (3.25, -3.85), 3.95, -.05), (10, (-.1, 2.85), 7.5, .0)]
@hold
def foam(j): i, (x, z), s, a = BIG[j]; R, o = frame((x, H0 - .52, z), (0, 1, 0), (0, 0, -1)); return turn(finer(glyph(word(14, i), 230 + i, a=rgb('#fbf6ea'), b=rgb('#cfc4b4'), h=.24, wild=.38, fat=1.12 if i < 10 else 1.0), 13), R @ rot(0, 0, a)[0], o, s)
ZP = [-6.9, -3.45, 0., 3.45, 6.9]; ORD = [1, 3, 0, 4, 2]; TP = [113.59, 113.59, 113.72, 113.79, 113.86]
@hold
def board(j): z = ZP[j]; l = math.sqrt(max(10.6 ** 2 - z * z, 1)); r = rng([j, 7]); return cat(pull_((-l, 0, z - .1 * (-1) ** j), (l, 0, z + .1 * (-1) ** j), 1.80, seed=[2, 5, 9, 7, 4][j], m=9, face=(0, 1, 0), col=rgb('#111014'), col2=rgb('#4a4850'), h=.24, wob=.003, L=np.array([[3, 7, 1, 5, 9][j]])), pull_(np.stack([-l * r.uniform(.2, .95, 7), np.full(7, .5), z + r.uniform(-1.3, 1.3, 7)], 1), np.stack([l * r.uniform(.2, .95, 7), np.full(7, .5), z + r.uniform(-1.3, 1.3, 7)], 1), r.uniform(.03, .09, 7), seed=j, m=9, face=(0, 1, 0), col=any_of(rgb('#8f8d8a', '#d8d2c6', '#2c2a31'), 7, r), h=.4))
NAIL = [h for h in C_.snare if 114.1 < h < 114.7]; NP_ = [(-6.3, -3.4), (6.3, -3.5), (6.2, 3.4), (-6.4, 3.5), (.2, -6.7), (-.2, 6.8), (0, 0)]
def nail(j, t):
    q = t - NAIL[j]
    if q < -.10: return []
    x, z = NP_[j]; b = 3.4 if j == 6 else 2.3; y = H0 + 1.35 + 9. * (1 - clamp((q + .10) / .10)) ** 1.5; C = rgb('#8f8d8a', '#d8d2c6', '#ffffff', '#5a585e'); O = [pull_((x, y - 1.2 * b, z), (x, y, z), .22 * b, seed=j, m=5, face=(.3, .2, 1), col=C[0], h=.9)]; H = ball((0, 0, 0), .62 * b, C, 60, j); H['P'] = H['P'] * F([1, .30, 1]); H['e'][:] = .9 * math.exp(-max(q, 0) / .05); O.append(turn(H, None, (x, y, z)))
    if 0 < q < .5: O.append(pow_((x, H0 + 1.4, z), q, np.stack([WH, YE, OR, RD]), 90, j, v=(3., 22.), s=1.2, eye=(0, 40, 0), w=(.02, .09), life=.5, T=(.02, .06)))
    return O
def wine_(t):
    """it turns, and in the middle it turns faster"""
    K = wine(); m = mid(K); q = np.hypot(m[:, 0], m[:, 2]); f = np.where(np.arange(len(q)) < 13, 0., -(t - 108.) * (1.9 / (q + 1.7) + .16)); c, s_ = np.cos(f)[:, None], np.sin(f)[:, None]; P = K['P'].copy(); x, z = P[..., 0].copy(), P[..., 2].copy(); P[..., 0], P[..., 2] = x * c - z * s_, x * s_ + z * c; return new(K, P=P.astype(F))
# to be buried with somebody: on every drum another one leaves the ring and goes in after it
LEMON_ = rgb('#5a3a00', '#c88a00', '#ffc400', '#ffe23a', '#fff8d0')
JUMP = {13: 111.49, 27: 111.75, 16: 112.01, 23: 112.28, 14: 112.41, 28: 112.62, 19: 112.80, 15: 113.07, 26: 113.20, 17: 113.33}; AIR = .60      # who, on which drum
WET = {13: (5.5, 4.7), 27: (-6.2, -5.6), 16: (6.9, .7), 23: (2.3, -7.7), 14: (5.6, 2.9), 28: (-7.3, .3), 19: (7.4, -2.7), 15: (6.9, 3.5), 26: (.55, -7.9), 17: (7.3, -.7)}      # where he goes in: beside the words
def lands(i): return np.array([WET[i][0], H0 - .6, WET[i][1]])
def wear(i): return [BONE, HR2, BONE, LEMON_][i % 4]
def goes(i, t):
    e = (t - JUMP[i] + .30) / AIR; f = phi_(i, JUMP[i] - .30); a, b = base_(f, R0), lands(i); O = []; C = wear(i)
    if 0 <= e < 1.03: at = a * (1 - e) + b * e + np.array([0, 4 * e * (1 - e) * 6.5, 0]); yw = math.atan2(-a[0], -a[2]); O.append(fig('leap_run_1' if i % 2 else 'jump_fwd_1', .25 + .8 * e, at, PS * (1.15 + 1.35 * math.sin(math.pi * min(e, 1)) ** .8), C, HL[i % 9], yaw=yw, pitch=-1.2 + 2.4 * e, seed=i, hs=1.8, hC=[BONE, HR2, FIRE, LEMON_][i % 4], lvl=1, light=(0, .9, .4)))
    u = t - JUMP[i] - (AIR - .30)
    if 0 < u < 3.:      # what splashes up opens into a chrysanthemum, the flower one brings to the dead; the wine turns it and slowly drinks its colour
        r = rng([i, 5]); q0 = math.hypot(b[0], b[2]); k = .85 * clamp((u - .8) / 1.7); rd = rgb('#7a0012'); f_ = -.35 * (1.9 / (q0 + 1.7) + .16) * u; cx, cz = b[0] * math.cos(f_) - b[2] * math.sin(f_), b[0] * math.sin(f_) + b[2] * math.cos(f_)
        for m, (nn, ln, el1, w) in enumerate([(23, 2.35, .05, .25), (17, 1.75, .30, .23), (11, 1.10, .62, .19)]):
            a0 = (np.arange(nn) + .5 * (m % 2)) / nn * 6.2832 + r.normal(size=nn) * .05; op = spring(max(u - .03 * m, 0.), 13., .55); l_ = ln * {27: .72, 23: .66, 26: .62}.get(i, 1.) * (.82 + .3 * r.random(nn)) * (.25 + .75 * op) * (1 + .05 * math.sin(u * 7 + m)); el = el1 + (1.40 - el1) * math.exp(-max(u - .05 * m, 0) / .17); s_ = np.linspace(.04, 1, 7)[None]; an = a0[:, None] + (.42 * s_ ** 1.5 + .9 * u * .3) * (-1) - .12 * math.sin(u * 5. + m) * s_; hz = l_[:, None] * s_ * math.cos(el); Pm = np.stack([cx + np.cos(an) * hz, H0 - .60 + .05 * m + l_[:, None] * s_ * math.sin(el) + .10 * np.sin(np.pi * s_), cz + np.sin(an) * hz], -1); nr = nz(np.stack([-np.cos(an) * math.sin(el), 0 * an + math.cos(el), -np.sin(an) * math.sin(el)], -1)); ok = (np.hypot(Pm[..., 0], Pm[..., 2]) < 8.45).all(1); col = any_of(C[2:], nn, r); O.append(pick(ink(Pm.astype(F), nr.astype(F), (w * {27: .8, 23: .75, 26: .72}.get(i, 1.) * (.8 + .4 * r.random(nn)))[:, None] * F([.40, .62, .85, 1., 1., .85, .45])[None], h=.45, a=(col * (1 - k) + rd * k).astype(F), b=(col * F(.66) * (1 - k) + rd * F(.5) * k).astype(F), seed=i * 7 + m, g=.16), ok))
        if u < 1.1: O.append(pow_((b[0], H0 - .5, b[2]), u, np.stack([C[2], C[3], C[4], WH]), 90, seed=i, v=(2., 9.), s=1., eye=(0, 60, 0), w=(.04, .16), life=1.1, up=1.5))
        for m in range(2):
            R = u * 6.5 - m * .9
            if .15 < R and R + q0 < 8.9 and u < 1.1: O.append(inside(ripple((b[0], H0 - .56, b[2]), R, .30 * (1 - u / 1.1) + .01, C[2:], 8, seed=i + m, g=.14)))
    return O
def inside(K): return pick(K, (np.hypot(K['P'][..., 0], K['P'][..., 2]) < 8.5).all(1))      # nothing on the wine runs through the wall
def jolt(t, x, z): return sum(math.exp(-(t - j - (AIR - .30)) / .22) * math.sin((t - j - (AIR - .30)) * 15) * math.exp(-math.hypot(lands(i)[0] - x, lands(i)[2] - z) / 5.) for i, j in JUMP.items() if 0 < t - j - (AIR - .30) < 1.2)
@scene(T14[8], at_(15, 0), wet=False)
class ring:
    def frame(t, c, p):
        HT = [T14[8], T14[9], T14[10], 112.01, 112.41, 112.80, 113.07, 113.59, 113.86]; q, k = last(HT, t); f = math.exp(-q / .10); up = spring(t - T14[8] + .02, 4.6, .92); fb = phi_(9.6, t); fv = math.pi / 2 - .16 * (t - T14[8]) * up; C, o, fb = coffin(t, True); K = [vat_(), wine_(t), cellar()] + flags(t, True) + C + [walker(i, t, .12 * (-1) ** i, True) for i in range(12, NP) if t < JUMP.get(i, 999.) - .30] + [k_ for i in JUMP for k_ in goes(i, t)]; done = ss(114.66, 114.76, t); nq, ni = last(NAIL, t); nf = math.exp(-nq / .035) if ni >= 0 else 0.
        aside = spring(t - T14[10], 9., .5) if t > T14[10] else 0.      # when the big one comes down the other two float apart
        for j in range(3):
            u = t - T14[8 + j]
            if u < -.03: continue
            s = spring(u + .03, 24., .45); x_, z_ = BIG[j][1]; jt = jolt(t, x_, z_); go = ss(.2, .8, u); K.append(turn(foam(j), rot(.085 * math.sin(t * 1.9 + j * 2.) * go + .10 * jt, .07 * math.sin(t * 2.5 + j) * go + .12 * jt, .07 * math.cos(t * 2.2 + j * 1.4) * go)[0], (.28 * math.sin(t * 1.3 + j) * go + ([-.40, .40, 0][j]) * aside, 6. * (1 - s) + .16 * math.sin(t * 3 + j) + .8 * jt, .22 * math.cos(t * 1.5 + j * 1.7) * go - (.50 * aside if j < 2 else 0)), at=(x_, H0 - .52, z_)))
            if 0 < u < 1.2:
                x, z = BIG[j][1]
                for m in range(3):
                    R = u * 6.4 - m * .85
                    if .2 < R and R + math.hypot(x, z) < 11: K.append(inside(ripple((x, H0 - .60, z), R, .30 * (1 - u / 1.2) + .01, rgb('#ff2a30', '#f4efe2', '#ff6a5a'), 10, seed=m + 4 * j, g=.14)))
        for a, j in enumerate(ORD):
            u = t - TP[a] + .14
            if u > 0: s = clamp(u / .14); y = H0 + .95 + 16. * (1 - s) ** 1.6 + .25 * math.exp(-max(u - .14, 0) / .06) * abs(math.sin(max(u - .14, 0) * 40)); K.append(turn(board(j), rot(0, 0, .35 * (1 - s) * (-1) ** j)[0], (0, y, 0)))
        for j in range(7): K += nail(j, t)
        el = 7. + 76. * up; d = 13.0 + 15.6 * up - 4.6 * ss(111.9, 113.5, t) - 1.0 * f - 2.1 * (ni + 1 if t > 114.1 else 0) * 1.0; el += (5. * (-1) ** ni) * (t > 114.1); E = np.array([0, H0 + 1.0, 0]) + d * np.array([math.cos(fv) * math.cos(math.radians(el)), math.sin(math.radians(el)), math.sin(fv) * math.cos(math.radians(el))]) + np.array([math.cos(fv), 0, math.sin(fv)]) * R0 * (1 - up); A = np.array([math.cos(fv) * R0 * (1 - up), H0 + 1.6 * (1 - up), math.sin(fv) * R0 * (1 - up)]); lt = max(1 - .11 * max(ni + 1, 0) * (t > 114.1), 0.)
        L = [key((-14., H0 + 24, 9.), (0, H0, 0), 1500 * (1 + .6 * f + 1.6 * nf) * lt, 1.1), lamp((0, H0 + 16., -15.), to=(0, H0, 0), w=2., h=2., e=np.array([1., .4, .3]) * 46 * lt, mir=0, hard=1), pyre(o, fb, 1.4 * lt), lamp((12., H0 + 9, 10.), to=(0, H0, 0), w=1.2, h=1.2, e=np.array([1., .92, .85]) * 30 * lt, mir=0), bar((6., H0 + 18, 4.), (0, H0, 0), 1., 6., 4.)]
        return dict(cam=shook(rolled(look(E, A, fov=43., ap=.03, fd=d), 3 * math.sin(t) + (7. * (-1) ** ni if t > 114.1 else 0.)), shake(t, HT, a=.10) + shake(t, NAIL, a=.30, tau=.05)), lamps=L, ink=[k_ for k_ in K if k_ is not None and len(k_['P'])], bg=(.74 * lt, .018 * lt, .012 * lt, .34 * lt), far=(150., 14.), vig=.3, fade=1. - done)
