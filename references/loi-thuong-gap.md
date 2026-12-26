# Lỗi thường gặp

## Máy và hàng chờ

| Thấy | Nguyên nhân và cách xử lý |
|---|---|
| `/Volumes/External` không có | ổ chưa cắm. Nhờ người dùng cắm, đừng tạo lại thư mục |
| Hàng chờ đứng yên | `cat $F/.may-ban/pid` rồi `ps -p`. `khoa.sh` tự bỏ khóa của tiến trình đã chết |
| Phiên bị đóng | việc nền chết theo. Kiểm tra từng phim: `voices/cand`, `bad.json`, `mix2.wav`, `seg/*.mp4`, `*.mp4`, rồi chạy lại đúng bước dở |
| Chạy hai việc nặng cùng lúc | máy hết bộ nhớ, cả hai chậm. Luôn qua `khoa.sh` |

## Giọng

| Thấy | Xử lý |
|---|---|
| Thu xong mà không có tệp | thiếu `voices/cand`. Xem `gen0.log` |
| Vẫn đọc chữ cũ sau khi sửa câu | xóa `voices/cand/<id>_*.wav` và khóa của câu đó trong `scores.json`, `scores_0.json`, `scores_1.json` |
| Thêm hay bớt câu làm lệch mã | mã câu đánh theo thứ tự. Dùng `remap.py`, đừng sửa tay |
| Điểm thấp hoài | đọc bản nghe được: đồng âm thì bỏ qua, sai thật thì đổi chữ |
| Phim hụt 8 phút sau khi trộn | thêm cảnh có nội dung rồi `remap.py`, không giảm tốc độ đọc |

## Hình

| Thấy | Xử lý |
|---|---|
| `Identifier … has already been declared` | trùng tên trong `film.js`, đổi tên trong tệp của phim |
| `Cannot read … 'shoe'` | id nhân vật chưa khai báo |
| Chữ có chân | dùng `'Bold'` thay `'ExtraBold'` |
| Dựng xong nhưng thiếu hình | một đoạn `seg` chết. So số khung với `frames.txt`, chạy `quet.sh`, sửa, dựng lại |
| Phụ đề quá dài | `timeline.py` đời mới tự tách dòng trên 60 ký tự. Phim chép từ khung cũ thì lấy tệp này từ `chia-deu` |

## Lệnh trên máy này

- zsh dừng cả lệnh khi mẫu `*` không khớp gì: thêm `(N)` hoặc dùng `find`.
- `sed` của macOS không hiểu `\b`: dùng Python để thay chữ.
- Đổi slug bằng tìm–thay toàn tệp làm hỏng tiêu đề và thẻ có chữ trùng slug (từng xảy ra với `buffet`). `phim-moi.py` chỉ
  đổi trong đường dẫn vì lý do này.
- zh.wikisource trả lỗi 429 khi hỏi nhanh: cách nhau vài giây.
- Xóa bằng đường dẫn đầy đủ, không `cd` rồi `rm *`.
