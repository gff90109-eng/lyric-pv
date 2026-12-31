"""逐字时刻：人声轨 + 每句的大概起止 → 每个字什么时候唱出来（MMS 强制对齐）"""
import json, numpy as np, torch, torchaudio, soundfile as sf, os, sys
from pypinyin import lazy_pinyin
H = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'mine'))
with open(os.path.join(H, 'lines.json'), encoding='utf-8') as f:
    L = json.load(f)
for i, r in enumerate(L): r['i'] = i
B = torchaudio.pipelines.MMS_FA; M = B.get_model(); tok, al = B.get_tokenizer(), B.get_aligner(); y, sr = sf.read(os.path.join(H, 'vocals.wav')); y = torchaudio.functional.resample(torch.tensor(y.mean(1) if y.ndim > 1 else y).float(), sr, 16000)
for r in L:
    a, b = max(r['t0'] - .7, 0), r['t1'] + .35; c = [q for q in r['text'] if q != ' ']; p = lazy_pinyin(''.join(c)); p = [q.replace('ü', 'v') for q in p]; w = y[int(a * 16000):int(b * 16000)][None]; w = w / (w.abs().max() + 1e-6) * .8
    with torch.inference_mode(): e, _ = M(w)
    s = al(e[0], tok(p)); k = w.shape[1] / e.shape[1] / 16000; r['ch'] = [[ch, round(a + q[0].start * k, 3), round(a + q[-1].end * k, 3), round(float(np.mean([z.score for z in q])), 2)] for ch, q in zip(c, s)]; print(r['i'], r['t0'], ' '.join(f'{q[1]:.2f}({q[3]:.1f})' for q in r['ch']), flush=True)
json.dump(L, open(H + '/chars.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
