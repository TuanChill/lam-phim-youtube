#!/bin/zsh
# Thu lại các câu trong bad.json (nếu có) rồi trộn tiếng
cd "${0:A:h}" || exit 1
[ "$(python3 -c "import json;print(len(json.load(open('bad.json'))))")" = 0 ] || zsh thu-them.sh 2 4 '' || exit 1
rm -f mix.wav mix2.wav; zsh am.sh
[ -s mix2.wav ] || { echo "HONG buoc tron tieng: chua co mix2.wav, xem loi o tren (thuong do mix.py con tro toi canh cua phim cu)"; exit 1 }
I=$(ffmpeg -hide_banner -i mix2.wav -af ebur128 -f null - 2>&1 | /usr/bin/grep 'I:' | tail -1 | awk '{print $2}')
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 mix2.wav)
python3 - "$I" "$D" <<'P' || { rm -f mix2.wav; exit 1 }
import sys
try: i=float(sys.argv[1])
except ValueError: i=-99
d=float(sys.argv[2]);print(f'am luong {i} LUFS, dai {int(d//60)}:{int(d%60):02d}'+('' if d>=480 else '   CHUA DU 8 PHUT'))
if not -18<=i<=-14: print('HONG am luong: neu mix.py in "peak nan" thi co track rong, them it nhat mot tieng vao track do'); sys.exit(1)
P
