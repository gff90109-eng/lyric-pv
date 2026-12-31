# -*- coding: utf-8 -*-
"""厚颜料歌词 PV 工具包，所有的事都从这里走：

  python run.py setup [--listen]        装环境（--listen 连自动对歌词的也装上，要多下 3 GB 左右）
  python run.py song 歌 [歌词]          听歌：拍子、鼓点、段落、每个字什么时候唱。结果在 mine/song
  python run.py draft                   按听到的，先排一份时间线 mine/film.py，然后你（或 AI）来改
  python run.py dry                     不画画，把整部片子空跑一遍，看有没有写错
  python run.py still [几秒 几秒 …]     画几张单张看看。不写时间就每个镜头三张，拼成一大张
  python run.py clip 起 止              画一小段，带声音
  python run.py film                    出全片，带声音。中间断了再跑一次，画好的不重画
  python run.py look 片子.mp4           把片子按时间摊成一大张，看有没有出毛病
  python run.py word 字…                看看这些字写出来什么样，有没有写不了的
  python run.py model 名字 文件         把一个三维模型（glb、obj、stl、zip）变成笔触，之后就能按名字用

  后面可以加：--size 1280x720   --spp 10（一个像素采几次，越多越干净也越慢）   --demo（用自带的例子）
              --ref 段名（看原片《缸》的某一段，配的是占位字）"""
import sys, os, subprocess, shutil, json, re, math, time, platform
R = os.path.dirname(os.path.abspath(__file__)); WIN, MAC = sys.platform == 'win32', sys.platform == 'darwin'; J = lambda *p: os.path.join(R, *p); VENV = J('.venv'); VPY = J('.venv', *(('Scripts', 'python.exe') if WIN else ('bin', 'python'))); A = sys.argv[1:]
if os.path.exists(VPY) and os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(VENV)) and A[:1] != ['setup']: sys.exit(subprocess.call([VPY, '-X', 'utf8', '-B', os.path.abspath(__file__), *A]))
for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8', errors='replace')
def opt(k, d=None):
    if k not in A: return d
    i = A.index(k); v = A[i + 1]; del A[i:i + 2]; return v
def flag(k): return k in A and (A.remove(k) or True)
say = lambda *a: print(*a, flush=True)
def stop(t): say(t); sys.exit(1)
OIDN = 'https://github.com/RenderKit/oidn/releases/download/v2.5.1/'
def oidn():
    lib = J('oidn', *(('bin', 'OpenImageDenoise.dll') if WIN else ('lib', 'libOpenImageDenoise.2.dylib' if MAC else 'libOpenImageDenoise.so.2')))
    if os.path.exists(lib): return True
    arm = platform.machine().lower() in ('arm64', 'aarch64'); n = 'oidn-2.5.1.x64.windows.zip' if WIN else f"oidn-2.5.1.{'arm64' if arm else 'x86_64'}.macos.tar.gz" if MAC else f"oidn-2.5.1.{'aarch64' if arm else 'x86_64'}.linux.tar.gz"; d = J('oidn'); os.makedirs(d, exist_ok=True); f = os.path.join(d, n)
    if not os.path.exists(f):
        say('下载去噪库', OIDN + n); ok = shutil.which('curl') and subprocess.call(['curl', '-L', '--fail', '--retry', '3', '-o', f + '.part', OIDN + n]) == 0
        if not ok:
            try: import urllib.request; urllib.request.urlretrieve(OIDN + n, f + '.part'); ok = True
            except Exception as e: say(e)
        if not ok: stop(f'没下下来。用浏览器下载 {OIDN + n}\n放进 {d} 再跑一次 setup')
        os.replace(f + '.part', f)
    t = os.path.join(d, 'x'); shutil.rmtree(t, ignore_errors=True); shutil.unpack_archive(f, t); top = os.path.join(t, os.listdir(t)[0])
    for k in os.listdir(top): shutil.rmtree(os.path.join(d, k), ignore_errors=True) if os.path.isdir(os.path.join(d, k)) else None; os.replace(os.path.join(top, k), os.path.join(d, k))
    shutil.rmtree(t, ignore_errors=True); os.remove(f); return os.path.exists(lib)
def bvh():
    f = J('src', 'bvh.dll' if WIN else 'bvh.dylib' if MAC else 'bvh.so'); import ctypes
    try: ctypes.CDLL(f); return
    except OSError: pass
    cc = next((c for c in ('clang', 'gcc', 'cc') if shutil.which(c)), None); cc or stop('这台机器要自己编译 src/bvh.c，先装一个 C 编译器（gcc 或 clang），再跑一次 setup'); subprocess.run([cc, '-O3', '-march=native', '-shared', *([] if WIN else ['-fPIC']), '-o', f, J('src', 'bvh.c'), *([] if WIN else ['-lm', '-lpthread'])], check=True)
def setup():
    if sys.version_info < (3, 10): stop('要 Python 3.10 以上，64 位')
    if not os.path.exists(VPY): say('建一个单独的 Python 环境 .venv'); subprocess.run([sys.executable, '-m', 'venv', VENV], check=True)
    q = opt('--index-url'); pip = [VPY, '-m', 'pip', 'install', '--disable-pip-version-check', *(['--index-url', q] if q else [])]; e = dict(os.environ)
    if MAC and os.path.exists('/etc/ssl/cert.pem'): e.setdefault('PIP_CERT', '/etc/ssl/cert.pem')
    for f in ['requirements.txt'] + (['requirements-listen.txt'] if '--listen' in A else []): say('装', f); subprocess.run([*pip, '-r', J(f)], check=True, env=e)
    oidn() or stop('去噪库没装好'); bvh(); say('试画一张…'); f = J('out', '试画.png')
    if subprocess.call([VPY, '-X', 'utf8', '-B', os.path.abspath(__file__), 'still', '3.3', '--demo', '--size', '640x360', '--spp', '8', '--out', f]) or not os.path.exists(f): stop('没画出来。把上面的报错原样贴给 AI 看；常见的是显卡驱动太旧，或者没有独立显卡')
    say('装好了，试画的在', f)
def environ(demo=False, ref=None):
    e = dict(os.environ); e['PYTHONUTF8'] = '1'; e['PYTHONDONTWRITEBYTECODE'] = '1'; e.setdefault('PV_SONG', J('reference', 'song') if ref else J('demo', 'song') if demo else J('mine', 'song')); e['PYTHONPATH'] = os.pathsep.join(([J('reference')] if ref else [J('demo') if demo else J('mine')]) + [R, J('src')]); os.makedirs(J('out', 'bits'), exist_ok=True); return e
def py(e, *a, **k): return subprocess.run([sys.executable, '-X', 'utf8', '-B', '-u', *map(str, a)], cwd=J('src'), env=e, **k)
def plan(e, m):
    """时间线上有哪些镜头；墙怎么裂之类的先在这儿算好"""
    r = py(e, '-c', f"import json,importlib; m=importlib.import_module({m!r})\ntry:\n    from fx.base import PREP\n    for f in PREP: f()\nexcept ImportError: pass\nprint('PLAN'+json.dumps([[s.t0,s.t1] for s in m.S]))", stdout=subprocess.PIPE, encoding='utf-8'); L = [x for x in r.stdout.splitlines() if x.startswith('PLAN')]
    if r.returncode or not L: stop('时间线读不进来，看上面的报错')
    P = json.loads(L[0][4:]); P or stop('时间线上一个镜头也没有'); bad = [(a[1], b[0]) for a, b in zip(P, P[1:]) if abs(a[1] - b[0]) > 1e-6]
    if bad: stop('镜头没接上：' + '，'.join(f'一个到 {a:.3f} 秒，下一个从 {b:.3f} 秒开始' for a, b in bad))
    return P
def main():
    if not A or A[0] in ('-h', '--help', 'help'): say(__doc__); return
    c = A.pop(0)
    if c == 'setup': return setup()
    if not os.path.exists(VPY) and c not in ('song',):
        try: import numpy, wgpu
        except ImportError: stop('先装环境：python run.py setup')
    demo, ref = flag('--demo'), opt('--ref'); e = environ(demo, ref); m = ref or 'film'; size = opt('--size'); spp = opt('--spp'); out = opt('--out'); PY_ = lambda *a: py(e, *a).returncode and sys.exit(1)
    if c == 'song':
        if not A: stop('python run.py song 歌.mp3 歌词.txt')
        f = [os.path.abspath(x) if os.path.exists(x) else x for x in A]; os.makedirs(J('mine', 'song'), exist_ok=True); return PY_('listen.py', *f, '--out', J('mine', 'song'))
    if c == 'word': return PY_(J('check', 'words.py'), out or J('out', '写字.png'), *A)
    if c == 'model': return PY_(J('check', 'model.py'), A[0], os.path.abspath(A[1]), *A[2:], out or J('out', f'模型_{A[0]}.png'))
    if c == 'look': return PY_(J('check', 'look.py'), os.path.abspath(A[0]), out or os.path.splitext(os.path.abspath(A[0]))[0] + '_摊开.jpg', *A[1:])
    if c == 'draft':
        f = J('mine', 'film.py')
        if os.path.exists(f) and not flag('--force'): stop('mine/film.py 已经有了，不覆盖。想重新排就加 --force，旧的会改名留着')
        if os.path.exists(f): os.replace(f, f[:-3] + time.strftime('_%m%d_%H%M%S.py'))
        return PY_(J('check', 'draft.py'), f)
    if not ref:
        if not os.path.exists(os.path.join(e['PV_SONG'], 'cues.json')): stop('还没听歌：python run.py song 歌 歌词')
        if not os.path.exists(J('demo' if demo else 'mine', 'film.py')): stop('还没有时间线：python run.py draft')
    P = plan(e, m); a0, b0 = P[0][0], P[-1][1]; song = os.path.join(e['PV_SONG'], 'song.wav'); name = m if not demo else 'demo'
    if c == 'dry': return PY_(J('check', 'dry.py'), m, *(A[:2] or (a0, b0)), *(A[2:3] or ('2',)))
    if c == 'still':
        T = [float(x) for x in A] or [a + (b - a) * q for a, b in P for q in (.2, .55, .9)]; T = [t for t in T if a0 <= t < b0]; T or stop('这些时间不在片子里'); W, H = (size or '960x540').split('x'); PY_('still.py', m, W, H, spp or 12, *(f'{t:.3f}' for t in T)); F = [J('out', f'{m}_{t:.2f}.png') for t in T]; o = os.path.abspath(out) if out else F[0] if len(F) == 1 else J('out', '单张一览.png')
        if len(F) > 1: PY_('sheet.py', o, min(3, len(F)), 640, *F)
        elif o != F[0]: shutil.copyfile(F[0], o)
        return say('在', o)
    sys.path.insert(0, J('src')); from ff import ffmpeg
    if c == 'clip':
        a, b = max(float(A[0]), a0), min(float(A[1]), b0); W, H = (size or '1280x720').split('x'); q = f'{name}_{a:.1f}-{b:.1f}'; PY_('cut.py', 'bits/' + q, m, a, b, W, H, spp or 10); v = J('out', 'bits', q + '.mp4')
    elif c == 'film':
        a, b = a0, b0; W, H = (size or '1920x1080').split('x'); spp = spp or 12; k = f'{m}{W}x{H}x{spp}'; name += f'_{H}'; v = J('out', name + '.mp4'); mark = J('out', 'bits', name + '.key'); now = finger(demo, ref) + k; old = open(mark, encoding='utf-8').read() if os.path.exists(mark) else ''; go = []
        if old.split(' ')[0] == now: go = ['cont' + old.split(' ')[1]]; say('接着上次断的地方画')
        else: open(mark, 'w', encoding='utf-8').write(now + ' ' + time.strftime('%Y%m%d%H%M%S', time.localtime(time.time() - 1)))
        PY_('roll.py', name, m, a, b, W, H, spp, 3, *go)
    else: stop(f'不认得 {c}\n' + __doc__)
    if not os.path.exists(song): return say('在', v, '（没有声音，因为没有 song.wav）')
    o = os.path.abspath(out) if out else J('out', f'{name}_带声音.mp4' if c == 'film' else q + '.mp4'); subprocess.run([ffmpeg(), '-y', '-v', 'error', '-i', v, '-ss', f'{a:.4f}', '-t', f'{b - a:.4f}', '-i', song, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', o], check=True); say('在', o)
def finger(demo, ref):
    """画面由哪些文件决定：有一个变了，就不能接着用上次画好的"""
    import hashlib; h = hashlib.md5()
    for d in (J('src'), J('fx'), J('reference') if ref else J('demo') if demo else J('mine')):
        for r, ds, fs in sorted(os.walk(d)):
            for n in sorted(fs):
                if n.endswith(('.py', '.wgsl')) or n in ('cues.json', 'lyrics.json'): h.update(open(os.path.join(r, n), 'rb').read())
    return h.hexdigest()[:16]
if __name__ == '__main__': main()
