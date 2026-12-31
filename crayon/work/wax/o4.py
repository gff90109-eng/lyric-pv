# -*- coding: utf-8 -*-
"""73.7–111.8 秒：跳绳（7 岁跳到 35 岁）→ 四个一样（醉 眼泪 屈辱 感觉）→ 时间（扫堂绳）"""
from grown import *
# ---------------- 跳绳 73.7–90.06 ----------------
HB = 73.695; T2 = 2 * BEAT; HITS = [HB + T2 * n for n in range(21)] + [87.33 + BEAT, 87.33 + 2 * BEAT, 88.35 + .0001 + BEAT * 0 + .34 * 1, 89.03, 89.20, 89.37]; HITS = sorted(set(round(h, 3) for h in HITS)); AGES = list(range(7, 28)) + [28, 29, 31, 33, 34, 35]; TRIP = 89.37
def age(t): n = sum(t >= h for h in HITS); return AGES[min(max(n - 1, 0), len(AGES) - 1)], n - 1
def phase(t):
    """绳子转到哪：整数就是打在地上。最后越甩越快"""
    H_ = [HB - T2] + HITS + [HITS[-1] + .2]; i = min(max(np.searchsorted(H_, t, 'right') - 1, 0), len(H_) - 2); e = (t - H_[i]) / (H_[i + 1] - H_[i]); return i + e - .055 * math.sin(2 * math.pi * e)
RP = [(HB - .15, '#FF6A00', .3), (HITS[6], '#00C2A8', -.5), (HITS[12], '#FF4F9A', .9), (HITS[16], '#FFE100', -.2), (HITS[21], '#8E5BFF', .6), (HITS[23], '#16C15C', -.9), (HITS[25], '#FF6A00', .2)]
JX = (-4.65, -2.95, -1.25, .45, 2.15); JI = (7, 0, 3, 5, 4); GY = -3.75
def body(ag): return float(np.clip((ag - 7) / 13, 0, 1)) ** .8
def rope(R, t):
    ag, n = age(t); ph = phase(t); f = ph - math.floor(ph); th = 2 * math.pi * f; trip = t > TRIP; e = t - TRIP; k = kick(t, .1); pop = math.exp(-(t - HITS[max(n, 0)]) / .07) if n >= 0 else 0; g = body(ag); g0 = body(AGES[max(n - 1, 0)]); g = g0 + (g - g0) * out(0, .12, t - HITS[max(n, 0)], 3); z = 1.0 - .10 * g; s = shake(R, t, .035, z); cam = (s[0], s[1] + .25 * g, z, 0); bg = page(R, RP, t, cam, '#FFD400')
    R.line([(-10, GY - .55), (10, GY - .5)], .30, '#FFFFFF', .9, seed=.3)
    yy = 1.25 + .45 * g; nm = str(ag); n0 = len(R.S); num(R, nm, -2.0, yy, 5.5 * (1 + .16 * pop), min((t - HITS[max(n, 0)] + .03) / min(.16, (HITS[min(n + 1, len(HITS) - 1)] - HITS[max(n, 0)]) * .7 + 1e-3), 1), W_, INK, sui=.62, rot=.05 * math.sin(n * 2.4), w=.115, uw=.19) if not trip else None; onpaper(R, n0)
    # 绳子：转到后面先画，转到前面后画
    hy = -1.35 + 1.0 * g; HA = np.array([[-6.55, hy], [4.05, hy]]) + np.array([[.28 * math.sin(th), -.34 * math.cos(th)]] * 2); u = np.linspace(0, 1, 44); bow = np.sin(np.pi * u) ** .72; lag = th - .75 * np.sin(np.pi * u) * (1 if not trip else 0); up, dn = 5.0 + .4 * g, hy - GY + .42; vy = -np.cos(lag); amp = np.where(vy > 0, vy * up, vy * dn); rp = np.stack([HA[0, 0] + (HA[1, 0] - HA[0, 0]) * u + .25 * np.sin(np.pi * 2 * u) * np.sin(lag), HA[0, 1] + bow * amp], 1); rp[:, 1] = np.maximum(rp[:, 1], GY - .55); front = math.sin(th) < 0; blur = abs(math.sin(th))
    def drawrope():
        if not trip:
            for q in (2, 1): lg = lag - q * .16; vy2 = -np.cos(lg); y2 = HA[0, 1] + bow * np.where(vy2 > 0, vy2 * up, vy2 * dn); R.line(np.stack([rp[:, 0], np.maximum(y2, GY - .55)], 1), .10, '#FF8E9A', .55, taper=.1)
            R.line(rp, .19, RED, 1.25, seed=.31, h=1.4)
    if not front: drawrope()
    for j, (sg, i) in enumerate(((-1, 10), (1, 13))):                     # 甩绳的两个
        r = tall(g); P = pose2((-7.15 if sg < 0 else 4.65, GY + (.68 + .37 * g) * .95), (-sg * .05 * math.cos(th), 1), .95, r)[0]; hs_ = HL if sg > 0 else HR; es = EL if sg > 0 else ER; P[hs_] = HA[j]; P[es] = (P[CHEST] + P[hs_]) / 2 + [0, -.2]; V = np.zeros((12, 2)); V[HEAD, 0] = 3 * math.sin(th)
        if trip: P = P + P2(1.3 - sg * -.7) * 0 + np.array([sg * 7 * e, 6 * e - 16 * e * e])
        man(R, P, V, i, ag, .95, 'grin', (-sg, .2), .7 * snare(t, .15), 0, 1.1)
    air = .20; nx = min([abs(t - h) for h in HITS] + [9]); fast = t > 87.4
    for j, (x, i) in enumerate(zip(JX, JI)):
        a_ = max([1 - ((t - h) / (air if not fast else .13)) ** 2 for h in HITS] + [0]) if not trip else 0; h_ = (1.0 + .12 * math.sin(j * 2.3)) * a_ * (1 if not fast else .6); ld = sum(math.exp(-(t - h - air) / .07) for h in HITS if 0 < t - h - air < .5) if not fast else 0; r = tall(g); r[[KL, FL, KR, FR], 1] += np.array([.12, .34, .12, .34]) * a_; r[[KL, KR], 0] *= 1 + 1.0 * a_ + .8 * ld; r[[HL, HR], 1] += .75 * a_; r[[HL, HR], 0] *= 1.25; r[[EL, ER], 1] += .35 * a_; r[:, 1] = np.where(r[:, 1] > 0, r[:, 1] * (1 - .13 * ld), r[:, 1])
        vv = 9 * (-(t - min(HITS, key=lambda q: abs(q - t)))) / air if a_ > 0 else 0; c = np.array([x * (1 + .05 * g), GY + (.68 + .37 * g) * .93 + h_ - .10 * ld]); d = np.array([.05 * math.sin(t * 5 + j * 2), 1.])
        if trip: kx = (x + 1.25) or .8; c = c + np.array([kx * 2.4 * e, (9 + 2.5 * math.sin(j * 4)) * e - 17 * e * e]); d = P2(math.pi / 2 - (kx + .5 * np.sign(kx)) * 3.2 * e)
        P = pose2(c, d, .93, r)[0]; V = np.zeros((12, 2)); V[HEAD, 1] = vv * 1.5; man(R, P, V, i, ag, .93, 'grin' if not trip else 'scream', (.25 * math.sin(t * 3 + j), .3), (.75 if a_ > .3 else .0) if j % 2 == n % 2 else 0, 0, 1.08 if not trip else 1.4)
    # 他：在外面，跟着绳子前后晃，老想往里进
    run = ss(87.35, 89.30, t); hx = 6.75 - .15 * g - 6.6 * run ** 1.5; rock = .22 * math.sin(th + .6); step_ = .5 * (1 - run); g2 = body(ag); c = np.array([hx + rock * 1.6 * step_, GY - .72 + (.68 + .37 * g) * 1.12 + .10 * abs(math.sin(th))]); r = tall(g); r[[HL, HR]] = [(-.85, 1.25 + .3 * math.sin(th)), (.80, 1.15 + .3 * math.sin(th + .4))]; r[[EL, ER]] = [(-.6, .95 + .2 * g), (.6, .9 + .2 * g)]; r[[FL, FR], 0] = [-.45 - .2 * math.sin(th) * step_, .30 + .2 * math.sin(th) * step_]
    if run > 0 and not trip: q = t * 22; r[[FL, FR]] = [(-.5 * math.sin(q), r[FL, 1] + .3 * max(math.cos(q), 0)), (.5 * math.sin(q), r[FR, 1] + .3 * max(-math.cos(q), 0))]
    d = np.array([-.16 - .20 * math.sin(th) * step_ - .25 * run * (not trip), 1.])
    if trip: c = c + np.array([-9 * e, 6 * e - 15 * e * e]); d = P2(math.pi / 2 + 5 * e)
    P = pose2(c, d, 1.12, r)[0]; V = np.zeros((12, 2)); V[HEAD, 0] = -4 * math.cos(th) * step_ - 8 * run; kid(R, P, V, HSTY, 1.12, 'flat' if not trip else 'scream', (-1, .3 * math.cos(th)) if not trip else (0, 1), .15 * (run > 0) + .8 * trip, 0, 1.2, stool=False, hs=1.08); dress(R, P, 0, ag, 1.12, hero=True)
    if front: drawrope()
    if trip:                                                            # 绳子缠成一圈，变成桌子的边
        q = ss(0, .62, e); a = np.linspace(0, 6.283, 60) + 1.2; b = np.stack([np.cos(a) * 4.6, np.sin(a) * 2.0 - .05], 1); c0 = np.stack([-6 + 12 * np.linspace(0, 1, 60), -3 + 1.3 * np.sin(np.linspace(0, 1, 60) * 19 + e * 20) * (1 - q)], 1); R.line(c0 * (1 - q) + b * q, .20 + .05 * q, RED, 1.25, seed=.31, h=1.4)
    return cam, bg
# ---------------- 四个一样 90.06–101.2 ----------------
C13, C14, C15, C16, C17, C18, C19, C20 = ([c[1] for c in CH(i)] for i in range(13, 21)); AGE = [34, 35, 37, 33, 36, 34, 35, 33, 36, 34, 37, 35, 34, 36, 33, 35]
def SAY(R, li, t, cam, t0, end=None):
    """看图写话：上面是画，下面是田字格。用“一样”造句，每次都从同一格写起"""
    x, y, z, r = cam; cr, sr = math.cos(-r), math.sin(-r); T = lambda P: np.atleast_2d(P) @ np.array([[cr, sr], [-sr, cr]]) / z + [x, y]; up = -2.75 * (1 - out(t0 - .06, t0 + .14, t, 3)); up = up - 3.2 * ss(end, end + .16, t) if end else up; w = lambda q: q / z; q = np.random.default_rng(3 + li); X = np.linspace(-8.6, 8.6, 18); top = np.stack([X, -2.12 + q.uniform(-.05, .05, 18) + up], 1); R.fill(T(np.vstack([top, [(8.6, -5.2 + up), (-8.6, -5.2 + up)]])), '#FFFDF6', w=w(.5), gap=.45, pr=1.2, ang=.05 - r, ov=0, seed=.3); R.fill(T(np.vstack([top, [(8.6, -5.2 + up), (-8.6, -5.2 + up)]])), '#FFFDF6', w=w(.5), gap=.55, pr=1.1, ang=1.4, ov=0, seed=.6); R.line(T(top), w(.10), INK, 1.1, seed=.4); C = CH(li); S_ = 1.93; keep, R.bg = R.bg, '#FFFDF6'
    for j in range(8):
        c = np.array([-6.76 + S_ * j, -3.32 + up]); h = S_ / 2 - .03; g = '#00A862'; [R.line(T([c + a_, c + b_]), w(.055), g, 1.1, jit=w(.008)) for a_, b_ in (((-h, -h), (h, -h)), ((h, -h), (h, h)), ((h, h), (-h, h)), ((-h, h), (-h, -h)))]
        for a_, b_ in (((-h, 0), (h, 0)), ((0, -h), (0, h))): a_, b_ = np.array(a_), np.array(b_); [R.line(T([c + a_ + (b_ - a_) * m / 7, c + a_ + (b_ - a_) * (m + .5) / 7]), w(.035), '#7FD8A8', .9) for m in range(7)]
        if j < len(C) and t > C[j][1] - .02: k = t - C[j][1]; p = T(c + [0, .04])[0]; han(R, C[j][0], p[0], p[1], w(1.72 * (1 + .55 * math.exp(-max(k - .08, 0) / .05) * (k > .08))), min((k + .02) / .12, 1), INK, rot=-r + .05 * math.sin(j * 3), seed=5 if j < 2 else li, wt=.112)
    R.bg = keep
def cup(R, p, u, s, lv=.8, c='#FFD400', foam=True):
    u = np.asarray(u, float); u = u / (np.linalg.norm(u) + 1e-6); v = np.array([u[1], -u[0]]); at = lambda x, y: np.asarray(p) + (v * x + u * y) * s; R.fill(np.array([at(-.30, -.45), at(.30, -.45), at(.40, .5), at(-.40, .5)]), '#EAF9FF', w=.13 * s, gap=.5, pr=1.1, ov=0)
    if lv > .02: y = -.42 + .84 * lv; h = .30 + .1 * lv; R.fill(np.array([at(-.29, -.42), at(.29, -.42), at(h, y), at(-h, y)]), c, w=.13 * s, gap=.45, pr=1.2, ov=0); R.line([at(-h, y), at(h, y)], .20 * s, '#FFFFFF' if foam else '#9FE3FF', 1.3, jit=.03 * s)
    R.line([at(-.42, .52), at(-.31, -.48), at(.31, -.48), at(.42, .52)], .075 * s, INK, 1.1)
def dish(R, k, p, s, t):
    p = np.asarray(p, float); R.fill(ell(p, .80 * s, .52 * s), '#FFFFFF', w=.16 * s, gap=.5, pr=1.15, ov=0); ring(R, ell(p, .82 * s, .54 * s), .07 * s, INK, 1, .01)
    if k == 0: R.fill(ell(p + [-.08 * s, 0], .52 * s, .20 * s), '#FF7A00', w=.12 * s, gap=.5, pr=1.2); R.fill(p + np.array([(.35, 0), (.68, .22), (.68, -.22)]) * s, '#FF7A00', w=.1 * s, gap=.5, pr=1.2); R.line([p + [-.40 * s, .04 * s], p + [-.39 * s, .04 * s]], .12 * s, INK, 1.3); [R.line([p + [q * s, .14 * s], p + [(q + .06) * s, -.14 * s]], .05 * s, '#C93A00', 1.) for q in (-.2, -.02, .16)]
    elif k == 1: [(R.fill(ell(p + np.array(q) * s, .22 * s, .18 * s), '#FFF3D9', w=.1 * s, gap=.5, pr=1.2), ring(R, ell(p + np.array(q) * s, .22 * s, .18 * s), .05 * s, INK, 1, .01), R.line([p + np.array(q) * s, p + np.array(q) * s + [.01, 0]], .11 * s, '#FF2E63', 1.3)) for q in ((-.28, -.08), (.28, -.08), (0, .14))]
    elif k == 2: [R.line(smooth([p + [q * s, -.18 * s], p + [(q + .1) * s, .05 * s], p + [(q - .02) * s, .24 * s]], 4), .15 * s, ('#00A862', '#7BD100')[j % 2], 1.2) for j, q in enumerate((-.4, -.22, -.04, .14, .32))]
    elif k == 3: R.fill(ell(p, .58 * s, .34 * s), '#FFD400', w=.13 * s, gap=.5, pr=1.2); [R.line([p + np.array(q) * s, p + np.array(q) * s + [.01, 0]], .13 * s, c, 1.3) for q, c in (((-.2, .05), '#FFFFFF'), ((.15, .1), '#00A862'), ((.05, -.12), '#E3182D'))]
    elif k == 4: [(R.fill(p + np.array([(q - .2, -.2), (q + .2, -.2), (q, .28)]) * s, '#FF2E63', w=.1 * s, gap=.5, pr=1.2), R.line([p + [(q - .22) * s, -.22 * s], p + [(q + .22) * s, -.22 * s]], .10 * s, '#00A862', 1.2)) for q in (-.32, .02, .36)]
    else: R.fill(ell(p + [0, .02 * s], .45 * s, .28 * s), '#C46A1A' if False else '#FF5A1F', w=.12 * s, gap=.5, pr=1.2); [R.line([p + [q * .3 * s, .05 * s], p + [q * .62 * s, .28 * s]], .13 * s, '#FFB070', 1.2) for q in (-1, 1)]
def turn(t, qs, d=.24): return sum(out(q, q + d, t, 3) for q in qs)
def _even():
    """圆桌边的座位：让脑袋之间一样宽，两头不挤"""
    g = np.linspace(0, 2 * np.pi, 721); p, d = slot(g, 8.7, 4.75); h = p - d * 1.55; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]); f = lambda q: np.interp(q % L[-1], L, g); a0 = (o1.TH[0] + o1.RHO) % (2 * np.pi); return f(np.interp(a0, g, L) + L[-1] * np.arange(16) / 16)
EVEN = _even()
def drunk(R, t):
    e = t - 90.06; dr = ss(91.3, 92.2, t); k = kick(t, .12); z = .84 * (1 + .035 * k) + .5 * math.exp(-e / .09); s = shake(R, t, .04, z); cam = (s[0] + .25 * dr * math.sin(t * 2.6), s[1] - 1.30 / z + .15 * dr * math.cos(t * 3.1), z, .07 * dr * math.sin(t * 2.2)); bg = page(R, [(89.98, '#00C2B8', .6)], t, cam, '#FFD400'); bk = [q for q, v in K if 90 < q < 93.2 and v > .4]; sp = .42 * turn(t, bk) + .25 * e
    E_ = ell((0, -.05), 5.15, 2.42, n=46); R.fill(E_, '#E3182D', w=.5, gap=.5, pr=1.1, ang=.3, ov=0, seed=.3); R.fill(E_, '#E3182D', w=.42, gap=.55, pr=1., ang=1.6, ov=0, seed=.6); ring(R, E_, .22, '#A80C22', 2, .015); a = np.linspace(0, 6.283, 40); [R.line([(math.cos(q) * 5.1, math.sin(q) * 2.37 - .05), (math.cos(q) * 5.35, math.sin(q) * 2.6 - .35)], .10, '#FFFFFF', 1.) for q in a[20:]]
    R.fill(ell((0, -.05), 3.75, 1.72, n=40), '#FF8FA8', w=.4, gap=.5, pr=1., ang=.8, ov=0); ring(R, ell((0, -.05), 3.75, 1.72, n=40), .09, '#FFFFFF', 1, .01)
    for m in sorted(range(8), key=lambda m: -math.sin(sp + m * math.pi / 4)): q = sp + m * math.pi / 4; dish(R, m % 6, (2.72 * math.cos(q), 1.12 * math.sin(q) - .05), .78, t) if math.sin(q) >= -.2 else None
    a = EVEN + .06 * math.sin(t * 2.2) * dr; p, d = slot(a, 8.7, 4.75); pop = out(0, .16, e, 3); hits = max([math.exp(-((t - q - .06) / .10) ** 2) for q in C13[:3] + [92.45, 92.79]] + [0]); sip = ss(91.34, 91.5, t) * (1 - ss(91.95, 92.1, t)); L = []
    for i in range(16):
        b = math.atan2(d[i, 1], d[i, 0]) + math.pi + .22 * dr * math.sin(t * 5 + i * 1.7); u = P2(b); S = p[i] - u * (1 - pop) * 6 + u * .10 * abs(math.sin((t - T0_) * math.pi / BEAT + i)); P = pose2(S, u, .80, sit(1.))[0]; h = P[CHEST] + (P[HEAD] - P[CHEST]) * .6 + u * (.75 + 1.35 * hits) + np.array([u[1], -u[0]]) * .55; m = P[HEAD] + u * .1; h = h * (1 - sip) + m * sip; P[HR] = h; P[ER] = (P[CHEST] + h) / 2 + np.array([u[1], -u[0]]) * .3; man(R, P, np.zeros((12, 2)), i, AGE[i], .80, 'grin', u if dr < .5 else P2(t * 9 + i), (.8 * hits if i % 2 else .5 * hits) if sip < .5 else .5, .85 * ss(90.7, 91.8, t), 1.1, stool=True, sw=.25 * math.sin(t * 5 + i)); L.append((h, u, i))
    for h, u, i in L: cup(R, h, u * (1 - 1.7 * sip) + np.array([u[1], -u[0]]) * .3 * sip + [0, .35], .62, 1 - .8 * ss(91.4, 91.9, t))
    if hits > .5: [R.line([h + P2(q) * .5, h + P2(q) * (.5 + .5 * hits)], .10, W_, 1.1) for h, u, i in L[::2] for q in np.arange(5) * 1.257 + .3 * i]
    # 他：没座，站在转盘中间，跟菜一起转
    R.fill(ell((0, -.62), 1.05, .50), W_, w=.2, gap=.5, pr=1.15, ov=0); ring(R, ell((0, -.62), 1.07, .52), .08, INK, 1, .01); f = math.cos(sp * 1.0); r = tall(1.); r[:, 0] *= .35 + .65 * abs(f); r[[HL, HR]] = [(-.45, .75), (.45, .75)]; P = pose2((0, .22 + .12 * k), (.12 * dr * math.sin(t * 4), 1), .66, r)[0]; kid(R, P, np.zeros((12, 2)), HSTY, .66, 'flat', (f, .2), 0, 0, 1.3, stool=False, hs=1.15); dress(R, P, 0, 35, .66, 1.15, hero=True)
    for m in range(8): q = sp + m * math.pi / 4; dish(R, m % 6, (2.72 * math.cos(q), 1.12 * math.sin(q) - .05), .78, t) if math.sin(q) < -.2 else None
    SAY(R, 13, t, cam, 90.12); return cam, bg
def weep(R, t):
    """每个人的眼泪，掉进下一个人的杯子"""
    e = t - 92.95; z = .95; s = shake(R, t, .04); cam = (s[0], s[1] - .95, z, 0); bg = page(R, [(92.95, '#FF7A00', -.4)], t, cam, '#00C2B8'); X0 = -2.3 * e - 2.6 * out(0, .5, e, 3) * 0; SPX = 4.7; op = .30 + .70 * max([math.exp(-(t - q) / .30) for q in C14 if t > q] + [0]); pk = [0, 8, -1, 9, 7, 6, 14, 3, 11, 5]
    J = [j for j in range(-1, 9) if abs(X0 + 3.0 + (j - 1) * SPX) < 11]; pos = lambda j: np.array([X0 + 3.0 + (j - 1) * SPX, .15 + .16 * math.sin(t * 9.2 + j * 1.3)]); sc = 1.85; H = {}
    for j in J:
        i = pk[j % 10]; c = pos(j); hd = c + [0, .9]; r = tall(1.); P = pose2(hd - np.array([0, 2.62]) * sc, (.05 * math.sin(t * 5 + j), 1), sc, r)[0]; cu = c + [-1.75, -1.75 + .1 * math.sin(t * 9 + j)]; P[HL] = cu + [.1, -.2]; P[EL] = (P[CHEST] + P[HL]) / 2 + [-.4, -.7]; sty = HSTY if i < 0 else wear(i, AGE[i]); u = P[HEAD] - P[CHEST]; u = u / np.linalg.norm(u); v = np.array([u[1], -u[0]]); w = .085 * sc
        q = np.array([P[CHEST] + v * .30 * sc, P[CHEST] - v * .30 * sc, P[HIP] - v * .5 * sc, P[HIP] + v * .5 * sc]); R.fill(q, sty[0], w=w * 1.35, gap=.5, pr=1.05, ang=1., ov=.02); ring(R, np.vstack([np.linspace(q[a_], q[(a_ + 1) % 4], 5)[:-1] for a_ in range(4)]), w * .8, sty[5], 1, .02); [R.line(smooth([P[CHEST] + v * sg * .25 * sc, P[f], P[g]], 5), w * 2.2, sty[0] if i >= 0 else '#FFFFFF', 1.1) for sg, f, g in ((-1, EL, HL), (1, ER, HR))]; rr = .62 * sc * 1.12; Hc = ell(P[HEAD], rr * (1 - .05 * op), rr * (.95 + .12 * op), u, 32); R.fill(Hc, sty[2], w=w * 1.8, gap=.46, pr=1.05, ov=0); ring(R, Hc, w * 1.05, sty[5], 2, .02); hair(R, P[HEAD], u, rr, sty[4], sty[3], w); bawl(R, P[HEAD], u, rr, sty[2], op, t + j, INK if i >= 0 else '#C80F26'); PP = P.copy(); PP[HEAD] = P[HEAD]; dress(R, P, max(i, 0), AGE[i] if i >= 0 else 35, sc, 1.12, .1 * math.sin(t * 5 + j), hero=i < 0); H[j] = (P[HEAD], cu)
    lv = .15 + .85 * ss(93.1, 95.1, t)
    for j in J:
        cu = H[j][1]; cup(R, cu, (.12 * math.sin(t * 7 + j), 1), 1.5, lv, '#1B49FF', False); R.line([cu + [.55, -.1], cu + [.30, -.25]], .30, '#FFD0A0', 1.2)
        hd = H[j][0]; to = cu + [SPX, .55]; r_ = np.random.default_rng(j + 40)
        for sg in (-.40, .40):                                          # 一股泪，抛出去，落进下一只杯子
            a = hd + np.array([sg * 1.28, .30]); T_ = .74; g = 15.; vx = (to[0] + sg * .3 - a[0]) / T_; vy = (to[1] - a[1] + .5 * g * T_ * T_) / T_
            for m in range(9): q0 = ((t * 1.9 + m / 9 + sg) % 1) * 1.18; u0 = np.linspace(max(q0 - .17, 0), min(q0, 1), 7) * T_; R.line(np.stack([a[0] + vx * u0, a[1] + vy * u0 - .5 * g * u0 * u0], 1) + r_.normal(size=2) * .06, .17 * (.55 + .6 * op), (W_, '#1B49FF', '#7FE0FF')[m % 3], 1.15, taper=.2) if q0 - .17 < 1 else None
        crumbs(R, to, (t * 3 + j * .3) % 1 * .3, .8, '#7FE0FF', j + 5)
    if t > 94.95:                                                       # 满出来了，把整页淹掉
        y = -5.2 + 10.6 * ss(94.95, 95.46, t); x = np.linspace(-9.5, 9.5, 24); top = np.stack([x, y + .35 * np.sin(x * 1.3 + t * 9)], 1); R.fill(np.vstack([top, [(9.5, -6), (-9.5, -6)]]), '#7FE0FF', w=.7, gap=.45, pr=1.1, ang=.1); R.line(top, .3, W_, 1.2)
    SAY(R, 14, t, cam, 92.98); return cam, bg
def press(R, t):
    """每个人按着比自己小的那个人的头"""
    S_ = 1.62; tau = -.25 + .25 * ss(95.44, 95.6, t) + turn(t, C15[1:], .30) + .10 * max(t - 95.6, 0); z = 1.; s = shake(R, t, .045); cam = (s[0], s[1], z, 0); bg = page(R, [(95.40, '#FFE100', .2)], t, cam, '#7FE0FF'); O = np.array([-7.7, -2.10]); hit = lambda d_: sum(math.exp(-(t - q - d_) / .10) for q in C15 if t > q + d_); R.line([(-9, O[1] - .05), (9, O[1] - .05)], .3, '#FF7A00', 1.1, seed=.3); who = [-1, 6, 3, 12, 0, 7, 5, 14, 2, 10, 9, 13]
    ks = [k_ for k_ in range(0, 10) if .06 < S_ ** (k_ - tau) < 9]; HD = {}
    def P_of(k_):
        m = S_ ** (k_ - tau); sq = .10 * hit(.03 * max(3 - (k_ - tau), 0)) + .02 * math.sin(t * 40 + k_); sc = .80 * m; x = O[0] + 3.2 * m; r = tall(1.) if k_ else tall(.35); lo = (1.05 if k_ else .84) * sc; r[:, 1] = np.where(r[:, 1] > .6, .6 + (r[:, 1] - .6) * (1 - 1.1 * sq), r[:, 1]); c = np.array([x, O[1] + lo - sq * .5 * m]); P = pose2(c, (-.16, 1), sc, r)[0]; P[FL, 1] = P[FR, 1] = O[1]; P[KL, 0] -= sq * .8 * m; P[KR, 0] += sq * .8 * m; return P, sc, m
    for k_ in ks: HD[k_] = P_of(k_)
    for k_ in ks[::-1]:
        P, sc, m = HD[k_]
        if k_: Q = HD[k_ - 1][0] if k_ - 1 in HD else P_of(k_ - 1)[0]; q = Q[HEAD] + [.08 * m, .47 * m / S_ + .06 * m]; P[HL] = q; P[EL] = (P[CHEST] + q) / 2 + [-.10 * m, .10 * m]
        P[HR] = P[HIP] + np.array([.55, .15]) * sc; P[ER] = (P[CHEST] + P[HR]) / 2 + [.35 * sc, .1 * sc]; i = who[k_]; lk = (-.8, -.9) if k_ else (.5, .9)
        if k_: man(R, P, np.zeros((12, 2)), i, AGE[i], sc, 'grin', lk, .5 * hit(0) if k_ % 2 else 0, 0, 1.15)
        else: kid(R, P, np.zeros((12, 2)), HSTY, sc, 'flat', lk, 0, 0, 1.35, stool=False, hs=1.1); dress(R, P, 0, 35, sc, 1.1, hero=True)
        if k_ + 1 <= 11:                                                # 按在头上的那只手
            m2 = m * S_; h = P[HEAD] + [.08 * m2, .47 * m + .06 * m2]; sk = wear(who[k_ + 1], 35)[2]
            if k_ + 1 in HD: cu = HD[k_ + 1][0][EL] - h; cu = cu / (np.linalg.norm(cu) + 1e-6); cb = h + [0, .05 * m2] + cu * .20 * m2; R.line([cb, cb + cu * .20 * m2], .34 * m2, INK, 1.25); R.line([cb, cb + cu * .15 * m2], .25 * m2, '#FFFFFF', 1.35)     # 白袖口
            for q in (-.42, -.16, .12, .38): a_, b_ = h + np.array([q * .5, 0]) * m2 * .8, h + np.array([q * 1.0, -.24 - .06 * (abs(q) < .3)]) * m2 * .8; R.line([a_, b_], .225 * m2 * .8, INK, 1.25); R.line([a_, b_], .125 * m2 * .8, sk, 1.3)
            R.fill(ell(h + [0, .05 * m2], .27 * m2, .17 * m2), sk, w=.12 * m2, gap=.5, pr=1.2, ov=0); ring(R, ell(h + [0, .05 * m2], .27 * m2, .17 * m2), .05 * m2, INK, 1, .01)
    SAY(R, 15, t, cam, 95.44); return cam, bg
def bones(R, P, s, u):
    w = .085 * s; sm = lambda *i: smooth([P[j] for j in i], 5); r = .62 * s * 1.08; v = np.array([u[1], -u[0]]); at = lambda x, y: P[HEAD] + (v * x + u * y) * r
    for g in ((HIP, KL, FL), (HIP, KR, FR), (CHEST, EL, HL), (CHEST, ER, HR), (CHEST, HIP)): R.line(sm(*g), w * 5.2, INK, 1.2)
    R.fill(np.array([P[CHEST] + v * .32 * s, P[CHEST] - v * .32 * s, P[HIP] - v * .4 * s, P[HIP] + v * .4 * s]), INK, w=w * 2, gap=.5, pr=1.2)
    for g in ((HIP, KL, FL), (HIP, KR, FR), (CHEST, EL, HL), (CHEST, ER, HR), (CHEST, HIP)): R.line(sm(*g), w * 1.5, W_, 1.3); [R.line([P[j], P[j] + [.01, 0]], w * 2.8, W_, 1.3) for j in g[1:]]
    for q in (.2, .45, .7): c = P[HIP] + (P[CHEST] - P[HIP]) * (q + .25); R.line(smooth([c - v * .30 * s - u * .08 * s, c + u * .05 * s, c + v * .30 * s - u * .08 * s], 4), w * 1.2, W_, 1.3)
    R.fill(ell(P[HEAD], r * 1.08, r * 1.05, u), INK, w=w * 2.4, gap=.45, pr=1.2, ov=0); R.fill(ell(P[HEAD], r * .85, r * .85, u), W_, w=w * 2, gap=.45, pr=1.3, ov=0)
    for x in (-.36, .36): R.fill(ell(at(x, .10), r * .24, r * .27, u, 12), INK, w=w * 1.4, gap=.45, pr=1.3, ov=0)
    R.line([at(-.45, -.48), at(.45, -.48)], w * 1.2, INK, 1.2); [R.line([at(x, -.34), at(x, -.62)], w * .9, INK, 1.2) for x in (-.3, -.1, .1, .3)]
def bolt(R, A, t, a=.32, w=.16):
    r_ = np.random.default_rng(int(t * 30)); Q = [np.asarray(A[0], float)]
    for p, q in zip(A[:-1], A[1:]):
        p, q = np.asarray(p, float), np.asarray(q, float); n = max(int(np.linalg.norm(q - p) / .42), 2); d = (q - p) / (np.linalg.norm(q - p) + 1e-6); n_ = np.array([-d[1], d[0]]); Q += [p + (q - p) * k_ / n + n_ * a * (1 if k_ % 2 else -1) * r_.uniform(.5, 1.2) * (k_ < n) for k_ in range(1, n + 1)]
    Q = np.array(Q); R.line(Q, w * 1.9, '#FF7A00', 1.2); R.line(Q, w * 1.1, '#FFF200', 1.3, h=1.3); R.line(Q, w * .4, W_, 1.3)
def jolt(R, t):
    """手拉手过电。他一伸手，一圈人全炸成他的头发"""
    e = t - 98.24; on = C16[3]; H_ = C16 + [100.55, 100.89]; j = max([math.exp(-(t - q) / .16) for q in H_ if t > q] + [0]); z = .70 * (1 + .05 * j); s = shake(R, t, .04, z) + np.random.default_rng(int(t * 60)).normal(size=2) * .10 * j; cam = (s[0], s[1] - 1.22 / z, z, .015 * math.sin(t * 60) * j); lh = t - max([q for q in H_ if q <= t] + [-9]); fl = lh < .10 or .16 < lh < .24; bg = page(R, [(98.22, '#8E2BFF', .5)], t, cam, '#FFE100')
    if any(0 <= t - q < .13 for q in (C16[3], C16[4], 100.89)): flood(R, '#FFE100', 1, .3, w=1.5, pr=1., cam=cam)
    a = o1.TH + o1.RHO; p, d = slot(a, 7.3, 2.0); sc = .86; pop = out(0, .2, e, 3); PP = []; w_ = (t * 9) % 6.283
    for i in range(16): P = pose2(p[i] + d[i] * (.32 * j + (1 - pop) * 7), d[i], sc, tall(1.))[0]; PP.append(P + np.random.default_rng(int(t * 60) * 16 + i).normal(size=(12, 2)) * .07 * j)
    for i in range(16): q = (PP[i][CHEST] + PP[(i + 1) % 16][CHEST]) / 2 + d[i] * -.45; PP[i][HR if False else HL] = q; PP[(i + 1) % 16][HR] = q
    for i in range(16): P = PP[i]; P[EL] = (P[CHEST] + P[HL]) / 2 - d[i] * .12; P[ER] = (P[CHEST] + P[HR]) / 2 - d[i] * .12
    lit = lambda i: t > on or any(0 < t - q < .30 and True for q in C16[:3]); red_ = t > on; order = np.argsort(-p[:, 1])
    for i in order:
        P = PP[i]; u = P[HEAD] - P[CHEST]; u = u / np.linalg.norm(u)
        if fl and lit(i): hair(R, P[HEAD], u, .62 * sc * 1.25, 0, '#FFE100' if not red_ else RED, .12, u * .5); bones(R, P, sc, u)
        else:
            sty = wear(i, AGE[i]); sty = (*sty[:3], RED, 0, sty[5]) if red_ else sty; V = np.zeros((12, 2)); kid(R, P, V, sty, sc, 'grin', -d[i] if t < on else P2(t * 20 + i), .8 * j if j > .3 else 0, 0, 1.1 + .5 * j, stool=False, hs=1.08); dress(R, P, i, AGE[i], sc, 1.08, .3 * math.sin(t * 30 + i) * j); hair(R, P[HEAD], u, .62 * sc * (1.10 + .35 * j), 0, RED, .13, u * .9 * j) if red_ else None
    reach = out(on - .16, on, t, 3); r = tall(1.); P = pose2((0, -.45), (.05 * math.sin(t * 30) * j, 1), .78, r)[0]; kL, kR = min(range(16), key=lambda i: np.linalg.norm(PP[i][HL] - [-6.8, .1])), min(range(16), key=lambda i: np.linalg.norm(PP[i][HL] - [6.8, .1])); tg = [PP[kL][HL], PP[kR][HL]]; P[HL], P[HR] = P[HL] * (1 - reach) + tg[0] * reach, P[HR] * (1 - reach) + tg[1] * reach; P[EL], P[ER] = (P[CHEST] + P[HL]) / 2 + [0, .15], (P[CHEST] + P[HR]) / 2 + [0, .15]
    if fl and red_: hair(R, P[HEAD], (0, 1), .62 * .78 * 1.3, 0, RED, .13, (0, .5)); bones(R, P, .78, np.array([0, 1.]))
    else: kid(R, P, np.zeros((12, 2)), HSTY, .78, 'flat' if t < on else 'scream', (math.sin(t * 5), .2), .7 * j * red_, 0, 1.25 + .4 * j * red_, stool=False, hs=1.12); hair(R, P[HEAD], (0, 1), .62 * .78 * (1.12 + .4 * j), 0, RED, .12, (0, .8 * j)) if red_ else None; dress(R, P, 0, 35, .78, 1.12, hero=True)
    if j > .12 and t > C16[0]:
        n = 16 if red_ else int(16 * min((t - max(q for q in C16 if q <= t)) / .2, 1)); L = [PP[i % 16][HL] for i in range(n + 1)]
        if len(L) > 1: bolt(R, L, t, .30, .15 * (.5 + j))
        if red_: bolt(R, [P[HL], P[EL], P[CHEST], P[ER], P[HR]], t + 7, .22, .13 * (.5 + j))
    SAY(R, 16, t, cam, 98.28, 100.98); return cam, bg
# ---------------- 时间：扫堂绳 101.2–111.8 ----------------
def _th():
    """指针走了多少弧度：先一拍一格，中间两圈是一把扫过去"""
    g = np.arange(101., 112.4, 1 / 240); a = np.zeros(len(g))
    for q in np.arange(HB + 20 * 4 * BEAT, 112, BEAT):
        if 102.7 < q < 104.75 or 107.95 < q < 110.2: a += .5236 * np.clip((g - q) / .10, 0, 1)
    f = lambda t0, t1, v: v * np.clip((g - t0) / (t1 - t0), 0, 1); return g, a + f(104.90, 106.05, 6.6) + f(106.05, 107.9, 1.6) + f(110.36, 111.42, 6.6) + f(111.42, 111.75, 6.0)
_G, _A = _th(); TT_ = lambda t: float(np.interp(t, _G, _A)); AX2, BX2 = 4.5, 2.75
def passed(i, t0, t1, a0):
    """指针在 t0–t1 之间什么时候扫过第 i 个人"""
    w = (math.pi / 2 - o1.TH[i] - a0) % (2 * math.pi) + a0; return float(np.interp(w, _A, _G)) if w <= TT_(t1) else 1e9
QB = [passed(i, 104.9, 106.05, TT_(104.9)) for i in range(16)]; QO = [passed(i, 110.36, 111.42, TT_(110.36)) for i in range(16)]; QX = [passed(i, 111.42, 111.75, TT_(111.42)) for i in range(16)]
def baby(R, P, V, i, s, look, gape):
    kid(R, P, V, (W_, W_, STY[i][2], INK, 3, INK), s, 'flat', look, gape, .6, 1.25, stool=False, hs=1.45); u = P[HEAD] - P[CHEST]; u = u / (np.linalg.norm(u) + 1e-6); v = np.array([u[1], -u[0]]); r = .62 * s * 1.45; m = P[HEAD] - u * .46 * r
    R.fill(np.array([P[HIP] + v * .42 * s + u * .22 * s, P[HIP] - v * .42 * s + u * .22 * s, P[HIP] - v * .25 * s - u * .25 * s, P[HIP] + v * .25 * s - u * .25 * s]), W_, w=.12 * s, gap=.5, pr=1.2)
    if gape < .3: R.line(ell(m, .20 * r, .15 * r, u, 12), .12 * s, STY[i][0], 1.3); R.line([m, m + [.01, 0]], .16 * s, '#FFE100', 1.3)
def clock(R, t):
    e = t - 101.2; k = kick(t, .1); z = .80 * (1 + .03 * k) + .4 * math.exp(-e / .08); bl = t > 111.42; s = shake(R, t, .04 + .06 * bl, z); cam = (s[0], s[1], z, 0); bg = page(R, [(101.14, '#2FC4FF', -.5), (106.62, '#8EE000', .7), (110.30, '#FF5FA8', -.3)], t, cam, '#8E2BFF'); th = TT_(t); A = math.pi / 2 - th; pop = out(102.6, 102.85, t, 3)
    E_ = ell((0, 0), 4.35 * pop, 2.62 * pop, n=46)
    if pop > .02:
        R.fill(E_, '#FFFDF6', w=.55, gap=.5, pr=1.1, ang=.5, ov=0, seed=.3); R.fill(E_, '#FFFDF6', w=.5, gap=.6, pr=1., ang=1.9, ov=0, seed=.6); ring(R, E_, .22, INK, 2, .015)
        for h in range(12): a = h * math.pi / 6; q = np.array([math.cos(a) * 4.35, math.sin(a) * 2.62]) * pop; R.line([q * .93, q * (.80 if h % 3 == 0 else .86)], .24 if h % 3 == 0 else .14, INK, 1.2)
    # 字写在钟面上：时 间 / 起 点 / 时 间 / 终 点
    gone = lambda q: min(max((t - q) / .10, 0), 1); dl = -.07 * math.sin(t * 9)
    def big(li, j, x, c, u, off):
        q = C(li)[j]
        if q - .02 < t < off: k_ = t - q; han(R, CH(li)[j][0], x, -.05, 3.3 * (1 + .35 * math.exp(-max(k_ - .1, 0) / .06) * (k_ > .1)), min((k_ + .02) / .15, 1), c, u, rot=.05 * math.sin(j * 3 + t * 5), w=.145, uw=.21)
    C = lambda li: [c[1] for c in CH(li)]; pg, R.bg = R.bg, '#FFFDF6'
    for li, j0, c, u, off in ((17, 3, RED, None, 104.86), (18, 3, '#00A862', None, 106.70), (19, 3, RED, None, 110.32), (20, 3, INK, None, 111.80)): big(li, j0, -2.35, c, u, off); big(li, j0 + 1, 2.35, c, u, off)
    R.bg = pg; pp, d = slot(o1.TH, AX2 + .55, BX2 + .45); PT = C17[:3] + C19[:3]; blame_ = [q for q in PT if q <= t]
    drawn = sorted(range(16), key=lambda i: -pp[i, 1]); arms = []
    for i in drawn:
        da = (math.pi / 2 - o1.TH[i] - th + math.pi) % (2 * math.pi) - math.pi; near = math.exp(-(da / .30) ** 2) * (t > 102.7); u = d[i]; state = 'old' if t > QO[i] else 'baby' if QB[i] < t < 106.74 + .02 * i else 'man'; sc = .72; age_ = 72 if state == 'old' else AGE[i]; kq = t - QX[i]
        if kq > 0: S = pp[i] + u * (3 + 26 * kq) * min(kq * 12, 1); u = P2(math.atan2(u[1], u[0]) + 14 * kq)
        else: S = pp[i] + u * (.75 * near + .10 * abs(math.sin((t - T0_) * math.pi / BEAT + i * .5)))
        if kq > .8: continue
        seat(R, pp[i], d[i], .72, .062) if (bl or t > 110.3) else None
        g = 1.; tr = [QB[i], 106.74 + .02 * i, QO[i]]; q0 = max([q for q in tr if q <= t] + [-9]); sz = 1 + .45 * math.exp(-(t - q0) / .07) * math.cos((t - q0) * 24) * (t - q0 < .6); lean = .10 * math.sin(t * 6 + i); b = math.atan2(u[1], u[0]) + lean * (kq <= 0); u2 = P2(b); V = np.zeros((12, 2)); lk = P2(A) if t > 102.7 else -d[i]
        if state == 'baby': P = pose2(S, u2, .70 * sz, REST)[0]; P[[HL, HR]] += np.random.default_rng(int(t * 14) * 16 + i).normal(size=(2, 2)) * .10; baby(R, P, V, i, .70 * sz, lk, .9 * near + (.6 if (i + int(t / BEAT)) % 4 == 0 else 0)); continue
        r = tall(1.); st = math.sin(t * 11 + i) * .25; r[[KL, KR], 1] += [max(st, 0), max(-st, 0)]
        if state == 'old': r[HEAD] = [.35, 2.3]; r[CHEST] = [.18, 1.6]
        P = pose2(S, u2, sc * sz, r)[0]; hot = kq <= 0 and state == 'man' and ((101.2 < t < 102.75) or (106.7 < t < 107.95))
        if hot:
            G = [q for m, q in enumerate(C17[:3] if t < 104 else C19[:3]) if m == i % 3][0]; x = out(G, G + .12, t, 3)
            if x > 0: a0 = P[CHEST]; to = P2(math.atan2(-a0[1], -a0[0])) ; arms.append((a0, a0 + (-a0 + P2(i * 1.7) * .75 + [0, .35]) * x, i)); P[HR] = P[CHEST] - u2 * .1; P[ER] = P[CHEST]
        man(R, P, V, i, age_, sc * sz, 'grin' if state == 'man' and kq <= 0 else 'scream' if kq > 0 else 'flat', lk, .8 if kq > 0 else (.7 * near + (.45 * snare(t, .15) if i % 2 else .45 * kick(t, .15)) * (state == 'man')), 0, 1.1 + .4 * (kq > 0) + .3 * near, sw=.3 * math.sin(t * 7 + i))
        if state == 'old' and kq <= 0: v = np.array([u2[1], -u2[0]]); h = P[HL]; R.line(smooth([h - u2 * 1.0, h, h + u2 * .28, h + u2 * .33 - v * .22, h + u2 * .12 - v * .30], 4), .10, '#FF7A00', 1.2)
    # 他：指针。右手那根红线一直够到圈外
    h = P2(A); r = tall(1.); P = pose2((0, -.35), (h[0] * .10, 1), .74, r)[0]; tk = max([math.exp(-(t - q) / .05) for q in _G[::1][:0]] + [0]); on = t > 102.72; dz = ss(104.9, 105.1, t) * (1 - ss(106.1, 106.4, t)) + ss(110.36, 110.6, t)
    if on: P[HR] = P[CHEST] + h * [1.05, .85]; P[ER] = P[CHEST] + h * [.5, .42]; h2 = P2(math.pi / 2 - th / 12 - 2.2); P[HL] = P[CHEST] + h2 * .72; P[EL] = P[CHEST] + h2 * .36
    else: P[[HL, HR]] = P[HEAD] + np.array([[-.55, .1], [.55, .1]]); P[[EL, ER]] = P[CHEST] + np.array([[-.6, .1], [.6, .1]])
    if on:                                                              # 线甩得越快，越往后弯
        sp = (TT_(t + .01) - TT_(t - .01)) / .02; u = np.linspace(0, 1, 34); a = A + np.minimum(sp, 9) * .085 * u ** 1.5 + .03 * np.sin(u * 14 - t * 30) * u; R0 = u * 1.; q = np.stack([P[HR][0] * (1 - u) + np.cos(a) * 6.1 * u, P[HR][1] * (1 - u) + np.sin(a) * 4.0 * u], 1)
        for m in (3, 2, 1):
            a2 = a + sp * .013 * m
            if sp > 2: R.line(np.stack([P[HR][0] * (1 - u) + np.cos(a2) * 6.1 * u, P[HR][1] * (1 - u) + np.sin(a2) * 4.0 * u], 1), .12, '#FF8E9A', .6, taper=.1)
        R.line(q, .20, RED, 1.3, seed=.31, h=1.4)
    kid(R, P, np.zeros((12, 2)), HSTY, .74, 'flat' if not bl else 'scream', tuple(h) if on else (math.sin(t * 9), 0), .7 * bl, 0, 1.3, stool=False, hs=1.12); dress(R, P, 0, 35, .74, 1.12, hero=True)
    for a, b, i in arms: arm(R, a, b - (b - a) / (np.linalg.norm(b - a) + 1e-6) * .3, wear(i, AGE[i])[0], wear(i, 30)[2], .20, True, t)
    say(R, 17, t, [(-7.0, 2.7, 2.1, W_, RED, -.08), (-7.0, .1, 2.1, W_, RED, .06), (-7.0, -2.6, 2.1, W_, RED, -.05)], cam, off=104.55); say(R, 18, t, [(7.0, 2.7, 2.1, W_, RED, .08), (7.0, .1, 2.1, W_, RED, -.06), (7.0, -2.6, 2.1, W_, RED, .05)], cam, off=106.5); say(R, 19, t, [(-7.0, 2.7, 2.1, W_, RED, -.08), (-7.0, .1, 2.1, W_, RED, .06), (-7.0, -2.6, 2.1, W_, RED, -.05)], cam, off=109.95); say(R, 20, t, [(7.0, 2.7, 2.1, W_, RED, .08), (7.0, .1, 2.1, W_, RED, -.06), (7.0, -2.6, 2.1, W_, RED, .05)], cam)
    return cam, bg
SC4 = [(73.62, rope), (90.0, drunk), (92.95, weep), (95.40, press), (98.22, jolt), (101.14, clock)]
