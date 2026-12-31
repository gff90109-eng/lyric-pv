# -*- coding: utf-8 -*-
"""听歌：一首歌变成画面用得上的时间。
python listen.py 歌 [歌词.txt 或 .lrc] [--out 文件夹] [--plain 不分轨] [--no-align 不对字] [--bpm 速度] [--sub 每拍几下]
写出 song.wav cues.json env60.npz lyrics.json，外加给人查的 click.wav 听一遍.png 听到了什么.txt"""
import os, sys, json, re, math, subprocess, difflib, numpy as np
SR = 48000; F = np.float32
def say(*a): print(*a, flush=True)
def decode(path, sr=SR, ch=2):
    from ff import ffmpeg
    r = subprocess.run([ffmpeg(), '-v', 'error', '-i', path, '-f', 'f32le', '-ac', str(ch), '-ar', str(sr), '-'], stdout=subprocess.PIPE)
    x = np.frombuffer(r.stdout, F).reshape(-1, ch).T
    if not x.shape[1]: raise SystemExit(f'读不出声音：{path}')
    return x
def save(path, x, sr=SR):
    import wave
    x = np.atleast_2d(x); y = (np.clip(x.T, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w: w.setnchannels(x.shape[0]); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
# ---- 分轨
def stems(x, plain=False):
    """-> {drums, bass, other, vocals}，都是单声道"""
    if not plain:
        try:
            import torch; from demucs.pretrained import get_model; from demucs.apply import apply_model
            m = get_model('htdemucs'); m.eval(); dev = 'cuda' if torch.cuda.is_available() else 'mps' if getattr(torch.backends, 'mps', None) and torch.backends.mps.is_available() else 'cpu'
            q = resample(x, SR, m.samplerate); w = torch.from_numpy(np.ascontiguousarray(q)); mu, sd = w.mean(), w.std() + 1e-8; say('分轨（demucs，', dev, '）…')
            with torch.no_grad(): o = apply_model(m, ((w - mu) / sd)[None], device=dev, split=True, overlap=.25)[0] * sd + mu
            return {k: resample(v.cpu().numpy(), m.samplerate, SR)[:, :x.shape[1]].mean(0).astype(F) for k, v in zip(m.sources, o)}, 'demucs'
        except Exception as e: say('没有 demucs，改用粗分（鼓靠“短”、人声靠“在中间”）。想准一点：python run.py setup --listen', f'[{type(e).__name__}]')
    from scipy.ndimage import median_filter
    m, s = x.mean(0), (x[0] - x[-1]) / 2; Z = stft(m); A = np.abs(Z); H, P = median_filter(A, (31, 1)), median_filter(A, (1, 31)); W = P ** 2 / (H ** 2 + P ** 2 + 1e-12); f = np.fft.rfftfreq(2048, 1 / SR); lo, mid_ = f < 160, (f > 180) & (f < 7000); C = np.clip(1 - 1.6 * np.abs(stft(s)) / (A + 1e-9), 0, 1); h = 1 - W
    return dict(drums=istft(Z * W, len(m)), bass=istft(Z * h * lo, len(m)), vocals=istft(Z * h * mid_ * C, len(m)), other=istft(Z * h * np.where(mid_, 1 - .7 * C, ~lo), len(m))), 'plain'
def resample(x, a, b):
    if a == b: return x
    from scipy.signal import resample_poly
    g = math.gcd(a, b); return resample_poly(x, b // g, a // g, axis=-1).astype(F)
def stft(x, n=2048, h=512):
    w = np.hanning(n + 1)[:-1].astype(F); y = np.pad(x, (n // 2, n)); k = 1 + (len(y) - n) // h; return np.stack([np.fft.rfft(y[i * h:i * h + n] * w) for i in range(k)]).astype(np.complex64)
def istft(Z, L, n=2048, h=512):
    w = np.hanning(n + 1)[:-1]; o = np.zeros(L + 3 * n); d = np.zeros(L + 3 * n)
    for i, z in enumerate(Z):
        a = i * h
        if a + n <= len(o): o[a:a + n] += np.fft.irfft(z, n) * w; d[a:a + n] += w * w
    return (o / np.maximum(d, 1e-3))[n // 2:n // 2 + L].astype(F)
# ---- 每一下
HOP = 96      # 2 毫秒
def bands(x, E, n=1024):
    """每 2 毫秒各频段有多响（取对数）。E: 频段边界"""
    w = np.hanning(n).astype(F); y = np.pad(x, (n // 2, n)); k = len(x) // HOP; f = np.fft.rfftfreq(n, 1 / SR); ix = [np.nonzero((f >= a) & (f < b))[0] for a, b in zip(E[:-1], E[1:])]; O = np.zeros((k, len(ix)), F)
    for i in range(0, k, 4096): j = np.arange(i, min(i + 4096, k)); S = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, n)[j * HOP] * w, axis=1)) ** 2; O[j] = np.stack([S[:, q].sum(1) for q in ix], 1)
    return np.log10(O + 1e-7)
def rise(B, lag=6): return np.maximum(B - np.pad(B, ((lag, 0), (0, 0)), 'edge')[:-lag], 0)
def peaks(v, gap, floor):
    """比左右都高、比周围高出一截的地方"""
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    g = int(gap * SR / HOP); m = (v == maximum_filter1d(v, 2 * g + 1)) & (v > floor) & (v > 1.6 * uniform_filter1d(v, 5 * g + 1)); i = np.nonzero(m)[0]; return i[np.concatenate([[True], np.diff(i) > g])] if len(i) else i
def attack(x, i, back=.030, fwd=.012):
    """把一下的时间挪到它真正开始响的那一刻"""
    o = []
    for k in np.asarray(i) * HOP:
        a, b = max(0, int(k - back * SR)), min(len(x), int(k + fwd * SR)); e = np.abs(x[a:b]); e = np.convolve(e, np.ones(48) / 48, 'same') if len(e) > 48 else e
        if not len(e) or e.max() < 1e-5: o.append(k / SR); continue
        q = int(e.argmax()); p = e[:q + 1]; j = np.nonzero(p < .22 * e[q])[0]; o.append((a + (j[-1] + 1 if len(j) else 0)) / SR)
    return np.array(o)
def drums(x):
    """鼓轨 -> 底鼓、军鼓、通鼓、镲、吊镲。看每一下各个频段够不够响、是不是突然响起来的、过后还剩多少"""
    B = bands(x, [20, 60, 110, 220, 500, 1500, 5000, 9000, 18000]); R = rise(B); top = np.quantile(B, .995, axis=0); R = R * (B > top - 3.); al = R[:, :2].sum(1) / 2 + R[:, 3:6].sum(1) / 3 + R[:, 6:].sum(1) / 2; i = peaks(al, .045, .28); t = attack(x, i); at = lambda A, k: A[np.minimum(i + k, len(B) - 1)]
    P, r, L = np.stack([at(B, k) for k in (4, 8, 12, 16)]).max(0) - top, np.stack([at(R, k) for k in range(-4, 9, 2)]).max(0), np.stack([at(B, k) for k in (60, 90, 120)]).mean(0) - top; v = 10 ** ((P + top).max(1) / 2); v = np.clip(v / (np.quantile(v, .95) + 1e-9), 0, 1.2) if len(i) else v
    kick = (P[:, :2].max(1) > -.70) & (r[:, :2].max(1) > 1.); snare = (P[:, 2:5].mean(1) > -.5) & (r[:, 3] > 1.) & (r[:, 4] > .7); tom = (L[:, 1] > -1.6) & (L[:, 1] > L[:, 3] + .5) & (P[:, 3] > -1.3) & (r[:, 1:4].max(1) > 1.) & ~kick; crash = (L[:, 5:].mean(1) > -.95) & (r[:, 5:].max(1) > .8); hat = (r[:, 6:].max(1) > .5) & (P[:, 6:].mean(1) > -2.) & ~crash
    w = lambda m: [dict(t=round(float(a), 4), v=round(float(b), 3)) for a, b in zip(t[m], v[m])]; return dict(kick=w(kick), snare=w(snare), tom=w(tom), hat=w(hat), crash=w(crash)), t, v, al
def notes(x, lo, hi, gap=.09):
    B = bands(x, [lo, (lo * hi) ** .5, hi]); top = np.quantile(B, .995, axis=0); r = (rise(B, 9) * (B > top - 2.4)).sum(1); i = peaks(r, gap, .22); t = attack(x, i, .04, .02); e = 10 ** ((B[np.minimum(i + 14, len(B) - 1)].max(1) - top.max()) / 2) if len(i) else np.zeros(0); lv = B.max(1); O = []
    for k, (a, tt, v) in enumerate(zip(i, t, e)): b = i[k + 1] if k + 1 < len(i) else len(lv) - 1; q = np.nonzero(lv[a + 10:b] < lv[min(a + 14, len(lv) - 1)] - 1.2)[0]; O.append(dict(t=round(float(tt), 4), v=round(float(np.clip(v, 0, 1.2)), 3), dur=round(float((q[0] + 10 if len(q) else b - a) * HOP / SR), 3)))
    return O
# ---- 拍子
def beats(on, D, dur, bpm=None):
    """on: 每 2 毫秒有多像一下；D: 分好类的鼓。动态规划找拍子（Ellis 2007），再决定哪一拍是第一拍"""
    k = 5; n = len(on) // k; o = on[:n * k].reshape(n, k).max(1); fs = SR / HOP / k; o = np.log1p(3 * o / (np.quantile(o, .98) + 1e-9)); o = o - np.convolve(o, np.ones(int(fs) | 1) / (int(fs) | 1), 'same'); o = np.maximum(o, 0); o = np.convolve(o, np.hanning(9) / 4, 'same')
    if not bpm:
        L = np.arange(int(fs * 60 / 220), int(fs * 60 / 55)); a = np.fft.rfft(o, 2 * n); ac = np.fft.irfft(a * np.conj(a))[:n]; q = lambda l: np.interp(l, np.arange(n), ac); s = np.array([q(l) + .5 * q(2 * l) + .25 * q(4 * l) + .3 * q(l / 2) for l in L.astype(float)]); b = 60 * fs / L; s = s * np.exp(-.5 * (np.log2(b / 122) / .75) ** 2); P = float(L[s.argmax()]); f = np.arange(P * .96, P * 1.04, .01); m = min(16, int(n / P / 2)); P = float(f[np.argmax([sum(q(l * j) for j in range(1, max(m, 2))) for l in f])])
    else: P = fs * 60 / bpm
    C = np.zeros(n); B = np.full(n, -1); a, b = int(round(P * .5)), int(round(P * 2)); lag = np.arange(-b, -a + 1); pen = -90 * np.log(-lag / P) ** 2; sc = o.std() + 1e-9
    for t in range(n):
        j = t + lag; k_ = j >= 0; C[t] = o[t] / sc
        if k_.any(): q = C[j[k_]] + pen[k_]; m = q.argmax(); C[t], B[t] = (C[t] + q[m], j[k_][m]) if q[m] > 0 else (C[t], -1)
    t = int(n - 1 - np.argmax(C[::-1][:int(2 * P)])); O = [t]
    while B[O[-1]] >= 0: O.append(B[O[-1]])
    T = np.array(O[::-1]) / fs; per = P / fs
    while T[0] > per * .75: T = np.concatenate([[T[0] - per], T])
    while T[-1] < dur - per * .75: T = np.concatenate([T, [T[-1] + per]])
    H = np.sort(np.concatenate([[q['t'] for q in D['kick']], [q['t'] for q in D['snare']]])); S = T.copy()      # 贴到真打的那一下；附近没有就顺着前后走
    if len(H): d = H[np.abs(H[None] - T[:, None]).argmin(1)] - T; ok = np.abs(d) < .055; x = np.arange(len(T)); S = np.where(ok, T + d, T + np.interp(x, x[ok], d[ok])) if ok.any() else T
    conf = np.interp(S * fs, np.arange(n), o) / (np.quantile(o, .98) + 1e-9)
    hit = lambda K: np.array([max([q['v'] for q in D[K] if abs(q['t'] - t) < .05], default=0.) for t in S]); kk, sn, cr = hit('kick'), hit('snare'), hit('crash'); ph = [kk[p::4].mean() * .8 + 1.4 * cr[p::4].mean() + 1.0 * sn[(p + 1) % 4::4].mean() + 1.0 * sn[(p + 3) % 4::4].mean() - 1.1 * sn[p::4].mean() for p in range(4)]; p = int(np.argmax(ph)); return S, (np.arange(len(S)) - p), conf
# ---- 响度，60 分之一秒一个数
def envs(x, S, dur):
    from scipy.signal import butter, sosfilt
    n = int(math.ceil(dur * 60)) + 1; O = {}; hop = SR // 60
    def env(y):
        y = np.pad(np.abs(y), (0, max(0, n * hop - len(y))))[:n * hop].reshape(n, hop); e = np.sqrt((y ** 2).mean(1)); o = np.zeros(n); a = 0.; k = math.exp(-1 / 6.)
        for i, v in enumerate(e): a = max(v, a * k + v * (1 - k)); o[i] = a
        return np.clip(o / (np.quantile(o, .9997) + 1e-9), 0, 1).astype(F)
    B = dict(low=butter(4, 150, 'low', fs=SR, output='sos'), mid=butter(4, (150, 5000), 'band', fs=SR, output='sos'), high=butter(4, 5000, 'high', fs=SR, output='sos'))
    for k, y in list(S.items()) + [('gtr', S['other']), ('voc', S['vocals'])]:
        O[k + '_rms'] = env(y)
        for b, sos in B.items(): O[f'{k}_{b}'] = env(sosfilt(sos, y))
    m = x.mean(0); O['loud'] = env(m); e = np.pad(m, (0, max(0, n * hop - len(m))))[:n * hop].reshape(n, hop); p = (e ** 2).mean(1); q = np.convolve(p, np.ones(180) / 180, 'same'); O['lufs_short'] = np.clip(1 + (10 * np.log10(q + 1e-9) - 10 * np.log10(q.max() + 1e-9)) / 40, 0, 1).astype(F)
    Z = np.abs(stft(S['other'], 2048, 800)); f = np.fft.rfftfreq(2048, 1 / SR); c = (Z * f).sum(1) / (Z.sum(1) + 1e-6); O['gtr_centroid'] = np.interp(np.arange(n), np.arange(len(c)), np.clip(c / 6000, 0, 1)).astype(F); return O
# ---- 字
CJK = re.compile(r'[\u3040-\u30ff\u3400-\u9fff々]')
def units(s):
    """一行歌词拆成一个个要写出来的东西：汉字、假名一个一个来，字母按词"""
    return re.findall(r"[\u3040-\u309f\u30a0-\u30ff\u3400-\u9fff々]|[A-Za-z0-9][A-Za-z0-9'&]*[!?]*", s.replace('！', '!').replace('？', '?').replace('’', "'"))
STAMP = re.compile(r'[\[<](\d+):(\d+(?:[.:]\d+)?)[\]>]')
def words_in(path):
    """[(什么时候开始或 None, [字], [每个字的时间或 None])]。认得 .lrc 的行时间，也认得一字一个时间的写法"""
    t = open(path, 'rb').read(); t = next(t.decode(c) for c in ('utf-8-sig', 'gb18030', 'latin-1') if ok_(t, c)); O = []; sec = lambda m: int(m.group(1)) * 60 + float(m.group(2).replace(':', '.'))
    for l in t.splitlines():
        if re.match(r'\s*\[[a-zA-Z]+:', l): continue
        lead = []; q = l.strip()
        while q[:1] == '[' and (m := STAMP.match(q)): lead.append(sec(m)); q = q[m.end():].lstrip()
        parts = STAMP.split(q)
        if len(parts) > 3:
            U, T = units(parts[0]), []; T = [lead[0] if lead else None] * len(U)
            for i in range(1, len(parts), 3): u = units(parts[i + 2]); a = int(parts[i]) * 60 + float(parts[i + 1].replace(':', '.')); U += u; T += [a] + [None] * (len(u) - 1) if u else []
            if U: O.append((lead[0] if lead else T[0], U, T))
            continue
        U = units(q)
        for a in lead or [None]:
            if U: O.append((a, U, [None] * len(U)))
    return sorted(O, key=lambda x: x[0]) if all(x[0] is not None for x in O) else O
def ok_(b, c):
    try: b.decode(c); return True
    except UnicodeDecodeError: return False
def heard(v, L):
    """让 faster-whisper 听人声，先把歌词告诉它，-> [(字, 开始, 结束, 把握)]"""
    from faster_whisper import WhisperModel
    say('听人声（faster-whisper，几分钟的歌要听一两分钟）…'); name = os.environ.get('PV_WHISPER', 'large-v3-turbo')
    try: import torch; cuda = torch.cuda.is_available()
    except Exception: cuda = False
    try: m = WhisperModel(name, device='cuda' if cuda else 'cpu', compute_type='float16' if cuda else 'int8')
    except Exception: m = WhisperModel(name, device='cpu', compute_type='int8')
    t = ' '.join((''.join(u) if CJK.search(''.join(u)) else ' '.join(u)) for _, u, _ in L); kana, han = len(re.findall(r'[\u3040-\u30ff]', t)), len(re.findall(r'[\u3400-\u9fff]', t)); lang = os.environ.get('PV_LANG') or ('ja' if kana > 3 else 'zh' if han > 3 else None)
    y = resample(v, SR, 16000); y = y / (np.abs(y).max() + 1e-9) * .9; S, _ = m.transcribe(y, language=lang, word_timestamps=True, vad_filter=False, condition_on_previous_text=False, beam_size=5, hotwords=t); O = []
    for s in S:
        for w in s.words or []:
            u = units(w.word); n = len(u)
            for i, c in enumerate(u): O.append((c, float(w.start + (w.end - w.start) * i / n), float(w.start + (w.end - w.start) * (i + 1) / n), float(w.probability)))
    return O
def begins(H, h, lev):
    """它给的开头总是偏早：一串里的早一点点，一句的头一个字会一直伸到前面没人唱的地方去"""
    a, b = H[h][1], H[h][2]; q = [x for x in np.arange(a, max(b - .06, a + .01), .02) if lev(x, x + .04) > .13]
    if b - a > .6 and len(q):      # 从后往前找最近的一次开口
        g = [y for x, y in zip(q[:-1], q[1:]) if y - x > .09]; t = g[-1] if g else q[0]; return t if t > a + .03 else max(a + .09, b - .9)
    return a + .09
def alike(a, b):
    """两个字有多像：一样 1，同音 .8，声母或韵母一样 .3"""
    if a.lower() == b.lower(): return 1.
    if len(a) > 1 or len(b) > 1: return .8 * difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio() if a.isascii() and b.isascii() else 0.
    try: from pypinyin import lazy_pinyin, Style
    except Exception: return 0.
    f = lambda c: _PY.setdefault(c, (lazy_pinyin(c)[0], lazy_pinyin(c, style=Style.INITIALS)[0], lazy_pinyin(c, style=Style.FINALS)[0])); x, y = f(a), f(b); return 0. if not CJK.match(a) or not CJK.match(b) else .8 if x[0] == y[0] else .3 if (x[2] and x[2] == y[2]) or (x[1] and x[1] == y[1]) else 0.
_PY = {}
def pair(a, H, lev):
    """歌词的字和听到的字按顺序配对，连着的一串比零散的可信，没人声的地方听到的不算"""
    n, m = len(a), len(H); M = np.full((n + 1, m + 1), -1e9); B = np.zeros((n + 1, m + 1)); fm = np.zeros((n + 1, m + 1), int); fb = np.zeros((n + 1, m + 1), int); g = np.array([.25 * h[3] + .5 * (lev(h[1], h[2]) > .10) - .25 for h in H] or [0.])
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s = alike(a[i - 1], H[j - 1][0]); s = s + g[j - 1] if s > .15 else -.15; c = M[i - 1, j - 1] + (.35 if j > 1 and H[j - 1][1] - H[j - 2][2] < 1. else 0.); q = B[i - 1, j - 1] if s > .15 else -1e9; M[i, j] = s + max(c, q); fm[i, j] = c >= q; k = int(np.argmax((B[i, j - 1], B[i - 1, j], M[i, j]))); B[i, j] = (B[i, j - 1], B[i - 1, j], M[i, j])[k]; fb[i, j] = k
    i, j, O, st = n, m, [], 0
    while i > 0 and j > 0:
        if st: O.append((i - 1, j - 1)); st = fm[i, j]; i, j = i - 1, j - 1
        elif fb[i, j] == 2: st = 1
        elif fb[i, j] == 1: i -= 1
        else: j -= 1
    return O[::-1]
def onsets(v):
    """人声里每一次开口：能量往上走，或者音色一下变了"""
    B = bands(v, [90, 250, 500, 1000, 2000, 4000, 8000], 2048); top = np.quantile(B, .995); r = (rise(B, 14) * (B > top - 3.2)).sum(1); return peaks(r, .06, .35) * HOP / SR, r
def align(L, v, dur, whisper=True):
    """歌词是对的，时间是听来的。先用有时间的，没有的按听到的字去对，还没有的在前后之间匀开，最后贴到最近的开口上"""
    U = [(i, j, c) for i, (_, u, _) in enumerate(L) for j, c in enumerate(u)]; T = np.full(len(U), np.nan); src = np.array(['匀'] * len(U), object); given = 0
    for k, (i, j, _) in enumerate(U):
        a = L[i][2][j] if L[i][2][j] is not None else L[i][0] if j == 0 else None
        if a is not None: T[k] = a; src[k] = '给'; given += 1
    H = []
    if whisper and len(U):
        try: H = heard(v, L)
        except Exception as e: say('没有 faster-whisper，对字只能靠你给的时间和人声的开口。想自动对：python run.py setup --listen', f'[{type(e).__name__}]')
    if H:
        e = np.sqrt(np.convolve(v ** 2, np.ones(2400) / 2400, 'same')); e = e / (np.quantile(e, .98) + 1e-9); lev = lambda x, y: float(e[int(x * SR):max(int(y * SR), int(x * SR) + 1)].max(initial=0.))
        for k, h in pair([c for _, _, c in U], H, lev):
            if src[k] == '给': continue
            if given:
                i = U[k][0]; lo = L[i][0]; hi = next((L[n][0] for n in range(i + 1, len(L)) if L[n][0] is not None), dur)
                if lo is not None and not lo - .4 <= H[h][1] <= hi + .6: continue
            T[k] = begins(H, h, lev); src[k] = '听'
    k = np.nonzero(src == '听')[0]; bad = np.zeros(len(k), bool)      # 没人唱得了一秒十几个字：挤成一团的是它瞎编的
    for i in range(len(k) - 4): bad[i:i + 5] |= T[k[i + 4]] - T[k[i]] < .36
    if len(k) and (~bad).sum() < .2 * (src != '给').sum(): bad[:] = True; say('没听清唱的是什么，字先按开口的地方排开。请用 敲字.html 敲一遍，或者给带时间的 .lrc')
    T[k[bad]] = np.nan; src[k[bad]] = '匀'
    O_, r = onsets(v)
    for _ in range(3):      # 时间不能倒着走
        m = -1.
        for k in range(len(T)):
            if np.isnan(T[k]): continue
            if T[k] < m - .02 and src[k] != '给': T[k] = np.nan; src[k] = '匀'
            else: m = max(m, T[k])
    for i in range(len(L)):      # 一行里忽然隔开好几秒，多半是配错了：留人多的那一边
        k = np.array([x for x in range(len(U)) if U[x][0] == i and not np.isnan(T[x])], int)
        while len(k) > 1:
            d = np.diff(T[k]); m = int(d.argmax())
            if d[m] < max(2.5, 6 * np.median(d)) or (src[k] == '给').any(): break
            z = k[:m + 1] if m + 1 < len(k) - m - 1 else k[m + 1:]; T[z] = np.nan; src[z] = '匀'; k = np.setdiff1d(k, z)
    kn = np.nonzero(~np.isnan(T))[0]
    if not len(kn):
        if len(O_) >= len(U) > 0: T[:] = O_[np.linspace(0, len(O_) - 1, len(U)).round().astype(int)]
        elif len(U): T[:] = np.linspace(dur * .1, dur * .9, len(U))
        kn = np.arange(len(U))
    st = np.median(np.diff(T[kn])[(np.diff(kn) == 1) & (np.diff(T[kn]) < 1.2)]) if (np.diff(kn) == 1).any() else .3; st = float(np.clip(np.nan_to_num(st, nan=.3), .12, .6))
    for a, b in zip(np.concatenate([[-1], kn]), np.concatenate([kn, [len(U)]])):
        m = b - a - 1
        if m <= 0: continue
        t0 = T[a] if a >= 0 else max(0., T[b] - st * (m + 1)); t1 = T[b] if b < len(U) else min(dur, t0 + st * (m + 1)); q = [o for o in O_ if t0 + .08 < o < t1 - .08]; brk = [k for k in range(a + 1, b) if U[k][1] == 0]
        if t1 - t0 > st * (m + 1) * 2.2 and brk and b < len(U):      # 中间换了一行，空着的那段留给换行
            k0 = brk[0]; n1 = k0 - a - 1; T[a + 1:k0] = t0 + st * np.arange(1, n1 + 1); T[k0:b] = t1 - st * np.arange(b - k0, 0, -1)
        elif len(q) == m: T[a + 1:b] = q
        else: T[a + 1:b] = t0 + (t1 - t0) * np.arange(1, m + 1) / (m + 1)
    for k in range(len(U)):      # 贴到开口
        w = {'听': .11, '匀': .13, '给': .05}[src[k]]
        if len(O_): o = O_[np.abs(O_ - T[k]).argmin()]; lo = T[k - 1] + .05 if k else 0.; hi = T[k + 1] - .05 if k + 1 < len(U) else dur; T[k] = o if abs(o - T[k]) < w and lo < o < hi else T[k]
    T = np.maximum.accumulate(T); O = []; k = 0; lev = np.convolve(np.abs(v), np.ones(1920) / 1920, 'same')
    for i, (_, u, _) in enumerate(L):
        q = []
        for j, c in enumerate(u):
            nx = T[k + 1] if k + 1 < len(U) else dur; t1 = min(nx, T[k] + 1.6); a, b = int(T[k] * SR), max(int(t1 * SR), int(T[k] * SR) + 1); s = lev[a:b]; p = s.max(initial=0.); z = np.nonzero(s[2400:] < .12 * p)[0] if len(s) > 2400 else []; t1 = min(t1, T[k] + (z[0] + 2400) / SR) if len(z) else t1; q.append(dict(c=c, s=c, t0=round(float(T[k]), 3), t1=round(float(max(t1, T[k] + .06)), 3), v=round(float(p), 4), src=src[k])); k += 1
        O.append(dict(line=i + 1, t0=q[0]['t0'], t1=q[-1]['t1'], text=''.join(u) if CJK.search(''.join(u)) else ' '.join(u), chars=q))
    m = max([c['v'] for l in O for c in l['chars']] or [1.]) + 1e-9
    for l in O:
        for c in l['chars']: c['v'] = round(c['v'] / m, 3); c['accent'] = int(c['v'] > .7)
    return O
# ---- 段落：响度变了、换了和弦走法的地方，都落在小节线上
def sections(E, B, dur):
    if len(B) < 6: return [dict(name='全曲', t0=0., t1=dur)]
    B = np.maximum(np.asarray(B, float), 0.); K = ['drums_rms', 'bass_rms', 'gtr_rms', 'voc_rms', 'drums_high', 'loud']; V = np.stack([[E[k][int(a * 60):max(int(b * 60), int(a * 60) + 1)].mean() for k in K] for a, b in zip(B, np.append(B[1:], dur))]); V = (V - V.mean(0)) / (V.std(0) + 1e-6); n = len(V); w = 4; N = np.array([np.linalg.norm(V[max(0, i - w):i].mean(0) - V[i:i + w].mean(0)) if 2 <= i <= n - 2 else 0. for i in range(n)]); cut = []
    for i in np.argsort(-N):
        if N[i] > 1.1 and all(abs(i - j) >= 4 for j in cut + [0, n]): cut.append(int(i))
    c = [0] + sorted(cut) + [n]; T = np.append(B, dur); return [dict(name=f'第 {i + 1} 段', t0=round(float(T[a]) if i else 0., 3), t1=round(float(T[b]), 3), loud=round(float(E['loud'][int(T[a] * 60):int(T[b] * 60) + 1].mean()), 3), voice=round(float(E['voc_rms'][int(T[a] * 60):int(T[b] * 60) + 1].mean()), 3)) for i, (a, b) in enumerate(zip(c[:-1], c[1:]))]
def picture(path, x, c, L, dur):
    """听到了什么，画成一张图，一行 12 秒"""
    from PIL import Image, ImageDraw
    import hand
    W, R = 1800, 150; n = max(1, math.ceil(dur / 12)); im = Image.new('RGB', (W, R * n), (250, 247, 240)); d = ImageDraw.Draw(im); X = lambda t: (t % 12) / 12 * W; Y = lambda t: int(t // 12) * R; m = np.abs(x).max(0); k = SR * 12 // W
    for i in range(int(len(m) / k)): t = i * k / SR; h = float(m[i * k:i * k + k].max()) * 34; y = Y(t) + 104; d.line([(X(t), y - h), (X(t), y + h)], fill=(196, 190, 178))
    for b in c['beats']: d.line([(X(b['t']), Y(b['t']) + (58 if b['beat'] == 1 else 74)), (X(b['t']), Y(b['t']) + 146)], fill=(30, 30, 30) if b['beat'] == 1 else (170, 160, 150), width=2 if b['beat'] == 1 else 1)
    for k_, y, col in (('kick', 132, (220, 30, 20)), ('snare', 84, (20, 90, 220)), ('tom', 118, (150, 60, 190)), ('crash', 70, (240, 150, 0))): [d.ellipse([X(q['t']) - 4, Y(q['t']) + y - 4, X(q['t']) + 4, Y(q['t']) + y + 4], fill=col) for q in c[k_]]
    for l in L:
        for q in l['chars']:
            if not hand.known(q['s']): continue
            x0, y0 = X(q['t0']) + 15, Y(q['t0']) + 30; d.line([(x0 - 15, y0 - 18), (x0 - 15, y0 + 60)], fill=(230, 60, 40) if q['src'] != '匀' else (250, 180, 60))
            for p, w, _ in hand.swipes(q['s'], 1, .2, 1.): d.line([(x0 + 28 * a, y0 + 28 * b) for a, b in p], fill=(20, 20, 20), width=2)
    im.save(path)
def main(a):
    song = a[0]; ly = next((x for x in a[1:] if x.lower().endswith(('.txt', '.lrc'))), None); opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d; out = opt('--out', '../mine/song'); os.makedirs(out, exist_ok=True); x = decode(song); dur = x.shape[1] / SR; say(f'{dur:.1f} 秒'); save(os.path.join(out, 'song.wav'), x); S, how = stems(x, '--plain' in a)
    D, t, v, al = drums(S['drums'] if how == 'demucs' else x.mean(0)); quiet = len(D['kick']) + len(D['snare']) < dur / 6; on = al if not quiet else al + rise(bands(x.mean(0), [30, 120, 500, 2000, 8000]), 9).sum(1)[:len(al)]; T, j, cf = beats(on, D, dur, float(opt('--bpm', 0)) or None); per = float(np.median(np.diff(T)))
    B = [dict(t=round(float(q), 4), bar=int(k // 4) + 1, beat=int(k % 4) + 1, conf=round(float(min(c_, 1.)), 3)) for q, k, c_ in zip(T, j, cf)]; bars = [dict(t=b['t'], bar=b['bar']) for b in B if b['beat'] == 1]; bass, gt = notes(S['bass'], 35, 260), notes(S['other'], 150, 5000); hits = [dict(t=q['t'], v=q['v']) for q in bass if any(abs(q['t'] - g['t']) < .045 for g in gt)]; E = envs(x, S, dur)
    L = align(words_in(ly), S['vocals'], dur, '--no-align' not in a) if ly else []; c = dict(sample_rate=SR, duration=round(dur, 4), tempo=round(60 / per, 2), stems=how, sections=sections(E, np.array([b['t'] for b in bars]), dur), beats=B, bars=bars, **D, bass_on=bass, gtr_on=gt, hits=hits); W = lambda n, o: json.dump(o, open(os.path.join(out, n), 'w', encoding='utf-8'), ensure_ascii=False, indent=0); W('cues.json', c); W('lyrics.json', L); np.savez_compressed(os.path.join(out, 'env60.npz'), **E)
    y = x.mean(0) * .5; tk = lambda f, n=1400: np.sin(6.2832 * f * np.arange(n) / SR) * np.exp(-np.arange(n) / 300) * .5
    for b in B: i = int(b['t'] * SR); z = tk(1800 if b['beat'] == 1 else 1100); z = z[:max(0, len(y) - i)] if i >= 0 else z[:0]; y[i:i + len(z)] += z
    for l in L:
        for q in l['chars']: i = int(q['t0'] * SR); z = tk(3200, 700) * .7; z = z[:max(0, len(y) - i)]; y[i:i + len(z)] += z
    save(os.path.join(out, 'click.wav'), y); tap(out, L); picture(os.path.join(out, '听一遍.png'), x, c, L, dur); report(out, c, L)
def tap(out, L):
    """一个能双击打开的网页：放歌，每唱一个字敲一下，敲完存成一字一个时间的 .lrc"""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tap.html'), encoding='utf-8').read(); q = [dict(t=[c['t0'] for c in l['chars']], c=[c['s'] for c in l['chars']]) for l in L]; open(os.path.join(out, '敲字.html'), 'w', encoding='utf-8').write(t.replace('/*LINES*/[]', json.dumps(q, ensure_ascii=False)))
def report(out, c, L):
    import hand
    O = [f"长 {c['duration']:.1f} 秒，大约每分钟 {c.get('tempo', 0):.1f} 拍，{len(c['bars'])} 小节。底鼓 {len(c['kick'])} 下，军鼓 {len(c['snare'])} 下，通鼓 {len(c['tom'])} 下，吊镲 {len(c['crash'])} 下。", '']
    if c.get('stems') == 'plain': O += ['这次没有分轨，鼓和人声是粗分的，时间会差一些。', '']
    O.append('段落（在响度变的小节线上切的，只是参考）'); O += [f"  {s['t0']:7.2f} – {s['t1']:7.2f}  {s['name']}  响 {s.get('loud', 0):.2f}  人声 {s.get('voice', 0):.2f}" for s in c['sections']]; O.append('')
    if L:
        n = [q['src'] for l in L for q in l['chars']]; O += [f"歌词 {len(L)} 行 {len(n)} 个字：听出来的 {n.count('听')} 个，你给了时间的 {n.count('给')} 个，按前后匀出来的 {n.count('匀')} 个（匀出来的要自己核对）。"]; bad = sorted({q['s'] for l in L for q in l['chars'] if not hand.known(q['s'])}); O += [f"写不出来的字：{' '.join(bad)}。换一个字，或者按 docs/做法.md 里的办法补笔画。"] if bad else []
        O += [f"  {l['line']:3d}  {l['t0']:7.2f} – {l['t1']:7.2f}  {l['text']}" + ('  ← 有匀出来的' if any(q['src'] == '匀' for q in l['chars']) else '') for l in L]
    O += ['', '听 click.wav：高的“嘀”是每小节第一拍，低的是其余的拍，最尖的是每个字。拍子不对就带 --bpm 重来。', '字不准就双击 敲字.html：放歌，每唱一个字敲一下空格，存下来的 字的时间.lrc 再当歌词喂一次（会自动贴到最近的开口）。']; t = '\n'.join(O); open(os.path.join(out, '听到了什么.txt'), 'w', encoding='utf-8').write(t + '\n'); say(t)
if __name__ == '__main__': main(sys.argv[1:])
