# -*- coding: utf-8 -*-
"""python look.py 片子 图 [隔几秒]：按时间摊开，一格一个时间；再找出“凭空冒出来”的地方"""
import sys, cv2, numpy as np
f, o = sys.argv[1:3]; c = cv2.VideoCapture(f); fps = c.get(5) or 30.; n = int(c.get(7)); dur = n / fps; st = float(sys.argv[3]) if len(sys.argv) > 3 else max(.5, dur / 60); W, H = 420, round(420 * c.get(4) / c.get(3)); want = {round(t * fps): t for t in np.arange(st / 2, dur, st)}; R, D, i, p = [], [0.], 0, None
while True:
    ok, im = c.read()
    if not ok: break
    s = cv2.resize(im, (160, 90), interpolation=cv2.INTER_AREA).astype(np.float32)
    if p is not None: D.append(float(np.abs(s - p).mean()))
    p = s
    if i in want: x = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA); [cv2.putText(x, f'{want[i]:.2f}', (8, 24), 0, .7, col, w) for col, w in (((0, 0, 0), 4), ((255, 255, 255), 1))]; R.append(x)
    i += 1
k = 4; R += [np.zeros_like(R[0])] * (-len(R) % k); im = np.vstack([np.hstack(R[j:j + k]) for j in range(0, len(R), k)]); cv2.imencode('.jpg', im, [1, 90])[1].tofile(o); D = np.array(D); J = [j for j in range(2, len(D) - 2) if D[j] > 30 and D[j] > 3.5 * np.median(D[max(0, j - 10):j + 11]) and D[j] == D[max(0, j - 5):j + 6].max()]
still_ = [j / fps for j in range(int(fps), len(D)) if D[j - int(fps) + 1:j + 1].max() < .25][::int(fps)]; print('在', o); J and print('画面一下全变的地方（是不是都落在鼓上、都有来由？）：', '  '.join(f'{j / fps:.2f}' for j in J)); still_ and print('整整一秒没动的地方：', '  '.join(f'{t:.1f}' for t in still_[:20]))
