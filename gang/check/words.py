# -*- coding: utf-8 -*-
"""python words.py 图 字…：这些字用大刷子写出来是什么样"""
import sys, numpy as np, hand
from PIL import Image, ImageDraw
from listen import units
U = [u for x in sys.argv[2:] for u in units(x)]; no = [u for u in U if not hand.known(u)]; U = [u for u in U if hand.known(u)]
if U:
    s, c = 280, min(6, len(U)); im = Image.new('RGB', (s * c, s * -(-len(U) // c)), (244, 239, 226)); d = ImageDraw.Draw(im)
    for i, u in enumerate(U):
        ox, oy = s * (i % c + .5), s * (i // c + .5)
        for P, w, _ in hand.swipes(u, i, .6, 1.15):
            P = np.asarray(P) * s * .66 + [ox, oy]; w = np.asarray(w) * s * .66; q = np.linspace(0, len(P) - 1, 60); x, y, r = (np.interp(q, range(len(P)), v) for v in (P[:, 0], P[:, 1], w)); [d.ellipse([a - k, b - k, a + k, b + k], fill=(20, 18, 24)) for a, b, k in zip(x, y, r)]
    im.save(sys.argv[1]); print('在', sys.argv[1])
if no: print('写不了：', ' '.join(no), '\n换一个字，或者照 docs/做法.md 里“补一个字”那段，把笔画写进 mine/strokes.json'); sys.exit(1)
