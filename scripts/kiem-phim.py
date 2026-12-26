#!/usr/bin/env python3
"""Kiểm tra phim đã dựng trước khi đăng: kiem-phim.py <slug>. Mã thoát 1 = chưa được đăng."""
import json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(os.environ.get('PHIM_ROOT', '/Volumes/External/phim-youtube'))
MIN_SECONDS, MAX_UNVERIFIED = 8 * 60, 15 * 60
CREDITS = ('VieNeu', 'Fluent Emoji', 'Be Vietnam Pro', 'Giọng đọc:', 'Phông chữ:')
ok = True


def check(good, text):
    global ok
    ok = ok and bool(good)
    print('ĐẠT ' if good else 'HỎNG', text)


def out(*cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout + r.stderr


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    d = ROOT / 'films' / slug
    goi = (d / 'goi.sh').read_text()
    # vài phim làm lại giữ tên mp4 cũ, nên đọc tên trong goi.sh
    name = re.search(r'\bf=([\w-]+\.mp4)', goi)
    mp4 = d / (name[1] if name else f'{slug}.mp4')
    if not mp4.exists():
        sys.exit(f'HỎNG chưa có {mp4}')
    v = json.loads(out('ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries',
                       'stream=width,height,nb_read_packets:format=duration', '-of', 'json', str(mp4)))
    s, dur = v['streams'][0], float(v['format']['duration'])
    want = int((d / 'frames.txt').read_text())
    check(int(s['nb_read_packets']) == want, f"khung hình {s['nb_read_packets']} / {want}")
    check((s['width'], s['height']) == (1920, 1080), f"cỡ {s['width']}x{s['height']}")
    check(dur >= MIN_SECONDS, f'dài {int(dur // 60)}:{int(dur % 60):02d} (cần từ 8:00)')
    if dur > MAX_UNVERIFIED:
        print('XEM  trên 15 phút: chỉ đăng được ở kênh đã xác minh điện thoại')
    check(mp4.stat().st_mtime >= (d / 'mix2.wav').stat().st_mtime, 'mp4 mới hơn bản trộn tiếng')
    log = out('ffmpeg', '-hide_banner', '-i', str(mp4), '-vn', '-af', 'ebur128,silencedetect=n=-45dB:d=4', '-f', 'null', '-')
    loud = float((re.findall(r'I:\s+(-?[\d.]+) LUFS', log) or ['-99'])[-1])
    check(-18 <= loud <= -14, f'âm lượng {loud} LUFS')
    gaps = re.findall(r'silence_start: ([\d.]+)', log)
    if gaps:
        print('XEM  im lặng trên 4 giây tại', ', '.join(gaps[:8]))
    srt = (d / 'subtitles_vi.srt').read_text()
    subs = [b.split('\n', 2)[2].strip() for b in srt.strip().split('\n\n')]
    longest = max(map(len, subs))
    check(longest <= 75, f'phụ đề {len(subs)} dòng, dài nhất {longest} ký tự')
    odd = [x for x in subs if re.search(r'<<|[{}|\[\]]|~\d', x)]
    check(not odd, 'phụ đề không dính ký hiệu kịch bản' + (f': {odd[:3]}' if odd else ''))
    title = re.search(r"\bT='([^']*)'", goi)
    check(title and 0 < len(title[1]) <= 100, f"tiêu đề {len(title[1]) if title else 0} ký tự: {title[1] if title else 'không thấy'}")
    twin = [g.parent.name for g in d.parent.glob('*/goi.sh') if title and g.parent != d and f"T='{title[1]}'" in g.read_text(errors='ignore')]
    check(not twin, 'tiêu đề không trùng phim khác' + (f', đang trùng: {twin}' if twin else ''))
    desc = (d / 'mo-ta.txt').read_text()
    check(len(desc) < 4900 and not re.search('[<>]', desc), f'mô tả {len(desc)} ký tự')
    check('0:00' in desc and 'NGUỒN' in desc or (d / 'tam.py').exists(), 'mô tả có mốc 0:00 và nguồn')
    found = [w for w in CREDITS if w in desc]
    check(not found, 'mô tả không ghi công' + (f', còn: {found}' if found else ''))
    pack = Path(re.search(r'\bW=(\S+?);', goi)[1])
    same = (pack / mp4.name).exists() and (pack / mp4.name).stat().st_size == mp4.stat().st_size
    check(same and (pack / 'dien.js').exists() and (pack / 'subtitles_vi.srt').exists(), f'gói đăng đủ và đúng bản: {pack.name}')
    print('\nMở tong.jpg và ảnh bìa để xem bằng mắt.' if ok else '\nCHƯA ĐĂNG: sửa các dòng HỎNG trước.')
    sys.exit(0 if ok else 1)


main()
