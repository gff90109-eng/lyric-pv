"""python strip.py 起 止 每秒几格 出图前缀 [列数 宽]：连着的接触表，看动作连不连。右下角是时刻"""
import sys, numpy as np, cv2; from PIL import Image; from wax import Wax; import all as A
a, b, f, o = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; c = int(sys.argv[5]) if len(sys.argv) > 5 else 5; w = int(sys.argv[6]) if len(sys.argv) > 6 else 384; h = w * 9 // 16; rows = max(1, 1900 // h); R = Wax(1280, 720, 1.0); T = np.arange(a, b - 1e-6, 1 / f); n = c * rows
for k in range(0, len(T), n):
    I = []
    for t in T[k:k + n]: im = cv2.resize(A.img(R, float(t)), (w, h), interpolation=cv2.INTER_AREA).copy(); cv2.rectangle(im, (w - 54, h - 15), (w, h), (255, 255, 255), -1); cv2.putText(im, f'{t:.2f}', (w - 52, h - 4), cv2.FONT_HERSHEY_SIMPLEX, .40, (0, 0, 0), 1, cv2.LINE_AA); I.append(im)
    I += [np.full((h, w, 3), 255, np.uint8)] * (-len(I) % c); p = f'{o}_{k // n}.jpg'; Image.fromarray(np.vstack([np.hstack(I[j:j + c]) for j in range(0, len(I), c)])).save(p, quality=88); print(p)
