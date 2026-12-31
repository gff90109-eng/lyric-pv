# -*- coding: utf-8 -*-
"""python all.py 起 止 出片 [宽 高]；python all.py still 出图 时刻…（拼成一张）"""
import sys, os, subprocess, time, numpy as np, cv2; from PIL import Image; from wax import Wax; import o1, p1, lib, o2, o3, o4, o5, o6, one, buy, ring3, g2, clock3, kick3, tug5, open5, open6, zoom7, zoom8, photo5, swing4, end5, who4, roar6, climax8, cry9, shop9, brag9
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); SC = [(0, zoom8.open8), (18.47, who4.who4), (31.92, who4.totower)] + [(35.14, cry9.cry), (39.40, shop9.shop9), (48.26, photo5.photo5)] + [(65.8, tug5.tug5)] + [(73.62, one.oneline)] + o4.SC4[1:-1] + [(101.14, clock3.clock3)] + [(q, {o5.mother2: cry9.buy2, o5.cry2: cry9.cry2, o5.show2: brag9.brag9, o5.join: swing4.swing4, o5.scorn: kick3.scorn3}.get(f, f)) for q, f in o5.SC5 if f is not o5.ask2] + o6.SC6[:2] + [x for x in g2.SC8 if x[0] < 177] + [(177.04, climax8.climax), (200.05, end5.end5)]
def img(R, t): f = [s for a, s in SC if t >= a][-1]; R.boil(int(t * 12 + 1e-6) * 131 + 5); R.after = None; R.now = t; cam, bg = f(R, t); im = R.shot(cam, bg, seed=int(t * 60)); af, R.after = R.after, None; return af(im) if af else im
def main(a):
    if a[0] == 'still':
        T = [float(x) for x in a[2:]]; c = 3 if len(T) > 4 else 2 if len(T) > 1 else 1; R = Wax(1280, 720, 1.5); I = [img(R, t) for t in T]; w = 1280 if c == 1 else 800 if c == 2 else 640; h = w * 9 // 16; I = [cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA) for i in I]; I += [np.full((h, w, 3), 255, np.uint8)] * (-len(I) % c); Image.fromarray(np.vstack([np.hstack(I[k:k + c]) for k in range(0, len(I), c)])).save(a[1]); return
    t0, t1, o = float(a[0]), float(a[1]), a[2]; W, H = (int(a[3]), int(a[4])) if len(a) > 4 else (1280, 720); R = Wax(W, H, 1.5 if W < 1900 else 1.25); F = int(os.environ.get('FPS', 60)); n = round((t1 - t0) * F)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{W}x{H}', '-r', str(F), '-i', '-']
    silent = os.environ.get('PV_SILENT') == '1'
    if not silent:
        cmd += ['-ss', str(t0), '-t', str(t1 - t0), '-i', os.path.join(ROOT, 'work/audio/song48.wav')]
    cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264',
            '-preset', 'medium', '-crf', os.environ.get('CRF', '20'), '-pix_fmt', 'yuv420p',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
    if not silent:
        cmd += ['-af', 'volume=-0.8dB', '-c:a', 'aac', '-b:a', '256k', '-shortest']
    cmd += ['-movflags', '+faststart', o]
    q = time.time()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
        for k in range(n):
            p.stdin.write(img(R, t0 + k / F).tobytes())
    if p.returncode:
        raise SystemExit(f'FFmpeg 编码失败，退出码 {p.returncode}')
    print(n, '帧', round(n / (time.time() - q), 1), '帧/秒')

if __name__ == '__main__':
    main(sys.argv[1:])
