# Chấm mù lần 4: sửa văn, ngày 4/12/2026

Ba bài nháp nhiều lỗi (giải thích CAPI, report tháng 11, email gửi dev) được hai bên sửa. Một bên dùng skill bản sau audit, bên kia chỉ có CLAUDE.md. Người dùng chọn 1B 2B 3B.

| Đề | Bài thắng |
|---|---|
| 1. Giải thích CAPI | không skill |
| 2. Report tháng 11 | không skill |
| 3. Email gửi dev | có skill |

Skill thắng 1 trên 3 đề. Script không bắt được lỗi nào ở cả 6 bản sửa. Qua bốn lần chấm, skill thắng 3/4, 3/5, 0/5 rồi 1/3.

## Bản có skill sửa quá tay ở hai đề thua

Đề 1, bản có skill bỏ hết tiêu đề và gộp các câu ngắn thành câu dài có từ nối. Bản thắng giữ khung bài gốc: vẫn có tiêu đề, chỉ đổi tiêu đề cụt thành tiêu đề nói ý chính, và giữ câu ngắn ("Trình duyệt ngày càng chặn nhiều. iOS 14 hạn chế theo dõi.").

Đề 2, bản có skill bỏ đoạn mở đầu có tiêu đề và đổi đoạn nguyên nhân thành ba gạch đầu dòng, gạch cuối cụt ("Deduplication cấu hình chưa đúng."). Bản thắng giữ đoạn văn, thêm con số "thiếu 1.310 so với Shopify". Bản thắng vẫn còn "Cửa sổ phân bổ (attribution window, ...)" và chú thích trong ngoặc, tức là phạm luật D2 và lỗi 1 của skill, nhưng người dùng vẫn chọn.

Đề 3, bản có skill thắng. Bản này ghi rõ nguyên nhân chỉ là phỏng đoán và để team chọn cách sửa ("Team xem cách nào hợp hơn nhé"), đúng ý D5.

Giả thuyết: mục "Bốn lỗi hay gặp nhất" rút từ chấm mù viết bài mới, nên khi sửa văn nó đẩy Claude dựng lại bài (bỏ tiêu đề, gộp câu, đổi đoạn thành danh sách). Người dùng muốn bản sửa giữ khung bài gốc và chỉ sửa câu hỏng.

Người dùng xác nhận. SKILL.md sửa cùng ngày:

- Bỏ mục "Bốn lỗi hay gặp nhất". Thêm luật giữ khung bài gốc (tiêu đề, chia đoạn, đoạn văn hay danh sách, độ dài câu) và bước 5 so bản sửa với bài gốc để trả lại chỗ dựng lại không cần thiết.
- Xử lý bốn rủi ro từ lần audit: thuật ngữ giữ khái niệm, chữ dịch nghe lạ thì đổi về tiếng Anh (R1); bắt buộc sửa nhãn mở câu và tiêu đề cụt như dấu cấm (R2); email gửi người chuyên môn chỉ hỏi và đưa thông tin (R3); cặp câu mới phải được người dùng duyệt trước khi ghi vào vi-du.md (R4).
- vi-du.md ghi chú rằng các cặp lần 2, lần 3 rút từ bài viết mới, không dùng để dựng lại bài khi sửa văn.
