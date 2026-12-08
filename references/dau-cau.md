# Dấu câu và trình bày

## Ba dấu cấm

Đây là quy ước của người dùng, không phải chuẩn tiếng Việt: ngữ pháp tiếng Việt vẫn coi gạch ngang là dấu câu hợp lệ (A48). Quy ước này áp cho mọi chữ viết cho người dùng.

Chấm giữa (U+00B7), gạch dài (U+2014), gạch ngắn (U+2013), kể cả dạng thực thể HTML của chúng (middot, mdash, ndash viết sau dấu và). Không dùng ở đâu: câu trả lời, file, tiêu đề, thiết kế, alt text.

| Thay vì | Viết |
|---|---|
| Meta [gạch dài] nền tảng quảng cáo lớn nhất | Meta, nền tảng quảng cáo lớn nhất, ... |
| Đơn bị thiếu [gạch dài] pixel bị chặn | Đơn bị thiếu vì pixel bị chặn |
| 2020 [gạch ngắn] 2022 | 2020 đến 2022, hoặc 2020-2022 |
| Drop 01 [chấm giữa] 11 tháng 12 | Drop 01 mở ngày 11 tháng 12 |
| Mục A [chấm giữa] Mục B [chấm giữa] Mục C | Mục A, Mục B, Mục C; hoặc xuống dòng |

Kiểm: `python3 scripts/check_vi.py --only-punct <file>` (bắt cả các biến thể gạch dài hiếm gặp).

## Dấu khác

- Dấu phẩy: đặt sau trạng ngữ đầu câu dài ("Khi khách mua xong, pixel gửi event."). Trạng ngữ ngắn chỉ thời gian, nơi chốn thì bỏ được ("Hôm qua shop có 12 đơn."). Không đặt phẩy giữa chủ ngữ và vị ngữ ("Pixel, gửi event" là sai), trừ khi chủ ngữ rất dài. Có "và" thì thường bỏ phẩy. (A48)
- Hai chấm: chỉ trước danh sách, ví dụ, lời trích. Không dùng sau một cái nhãn để mở câu ("Cách làm:", "Lý do:", "Câu trả lời ngắn:"), xem `van-ai.md`. Thay gạch dài bằng từ nối (vì, nên, nhưng, để) trước khi nghĩ tới hai chấm. Chữ sau hai chấm viết thường, trừ khi là câu trích hoặc danh sách.
- Ngoặc kép: cho lời trích, tên nút, tên màn hình ("bấm "Lưu""), và từ dùng với nghĩa đặc biệt hoặc ý mỉa. Không dùng ngoặc kép để nhấn mạnh. (A48)
- Ba chấm: hạn chế; trong văn bản công việc gần như không cần.
- Dấu chấm than: không dùng trong văn bản công việc (quy ước nhà; chuẩn chung vẫn cho phép ở câu cầu khiến).
- Khoảng trắng: một dấu cách sau dấu câu, không dấu cách trước dấu câu.

## Viết hoa

- Tiêu đề viết hoa chữ đầu và tên riêng thôi: "Cách cài pixel trên Shopify", không "Cách Cài Pixel Trên Shopify".
- Tên riêng tiếng Anh giữ nguyên cách viết của hãng: Shopify, Ads Manager, Events Manager.
- Tên nút, tên màn hình viết đúng như trên giao diện. Thuật ngữ tiếng Việt thường không viết hoa từng chữ: "học máy", không "Học Máy".
- Viết tắt người đọc chưa biết thì giải nghĩa một lần, gọn: "CAPI (Conversions API)". Người trong nghề đã quen thì không cần. Không nhồi cả câu giải thích vào ngoặc giữa câu. (chấm mù lần 3)
- Sau dấu hai chấm trong câu: viết thường.
- Thứ và tháng viết bằng chữ: "thứ Hai", "tháng Năm". Tên phòng ban, cơ quan viết hoa chữ đầu của cụm: "Phòng Kinh doanh", không "Phòng Kinh Doanh". Chức vụ chung viết thường ("trưởng phòng"), chỉ viết hoa khi đi liền tên người. (A45, A47)

## Số và đơn vị

- Số từ 1 đến 9 trong câu thường có thể viết chữ hoặc số; bảng và số liệu luôn viết số. Giữ một cách trong cả bài.
- Tiền: "150.000 đồng" hoặc "150k" (văn nội bộ); USD viết "$50" hoặc "50 USD", giữ một cách.
- Dấu phẩy thập phân, dấu chấm hàng nghìn: 3,14; 1.234.567. Có dấu cách giữa số và đơn vị: 250 GB. Phần trăm viết liền như báo chí: 20%. (A1, A45)
- Không viết số có 0 đứng đầu trong câu văn: "một năm", "1 năm", không "01 năm". (A38)
- Ngày: "4/12/2026" hoặc "4 tháng 12"; không "Dec 4".

## Bố cục

- Đoạn văn 2 đến 4 câu. Đoạn dài hơn thì tách.
- Gạch đầu dòng chỉ cho danh sách thật. Mỗi gạch đầu dòng là một cụm hoặc một câu, không phải cả đoạn.
- Bảng cho so sánh nhiều thuộc tính. Ô bảng ngắn.
- In đậm ít. Không in đậm cả câu.
