"""Paint.shoot hook. Attach once: p.clean = Clean(p.g, mix=0.).
mix is the fraction of unfiltered radiance retained (1 bypasses filtering).
"""
import ctypes as ct
import sys
from pathlib import Path
import warnings

import numpy as np
from gpu import BU, wgpu

MAC, WIN = sys.platform == 'darwin', sys.platform == 'win32'
_BIN = Path(__file__).resolve().parents[1] / 'oidn' / ('bin' if WIN else 'lib')
_CUDA, _CPU, _HALF3 = 5 if MAC else 3, 1, 259      # on the Mac the card speaks Metal


def _library():
    # Absolute path, using Windows' DLL_LOAD_DIR search for its dependencies.
    dll = ct.CDLL(str(_BIN / ('libOpenImageDenoise.2.dylib' if MAC else 'OpenImageDenoise.dll' if WIN else 'libOpenImageDenoise.so.2')))
    ptr, name, num, size = ct.c_void_p, ct.c_char_p, ct.c_int, ct.c_size_t

    def bind(fn, result, *args):
        f = getattr(dll, 'oidn' + fn)
        f.restype, f.argtypes = result, args

    bind('NewDevice', ptr, num)
    bind('CommitDevice', None, ptr)
    bind('GetDeviceError', num, ptr, ct.POINTER(name))
    bind('GetDeviceInt', num, ptr, name)
    bind('NewBuffer', ptr, ptr, size)
    bind('WriteBuffer', None, ptr, size, size, ptr)
    bind('ReadBuffer', None, ptr, size, size, ptr)
    bind('NewFilter', ptr, ptr, name)
    bind('SetFilterImage', None, ptr, name, ptr, num, size, size, size, size, size)
    bind('SetFilterBool', None, ptr, name, ct.c_bool)
    for fn in ('CommitFilter', 'ExecuteFilter', 'ReleaseFilter', 'ReleaseBuffer', 'ReleaseDevice'):
        bind(fn, None, ptr)
    return dll


class _RT:
    """Persistent OIDN RT filter. Output aliases the first (color) plane."""
    def __init__(self, lib, kind, w, h):
        self.lib, self.kind = lib, kind
        self.device = self.buffer = self.filter = None
        try:
            self.device = lib.oidnNewDevice(kind)
            self.check(self.device)
            d = self.device
            lib.oidnCommitDevice(d)
            self.check()
            self.version = lib.oidnGetDeviceInt(d, b'version')
            actual = lib.oidnGetDeviceInt(d, b'type')
            self.check()
            if actual != kind or self.version != 20501:
                raise RuntimeError(f'unexpected OIDN device {actual}, version {self.version}')
            plane = w * h * 8
            self.buffer = lib.oidnNewBuffer(d, 3 * plane)
            self.check(self.buffer)
            self.filter = f = lib.oidnNewFilter(d, b'RT')
            self.check(f)
            for key, index in ((b'color', 0), (b'albedo', 1), (b'normal', 2), (b'output', 0)):
                lib.oidnSetFilterImage(f, key, self.buffer, _HALF3, w, h, index * plane, 8, w * 8)
            lib.oidnSetFilterBool(f, b'hdr', True)
            lib.oidnSetFilterBool(f, b'cleanAux', False)  # noisy coverage, especially near defocused edges
            self.check()
            lib.oidnCommitFilter(f)  # default high quality
            self.check()
        except Exception:
            self.close()
            raise

    def check(self, handle=True):
        message = ct.c_char_p()
        code = self.lib.oidnGetDeviceError(self.device, ct.byref(message))
        if code or not handle:
            raise RuntimeError(f'OIDN error {code}: {(message.value or b"null handle").decode(errors="replace")}')

    def process(self, src, dst):
        self.lib.oidnWriteBuffer(self.buffer, 0, src.nbytes, src.ctypes.data)
        self.check()
        self.lib.oidnExecuteFilter(self.filter)
        self.check()
        self.lib.oidnReadBuffer(self.buffer, 0, dst.nbytes, dst.ctypes.data)
        self.check()

    def close(self):
        if self.filter:
            self.lib.oidnReleaseFilter(self.filter)
            self.filter = None
        if self.buffer:
            self.lib.oidnReleaseBuffer(self.buffer)
            self.buffer = None
        if self.device:
            self.lib.oidnReleaseDevice(self.device)
            self.device = None

    def __del__(self):
        self.close()


class Clean:
    def __init__(self, g, mix=1.):
        if not 0. <= mix <= 1.:
            raise ValueError('mix must be between 0 and 1')
        self.g, self.mix = g, float(mix)
        self._lib = self._rt = self._size = None
        self._kind = _CUDA

    def __bool__(self):
        # Paint.shoot can omit AUX entirely in bypass mode.
        return self.mix != 1.

    @property
    def backend(self):
        return ('CUDA' if self._kind == _CUDA else 'CPU') if self._rt else 'inactive'

    def close(self):
        if self._rt:
            self._rt.close()
            self._rt = None
        if self._size:
            self.g.flush()
            self._mapped.destroy()
            self._planes.free()
            self._out.free()
            self._host = self._size = None

    def _resize(self, size):
        self.close()
        g = self.g
        if self._lib is None:
            self._lib = _library()
        self._pack = g.comp('clean/pack.wgsl')
        self._finish = g.comp('clean/pack.wgsl', FINISH=1)
        n = size[0] * size[1]
        self._mapped = g.dev.create_buffer(size=n * 24, usage=BU.MAP_READ | BU.COPY_DST)
        self._planes = g.buf(n * 24)
        self._out = g.buf(n * 16)
        self._host = np.empty(n * 8, np.uint8)
        self._size = size

    def _filter(self, src):
        try:
            if self._rt is None:
                self._rt = _RT(self._lib, self._kind, *self._size)
            self._rt.process(src, self._host)
        except RuntimeError as err:
            if self._kind != _CUDA:
                raise
            if self._rt:
                self._rt.close()
                self._rt = None
            warnings.warn(f'CUDA unavailable ({err}), retrying on CPU', RuntimeWarning)
            self._kind = _CPU
            self._filter(src)

    def __call__(self, paint, seed):
        if self.mix == 1.:
            return paint.acc
        g = self.g
        size = paint.vw, paint.vh
        if size != self._size:
            self._resize(size)
        u = dict(res=size, keep=self.mix)
        g(self._pack, size, u, radiance=paint.acc, guides=paint.aux, planes=self._planes)
        g.end()
        buf = self._mapped
        g.enc.copy_buffer_to_buffer(self._planes.b, 0, buf, 0, self._planes.n)
        g.flush()
        buf.map_sync(wgpu.MapMode.READ)
        try:
            # OIDN copies synchronously. No CPU conversion or second readback.
            self._filter(np.frombuffer(buf.read_mapped(copy=False), dtype=np.uint8))
        finally:
            buf.unmap()
        self._planes.put(self._host)
        g(self._finish, size, u, radiance=paint.acc, filtered=self._planes, guides=paint.aux, result=self._out)
        return self._out
