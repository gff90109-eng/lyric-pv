# -*- coding: utf-8 -*-
"""示例歌：38 秒，全是代码合成的，词也是现编的，随便用。python make_song.py 会写出 song/song.wav 和旁边的 示例歌词.lrc、示例歌词.txt"""
import os, wave, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; BPM = 128.; B = 60 / BPM; T0 = .25; DUR = 38.4; N = int(DUR * SR); HERE = os.path.dirname(os.path.abspath(__file__)); R = np.random.default_rng(1)
at = lambda bar, beat=0.: T0 + (bar * 4 + beat) * B
LINES = [('都站好', [(0, 0), (0, 1), (0, 2)]), ('别回头', [(1, 0), (1, 1), (1, 2)]), ('醒', [(2, 0)]), ('风把脸吹走', [(6, 0), (6, 1), (6, 2), (7, 0), (7, 1.5)]), ('满桌的菜', [(8, 0), (8, 1), (8, 2), (8, 3)]), ('谁在吃谁', [(9, 0), (9, .5), (9, 1), (9, 2)]),
         ('墙外是什么', [(11, 0), (11, 2), (12, 0), (12, 1), (12, 2)]), ('原来是海', [(15, 2), (15, 3), (16, 0), (16, 2)]), ('一圈又一圈', [(17, 0), (17, 2), (18, 0), (18, 1), (18, 2)])]
TUNE = [(64, 67, 71), (67, 66, 64), (76,), (71, 69, 67, 66, 64), (64, 64, 67, 69), (71, 71, 69, 67), (64, 66, 67, 69, 71), (76, 74, 71, 79), (76, 74, 71, 74, 76)]
CHORD = [40, 40, 36, 36, 40, 43, 45, 36, 40, 36, 40, 40, 42, 43, 36, 43, 38, 40, 36, 40]      # 每小节的根音
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output='sos'), x); hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12); tt = lambda d: np.arange(int(d * SR)) / SR
def put(buf, t, x, g=1.):
    i = int(round(t * SR)); x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def saw(f, t, ph=0.):
    """锯齿波，没有毛边"""
    o = 0 * t
    for k in range(1, int(min(40, 9000 / np.max(f))) + 1): o = o + np.sin(6.28318 * k * (f * t + ph)) / k
    return o * .6
def kick(v=1.): t = tt(.32); f = 46 + 150 * np.exp(-t / .022); return v * (np.sin(6.283 * np.cumsum(f) / SR) * np.exp(-t / .10) + .5 * R.normal(size=len(t)) * np.exp(-t / .003))
def snare(v=1.): t = tt(.30); return v * (bp(R.normal(size=len(t)), 900, 9000) * np.exp(-t / .070) * 1.1 + np.sin(6.283 * (185 * t + 6 * (1 - np.exp(-t / .02)))) * np.exp(-t / .06) * .8)
def hat(v=1., d=.03): t = tt(d * 6); return v * hp(R.normal(size=len(t)), 7500) * np.exp(-t / d) * .30
def crash(v=1.): t = tt(2.6); return v * hp(R.normal(size=len(t)), 3800) * np.exp(-t / .75) * .42
def tom(f, v=1.): t = tt(.4); return v * np.sin(6.283 * np.cumsum(f * (1 + .7 * np.exp(-t / .03))) / SR) * np.exp(-t / .13) * 1.1
def gtr(m, d, mute=False, seed=0):
    """一下失真的强力和弦"""
    t = tt(d + .05); r = np.random.default_rng(seed); x = sum(saw(hz(m + k) * (1 + r.normal() * .0018), t, r.random()) * a for k, a in ((12, 1.), (19, .9), (24, .7))); e = np.exp(-t / (.055 if mute else 1.6)) * np.clip(t / .002, 0, 1) * np.clip((d + .05 - t) / .04, 0, 1); x = np.tanh(x * e * (5. if mute else 7.)); return lp(hp(x, 95), 4300, 4) * (.8 if mute else 1.)
def bass(m, d): t = tt(d + .02); return np.tanh(lp(saw(hz(m), t) * 2.4, 900) * 1.6) * np.exp(-t / 1.4) * np.clip(t / .003, 0, 1) * np.clip((d + .02 - t) / .02, 0, 1)
def voice(m, d, vow, seed=0):
    """一个字：先出一口气，再是有共振峰的嗓子，后半截带颤"""
    t = tt(d); r = np.random.default_rng(seed); f = hz(m) * (1 + .010 * np.sin(6.283 * 5.4 * t) * np.clip((t - .18) / .2, 0, 1) - .06 * np.exp(-t / .03)); ph = np.cumsum(f) / SR; x = sum(np.sin(6.28318 * k * ph) / k ** .8 for k in range(1, int(7000 / hz(m)))) + .08 * r.normal(size=len(t)); o = sum(bp(x, q * .86, q * 1.16) * a for q, a in zip(vow, (1., .8, .45))); e = np.clip(t / .025, 0, 1) * np.clip((d - t) / .07, 0, 1) * (.75 + .25 * np.exp(-t / .12)); c = bp(r.normal(size=len(t)), 2500, 7500) * np.exp(-t / .018) * .6; return np.tanh(o * e * 1.5) + c
VOW = [(750, 1200, 2600), (500, 900, 2500), (420, 1900, 2600), (350, 800, 2300), (650, 1700, 2500)]
D, G1, G2, BS, V = (np.zeros(N) for _ in range(5)); K8 = lambda b, L, v=1.: [put(D, at(b, x), kick(v)) for x in L]; S8 = lambda b, L, v=1.: [put(D, at(b, x), snare(v)) for x in L]; H8 = lambda b, n=8, v=1.: [put(D, at(b, i * 4 / n), hat(v * (1. if i % 2 == 0 else .6))) for i in range(n)]
def riff(b, pat, mute=True):
    for i, (x, d, k) in enumerate(pat): [put(G, at(b, x), gtr(CHORD[b] + k, d * B, mute and d < .6, seed=b * 40 + i * 2 + j)) for j, G in enumerate((G1, G2))]; put(BS, at(b, x), bass(CHORD[b] + k - 12 + 12 * (CHORD[b] < 38), d * B))
CHUG = [(0, .5, 0), (.5, .5, 0), (1, .5, 0), (1.5, .5, 3), (2, .5, 0), (2.5, .5, 0), (3, .5, 5), (3.5, .5, 3)]; HOLD = [(0, 4., 0)]
for b in (0, 1): K8(b, [0, 1, 2, 3]); [put(D, at(b, x), tom(f, .6)) for x, f in ((.5, 90), (1.5, 90), (2.5, 120), (3., 120), (3.25, 100), (3.5, 85), (3.75, 70))]; riff(b, CHUG[:6])
put(D, at(2), crash()); K8(2, [0, 2.5]); S8(2, [2]); K8(3, [0, 1.5]); S8(3, [2, 3, 3.25, 3.5, 3.75], .8); riff(2, HOLD); riff(3, [(0, 2., 0), (2, 2., 2)])
for b in (4, 5): put(D, at(b), crash(.8)); K8(b, [0, .75, 2, 2.5]); S8(b, [1, 3] if b == 4 else [1, 2.5, 3, 3.5]); H8(b); riff(b, CHUG)
for b in (6, 7): K8(b, [0, 2.5]); H8(b, 8, .6); put(BS, at(b), bass(CHORD[b] - 12 + 12 * (CHORD[b] < 38), 4 * B), .8); [put(G, at(b, i * .5), lp(gtr(CHORD[b] + 12 + k, .45 * B, True, 900 + b * 9 + i), 2200), .35) for i, k in enumerate((0, 7, 12, 7, 15, 12, 7, 12)) for G in (G1, G2)]
S8(7, [3, 3.5], .7)
for b in (8, 9): put(D, at(b), crash(.5)); K8(b, [0, 1, 2, 3]); S8(b, [1.5, 3.5], .6); riff(b, [(0, .5, 0), (1, .5, 0), (2, .5, 0), (3, .5, 3)])
put(D, at(10), crash(1.2)); K8(10, [0, 2.5]); S8(10, [1, 2, 3]); riff(10, [(0, 1., 0), (1, .5, 0), (2, .5, 0), (3, .5, 1)])
for b in (11, 12): K8(b, [0, 1, 2, 3]); put(BS, at(b), bass(CHORD[b] - 12, 4 * B)); [put(D, at(b, x), snare(.35 + .12 * (b - 11) + .05 * x)) for x in np.arange(0, 4, .5)]; riff(b, [(0, 2., 0), (2, 2., 0)], False)
K8(13, [0, 2]); [put(D, at(13, x), snare(.4 + .15 * x)) for x in np.arange(0, 2., .25)]; riff(13, [(0, 1.6, 0)], False); put(D, at(13, 3), tom(52, 1.6)); put(D, at(13, 3), kick(1.1))      # 第 14 小节的后一半几乎没有声音，只有一下闷响
for b in (14, 15, 16): put(D, at(b), crash(1.1)); K8(b, [0, 1.5, 2.5]); S8(b, [2]); H8(b, 4); riff(b, [(0, 2.5, 0), (2.5, 1.5, 0)], False)
for b in (17, 18): put(D, at(b), crash(.8)); K8(b, [0, 1, 2, 3]); S8(b, [1, 3]); H8(b); riff(b, [(0, 2., 0), (2, 1., 0), (3, 1., 3)], False)
put(D, at(19), crash(1.3)); K8(19, [0]); riff(19, [(0, 7., 0)], False)
for i, ((w, L), M) in enumerate(zip(LINES, TUNE)):
    for j, ((b, x), m) in enumerate(zip(L, M)): nx = L[j + 1] if j + 1 < len(L) else (b, x + (3. if i in (2, 6, 7, 8) else 1.6)); d = min(((nx[0] - b) * 4 + nx[1] - x) * B * .94, 1.5); put(V, at(b, x), voice(m - (0 if i > 5 else 0), d, VOW[(i + j * 2) % 5], i * 20 + j) + .5 * voice(m - 12, d, VOW[(i + j * 2) % 5], i * 20 + j + 7))
def room(x, d, g, seed): t = tt(d); h = np.random.default_rng(seed).normal(size=len(t)) * np.exp(-t / (d / 5)); return fftconvolve(x, h / np.sqrt((h ** 2).sum()))[:N] * g
V = hp(V, 180); V = V / np.abs(V).max(); L_, R_ = (D * .82 + BS * .34 + G1 * a + G2 * b + V * .50 + room(V, 1.4, .16, 3 + s) + room(D, .7, .07, 5 + s) for s, a, b in ((0, .34, .10), (1, .10, .34))); X = np.stack([L_, R_]); X = np.tanh(X * 1.25); X *= np.clip((DUR - np.arange(N) / SR) / 1.2, 0, 1); X *= .89 / np.abs(X).max()
if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'song'), exist_ok=True)
    with wave.open(os.path.join(HERE, 'song', 'song.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X.T * 32767).astype('<i2').tobytes())
    ts = lambda t: f'{int(t // 60):02d}:{t % 60:06.3f}'
    open(os.path.join(HERE, '示例歌词.lrc'), 'w', encoding='utf-8').write(''.join(f'[{ts(at(*L[0]))}]' + ''.join(f'<{ts(at(*q))}>{c}' for c, q in zip(w, L)) + '\n' for w, L in LINES)); open(os.path.join(HERE, '示例歌词.txt'), 'w', encoding='utf-8').write('\n'.join(w for w, _ in LINES) + '\n'); print('示例歌', DUR, '秒')
