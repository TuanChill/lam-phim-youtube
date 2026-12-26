# Vẽ cảnh và xem ảnh

## Ghép tệp cảnh vào phim

Cảnh tự vẽ có tên `dg:tivi`: `dg` là tiền tố riêng của phim, `tivi` là tên cảnh. Mã vẽ nằm trong tệp js riêng, `lap.py` lấy
`film.goc.js`, thay vài dòng bằng hàm `R("đoạn cũ","đoạn mới")` rồi nối tệp đó vào thành `film.js`. Có hai kiểu, tùy phim mẫu:

**Bốn kênh nói chuyện** (Mây, Tò Mò, Ví Nhỏ, Đi Làm): hàm `dg(c,v,s,t,li)`.

```js
function dg(c,v,s,t,li){            // c: canvas 1920×1080, v: 'tivi', s: cảnh, t: giây, li: thứ tự câu đang đọc
 const l=s.lines[li]||s.lines[0],k=cl((t-l.t0)/(l.t1-l.t0));   // k: 0→1 theo câu đang đọc
 if(v==='tivi'){c.fillStyle='#1c2440';c.fillRect(0,0,W,H);
  person(c,1400,900,1.1,'nam',{t,mood:'happy',mouth:0,talking:false,pose:POSE.open,look:-1})}}
```
```python
# trong lap.py: đọc thêm dg.js vào b, rồi nối nhánh mới ngay trước nhánh của phim cũ
R("if(k==='gm')return","if(k==='dg')return dg(c,v,s,t,li);if(k==='gm')return")
```

**Hiên Nhà**: hàm `lsn(c,s,t)` tự tách tên từ `s.bg`, gọi bằng `s.bg.startsWith('ls:')?lsn(c,s,t):`, và tiền tố phải thêm vào
biểu thức `!/^(voi-|map-|…|bd:|ls:)/` ở chỗ nạp nền.

Hai chỗ hay quên trong `lap.py`:
- **Nền có sẵn phải được nạp.** Kịch bản dùng `@office` thì thêm `'office'` vào danh sách `'theatre','library',…`. Quên thì
  `quet.sh` báo `drawImage … not of type`, và từ cảnh đó trở đi đều lỗi.
- **Biểu tượng năm thẻ chương**: danh sách `['…','…'][s.n-1]`.

`trang-thai.py <slug>` liệt kê cảnh có trong kịch bản mà chưa thấy trong mã vẽ.

Rồi `node icon.mjs` (thêm biểu tượng, in `THIEU` nếu không có tên đó), `python3 lap.py`, `node --check film.js`.

**Truyện ngủ** ghép hai bước: `python3 lap.py` (cảnh riêng của phim, ví dụ `cp.js`, thành `canh.js`) rồi `python3 dung-film.py` (thành
`film.js`). Chỉ chạy một bước thì vẫn thấy hình cũ. Hàm cảnh lấy mốc theo số thứ tự câu, nên đổi kịch bản mà chưa vẽ lại thì
`quet.sh` báo `reading 't0'`.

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

- Nhân vật có sẵn ở bốn kênh nói chuyện: `may nam lan khoa vy phong tung hung sep co be ase`. Khung Hiên Nhà có thêm nhân vật
  lịch sử. Xem đủ bằng `grep -oE "\b[a-z0-9]+:\{skin" film.goc.js`.
- Nét mặt: `talk happy calm sad worried sly surprised`. Tư thế: `POSE.` `down hip point point2 open chin both shy arms wave`.
- Nền có sẵn: `ls -L bg`. Bốn kênh nói chuyện dùng chung một bộ (office, living, cafe, kitchen, park, lab, town…).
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

`mix.py` đặt tiếng động theo tên cảnh. Phim mới phải thay phần của phim cũ: khối `for s in T['scenes']` có `startswith('gm:')`, và
mọi dòng xử lý giọng riêng cho một cảnh cũ (như `D2=`, `GIONG=` trong `giong-minh-dai`, để thành `GIONG={}`). Mỗi track `F`, `J`
cần ít nhất một tiếng, track rỗng làm cả bản trộn hỏng (`peak nan`). Tiếng
được tổng hợp bằng code, để nhỏ dưới giọng. Truyện ngủ có tiếng nền liên tục (mưa, nước, dế) và nghe lại phần đó.
Nhớ `python3 -m py_compile mix.py` trước khi đưa vào hàng máy.
