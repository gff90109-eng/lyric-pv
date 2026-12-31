"""60 fps CMU clips. load() -> (arrays, name_to_index)."""
import json
from functools import lru_cache
from pathlib import Path
import numpy as np

_DIR = Path(__file__).resolve().parent

@lru_cache(maxsize=1)
def _read():
    meta = json.loads((_DIR / "clips.json").read_text(encoding="utf-8"))
    with np.load(_DIR / "clips.npz", allow_pickle=False) as archive:
        arrays = dict(archive)
    return arrays, {m["name"]: i for i, m in enumerate(meta)}, meta

def load():
    """Return a cached dict of arrays and the name to index map."""
    return _read()[:2]

def at(name, t):
    """Linearly interpolate an in-place pose, in units of standing height."""
    arrays, index, meta = _read()
    i = index[name]
    start = int(arrays["start"][i])
    end = int(arrays["count"][i]) - 1
    f = float(t) * 60
    f = f % end if meta[i]["loop"] else min(end, max(0., f))
    k = min(int(f), end - 1)
    a, b = arrays["pos"][start+k:start+k+2]
    return a + (b-a) * np.float32(f-k)
