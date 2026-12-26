---
name: lam-phim-youtube
description: "Làm trọn một phim YouTube 16:9 tiếng Việt, hoạt hình vẽ bằng code: chọn đề tài, đọc nguồn, viết kịch bản, thu giọng VieNeu, vẽ cảnh canvas, trộn tiếng, dựng, kiểm tra rồi đăng lên 6 kênh của người dùng (Mây Và La Bàn, Hiên Nhà Kể Sử, Tò Mò Mỗi Tối, Ví Nhỏ Kể Chuyện, Ngủ Ngon Nghe Kể, Đi Làm Bớt Mệt). Makes and publishes long-form Vietnamese code-animated YouTube films end to end."
when_to_use: "Dùng khi người dùng nói 'làm phim', 'gen video', 'làm thêm 1 phim', 'chạy song song 1 phim nữa', 'làm tiếp phim', 'gen lại phim cho dài hơn', 'đăng phim lên kênh', hoặc nhắc tên một trong 6 kênh, kể cả khi không nói chữ 'skill'. Không dùng cho reel dọc từ vựng tiếng Anh (dùng crayon-vocab-reel) hay video AI tạo bằng mô hình sinh hình."
argument-hint: "[kênh] [đề tài | slug phim cần làm tiếp]"
---

# Làm phim YouTube vẽ bằng code

Mỗi phim là một thư mục trong `/Volumes/External/phim-youtube/films/<slug>`. Hình là hàm JavaScript vẽ lên canvas
theo thời gian, giọng là VieNeu-TTS chạy trên máy, nên sửa được từng câu và từng cảnh. Bộ máy vẽ (nhân vật, nền, phông,
môi trường Python) nằm trên ổ External, không nằm trong skill này: phim mới luôn được chép khung từ một phim gần nhất
của cùng kênh.

Trong các lệnh dưới đây: `F=/Volumes/External/phim-youtube/films`, `K=~/.claude/skills/lam-phim-youtube`.

## Điều người dùng đã chốt (không hỏi lại)

- **Dài từ 8 phút trở lên**, thường 8–10 phút (1.800–2.200 chữ). Truyện ngủ 10–14 phút, luôn dưới 15 phút.
  Người dùng từng phàn nàn phim ngắn, vì kịch bản bị rút dần để ra nhanh. Thiếu thì thêm chuyện thật và ví dụ, không
  đọc chậm lại. Muốn đổi độ dài thì nói trước.
- **Giọng đọc nhanh**, nghỉ giữa câu ngắn (0,24 giây). Riêng truyện ngủ cố ý chậm.
- **Đăng công khai** khi qua hết kiểm tra kỹ thuật và bản quyền, kèm phụ đề tiếng Việt và một bình luận mở đầu.
- **Mô tả không có phần ghi công** giọng đọc, biểu tượng, phông chữ, hình vẽ, nhạc. Nguồn tham khảo thì vẫn ghi.
- **Lưu trên ổ External.** Thành phẩm ở `/Volumes/External/phim-youtube/thanh-pham/<slug>`.
- **Bản làm lại là video mới.** YouTube không cho thay video trên link cũ. Không ẩn hay xóa bản cũ nếu chưa được bảo.
- Trả lời người dùng bằng tiếng Việt.

Đề tài: người dùng nêu thì làm theo. Khi họ bảo cứ làm tiếp thì tự chọn, chia đều các kênh, không trùng phim cũ.
Làm đúng số phim được yêu cầu; họ bảo dừng thì dừng.

## Đọc thêm khi tới bước đó

| Tệp | Đọc khi |
|---|---|
| `references/kenh.md` | chọn kênh, giọng, phim mẫu; trước khi đăng |
| `references/kich-ban.md` | trước khi viết kịch bản |
| `references/ve-canh.md` | trước khi vẽ cảnh và xem ảnh thử |
| `references/dang-youtube.md` | trước khi tải lên |
| `references/loi-thuong-gap.md` | khi có lỗi lạ, hoặc phiên bị ngắt giữa chừng |

Lịch sử từng phim và link nằm trong bộ nhớ dự án, tệp `youtube-channels.md`.

## Quy trình

### 1. Kiểm tra máy và phim dở
```
zsh $K/scripts/kiem-tra.sh
python3 $K/scripts/trang-thai.py          # mọi phim chưa xong, dở ở bước nào, lệnh kế tiếp
```
Khi người dùng nói "làm tiếp", "continue", "xong chưa", hoặc phiên vừa bị ngắt, bắt đầu từ `trang-thai.py`: nó đọc tệp thật
trên ổ, đáng tin hơn ghi chú cũ. Làm nốt phim dở trước khi mở phim mới.

Ổ External chưa cắm thì dừng và nhờ người dùng cắm. `~/lemo-opuscar/films` chỉ là liên kết tới ổ này: tạo lại nó thành
thư mục thật sẽ làm phim nằm lạc trên ổ trong.

Máy chỉ chịu được **một việc nặng mỗi lúc** (thu giọng, trộn, dựng). Mọi việc nặng đi qua khóa chung và chạy nền; các
phim khác tự xếp hàng:
```
zsh $F/khoa.sh zsh $F/<slug>/<script>.sh
```
"Chạy song song" nghĩa là trong lúc máy thu hoặc dựng phim này thì viết và vẽ phim khác. Không bớt nội dung để kịp hàng.

### 2. Đề tài và nguồn
Đối chiếu phim đã làm trong `youtube-channels.md` và `grep -h "T='" $F/*/goi.sh`. Tìm ít nhất 3–4 nguồn gốc (bài nghiên
cứu, sử liệu, trang chính thức), đọc thật rồi mới viết:
```
python3 -I $K/scripts/epmc.py 5 '<câu tìm Europe PMC>'
python3 -I $K/scripts/doc-trang.py <tệp html đã tải> '<regex>' <số đoạn>
```
Tệp tải về để trong thư mục trống riêng ở scratchpad. Chỉ đọc tóm tắt thì ghi "đọc phần tóm tắt". Chỗ các nguồn cãi
nhau hoặc chưa chắc thì nói luôn trong phim: đó là phần làm kênh đáng tin.

### 3. Tạo thư mục phim
```
python3 $K/scripts/phim-moi.py <slug phim mẫu> <slug mới>
```
Script chép khung, đổi đường dẫn, thay `dung.sh`, `tiep.sh`, `parse.py` bằng bản chuẩn (có bước chặn lỗi), rồi in các dòng còn
gọi tên cảnh cũ. Phải sửa hết các dòng đó. Sửa tay thêm `goi.sh` (tiêu đề `T='…'` tối đa 100 ký tự, thẻ tags), `mo-ta.py`,
`thumb.mjs`.

### 4. Kịch bản
Viết `script1.txt`, `script2.txt` theo `references/kich-ban.md`, rồi:
```
cd $F/<slug>; python3 parse.py && ../.vieneu-venv/bin/python timeline_tam.py    # truyện ngủ: python3 tam.py
```
Độ dài tạm chỉ là ước lượng, có giọng đọc ra ngắn hơn tới 25 giây. Nhắm khoảng 8 phút 30 để bản thật không hụt mốc 8 phút.

### 5. Thu giọng (chạy nền)
```
zsh $F/khoa.sh zsh $F/<slug>/thu.sh 0 2 ''
```
Mỗi câu thu 2 bản, Whisper nghe lại và chấm, câu nghi sai vào `bad.json`. Với bản làm lại, chép kịch bản cũ và
`parse.py` vào `st/cu/p/`, chạy `python3 ../remap.py ../<slug cũ>` để giữ câu đã thu, rồi `thu-them.sh 0 2 ''`.

### 6. Vẽ cảnh trong lúc chờ thu
Viết hàm vẽ trong tệp js riêng của phim, ghép vào `lap.py`, xuất ảnh thử và **tự xem ảnh** bằng Read. Chi tiết ở
`references/ve-canh.md`. Làm luôn `python3 mo-ta.py` và `node thumb.mjs`, xem ảnh bìa.

### 7. Chấm giọng và trộn tiếng
```
cd $F/<slug>; python3 ../xembad.py
```
Whisper hay nhầm chữ đồng âm (tr/ch, s/x, gi/d/r, hỏi/ngã), số và tên nước ngoài: những câu đó coi là đạt. Câu sai thật
thì để lại trong `bad.json`, rồi chạy nền `zsh $F/khoa.sh zsh $F/<slug>/tiep.sh` (thu lại rồi trộn). Không còn câu nào thì
`echo '[]' > bad.json` rồi chạy như trên. Sai hoài một chữ thì đổi chữ, đừng thu mãi.

`tiep.sh` in độ dài và âm lượng thật, và báo lỗi nếu trộn hỏng. Thấy `CHUA DU 8 PHUT` thì viết thêm cảnh, đừng dựng. Đủ rồi thì
xem ảnh theo giọng thật:
```
zsh ../anhthu.sh $PWD r1
```

### 8. Quét lỗi và dựng (chạy nền)
```
zsh $F/quet.sh $F/<slug> && zsh $F/khoa.sh zsh $F/<slug>/dung.sh
```
`quet.sh` vẽ thử mỗi 0,1 giây. Cần bước này vì một cảnh lỗi có thể làm hỏng một trong bốn đoạn dựng mà lệnh vẫn báo xong.
Thấy dòng `LOI` thì sửa trước khi dựng.

### 9. Kiểm tra thành phẩm
```
python3 $K/scripts/kiem-phim.py <slug>
```
Lệnh này soi số khung hình, độ dài, âm lượng, phụ đề, tiêu đề, mô tả và gói đăng. Còn dòng `HỎNG` thì chưa đăng. Nó không nhìn
được hình, nên vẫn mở `tong.jpg` và ảnh bìa bằng Read để tìm cảnh trống, chữ bị che, và đọc lại mô tả.

### 10. Đăng
Theo `references/dang-youtube.md`. Sau khi công khai, kiểm chứng từ bên ngoài:
```
python3 -I $K/scripts/kt.py <mã video>
```
Đạt khi thấy `private false`, `unlisted false`, `OK`, `phu de vi True`, `ghi cong False`.

### 11. Dọn và ghi lại
Đóng thẻ mình mở, trả tài khoản YouTube về như cũ. Xóa thư mục tạm của chính phim này sau khi thấy bản mp4 trong
`thanh-pham` cùng dung lượng. Ghi vào `youtube-channels.md`: slug, kênh, tiêu đề, link, độ dài.

Báo người dùng ngắn gọn: link, kênh, độ dài, và việc nào còn chờ họ. Chỉ nói "đã công khai" khi `kt.py` xác nhận.

## Giới hạn

- Google hỏi "Verify it's you", mật khẩu hoặc mã OTP thì dừng ở đó và nhờ người dùng tự làm. Không ghi mã hay số điện
  thoại vào tệp nào.
- Chỉ dùng tài khoản trong `references/tai-khoan.local.md`, và tránh những tài khoản tệp đó ghi là không được dùng.
- Chỉ dùng giọng có sẵn của VieNeu, không nhái giọng người thật. Nhân vật tự dựng thì ghi rõ trong mô tả.
- Khai báo nội dung tạo bằng AI khi tải lên (`dien.js` đã bật sẵn).
- Phim sức khỏe, tiền bạc: không đưa lời khuyên như bác sĩ hay cố vấn tài chính.
