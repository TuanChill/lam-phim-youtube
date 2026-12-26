# Đăng lên YouTube

Dùng công cụ `mcp__chrome-devtools__*` (nạp bằng ToolSearch) và lệnh `chrome-profile` để vào đúng tài khoản. Các đoạn js nằm
trong `scripts/youtube/`: truyền đường dẫn qua `sourcePath` của `evaluate_script`; công cụ từ chối đường dẫn thì dán nội dung
vào `function`.

`dung.sh` gọi sẵn `goi.sh`, tạo thư mục tạm `W=…/.kenh-youtube-tam-N` có mp4, `subtitles_vi.srt`,
`dien.js` (điền tiêu đề, mô tả, thẻ, khai báo AI, không dành cho trẻ em, ngôn ngữ) và `anh-thu-nho.jpg`. Đừng chạy lại `goi.sh`
khi đang tải lên: nó ghi đè mp4.

## Các bước

1. **Mở thẻ.** Mã kênh, profile, authuser ở `tai-khoan.local.md`.
   ```
   chrome-profile open --json --no-activate <profile> "https://studio.youtube.com/channel/<mã>/videos/upload?d=ud" | grep bind_selector
   ```
   `list_pages`, tìm thẻ có đúng `cdp-open=…`, rồi `navigate_page` tới cùng địa chỉ, thêm `&authuser=N` nếu bảng có ghi.
   Lần mở đầu hay ra trang lỗi nên bước này cần thiết. Xem `#entity-name` có đúng tên kênh chưa.
2. **Tải mp4.** `take_snapshot` ra tệp, tìm uid của nút `Select files|Chọn tệp`, `upload_file`.
3. **Chờ link**: `1-cho-link.js`. Ghi lại mã video.
4. **Điền thông tin**: `W/dien.js`. Đọc kết quả: tiêu đề đủ chữ, `ai` và `kid` là `true`.
5. **Ảnh bìa** (chỉ kênh đã xác minh điện thoại): snapshot, nút `Upload file|Tải tệp lên`, `upload_file` `anh-thu-nho.jpg`.
6. **Phụ đề**: `2-mo-phu-de.js`, snapshot, nút `Continue|Tiếp tục`, `upload_file` tệp srt, rồi `3-luu-phu-de.js`. `cap` phải là
   mấy câu đầu của phim.
7. **Bản quyền**: `4-ban-quyen.js`, lặp tới khi `ok:true`. Có khiếu nại thì không công khai, báo người dùng.
8. **Công khai**: `5-cong-khai.js`, `ck` phải là `true`.
9. **Kiểm chứng**: `python3 -I $K/scripts/kt.py <mã>`. Phụ đề đôi khi vài phút sau mới hiện.
10. **Bình luận mở đầu.** Kênh phụ thì đổi kênh trước (mục dưới). Mở `https://www.youtube.com/watch?v=<mã>[&authuser=N]`, thay
    `@HANDLE` và `TEXT` trong `binh-luan.js` rồi chạy. Bình luận là một câu hỏi cụ thể từ phim, viết như người dẫn. Script tự
    dừng nếu đang ở sai tài khoản.
11. **Trả lại như cũ**: đổi về kênh cũ, đóng thẻ mình mở.

## Đổi kênh

Chạy `doi-kenh.js` để mở danh sách, `take_snapshot`, rồi dùng công cụ `click` thật trên uid của chữ `"@handle"`. Bấm bằng script
không còn tác dụng. Đổi về cũng làm vậy.

## Khi vướng

- "Verify it's you", đăng nhập lại, mã OTP: dừng, giữ nguyên thẻ, nói người dùng cần bấm gì.
- uid và mã thẻ đổi sau mỗi lần trang tải lại: `list_pages` và chụp lại trước khi bấm.
- Hộp tải lên mất giữa chừng: tìm bản nháp trong danh sách video trước khi tải lại, để khỏi có hai bản.
