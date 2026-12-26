#!/usr/bin/env python3
"""Tạo thư mục phim mới từ khung của một phim đã xong: phim-moi.py <slug mẫu> <slug mới>"""
import json, os, re, shutil, sys
from pathlib import Path

KHUNG = Path(__file__).resolve().parent / 'khung'
ROOT = Path(os.environ.get('PHIM_ROOT', '/Volumes/External/phim-youtube'))
FILMS = ROOT / 'films'
# thứ sinh ra khi làm phim cũ, không thuộc khung
SKIP_DIRS = {'voices', 'seg', 'st', '__pycache__'}
SKIP_FILES = {'film.js', 'quet.tmp.mjs', 'lines.json', 'lines_old.json', 'scenes.json', 'timeline.json', 'bad.json',
              'frames.txt', 'mo-ta.txt', 'script1.txt', 'script2.txt', '.DS_Store'}
SKIP_EXT = {'.wav', '.mp4', '.srt', '.log', '.jpg', '.png'}
XUAT = '''import json,sys
# xuat.py <thư mục ảnh> <cảnh,cảnh>: bốn mốc trong mỗi câu của các cảnh tự vẽ
T=json.load(open('timeline.json'));o=[]
for s in T['scenes']:
    if (s.get('bg') or '')[3:] in sys.argv[2].split(','):
        for l in s['lines']:
            for q in(.22,.45,.66,.92):o.append('%.2f'%(l['t0']+(l['t1']-l['t0'])*q))
open(sys.argv[1]+'/moc.txt','w').write('\\n'.join(o));print(len(o))
'''


def is_kept(p):
    if p.is_dir():
        return p.name not in SKIP_DIRS
    return p.name not in SKIP_FILES and p.suffix not in SKIP_EXT and not p.name.startswith('scores')


def next_temp():
    used = [int(n) for g in FILMS.glob('*/goi.sh') for n in re.findall(r'youtube-tam-(\d+)', g.read_text(errors='ignore'))]
    return max(used, default=0) + 1


def retarget(text, old, new, temp):
    # chỉ đổi trong đường dẫn: slug có thể trùng một chữ trong tiêu đề
    o = re.escape(old)
    text = re.sub(rf'(films|thanh-pham)/{o}(?![\w-])', rf'\1/{new}', text)
    text = re.sub(rf'(?<![\w-]){o}\.mp4', f'{new}.mp4', text)
    return re.sub(r'youtube-tam-\d+', f'youtube-tam-{temp}', text)


def old_scenes(src, dst):
    # mix.py và cn.py của phim mẫu gọi thẳng tên cảnh cũ: để nguyên thì hỏng bước trộn hoặc có tiếng lạ
    try:
        scenes = json.loads((src / 'scenes.json').read_text())
    except (OSError, ValueError):
        return []
    pre = sorted({s['bg'].split(':')[0] for s in scenes if ':' in (s.get('bg') or '')})
    pat = re.compile('|'.join(f"'{re.escape(p)}[:']" for p in pre)) if pre else None
    return [f'{n}:{i}: {l.strip()[:140]}' for n in ('mix.py', 'cn.py', 'lap.py') if pat and (dst / n).exists()
            for i, l in enumerate((dst / n).read_text().split('\n'), 1) if pat.search(l)]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old, new = sys.argv[1:]
    src, dst = FILMS / old, FILMS / new
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', new):
        sys.exit('Slug chỉ gồm chữ thường không dấu, số và gạch nối.')
    if not src.is_dir():
        sys.exit(f'Không thấy phim mẫu {src}. Ổ External đã cắm chưa?')
    if dst.exists():
        sys.exit(f'{dst} đã có. Chọn slug khác hoặc làm tiếp phim đó.')
    temp = next_temp()
    dst.mkdir()
    for p in sorted(src.iterdir()):
        if not is_kept(p):
            continue
        if p.is_dir() and not p.is_symlink():
            shutil.copytree(p, dst / p.name, symlinks=True)
        else:
            shutil.copy2(p, dst / p.name, follow_symlinks=False)
    for d in ('voices/cand', 'seg', 'st'):
        (dst / d).mkdir(parents=True)
    (ROOT / 'thanh-pham' / new).mkdir(parents=True, exist_ok=True)
    (dst / 'st/xuat.py').write_text(XUAT)
    left = []
    for p in sorted(q for q in dst.iterdir() if q.suffix in {'.sh', '.py', '.mjs'} and not q.is_symlink()):
        text = retarget(p.read_text(), old, new, temp)
        p.write_text(text)
        left += [f'{p.name}:{i}: {l.strip()[:140]}' for i, l in enumerate(text.split('\n'), 1)
                 if re.search(rf'(?<![\w-]){re.escape(old)}(?![\w-])', l)]
    # bản chuẩn: phim mẫu đời cũ thiếu bước chặn đoạn dựng hỏng, có bản không hiểu <<0.6
    sleep = (dst / 'tam.py').exists()
    for name in ('dung.sh', 'tiep.sh') + (() if sleep else ('parse.py',)):
        shutil.copy2(KHUNG / name, dst / name)
    print(f'Đã tạo {dst}\nThư mục tạm khi đăng: .kenh-youtube-tam-{temp}')
    if left:
        print('Còn nhắc phim cũ, xem có phải sửa không:', *left, sep='\n  ')
    refs = old_scenes(src, dst)
    if refs:
        print('Dòng gọi tên cảnh của phim cũ, phải thay bằng cảnh mới:', *refs, sep='\n  ')
    print('Sửa tay: goi.sh (T=, thẻ), mo-ta.py, thumb.mjs, mix.py, lap.py; rồi viết script1.txt, script2.txt')


main()
