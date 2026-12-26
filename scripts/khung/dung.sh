#!/bin/zsh
# Dựng phim: 4 đoạn song song, ghép với mix2.wav, kiểm tra, đóng gói để đăng
cd "${0:A:h}" || exit 1; S=${PWD:t}
for f in frames.txt mix2.wav film.js; do [ -s $f ] || { echo "THIEU $f"; exit 1 }; done
rm -f seg/[0-3].mp4(N) $S.mp4; zsh renderall.sh; tail -qn1 seg/[0-3].log
for i in 0 1 2 3; do [ -f seg/$i.mp4 ] || { echo "THIEU DOAN $i, DUNG LAI"; cat seg/$i.log; exit 1 }; done
ffmpeg -y -v error -f concat -i seg/list.txt -i mix2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $S.mp4 || exit 1
python3 mo-ta.py && node thumb.mjs || { echo "HONG mo ta hoac anh bia, chua dong goi"; exit 1 }
zsh kiem.sh 2>&1 | tr '\r' '\n' | /usr/bin/grep -v "^frame="; zsh goi.sh
