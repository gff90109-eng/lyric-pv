# -*- coding: utf-8 -*-
"""《大风吹》蜡笔 PV 总入口。都在这个文件夹里跑：

  python pv.py 检查                       缺什么一次说清
  python pv.py 无声 预览.mp4 720 66 74     只导出动画，不需要音频
  python pv.py 准备 你的歌.flac            转成要用的格式，并自动对齐到原片的时间
  python pv.py 静帧 出图.png 15 79 182     看某几秒的画面，不需要歌
  python pv.py 接触表 60 66 4 出图前缀      每秒 4 格，看动作连不连，不需要歌
  python pv.py 出片 成片.mp4               整片 720p 60 帧
  python pv.py 出片 成片.mp4 1080          整片 1080p
  python pv.py 出片 一段.mp4 720 174 200   只出 174 到 200 秒
"""
import os, sys, subprocess, shutil, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); WAX = os.path.join(HERE, 'work', 'wax'); WAV = os.path.join(HERE, 'work', 'audio', 'song48.wav'); SHAPE = os.path.join(HERE, 'work', 'audio', 'song_shape.npy')
END = 236.133; NEED = dict(numpy='numpy', scipy='scipy', cv2='opencv-python-headless', PIL='pillow', numba='numba', wgpu='wgpu')


def run(script, *a, **env):
    os.makedirs(os.path.join(HERE, '.cache'), exist_ok=True)  # 算好的物理存在这里，删掉会自动重算
    return subprocess.call([sys.executable, os.path.join(WAX, script), *map(str, a)], env={**os.environ, 'PYTHONUTF8': '1', **env})


def check():
    bad = []
    for m, p in NEED.items():
        try: __import__(m)
        except Exception as e: bad.append(f'缺 {p}（{type(e).__name__}）：python -m pip install -r requirements.txt')
    if not shutil.which('ffmpeg'): bad.append('缺 ffmpeg：Mac 用 brew install ffmpeg，Windows 用 winget install ffmpeg')
    if not any('wgpu' in b for b in bad):
        import wgpu
        try: a = wgpu.gpu.request_adapter_sync(power_preference='high-performance'); print('显卡：', a.info.get('device'), '/', a.info.get('backend_type'))
        except Exception as e: bad.append(f'找不到能用的显卡：{e}')
    print('歌：', '已备好' if os.path.exists(WAV) else '还没有。静帧、接触表和无声预览都可以使用。')
    print('\n'.join(bad) if bad else '环境没问题'); return len(bad)


def shape(path):
    """响度的起伏，每秒 100 格。只用来对时间，听不出歌"""
    import numpy as np
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True).stdout
    x = np.frombuffer(r, np.float32); n = len(x) // 80; return np.log10(np.sqrt((x[:n * 80].reshape(n, 80) ** 2).mean(1)) + 1e-4)


def prepare(path):
    import numpy as np
    if not os.path.exists(path): sys.exit('找不到这个文件：' + path)
    a = np.load(SHAPE).astype(float); b = shape(path); f = lambda q: np.maximum(np.diff(q), 0); a, b = f(a), f(b); a = (a - a.mean()) / a.std(); b = (b - b.mean()) / b.std()
    n = 1 << int(np.ceil(np.log2(len(a) + len(b)))); c = np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(a, n)), n); k = int(c.argmax()); k = k - n if k > n // 2 else k; like = c.max() / min(len(a), len(b)); off = k / 100
    print(f'跟原片的歌像 {like:.2f}（1 是同一份），开头差 {off:+.2f} 秒')
    if like < .5: print('不像同一个录音（现场版、翻唱、变速都会这样）。画面是按原录音一鼓一鼓对的，换了就对不上。')
    af = [f'atrim=start={off}', 'asetpts=PTS-STARTPTS'] if off > .015 else [f'adelay={round(-off * 1000)}:all=1'] if off < -.015 else []
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-vn', '-af', ','.join(af + ['apad']), '-t', '236.138', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s24le', WAV], check=True); print('备好了：', WAV)


def main(a):
    if not a or a[0] in ('-h', '--help', '帮助'): print(__doc__); return 0
    c, a = a[0], a[1:]
    if c == '检查': return check()
    lack = [p for m, p in NEED.items() if not importlib.util.find_spec(m)] + ([] if shutil.which('ffmpeg') else ['ffmpeg'])
    if lack: sys.exit('还缺：' + '、'.join(lack) + '。先跑：python pv.py 检查')
    if c == '准备': return prepare(a[0])
    if c == '静帧': return run('all.py', 'still', os.path.abspath(a[0]), *a[1:])
    if c == '接触表': return run('strip.py', *a[:3], os.path.abspath(a[3]), *a[4:])
    if c in ('出片', '无声'):
        if len(a) not in (1, 2, 4):
            sys.exit('用法：python pv.py ' + c + ' 输出.mp4 [720 或 1080] [开始秒 结束秒]')
        silent = c == '无声'
        if not silent and not os.path.isfile(WAV):
            sys.exit('请先准备有权使用的音频，或改用“无声”。')
        h = int(a[1]) if len(a) > 1 else 720
        t0, t1 = (float(a[2]), float(a[3])) if len(a) == 4 else (0, END)
        if h not in (720, 1080) or not 0 <= t0 < t1 <= END or round((t1 - t0) * 60) == 0:
            sys.exit(f'请用 720 或 1080，起止时间须在 0 至 {END} 秒之间并至少生成一帧。')
        return run('all.py', t0, t1, os.path.abspath(a[0]), h * 16 // 9, h,
                   PV_SILENT='1' if silent else '0')
    print(__doc__); return 1


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
