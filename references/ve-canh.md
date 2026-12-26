# Vẽ cảnh và xem ảnh

## Ghép tệp cảnh vào phim

Mỗi phim có một tệp js riêng, ví dụ `dg.js`, với một hàm vẽ `function dgn(c,s,t)`: `c` là canvas 1920×1080, `s` là cảnh
trong `timeline.json`, `t` là giây. Trong đó rẽ nhánh theo tên cảnh sau dấu `:`. `lap.py` ghép các tệp thành `film.js`; khi
đổi tiền tố phải sửa đủ bốn chỗ trong `lap.py`:

1. danh sách tệp ghép, ví dụ `('goc.js','canh.js','dg.js')`;
2. biểu thức nhận tiền tố (`…|cv:|dg:`);
3. chỗ gọi hàm: `s.bg.startsWith('dg:')?dgn(c,s,t):`;
4. danh sách biểu tượng cho thẻ chương `[…][s.n-1]`.

Rồi `node icon.mjs` (thêm biểu tượng, in `THIEU` nếu không có tên đó), `python3 lap.py`, `node --check film.js`. Truyện ngủ
chạy `python3 dung-film.py` thay cho `lap.py`.

Trước khi đặt tên hàm hay hằng, tìm trong `film.js` xem đã có chưa: các tệp ghép chung một phạm vi nên trùng tên là hỏng cả
phim. Đồ vật, nhân vật, nền phim cũ dùng lại được bằng cách chép hàm sang.

Canh chuyển động theo mốc của câu đang đọc (`l.t0`, `l.t1` và phần trăm của câu), không theo số giây cố định, vì thời gian
sẽ đổi khi có giọng thật.

## Bố cục

| Chỗ | Quy tắc |
|---|---|
| Phụ đề | nằm quanh y = 1000, nên nhãn không xuống quá y = 930 |
| Tiêu đề cảnh | nằm quanh y = 62, nhãn tự vẽ bắt đầu từ y = 165–180 |
| Nhân vật | cỡ `z` 1,0–1,35. Đỉnh đầu khoảng `y − 555·z`, giữ từ 240 trở xuống |
| Chữ | không đè mặt, tóc, tay; không sát mép |
| Nhấp nháy | dưới 3 lần mỗi giây |

- `person()` cần đủ `mood` và `pose`, và id nhân vật phải có trong bảng nhân vật. Thiếu là phim dừng giữa chừng.
- Buồn là `'sad'`; không có `'cry'`. Chữ đậm dùng `'Bold'`; `'ExtraBold'` rơi về phông có chân.
- Mỗi câu nên có một thay đổi nhìn thấy được. Cảnh đứng yên quá 6–7 giây thì chán.
- Với chuyện buồn hay bạo lực trong lịch sử, vẽ gợi ý bằng đồ vật hoặc bóng, không vẽ máu me.

## Xem ảnh thử (thời gian tạm)

```
cd $F/<slug>; mkdir -p st/a1
python3 st/xuat.py st/a1 tivi,lanhha,ba
xargs env OUT=st/a1 nice -n 5 node render.mjs still < st/a1/moc.txt 2>&1 | /usr/bin/grep -A6 Error
ffmpeg -y -v error -framerate 1 -start_number 0 -i st/a1/%02d.jpg -vf "scale=560:-1,tile=5x7" st/a1/tam%d.png
```

`xuat.py` lấy bốn mốc trong mỗi câu của các cảnh đã nêu. Mở từng tấm `tam*.png` bằng Read và soi: chữ bị che, người lơ lửng, tay xuyên đồ vật, ảnh không khớp lời.
Sửa rồi xuất vào thư mục mới (`a2`, `a3`) để không lẫn ảnh cũ. Chi tiết nhỏ thì xem ảnh đơn cỡ lớn.

Sau khi trộn tiếng, xem lại toàn phim bằng `zsh ../anhthu.sh $PWD r1`, vì mốc thời gian đã đổi.

## Tiếng động

`mix.py` đặt tiếng động theo tên cảnh. Phim mới phải thay phần của phim cũ, nếu không sẽ có tiếng lạ hoặc im lặng. Tiếng
được tổng hợp bằng code, để nhỏ dưới giọng. Truyện ngủ có tiếng nền liên tục (mưa, nước, dế) và nghe lại phần đó.
Nhớ `python3 -m py_compile mix.py` trước khi đưa vào hàng máy.
