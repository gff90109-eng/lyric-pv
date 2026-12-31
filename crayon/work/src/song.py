# -*- coding: utf-8 -*-
"""歌：拍子、鼓点、音量。全曲 176 BPM，第一下 2.786 秒"""
import json, os, numpy as np
AU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio'); T0 = 2.786; BEAT = 60 / 176; BAR = 4 * BEAT; D = json.load(open(os.path.join(AU, 'drums.json'))); K, S, H = (np.array(D[k]) for k in ('kick', 'snare', 'hat')); WAV = os.path.join(AU, 'song48.wav')
bar = lambda n: T0 + n * BAR
beat = lambda t: (t - T0) / BEAT
def env(A, t, tau=.12): i = np.searchsorted(A[:, 0], t, 'right'); q = A[max(i - 12, 0):i]; return float((q[:, 1] * np.exp(-(t - q[:, 0]) / tau)).max()) if len(q) else 0.
def kick(t, tau=.10): return env(K, t, tau)
def snare(t, tau=.10): return env(S, t, tau)
def ss(a, b, t): q = np.clip((t - a) / (b - a), 0, 1); return q * q * (3 - 2 * q)
def out(a, b, t, p=3.): q = np.clip((t - a) / (b - a), 0, 1); return 1 - (1 - q) ** p
DR = dict(kick=K, snare=S)
