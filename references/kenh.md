# Sáu kênh

| Kênh | Chủ đề | Người dẫn | Giọng VieNeu, tốc độ `post.py` |
|---|---|---|---|
| Mây Và La Bàn | tâm lý, sách | Mây (id `may`), chương gọi là "chặng" | Mỹ Duyên, 1.3 |
| Hiên Nhà Kể Sử | lịch sử | cô Hiên, chương gọi là "hồi" | Quỳnh Anh, 1.12 |
| Tò Mò Mỗi Tối | khoa học đời thường | Nam (id `nam`), "câu hỏi" | Hải Đăng, 1.0 (đã nhanh sẵn, đừng tăng) |
| Ví Nhỏ Kể Chuyện | tiền bạc | Nam, "chặng" | Đức Trí, 1.36 |
| Đi Làm Bớt Mệt | công sở | Hạ, "chặng" | Ngọc Huyền, 1.03 |
| Ngủ Ngon Nghe Kể | truyện trước khi ngủ | giọng kể | Mỹ Duyên hạ tông 4%, khoảng 1.03, nghỉ khoảng 1,05 giây |

Tránh giọng "Thái Sơn" và "Ngọc Linh": hay nuốt chữ đầu câu.

## Đường vào Studio

Mã kênh, tên Chrome profile, `authuser`, handle và cách đổi kênh nằm trong `references/tai-khoan.local.md`. Tệp này chỉ có trên
máy người dùng, không đưa lên git. Chưa có thì hỏi người dùng rồi tạo, mỗi kênh một dòng:

| Kênh | Mã kênh | `chrome-profile` | `authuser` | Handle | Đã xác minh điện thoại |
|---|---|---|---|---|---|

Kênh chưa xác minh điện thoại thì không đặt được ảnh bìa riêng và không đăng được phim trên 15 phút.

## Phim mẫu để chép khung

Dùng phim xong gần nhất của kênh, vì khung mới hơn thì ít lỗi hơn: `ls -t $F/*/*.mp4 | head -20`. Tính đến 26/12/2026:

| Kênh | Slug |
|---|---|
| Mây Và La Bàn | `loi-che-dai` |
| Hiên Nhà Kể Sử | `lam-son-dai`, `can-voi-dai` |
| Tò Mò Mỗi Tối | `giong-minh-dai` |
| Ví Nhỏ Kể Chuyện | `gia-goc-dai` |
| Ngủ Ngon Nghe Kể | `chuyen-pha` |
| Đi Làm Bớt Mệt | `mot-tieng` |

Kênh Ngủ Ngon có khung riêng (`tam.py`, `dung-film.py`, chuyển cảnh chậm, tiếng nền), nên đừng chép từ kênh khác.
Các khung còn mượn tệp của phim cũ hơn (`mua-do-khong-can`, `thao-tung-tam-ly`, `dem-mua-nha-ngoai`, `lo-banh-mi`, `thu-vien`): đừng
dời, đổi tên hay xóa thư mục phim cũ nào, kể cả khi ổ đầy.
