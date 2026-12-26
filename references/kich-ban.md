# Viết kịch bản

## Cú pháp `script1.txt`, `script2.txt`

Hai tệp nối nhau thành một phim; chia đôi cho dễ sửa.

```
@dg:tivi|MƯỜI GIỜ TỐI|navy|
Mười giờ tối. Khoa với Vy ngồi coi một cuộc thi hát.
@living|TÒ MÒ MỖI TỐI|green|nam:happy
Chào bạn, mình là Nam, và đây là Tò Mò Mỗi Tối.
[#list:NĂM CÂU HỎI TỐI NAY;Da gà ở đâu ra?;Dựng lông để làm gì?@0.12,0.34] Năm câu hỏi. Da gà ở đâu ra? …

##1|DA GÀ Ở ĐÂU RA?|teal
Câu hỏi thứ nhất. Da gà ở đâu ra?
```

| Viết | Nghĩa |
|---|---|
| `@<nền>\|TIÊU ĐỀ\|màu\|nhân vật:nét mặt` | mở một cảnh. `dg:tivi` là cảnh tự vẽ, tiền tố riêng của phim; `living`, `office`, `lab`… là nền có sẵn trong `bg/` |
| `vy:worried>1happy` | đổi nét mặt từ câu thứ 1 (đếm từ 0); nhiều người thì cách nhau dấu phẩy |
| `##n\|TÊN CHƯƠNG\|màu` | thẻ chương; dòng ngay dưới là câu đọc trên thẻ |
| `{Darwin\|Đác Uyn}` | hiện chữ bên trái, đọc chữ bên phải. Dùng cho tên nước ngoài và số năm |
| `<<0.6` ở cuối dòng | nghỉ thêm 0,6 giây. Truyện ngủ dùng `~2.8` |
| `[eyes:ĐỂ Ý HAI TUẦN] …` | hiện biểu tượng Fluent Emoji kèm nhãn khi đọc câu đó |
| `[#list:Tựa;mục;mục@0.12,0.34] …` | bảng danh sách; mỗi số là phần của câu khi mục đó hiện ra |

Màu thường dùng: navy, teal, orange, purple, green, red. Mỗi dòng là một câu thu, **tối đa khoảng 45 chữ**: dài hơn thì
giọng dễ hụt hơi và phụ đề dồn cục.

Cú pháp có thể khác chút ít giữa các đời phim: thấy lạ thì đọc `parse.py` của phim vừa chép.

## Dàn bài

1. **Mở đầu, khoảng 3 cảnh**: vào giữa một tình huống cụ thể, có người, có giờ, có chuyện buồn cười. Không chào trước.
2. **Người dẫn chào** một câu, rồi bảng 5 câu hỏi hoặc 5 chặng.
3. **Năm chương.** Mỗi chương có một ý, một chuyện thật có nguồn, một ví dụ đời thường.
4. **Một cảnh nói thật**: nguồn nào còn cãi nhau, điều gì chưa ai chắc.
5. **Quay lại tình huống đầu phim** và khép nó lại.
6. **Điều mang về**, một câu hỏi cho người xem, rồi lời chào.

Bản dài 8 phút thường có 30–36 cảnh, 60–75 câu. Một phút khoảng 240 chữ. Truyện ngủ không cần chương hay câu hỏi: ít
chuyện xảy ra, nhiều chi tiết nhỏ, câu cuối càng lúc càng thưa.

## Giọng văn

- Câu ngắn, nói như kể cho bạn nghe. Hài khô: nói tỉnh bơ rồi bỏ đó, không giải thích câu đùa.
- Chi tiết đời thường Việt Nam (cái khăn, ly trà sữa, thẻ phòng tập) hơn là lời khuyên chung chung.
- Một nhân vật hoặc đồ vật biết "nói" chạy xuyên phim (tờ hóa đơn, con chuông, anh Kéo Dây) giúp nối các chương.
- Không đặt lời vào miệng nhân vật thật nếu nguồn không có. Truyền thuyết thì nói "người ta kể".
- Số liệu phải khớp nguồn; con số tự tính thì nói là "tính thử".

## Chữ giọng máy hay đọc sai

"sử" thành "sự" (đổi thành "sách"), "xúm", "Hả", tên "Miên". Số, năm, chữ viết tắt và tên nước ngoài luôn ghi cách đọc
trong `{…|…}`. "Muỗi" nghe thành "mũi" là lỗi của Whisper, không phải của giọng.

## Tiêu đề và mô tả

- Tiêu đề tối đa 100 ký tự: câu hỏi người ta thật sự thắc mắc, cộng một chi tiết lạ có trong phim. Không hứa điều phim
  không có.
- Mô tả dưới 4.900 ký tự, không có `<` hay `>`: tóm tắt, `NỘI DUNG` (mốc chương từ 0:00), `NGUỒN THAM KHẢO` (ghi rõ chỉ
  đọc tóm tắt nếu vậy), chỗ chưa chắc, nhân vật nào tự dựng, một câu hỏi, 3 hashtag.
