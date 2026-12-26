#!/usr/bin/env python3
"""Phim nào đang dở, dở ở bước nào, lệnh kế tiếp: trang-thai.py [slug …]   (không ghi slug = mọi phim chưa xong)"""
import json, os, re, sys
from pathlib import Path

FILMS = Path(os.environ.get('PHIM_ROOT', '/Volumes/External/phim-youtube')) / 'films'
SHARED = {'film.js', 'film.goc.js', 'kit.js', 'chars.js', 'canh.js', 'goc.js'}


def load(p, default):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return default


def movie(d):
    # vài phim làm lại giữ tên mp4 cũ, nên đọc tên trong goi.sh
    goi = d / 'goi.sh'
    m = re.search(r'\bf=([\w-]+\.mp4)', goi.read_text(errors='ignore')) if goi.exists() else None
    return d / (m[1] if m else f'{d.name}.mp4')


def undrawn(d):
    """Cảnh tự vẽ (dg:tivi) mà tên không thấy trong tệp js riêng của phim."""
    code = '\n'.join(p.read_text(errors='ignore') for p in d.glob('*.js') if p.name not in SHARED)
    names = {s['bg'].split(':', 1)[1] for s in load(d / 'scenes.json', []) if ':' in (s.get('bg') or '')}
    return sorted(n for n in names if not re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", code))


def status(d):
    slug, run = d.name, f'zsh $F/khoa.sh zsh $F/{d.name}'
    lines = [l['id'] for l in load(d / 'lines.json', [])]
    if not lines:
        return 'chưa có kịch bản', 'viết script1.txt, script2.txt rồi python3 parse.py'
    mp4, mix = movie(d), d / 'mix2.wav'
    if mp4.exists() and (not mix.exists() or mp4.stat().st_mtime >= mix.stat().st_mtime):
        goi = d / 'goi.sh'
        m = re.search(r'\bW=(\S+?);', goi.read_text(errors='ignore')) if goi.exists() else None
        if m and Path(m[1]).is_dir():
            return 'đã dựng, chờ đăng', f'python3 $K/scripts/kiem-phim.py {slug}, rồi references/dang-youtube.md'
        return 'xong', ''
    note = undrawn(d)
    note = f' | có thể chưa vẽ: {", ".join(note)}' if note else ''
    if mix.exists():
        return 'đã trộn tiếng, chờ dựng' + note, f'zsh $F/quet.sh $F/{slug} && {run}/dung.sh'
    takes = [p.stem for p in (d / 'voices/cand').glob('*.wav')]
    missing = [i for i in lines if not any(t.startswith(i) for t in takes)]
    if len(missing) == len(lines):
        return 'chưa thu giọng' + note, f"{run}/thu.sh 0 2 ''"
    if missing:
        return f'thu dở, thiếu {len(missing)}/{len(lines)} câu' + note, \
            f"ghi {json.dumps(missing)} vào bad.json, rồi {run}/thu-them.sh 0 2 ''"
    scores = {}
    for p in d.glob('scores*.json'):
        scores.update(load(p, {}))
    left = [t for t in takes if t not in scores]
    if left or not (d / 'scores.json').exists():
        return f'thu đủ, còn {len(left)}/{len(takes)} bản chưa chấm' + note, \
            f"echo '[]' > $F/{slug}/bad.json; {run}/thu-them.sh 0 2 ''   # không thu thêm, chỉ chấm nốt"
    bad = load(d / 'bad.json', [])
    return f'đã chấm, {len(bad)} câu cần xem' + note, f'cd $F/{slug}; python3 ../xembad.py; sửa bad.json; {run}/tiep.sh'


def main():
    if not FILMS.is_dir():
        sys.exit(f'Không thấy {FILMS}. Ổ External đã cắm chưa?')
    names = sys.argv[1:]
    dirs = [FILMS / n for n in names] if names else sorted(
        (p.parent for p in FILMS.glob('*/goi.sh')), key=lambda p: p.stat().st_mtime, reverse=True)
    for d in dirs:
        if not d.is_dir():
            print(f'{d.name}: không có thư mục này')
            continue
        state, cmd = status(d)
        if names or state != 'xong':
            print(f'{d.name}: {state}' + (f'\n    → {cmd}' if cmd else ''))


main()
