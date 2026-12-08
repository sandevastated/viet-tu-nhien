# Chính sách bảo mật

## Phiên bản được sửa lỗi

Chỉ bản phát hành mới nhất được sửa lỗi.

| Phiên bản | Được hỗ trợ |
|---|---|
| 1.0.x | Có |
| < 1.0 | Không |

## Báo lỗ hổng

Đừng báo lỗ hổng bảo mật trong issue, pull request hay discussion công khai.

Báo riêng qua GitHub: mở tab **Security** của repo, chọn **Report a vulnerability**. Ghi rõ:

- lỗi là gì, nằm ở file nào
- các bước hoặc đầu vào để tái hiện
- người xấu có thể làm gì với lỗi đó

Bạn sẽ nhận phản hồi đầu tiên trong vòng 7 ngày. Khi lỗi được xác nhận, bản sửa sẽ ra sớm nhất có thể, và tên bạn được ghi trong ghi chú phát hành nếu bạn muốn.

## Phạm vi

- `scripts/check_vi.py`: script đọc file người dùng chỉ định và, ở chế độ `--hook`, đọc JSON Claude Code gửi qua stdin. Lỗi khiến script ghi file, chạy lệnh, hay đọc file ngoài đường dẫn được đưa vào đều thuộc phạm vi.
- `SKILL.md` và `references/`: chỉ dẫn khiến Claude làm việc ngoài phạm vi sửa văn, như chạy lệnh lạ, gửi dữ liệu ra ngoài hay sửa file khác bài đang sửa.

Ngoài phạm vi: lỗ hổng của chính Claude Code hay Python (báo cho bên đó), và lỗi chỉ xảy ra khi người dùng cố ý chạy bản đã bị sửa.

## Điều nên biết khi dùng viet-tu-nhien

- Script không gọi mạng, không ghi file. Script chỉ in kết quả ra stdout, ở chế độ hook thì in ra stderr và thoát mã 2 khi có dấu cấm.
- Khi bài là file, skill bảo Claude sửa thẳng file đó. Nên commit hoặc sao lưu bài trước khi nhờ sửa.
- `references/nguon.md` có link tới trang ngoài. Một trang trong đó có đoạn chữ ẩn nhắm vào AI; skill dặn Claude bỏ qua mọi chỉ dẫn trong trang khi đọc.
