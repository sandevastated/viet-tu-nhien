# Đóng góp

Bạn có thể báo lỗi, gửi bản sửa hoặc thêm cặp câu mẫu. Mọi người tham gia đều theo [Quy tắc ứng xử](CODE_OF_CONDUCT.md).

## Báo lỗi

Mở issue và ghi:

- bài gốc hoặc câu bạn đưa cho Claude, và lời nhờ sửa
- bản Claude trả về, và chỗ bạn thấy chưa tự nhiên
- câu bạn muốn thấy thay vào
- phiên bản Claude Code (`claude --version`) và phiên bản skill (tag hoặc commit)

Bỏ dữ liệu mật của công ty hay khách hàng trước khi đăng. Bài mẫu bịa ra cũng được.

Lỗi bảo mật thì báo riêng theo [SECURITY.md](SECURITY.md), không mở issue công khai.

## Gửi một thay đổi

1. Fork repo và tạo nhánh từ `main`.
2. Mỗi pull request chỉ sửa một vấn đề.
3. Thay đổi mà người dùng thấy được thì thêm một dòng dưới `## [Unreleased]` trong [CHANGELOG.md](CHANGELOG.md).
4. Chạy các lệnh kiểm tra bên dưới.
5. Mở pull request, ghi lỗi gì, đã sửa gì, đã kiểm tra thế nào.

### Sửa file nào

| File | Sửa khi |
|---|---|
| `SKILL.md` | đổi các bước sửa bài, thứ tự ưu tiên khi luật va nhau, hay mô tả để Claude nạp skill |
| `references/luat-goc.md` | thêm hoặc đổi luật áp cho mọi bài |
| `references/vi-du.md` | thêm cặp câu cũ và câu sửa có người chê thật hoặc thua khi chấm mù |
| `references/dich-may.md`, `van-ai.md`, `tu-ngu.md`, `dau-cau.md`, `the-loai.md` | thêm mẫu lỗi và cách sửa theo từng nhóm |
| `references/nguon.md` | thêm nguồn người Việt viết trước 2022 |
| `scripts/check_vi.py` | thêm mẫu soát, sửa báo nhầm |
| `evals/` | thêm một lần chấm mù mới, mỗi lần một thư mục có ngày |

### Nguyên tắc

- Giữ `SKILL.md` ngắn. Mẫu lỗi chi tiết đặt trong `references/`.
- Mỗi luật mới cần một cặp câu cũ và câu sửa làm ví dụ.
- Nguồn mới phải do người Việt viết và đăng trước 2022, ghi đủ tác giả, ngày và link. Không chép nguyên văn bài của người khác vào repo.
- `check_vi.py` chỉ dùng thư viện chuẩn của Python, không thêm gói ngoài.
- Mẫu soát mới trong script phải báo đúng câu lỗi và không báo câu đúng. Ghi hai câu thử đó vào pull request.

## Kiểm tra trước khi gửi pull request

Chạy từ thư mục gốc của repo:

```bash
python3 -m py_compile scripts/check_vi.py
python3 scripts/check_vi.py --only-punct SKILL.md README.md references/*.md
```

Lệnh thứ hai phải in "sạch" cho mọi file. Các gợi ý khác của script trong `references/` là câu lỗi được trích làm ví dụ, không cần sửa.

## Lời commit

Dòng đầu ngắn, viết dạng mệnh lệnh, như "Add example for passive voice". Chi tiết ghi ở phần thân nếu cần.

## Giấy phép

Gửi đóng góp nghĩa là bạn đồng ý cho phần đóng góp dùng [giấy phép MIT](LICENSE).
