#!/bin/zsh
# Kiểm tra trước khi làm phim. Chỉ đọc, không sửa gì. Mã thoát 1 = chưa làm được.
R=${PHIM_ROOT:-/Volumes/External/phim-youtube}; F=$R/films; loi=0
ok() { echo "ĐẠT   $1" }
hong() { echo "THIẾU $1"; loi=1 }
if [ ! -d $F ]; then
  hong "ổ External chưa cắm (không thấy $F). Nhờ người dùng cắm ổ, đừng tạo lại thư mục."
  exit 1
fi
ok "ổ External, còn trống $(df -h $R | tail -1 | awk '{print $4}')"
for f in khoa.sh quet.sh anhthu.sh remap.py xembad.py; do [ -f $F/$f ] || hong "$F/$f"; done
[ -x $F/.vieneu-venv/bin/python ] && ok "môi trường giọng đọc" || hong "$F/.vieneu-venv (uv venv --python 3.12, cài vieneu và faster-whisper)"
for c in node ffmpeg ffprobe python3 chrome-profile; do command -v $c >/dev/null && ok $c || hong "lệnh $c"; done
if [ -d $F/.may-ban ]; then
  p=$(cat $F/.may-ban/pid 2>/dev/null)
  if [ -n "$p" ] && kill -0 $p 2>/dev/null; then echo "BẬN   $(ps -o etime=,command= -p $p | cut -c1-150)"
  else echo "KHÓA  tiến trình cũ đã chết, khoa.sh sẽ tự bỏ khóa"; fi
else ok "máy đang rảnh"; fi
q=$(ps -axo command | grep "khoa.sh zsh" | grep -v grep | wc -l | tr -d ' '); echo "HÀNG  $q việc đang chạy hoặc chờ"
exit $loi
