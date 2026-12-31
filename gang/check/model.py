# -*- coding: utf-8 -*-
"""python model.py 名字 文件 [--rot x 90 --rot y 180 …] 图：把一个三维模型变成笔触，存进 mine/data，时间线里就能按名字用
模型要自己有权利用。脸要朝前（+z）、头朝上（+y），不是就用 --rot 转"""
import sys, os, zipfile, numpy as np, shapes
A = sys.argv[1:]; pic = A.pop(); rot = {}
while '--rot' in A: i = A.index('--rot'); rot[A[i + 1]] = float(A[i + 2]); del A[i:i + 3]
name, f = A[:2]; mine = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'mine'); os.makedirs(os.path.join(mine, 'data'), exist_ok=True)
def read(n, b=None):
    e = f.lower().split('.')[-1]; b = open(f, 'rb').read()
    if e == 'zip': z = zipfile.ZipFile(f); q = max((i for i in z.infolist() if i.filename.lower().split('.')[-1] in ('obj', 'stl', 'glb') and '__MACOSX' not in i.filename), key=lambda i: i.file_size); b = z.read(q); e = q.filename.lower().split('.')[-1]
    if e == 'obj': return shapes.obj(b.decode('utf-8', 'ignore'))
    if e == 'stl': return shapes.stl(b)
    if e in ('glb', 'gltf'): return shapes.glb(b, os.path.dirname(f))
    raise SystemExit('只认得 glb、gltf、obj、stl，和装着它们的 zip')
shapes.load = read; shapes.HERE = mine; shapes.CONF[name] = dict(rot=rot) if rot else {}; P, N = shapes.cloud(name, 160000)
from PIL import Image
Image.fromarray(np.hstack([shapes.view(P, N, y, p, 320) for y, p in ((0, 0), (45, 0), (90, 0), (0, 60))])).save(pic); print('先看看朝向（正面、斜侧、侧面、俯视）：', pic, flush=True); shapes.strokes(name); print(f'好了，时间线里写 {name!r} 就能用')
