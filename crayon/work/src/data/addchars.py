"""补充本地汉字。用法见 crayon/README.md。"""
import argparse
import json
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description='从 Make Me a Hanzi 的 graphics.txt 提取指定字的笔画')
    ap.add_argument('graphics', type=Path)
    ap.add_argument('text', nargs='+', help='要补的字')
    args = ap.parse_args()
    out = Path(__file__).resolve().parents[3] / 'mine' / 'strokes.json'
    data = json.loads(out.read_text(encoding='utf-8')) if out.exists() else {}
    wanted = set(''.join(args.text)) - set(data)
    with args.graphics.open(encoding='utf-8') as source:
        for line in source:
            record = json.loads(line)
            char = record['character']
            if char in wanted:
                data[char] = record['medians']
                wanted.remove(char)
                if not wanted:
                    break
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True), encoding='utf-8')
    print('本地字数', len(data))
    if wanted:
        raise SystemExit('没找到这些字：' + ''.join(sorted(wanted)))

if __name__ == '__main__':
    main()
