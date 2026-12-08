# Chấm mù lần 3, ngày 4/12/2026

Dùng skill bản đã sửa sau lần 2: bài giải thích phải định nghĩa ngay câu đầu, so sánh đời thường thành tuỳ chọn, có thêm mục ghi chú wiki. Lần này dùng 5 đề mới, vẫn giữ 5 thể loại cũ. Bản không có skill vẫn đọc CLAUDE.md và vẫn bị hook soát dấu.

| Đề | Người dùng chọn | Bài thắng |
|---|---|---|
| 1. Giải thích ROAS | 1A | không skill |
| 2. Report trước và sau khi bật CAPI | 2B | không skill |
| 3. Email báo AddToCart không bắn | 3B | không skill |
| 4. Wiki về deduplication | 4B | không skill |
| 5. Trả lời chủ shop vì sao số đơn lệch | 5B | không skill |

Skill thua cả 5 đề. Qua ba lần chấm, skill thắng 3 trên 4 đề, rồi 3 trên 5, rồi 0 trên 5. Script bắt được 3 lỗi nhỏ ở bài không có skill, còn bài có skill không có lỗi nào. Người dùng vẫn chọn bài không có skill. Nghĩa là các lỗi script bắt không phải thứ quyết định bài nào đọc tự nhiên hơn.

## Năm bài có skill thua theo bốn kiểu giống nhau

Bài có skill chèn chú thích trong ngoặc ngay giữa câu, như "EMQ, điểm Meta chấm mức khớp thông tin khách trong event, thang 10", "pixel (gửi từ trình duyệt của khách)", "ROAS (return on ad spend)". Đây là luật "thuật ngữ chú nghĩa một lần" bị áp quá tay.

Bài có skill nhồi thêm chi tiết thay vì giải thích lý lẽ. Ở đề 1, bài nhắc thêm cột Purchase ROAS và attribution window. Bài thắng dành chỗ đó để tính một ví dụ hoà vốn cho người mới hiểu vì sao ROAS 4 chưa chắc có lãi. Đây là luật vừa thêm ở lần 2 ("dùng chỗ đó đưa thêm thông tin thật") bị áp thành khuôn.

Câu của bài có skill ngắn, cụt, ít từ nối ("Vì hai bên đếm khác nhau. Shopify đếm mọi đơn khách đặt."). Bài thắng có những câu dài hơn, nối bằng "Nói cách khác", "Vì vậy", "Lỗi ngược lại cũng có", nên đọc trôi hơn.

Bài có skill dùng danh sách ngược chỗ. Ở đề 2, bốn giới hạn là danh sách thật nhưng bị viết dồn thành một đoạn đặc. Ở đề 3, email lại thành biểu mẫu: một danh sách thông tin, một danh sách ba câu hỏi. Bài email thắng kể các bước theo thứ tự, đưa một phỏng đoán có ghi rõ là phỏng đoán, rồi nhờ team kiểm tra.

Giả thuyết: CLAUDE.md đã làm phần lớn việc. Skill càng thêm luật thì bài càng giống làm theo khuôn. Ba lần chấm cho thấy điểm giảm dần khi skill dày lên.

Người dùng xác nhận và đồng ý cắt gọn skill. Những gì đã đổi cùng ngày:

- SKILL.md bỏ 11 luật lõi, chỉ còn bốn lỗi rút từ chấm mù và cách sửa văn. Skill chỉ nạp khi người dùng nhờ sửa văn hoặc viết lại, không tự nạp mỗi lần viết bài mới. Dòng cuối của CLAUDE.md đổi theo.
- the-loai.md bỏ các khuôn theo thể loại, chỉ giữ email, report, ghi chú wiki với những điều người dùng đã chê hoặc đã chọn.
- vi-du.md bỏ các bảng câu mẫu chung, chỉ giữ câu người dùng chê và câu làm bài thua khi chấm mù.
- dich-may.md và dau-cau.md nới hai luật: câu dài nối bằng từ nối thì được giữ, viết tắt chỉ giải nghĩa khi người đọc chưa biết.
- check_vi.py không còn báo "có ... giới hạn:" khi ngay sau đó là danh sách xuống dòng.
