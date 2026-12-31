# -*- coding: utf-8 -*-
"""somebody made of strokes, who moves as people move (folk.Moves), with whatever head you like; and arms with hands that can do things"""
import json; from ink import *; import folk
from folk import HIPS, SPINE, CHEST, NECK, HEAD, CROWN, LSH, LEL, LWR, LHA, RSH, REL, RWR, RHA, LHI, LKN, LAN, LTO, RHI, RKN, RAN, RTO
B_ = json.load(open(os.path.join(DATA, 'b_bone.json'))); REST = np.array([B_['rest'][k] for k in ('hips', 'spine', 'chest', 'neck', 'head', 'crown', 'lsh', 'lel', 'lwr', 'lha', 'rsh', 'rel', 'rwr', 'rha', 'lhi', 'lkn', 'lan', 'lto', 'rhi', 'rkn', 'ran', 'rto')], F); REST[CHEST] = (REST[LSH] + REST[RSH]) / 2
HB = [HIPS, SPINE, CHEST, NECK, HEAD, LSH, LEL, LWR, RSH, REL, RWR, LHI, LKN, LAN, RHI, RKN, RAN]; TB = [SPINE, CHEST, NECK, HEAD, CROWN, LEL, LWR, LHA, REL, RWR, RHA, LKN, LAN, LTO, RKN, RAN, RTO]; UP = {5: 2, 6: 5, 7: 6, 8: 2, 9: 8, 10: 9, 11: 0, 12: 11, 13: 12, 14: 0, 15: 14, 16: 15}
_b = {}
def load(n):
    if n not in _b: z = np.load(os.path.join(DATA, f'b_{n}.npz')); _b[n] = {k: z[k] for k in z.files}
    return _b[n]
def fr(up, side):
    """frames from an axis and something to the side of it"""
    y = nz(up); x = nz(side - y * dot(side, y)[..., None]); return np.stack([x, y, np.cross(x, y)], -1)
def least(a, b):
    """the least turn that brings a to b"""
    a, b = nz(a), nz(b); v = np.cross(a, b); c = np.clip(dot(a, b), -.9999, 1)[..., None, None]; O = 0 * v[..., 0]; K = np.stack([np.stack([O, -v[..., 2], v[..., 1]], -1), np.stack([v[..., 2], O, -v[..., 0]], -1), np.stack([-v[..., 1], v[..., 0], O], -1)], -2); return np.eye(3, dtype=F) + K + K @ K / (1 + c)
def bones(J, L):
    """how every bone is turned (N,17,3,3)"""
    J = np.asarray(J, F).reshape(-1, 22, 3); L = np.broadcast_to(np.asarray(L, F), (len(J), 3)); n = len(J); R = np.zeros((n, 17, 3, 3), F); r = REST[None]; hip = lambda q: q[:, LHI] - q[:, RHI]; sh = lambda q: q[:, LSH] - q[:, RSH]; z = np.array([[0, 0, 1.]], F)
    f = lambda q, l: [fr(q[:, SPINE] - q[:, HIPS], hip(q)), fr(q[:, CHEST] - q[:, SPINE], hip(q) + sh(q)), fr(q[:, CHEST] - q[:, SPINE], sh(q)), fr(q[:, HEAD] - q[:, NECK], sh(q)), fr(q[:, CROWN] - q[:, HEAD], np.cross(q[:, CROWN] - q[:, HEAD], l))]
    for i, (a, b) in enumerate(zip(f(J, L), f(r, z))): R[:, i] = a @ np.swapaxes(b, 1, 2)
    for i in range(5, 17): p = R[:, UP[i]]; d = REST[TB[i]] - REST[HB[i]]; R[:, i] = least(np.einsum('nij,j->ni', p, d), J[:, TB[i]] - J[:, HB[i]]) @ p
    return R
class Man:
    def __init__(s, lod='man'): s.z = load(lod); s.a = REST[HB]; d = REST[TB] - REST[HB]; s.l = np.linalg.norm(d, axis=1); s.d = d / s.l[:, None]; s.top = s.z['S'][:, 2]
    def __call__(s, J, L=(0, 0, 1.), size=1., C=None, light=(-.5, .65, .6), jit=.10, streak=.22, k=1.15, seed=0, fat=1., head=None, hs=1., hC=None, spice=None, much=0., h=.32, g=.17, keep=None, slim=1., lift=0., part=None, e=0., hup=.0, hk=None, hR=None, lvl=9):
        """J (22,3) or (N,22,3) in the world, size: how tall. C: paints from shade to light, or one such row for each of them. head: None his own, '' none, or the name of any scanned thing (or a list, one for each), hs: how big; hC its paints; slim: thickness of the body; part: which bones only"""
        J = np.asarray(J, F).reshape(-1, 22, 3); N_ = len(J); sz = np.broadcast_to(np.asarray(size, F), (N_,)); L = np.broadcast_to(np.asarray(L, F), (N_, 3)); R = bones(J, L); z = s.z; o = J[:, HB]; ln = np.linalg.norm(J[:, TB] - o, axis=2) / s.l; ln[:, 4] = sz; ln[:, 13] = ln[:, 16] = sz; dd = s.d[:, :, None] * s.d[:, None]; M = (np.eye(3, dtype=F)[None, None] - dd[None]) * (sz * slim)[:, None, None, None] + dd[None] * ln[:, :, None, None]; M[:, 4] = np.eye(3) * sz[:, None, None]; M = R @ M; O = []
        for i in range(N_):
            hd = head[i % len(head)] if isinstance(head, (list, tuple)) else head; own = hd is None; m = np.ones(len(z['P']), bool) if own else s.top[:, 4] < .5
            if lvl < 9: m &= z['lvl'] <= lvl
            if part is not None: m &= z['S'][:, 2, list(part)].sum(1) > .5
            Q, W, NN = z['P'][m], z['S'][m], z['N'][m]; q = np.einsum('nmb,nmbi->nmi', W, np.einsum('bij,nmbj->nmbi', M[i], Q[:, :, None] - s.a) + o[i]); u = nz(np.einsum('nmb,nmbi->nmi', W, np.einsum('bij,nmj->nmbi', R[i], NN))); Ci = np.asarray(C[i % len(C)] if np.ndim(C[0]) > 1 else C, F); r = np.random.default_rng([seed, i]); n = len(q); v = shade(u[:, 2], z['ao'][m], z['cav'][m], light, k) + r.normal(size=n) * jit; a = ramp(Ci, v); b = ramp(Ci, v + r.normal(size=n) * streak)
            if spice is not None: j = r.random(n) < much; S_ = np.atleast_2d(spice); a[j] = S_[r.integers(len(S_), size=j.sum())]; j = r.random(n) < much * 2; b[j] = S_[r.integers(len(S_), size=j.sum())]
            O.append(ink(q, u, z['w'][m] * 1.25 * fat * float(sz[i]) * (.5 + .5 * slim), h=h * r.uniform(.7, 1.3, n), a=a, b=b, seed=seed * 7 + i, g=g, e=e))
            if hd:
                Rh = R[i, 4] if hR is None else R[i, 4] @ np.asarray(hR, F); up = R[i, 4][:, 1]; hsz = (hs[i % len(hs)] if isinstance(hs, (list, tuple)) else hs) * .24 * float(sz[i]); at = J[i, HEAD] + up * (hup * float(sz[i]) + hsz * .10); Cq = hC if hC is not None else Ci; Cq = np.asarray(Cq[i % len(Cq)] if np.ndim(Cq[0]) > 1 else Cq, F); O.append(statue(hd, Cq, light, R=Rh, t=at, s=hsz, seed=seed + i, spice=spice, much=much, g=g, e=e, lvl=lvl, **(hk or {})))
        return cat(*O) if O else None
_mv = [None]
def moves():
    if _mv[0] is None: _mv[0] = folk.Moves()
    return _mv[0]
def act(clip, t, at=(0, 0, 0), size=1., yaw=0., pitch=0., roll=0., pivot=HIPS, walk=False, flip=None, R=None):
    """(J, L) of people doing something, t seconds into it"""
    m = moves(); c = m.ids(clip if isinstance(clip, (list, tuple)) else [clip]); return folk.place(m.at(c, t, flip), at, size, yaw, pitch, roll, pivot, R=R, walk=walk)
def chin_up(J, fwd, size=1., up=.075, out=.055):
    """his head stands upright, whatever the rest of him does: for heads that have to be seen"""
    J = np.array(J, F); f = nz(np.asarray(fwd, F)); J[:, HEAD] = J[:, NECK] + (np.array([0, up, 0], F) + f * out) * size; J[:, CROWN] = J[:, HEAD] + np.array([0, .07, 0], F) * size; return J
# ---- arms and hands
A_ = B_['arm']; aS, aE, aW = [np.array(A_[k], F) for k in ('sh', 'el', 'wr')]; FG = np.array(A_['fingers'], F); KN = np.array(A_['kn'], F); PALM = nz(np.cross(KN[3] - aW, KN[0] - aW)); FDIR = nz(KN[1] - aW)      # PALM points out of the palm or out of the back: set right below
if dot(PALM, np.array([0, -1., 0])) < 0: PALM = -PALM
LU, LF, LH = np.linalg.norm(aE - aS), np.linalg.norm(aW - aE), np.linalg.norm(FG[2, 3] - aW)
def curl(th=0, i=0, m=0, r=0, p=0, s=0., t2=None):
    """how far every finger is bent, 0 straight .. 1 closed; s: how far spread"""
    o = np.zeros((5, 4), F); o[0] = (th * 25, th * 40, th * 55, 0)
    for k, x in enumerate((i, m, r, p)): o[k + 1] = (x * 78, x * 95, x * 62, (1.5 - k) * -9 * s)
    if t2 is not None: o[0, 3] = t2
    return o
HAND = dict(open=curl(0, .04, .02, .04, .08, .6), flat=curl(.1, .02, .0, .0, .02, 0), fist=curl(1, 1, 1, 1, 1), one=curl(1, 0, 1, 1, 1), two=curl(1, .0, .0, 1, 1, 1.3), three=curl(1, .0, .0, .02, 1, 1.), horns=curl(.9, 0, 1, 1, 0, .3), grip=curl(.5, .52, .50, .50, .54), claw=curl(.2, .34, .30, .32, .38, 1.4), ok=curl(.75, .52, .10, .06, .04, .8), limp=curl(.2, .22, .26, .30, .34, .2), finger=curl(.9, 1, 0, 1, 1), pray=curl(.05, .02, 0, .02, .05, .1), pinch=curl(.65, .5, .55, .75, .85))
def ax(v, a): v = nz(np.asarray(v, F)) * F(a); return axis(v)[0]
def arm(S, H, pole=(0, -1, 0), fdir=None, palm=(0, 0, 1), hand='open', size=1., C=None, light=(-.5, .65, .6), flip=False, seed=0, jit=.10, streak=.22, k=1.15, fat=1., h=.32, g=.17, only=None, lvl=9, e=0., spice=None, much=0., spin=0.):
    """from the shoulder S to the wrist H (as far as it reaches), elbow towards pole; fingers along fdir, palm facing palm. size: 1 as for somebody one unit tall. flip: the other hand. only='hand': no arm. gives (bundle, frame of the hand: middle of the palm, R with x across, y along the fingers, z out of the palm)"""
    z = load('arm'); S, H, pole = [np.asarray(v, F) for v in (S, H, pole)]; mir = np.array([-1, 1, 1], F) if flip else np.ones(3, F); lu, lf = LU * size, LF * size; d = H - S; D = np.linalg.norm(d); u = d / (D + 1e-9); D = min(D, (lu + lf) * .999); x = (D * D + lu * lu - lf * lf) / (2 * D); y = math.sqrt(max(lu * lu - x * x, 0)); q = pole - u * dot(pole, u); q = q / (np.linalg.norm(q) + 1e-9); E = S + u * x + q * y; H = S + u * D; hd = HAND[hand] if isinstance(hand, str) else np.asarray(hand, F); fdir = nz(H - E) if fdir is None else nz(np.asarray(fdir, F)); palm = np.asarray(palm, F)
    m = lambda v: v * mir; hin = lambda a, b, c: np.cross(b - a, c - b); rS, rE, rW = m(aS), m(aE), m(aW); n0 = hin(rS, rE, rW); n1 = hin(S, E, H); n1 = np.cross(q, u) * -1 if np.linalg.norm(n1) < 1e-4 * size * size else n1; f1 = lambda up, sd: fr(np.asarray(up, F), np.asarray(sd, F)); Ru = f1(E - S, n1) @ f1(rE - rS, n0).T; Rf = f1(H - E, n1) @ f1(rW - rE, n0).T; Rh = f1(fdir, np.cross(fdir, palm)) @ f1(m(FDIR), np.cross(m(FDIR), m(PALM))).T
    if spin: Rh = Rh @ ax(m(FDIR), spin)
    R = np.zeros((18, 3, 3), F); o = np.zeros((18, 3), F); a = np.zeros((18, 3), F); R[0], R[1], R[2] = Ru, Rf, Rh; a[0], a[1], a[2] = rS, rE, rW; o[0], o[1], o[2] = S, E, H; pn = m(PALM); W = H
    for f in range(5):
        G = m(FG[f]); Rk = Rh; at = W + Rh @ (G[0] - rW) * size; fd = nz(G[3] - G[0]); hx = nz(np.cross(fd, pn)) if f else nz(np.cross(fd, nz(m(KN[3]) - m(KN[0])) * .7 + pn * .7)); Rk = Rk @ ax(pn, math.radians(hd[f, 3]) * (-1 if flip else 1)) if hd[f, 3] else Rk
        for j in range(3): Rk = Rk @ ax(hx, math.radians(hd[f, j])); i = 3 + f * 3 + j; R[i], o[i], a[i] = Rk, at, G[j]; at = at + Rk @ (G[j + 1] - G[j]) * size
    P, N, Sk = z['P'] * mir, z['N'] * mir, z['S']; M = R * F(size); sc = np.ones(18, F); Q = np.einsum('nmb,nmbi->nmi', Sk, np.einsum('bij,nmbj->nmbi', M, P[:, :, None] - a) + o); U = nz(np.einsum('nmb,nmbi->nmi', Sk, np.einsum('bij,nmj->nmbi', R, N))); r = np.random.default_rng(seed); n = len(Q); v = shade(U[:, 2], z['ao'], z['cav'], light, k) + r.normal(size=n) * jit; A, B = ramp(C, v), ramp(C, v + r.normal(size=n) * streak)
    if spice is not None: j = r.random(n) < much; S_ = np.atleast_2d(spice); A[j] = S_[r.integers(len(S_), size=j.sum())]; j = r.random(n) < much * 2; B[j] = S_[r.integers(len(S_), size=j.sum())]
    K = ink(Q, U, z['w'] * 1.25 * fat * size, h=h * r.uniform(.7, 1.3, n), a=A, b=B, seed=seed, g=g, e=e); k_ = z['lvl'] <= lvl
    if only == 'hand': k_ &= Sk[:, 2, 2:].sum(1) > .5
    if only == 'fore': k_ &= Sk[:, 2, 1:].sum(1) > .5
    z_ = nz(Rh @ pn); y_ = nz(Rh @ m(FDIR)); return pick(K, k_), (W + Rh @ (m(KN[1]) - rW) * size * .9 + z_ * .018 * size, np.stack([np.cross(y_, z_), y_, z_], 1))
